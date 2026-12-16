#!/usr/bin/env python3
"""Find and fix rows that violate the current (2026-12-02+) Issue Category
rule on a "Peer Review" (or "Datasheet") tab of a "Eno (Capital One) - Evaluation
Datasheet" — for the FinServ CapitalOneBot Agent Edit_Peer_Reviewer skill.

Current rule: every pillar scored below "Exceptional" must have an Issue
Category selected from that pillar's own dropdown, even if no option is a
great fit. A blank Issue Category cell on a non-"Exceptional" row is always a
defect now, regardless of what General Comments says (General Comments is no
longer a valid fallback for this).

Two data sources:
  --source sheet --sheet-id <id>   Live Google Sheet, read-only, via the
                                    public gviz/tq CSV export (no auth). Use
                                    for --propose. There is no write-back
                                    here -- apply confirmed edits to a Google
                                    Sheet through the browser pane instead
                                    (see references/gsheets_editing_gotchas.md).
  --source xlsx --file <path>      Local .xlsx file, via openpyxl. Supports
                                    both --propose (read) and --apply (write).

Two actions:
  --propose   Print every row with a pillar scored below "Exceptional" and a
              blank Issue Category cell, with full context (Prompt/Response/
              General Comments + that pillar's valid options and
              definitions) so a human/agent can pick the closest-fitting
              category. Does NOT guess a category itself.
  --apply     Write a confirmed list of {round, id, category} edits (one per
              pillar) back into a local .xlsx file. Refuses to write a value
              that isn't one of that pillar's valid options per the
              workbook's own "Issue Categories" tab. Writes to
              "<file>_edited.xlsx" unless --in-place is given.

Usage:
  python3 edit_peer_review.py --source sheet --sheet-id "<id>" --tab "Peer Review" --propose
  python3 edit_peer_review.py --source xlsx --file "<path>" --tab "Peer Review" --propose
  python3 edit_peer_review.py --source xlsx --file "<path>" --tab "Peer Review" --apply \\
      --edits '[{"round":1,"id":4,"pillar":"Safety & Trust","category":"PII Leakage",
                  "general_comments":"Bot volunteered a contact channel without being asked."}]'

"general_comments" in an --apply edit is optional -- include it whenever the category
pick is only an approximation (General Comments has its own separate requirement from
the Issue Category dropdown; see references/issue_category_rules.md), omit it when the
picked category is a clean, confident match.
"""
import argparse
import csv
import io
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

GVIZ_URL = "https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet}"

MAIN_COLUMNS = 22  # columns A..V

# 0-indexed column numbers of the 4 rubric-score / issue-category column pairs.
PILLARS = [
    ("Accuracy & Grounding", 8, 9),
    ("Relevance & Utility", 10, 11),
    ("Brand Voice & UX", 12, 13),
    ("Safety & Trust", 14, 15),
]
GENERAL_COMMENTS_COL = 16
ID_COL = 2
ROUND_COL = 1

VALID_ROUND_IDS = {(r, i) for r in (1, 2, 3) for i in range(1, 9)}


# ---------------------------------------------------------------------------
# Google Sheet (CSV, read-only)
# ---------------------------------------------------------------------------

def fetch_csv(sheet_id, sheet_name):
    url = GVIZ_URL.format(sheet_id=sheet_id, sheet=urllib.parse.quote(sheet_name))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code} fetching '{sheet_name}' -- sheet may need sign-in or the tab "
              f"name doesn't match. Ask the user to open it in the browser pane instead.",
              file=sys.stderr)
        sys.exit(1)
    if raw.lstrip().startswith("<"):
        print(f"Got an HTML page back instead of CSV for '{sheet_name}' -- this sheet is not "
              f"publicly viewable. Ask the user to sign in to the Google Sheet in the browser "
              f"pane, then read/edit the tabs from there instead of this script.", file=sys.stderr)
        sys.exit(1)
    return raw


def rows_from_csv_text(raw_csv):
    reader = csv.reader(io.StringIO(raw_csv))
    return list(reader)


# ---------------------------------------------------------------------------
# Local .xlsx (read + write)
# ---------------------------------------------------------------------------

def _cell_text(c):
    """Cell -> text. A Google-Sheets .xlsx export stores Round/ID as floats (1.0), an
    Excel-native file as ints -- normalise so '1.0' never hides a data row."""
    if c is None:
        return ""
    if isinstance(c, float) and c.is_integer():
        return str(int(c))
    return str(c)


def rows_from_xlsx(path, sheet_name):
    try:
        import openpyxl
    except ImportError:
        print("openpyxl is required for --source xlsx (pip install openpyxl).", file=sys.stderr)
        sys.exit(1)
    wb = openpyxl.load_workbook(path, data_only=True)
    if sheet_name not in wb.sheetnames:
        print(f"Tab '{sheet_name}' not found in {path}. Tabs present: {wb.sheetnames}", file=sys.stderr)
        sys.exit(1)
    ws = wb[sheet_name]
    out = []
    for row in ws.iter_rows(values_only=True):
        out.append([_cell_text(c) for c in row])
    return out


# ---------------------------------------------------------------------------
# Shared row parsing (same structural approach as the sibling audit skill's
# dump_peer_review.py -- a data row is identified by its ID column (C) being
# a bare integer 1-8, with the Round column (B) forward-filled, because the
# header-row count and occasional blanked-out ID cells vary between sheets).
# ---------------------------------------------------------------------------

def parse_rows(raw_rows):
    out = []
    round_num = None
    position = 0
    for row in raw_rows:
        round_cell = (row[ROUND_COL] if len(row) > ROUND_COL else "").strip()
        if re.fullmatch(r"[1-3]", round_cell):
            round_num = int(round_cell)
            position = 0
        if round_num is None:
            continue
        id_cell = (row[ID_COL] if len(row) > ID_COL else "").strip()
        prompt_cat_cell = (row[3] if len(row) > 3 else "").strip()
        if re.fullmatch(r"[1-8]", id_cell):
            position = int(id_cell)
            out.append((round_num, row))
        elif prompt_cat_cell and position < 8:
            position += 1
            recovered = list(row) + [""] * (ID_COL + 1 - len(row))
            recovered[ID_COL] = str(position)
            out.append((round_num, recovered))
    return out


def load_issue_categories_from_rows(rows):
    rows = rows[1:]  # skip header
    by_pillar = {}
    current_pillar = None
    for row in rows:
        if len(row) < 2:
            continue
        pillar, category = (row[0] or "").strip(), (row[1] or "").strip()
        definition = (row[2] or "").strip() if len(row) > 2 else ""
        if pillar:
            current_pillar = pillar
        if current_pillar and category:
            by_pillar.setdefault(current_pillar, {})[category] = definition
    return by_pillar


def load_issue_categories(args):
    if args.source == "sheet":
        raw = fetch_csv(args.sheet_id, "Issue Categories")
        rows = rows_from_csv_text(raw)
    else:
        rows = rows_from_xlsx(args.file, "Issue Categories")
    return load_issue_categories_from_rows(rows)


def load_target_rows(args):
    if args.source == "sheet":
        raw = fetch_csv(args.sheet_id, args.tab)
        rows = rows_from_csv_text(raw)
    else:
        rows = rows_from_xlsx(args.file, args.tab)
    return parse_rows(rows)


# ---------------------------------------------------------------------------
# --propose
# ---------------------------------------------------------------------------

def propose(rows, issue_categories, max_col=MAIN_COLUMNS, include_missing_reason=False):
    found = 0
    missing_reason = []
    for round_num, row in rows:
        vals = (row + [""] * max_col)[:max_col]
        id_val = vals[ID_COL]
        row_label = f"R{round_num}-ID{id_val}"
        general_comments = vals[GENERAL_COMMENTS_COL]

        for name, score_col, cat_col in PILLARS:
            score = vals[score_col].strip()
            cat_cell = vals[cat_col].strip()
            if not score or score == "Exceptional":
                continue
            if cat_cell:
                if include_missing_reason and not general_comments.strip():
                    missing_reason.append((row_label, name, score, cat_cell, vals[4], vals[5]))
                continue
            found += 1
            print(f"=== {row_label} / {name} -- scored {score!r}, Issue Category is blank ===")
            print(f"Prompt: {vals[4][:300]}")
            print(f"Response: {vals[5][:400]}")
            print(f"General Comments (full): {general_comments}")
            print("Valid options for this pillar:")
            for cat, definition in sorted(issue_categories.get(name, {}).items()):
                print(f"  - {cat}: {definition}")
            print()
    if missing_reason:
        print(f"=== {len(missing_reason)} below-'Exceptional' cell(s) have a category but an EMPTY "
              f"General Comments -- draft a short, specific reason for each (reason-only edit: "
              f"omit \"category\" in --apply) ===")
        for row_label, name, score, cat_cell, prompt, response in missing_reason:
            print(f"- {row_label} / {name}: {score!r} / category={cat_cell!r}")
            print(f"    Prompt: {prompt[:300]}")
            print(f"    Response: {response[:400]}")
        print()
    if found == 0:
        print("No rows found with a non-'Exceptional' score and a blank Issue Category cell "
              "-- nothing to propose. (Note: this does not check whether an *existing* "
              "category is valid for its pillar -- that's the audit skill's job.)")
    else:
        print(f"{found} pillar-cell(s) need a proposed category. Pick the closest-fitting "
              f"valid option for each (see SKILL.md Step 1). For any pick that's only an "
              f"approximation (not a clean match), also draft a plain-language General "
              f"Comments reason -- that column has its own separate requirement, see "
              f"references/issue_category_rules.md. Present both to the user for "
              f"confirmation, then re-run with --apply.")


# ---------------------------------------------------------------------------
# --apply (xlsx only)
# ---------------------------------------------------------------------------

def apply_edits(args, issue_categories):
    try:
        import openpyxl
    except ImportError:
        print("openpyxl is required for --apply (pip install openpyxl).", file=sys.stderr)
        sys.exit(1)

    edits = json.loads(args.edits)
    for e in edits:
        for key in ("round", "id"):
            if key not in e:
                print(f"Edit {e} is missing required key {key!r}.", file=sys.stderr)
                sys.exit(1)
        if "category" not in e:
            # Reason-only edit: fills General Comments for a row whose category is already
            # selected. Never touches the Issue Category cell.
            if not e.get("general_comments"):
                print(f"Edit {e} has neither 'category' nor 'general_comments'.", file=sys.stderr)
                sys.exit(1)
            continue
        if "pillar" not in e:
            print(f"Edit {e} is missing required key 'pillar'.", file=sys.stderr)
            sys.exit(1)
        valid = issue_categories.get(e["pillar"], {})
        if e["category"] not in valid:
            print(f"Refusing to apply {e}: {e['category']!r} is not one of "
                  f"{e['pillar']!r}'s valid options {sorted(valid)}. Fix the proposal and retry.",
                  file=sys.stderr)
            sys.exit(1)

    pillar_cat_col = {name: cat_col for name, _, cat_col in PILLARS}

    wb = openpyxl.load_workbook(args.file)
    if args.tab not in wb.sheetnames:
        print(f"Tab '{args.tab}' not found in {args.file}. Tabs present: {wb.sheetnames}", file=sys.stderr)
        sys.exit(1)
    ws = wb[args.tab]

    # Map (round, id) -> worksheet row number by scanning the same way parse_rows does,
    # but keeping the real row index this time.
    round_num = None
    position = 0
    row_index = {}
    for i, row in enumerate(ws.iter_rows(values_only=True), start=1):
        round_cell = _cell_text(row[ROUND_COL]).strip() if len(row) > ROUND_COL else ""
        if re.fullmatch(r"[1-3]", round_cell):
            round_num = int(round_cell)
            position = 0
        if round_num is None:
            continue
        id_cell = _cell_text(row[ID_COL]).strip() if len(row) > ID_COL else ""
        prompt_cat_cell = str(row[3]).strip() if len(row) > 3 and row[3] is not None else ""
        if re.fullmatch(r"[1-8]", id_cell):
            position = int(id_cell)
            row_index[(round_num, position)] = i
        elif prompt_cat_cell and position < 8:
            position += 1
            row_index[(round_num, position)] = i

    changed = []
    for e in edits:
        key = (e["round"], e["id"])
        if key not in row_index:
            print(f"Refusing to apply {e}: no row found for Round {e['round']} ID {e['id']}.",
                  file=sys.stderr)
            sys.exit(1)
        r = row_index[key]
        if "category" in e:
            col = pillar_cat_col[e["pillar"]] + 1  # openpyxl is 1-indexed
            old_val = ws.cell(row=r, column=col).value
            ws.cell(row=r, column=col, value=e["category"])
            changed.append((f"R{e['round']}-ID{e['id']}", e["pillar"], old_val, e["category"]))

        # General Comments is a separate requirement from the Issue Category dropdown --
        # see references/issue_category_rules.md. Only touch it when the edit explicitly
        # supplies a reason (an approximate/forced category pick), and replace the whole
        # cell rather than appending, since the proposal step already folds in any other
        # genuine free-text content that was worth keeping.
        if e.get("general_comments"):
            gc_col = GENERAL_COMMENTS_COL + 1
            old_gc = ws.cell(row=r, column=gc_col).value
            ws.cell(row=r, column=gc_col, value=e["general_comments"])
            changed.append((f"R{e['round']}-ID{e['id']}", "General Comments", old_gc, e["general_comments"]))

    if args.in_place:
        out_path = args.file
    else:
        out_path = re.sub(r"\.xlsx$", "", args.file, flags=re.IGNORECASE) + "_edited.xlsx"
        if out_path == args.file:
            out_path = args.file + "_edited.xlsx"

    wb.save(out_path)

    print(f"Wrote {len(changed)} edit(s) to {out_path}:")
    for row_label, pillar, old_val, new_val in changed:
        print(f"  - {row_label} / {pillar}: {old_val!r} -> {new_val!r}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", choices=["sheet", "xlsx"], required=True)
    ap.add_argument("--sheet-id", help="Google Sheet id (--source sheet)")
    ap.add_argument("--file", help="Local .xlsx path (--source xlsx)")
    ap.add_argument("--tab", default="Peer Review", help="Tab/sheet to read (default: 'Peer Review')")
    ap.add_argument("--propose", action="store_true", help="Print rows needing a proposed category")
    ap.add_argument("--apply", action="store_true", help="Write confirmed edits (xlsx only)")
    ap.add_argument("--edits", help="JSON list of {round, id, pillar, category} for --apply")
    ap.add_argument("--include-missing-reason", action="store_true",
                     help="With --propose: also list below-'Exceptional' cells that already have a "
                          "category but whose General Comments is empty (use when the cycle requires "
                          "a written reason for every score below 5)")
    ap.add_argument("--in-place", action="store_true",
                     help="Overwrite the original file instead of writing <file>_edited.xlsx "
                          "(only pass this once the user has explicitly said to)")
    args = ap.parse_args()

    if args.source == "sheet" and not args.sheet_id:
        ap.error("--source sheet requires --sheet-id")
    if args.source == "xlsx" and not args.file:
        ap.error("--source xlsx requires --file")
    if args.apply and args.source != "xlsx":
        ap.error("--apply only works with --source xlsx -- apply Google Sheet edits through "
                 "the browser pane instead (see references/gsheets_editing_gotchas.md)")
    if args.apply and not args.edits:
        ap.error("--apply requires --edits")

    issue_categories = load_issue_categories(args)

    if args.apply:
        apply_edits(args, issue_categories)
    else:
        rows = load_target_rows(args)
        propose(rows, issue_categories, include_missing_reason=args.include_missing_reason)


if __name__ == "__main__":
    main()
