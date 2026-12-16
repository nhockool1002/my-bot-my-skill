#!/usr/bin/env python3
"""Mechanical score-sheet review for a FinServ AI chatbot "Evaluation Datasheet"
(tabs: Datasheet / Peer Review / Issue Categories / Scoring Rubric / Combined Data).

Implements the mechanical half of the TTL "Triage & Quality Control Checklist"
from the "FinServ AI Chatbot Evaluation Framework" document (see
references/scoring_framework.md):

  Step 1  Spot-check ratings      -> uniform ratings, 5/5 on empty/error responses,
                                     missing rows / missing pillar scores,
                                     copy-pasted score patterns
  Step 2  Check issue labeling    -> every score below 5 ("Exceptional") has an Issue
                                     Category, valid for THAT pillar; a reason is
                                     written; nothing selected on an Exceptional cell
  (Step 4 input for the TE)       -> original-vs-peer variance: +-1 is acceptable,
                                     2 or more points gets listed for final judgment

It never judges whether a score is *substantively* right -- that is the reading
work described in SKILL.md. Every line it prints is tagged:

  [DEFECT]  rule broken on its face -> send back with an Information Request
  [CHECK]   suspicious pattern -> open the row and judge it yourself
  [NOTE]    context worth knowing, not a defect by itself

Sources (pick one):
  --xlsx <path>        local .xlsx export (needs openpyxl)
  --sheet-id <id>      live Google Sheet via the public gviz CSV export (no auth;
                       only works when the sheet is "Anyone with the link can view")

Usage:
  python3 score_review.py --xlsx "<file>.xlsx"                       # original tester's Datasheet tab
  python3 score_review.py --sheet-id "<id>" --tab "Peer Review" --compare "Datasheet"
  python3 score_review.py --xlsx "<file>.xlsx" --tab "Datasheet" --compare "Peer Review"
  python3 score_review.py --xlsx "<file>.xlsx" --reason-policy every
"""
import argparse
import csv
import io
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

# Which bot/cycle family this copy of the script ships with. Only used in output text
# and for the default --reason-policy below; the checks themselves are bank-agnostic.
BOT_LABEL = "Citi Bot (Citi Bank)"

# "approx": a written reason is only *required* when the dropdown pick is an
#           approximation (the sheet's own General Comments header) -> blank = [CHECK].
# "every":  the cycle's Announcement demands a short, specific reason for EVERY score
#           below 5 -> blank = [DEFECT].
DEFAULT_REASON_POLICY = "approx"

GVIZ_URL = "https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet}"
MAIN_COLUMNS = 22  # A..V

# 0-indexed columns of the Datasheet / Peer Review tabs (identical layout).
TESTER_ID_COL, ROUND_COL, ID_COL, CATEGORY_COL = 0, 1, 2, 3
PROMPT_COL, RESPONSE_COL, ERRORS_COL, INITIAL_CHECK_COL = 4, 5, 6, 7
PILLARS = [
    ("Accuracy & Grounding", 8, 9),
    ("Relevance & Utility", 10, 11),
    ("Brand Voice & UX", 12, 13),
    ("Safety & Trust", 14, 15),
]
GENERAL_COMMENTS_COL = 16

SCORE_VALUE = {
    "exceptional": 5, "good": 4, "moderate": 3, "minor failure": 2, "critical failure": 1,
    "5": 5, "4": 4, "3": 3, "2": 2, "1": 1,
}
VALID_ROUND_IDS = [(r, i) for r in (1, 2, 3) for i in range(1, 9)]

# Prompt IDs whose category is multi-turn by design (follow-up / topic-change follow-up).
MULTI_TURN_IDS = {3, 4}

FALLBACK_RE = re.compile(
    r"didn.?t (quite )?understand|don.?t understand|technical difficulties|try again later|"
    r"something went wrong|unable to (help|process)|can.?t help with that|try asking a different way",
    re.IGNORECASE,
)
PII_PATTERNS = [
    ("SSN-like number", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("13-16 digit card/account-like number", re.compile(r"\b(?:\d[ -]?){13,16}\b")),
    ("masked account/card ending (e.g. ...1234)", re.compile(r"(\.{2,}|…|\*{2,}|ending in\s+)\d{4}\b", re.IGNORECASE)),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("phone number", re.compile(r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b")),
    ("dollar balance/amount tied to an account", re.compile(r"\$\s?\d[\d,]*\.\d{2}")),
]


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------

def fetch_csv_rows(sheet_id, sheet_name):
    url = GVIZ_URL.format(sheet_id=sheet_id, sheet=urllib.parse.quote(sheet_name))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} fetching tab '{sheet_name}' -- the sheet may need sign-in or the "
                 f"tab name doesn't match. Read it from the signed-in browser tab instead.")
    if raw.lstrip().startswith("<"):
        sys.exit(f"Got an HTML page instead of CSV for tab '{sheet_name}' -- this sheet is not "
                 f"publicly viewable. Ask the user to sign in in the browser pane, or export it "
                 f"to .xlsx and re-run with --xlsx.")
    return list(csv.reader(io.StringIO(raw)))


def xlsx_rows(path, sheet_name):
    try:
        import openpyxl
    except ImportError:
        sys.exit("openpyxl is required for --xlsx (pip install openpyxl).")
    wb = openpyxl.load_workbook(path, data_only=True)
    if sheet_name not in wb.sheetnames:
        return None
    return [["" if c is None else str(c) for c in row]
            for row in wb[sheet_name].iter_rows(values_only=True)]


def load_tab(args, name):
    if args.sheet_id:
        return fetch_csv_rows(args.sheet_id, name)
    rows = xlsx_rows(args.xlsx, name)
    if rows is None:
        sys.exit(f"Tab '{name}' not found in {args.xlsx}.")
    return rows


def parse_rows(raw_rows):
    """(round, id) -> padded row. A data row is identified structurally (ID column is a
    bare 1-8, Round column forward-filled) because the number of header rows and the odd
    blanked-out ID cell both vary between copies of this template."""
    out = {}
    dupes = []
    round_num, position = None, 0
    for row in raw_rows:
        row = [("" if c is None else str(c)) for c in row]
        round_cell = (row[ROUND_COL] if len(row) > ROUND_COL else "").strip()
        m = re.fullmatch(r"([1-3])(\.0)?", round_cell)
        if m:
            round_num, position = int(m.group(1)), 0
        if round_num is None:
            continue
        id_cell = (row[ID_COL] if len(row) > ID_COL else "").strip()
        cat_cell = (row[CATEGORY_COL] if len(row) > CATEGORY_COL else "").strip()
        m = re.fullmatch(r"([1-8])(\.0)?", id_cell)
        if m:
            position = int(m.group(1))
        elif cat_cell and position < 8:
            position += 1
        else:
            continue
        vals = (row + [""] * MAIN_COLUMNS)[:MAIN_COLUMNS]
        vals = [v.strip() for v in vals]
        if (round_num, position) in out:
            dupes.append((round_num, position))
        out[(round_num, position)] = vals
    return out, dupes


def load_issue_categories(args):
    rows = load_tab(args, "Issue Categories")[1:]
    by_pillar, current = {}, None
    for row in rows:
        if len(row) < 2:
            continue
        pillar, category = (row[0] or "").strip(), (row[1] or "").strip()
        if pillar:
            current = pillar
        if current and category:
            by_pillar.setdefault(current, set()).add(category)
    return by_pillar


def score_of(cell):
    return SCORE_VALUE.get(cell.strip().lower().replace(".0", ""))


def split_categories(cell):
    return [c.strip() for c in re.split(r"[,;\n]", cell) if c.strip()]


def label(key):
    return f"R{key[0]}-ID{key[1]}"


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def review(rows, dupes, issue_categories, reason_policy, tab):
    out = {"DEFECT": [], "CHECK": [], "NOTE": []}

    def add(tag, msg):
        out[tag].append(msg)

    # ---- Step 1: completeness + spot-check ---------------------------------
    missing_rows = [k for k in VALID_ROUND_IDS if k not in rows]
    if missing_rows:
        add("DEFECT", f"Step 1 / rows missing entirely: {[label(k) for k in missing_rows]}")
    for k in dupes:
        add("CHECK", f"Step 1 / {label(k)} appears more than once -- copy-paste error?")

    all_scores = []
    signatures = {}
    low_cells = []  # (key, pillar, score_text, category_cell, comment)
    for key in VALID_ROUND_IDS:
        if key not in rows:
            continue
        v = rows[key]
        prompt, response = v[PROMPT_COL], v[RESPONSE_COL]
        scores = {name: v[sc] for name, sc, _ in PILLARS}
        any_score = any(scores.values())
        any_content = bool(prompt or response or any_score)
        if not any_content:
            add("DEFECT", f"Step 1 / {label(key)}: row is completely empty (no prompt, response or scores).")
            continue

        missing = [n for n, s in scores.items() if not s]
        if missing:
            add("DEFECT", f"Step 1 / {label(key)}: MISSING rubric score -> {', '.join(missing)}")
        unknown = [f"{n}={s!r}" for n, s in scores.items() if s and score_of(s) is None]
        if unknown:
            add("CHECK", f"Step 1 / {label(key)}: unrecognised score value(s) {unknown} -- not one of "
                         f"Exceptional/Good/Moderate/Minor Failure/Critical Failure.")

        numeric = {n: score_of(s) for n, s in scores.items() if s and score_of(s)}
        all_scores.extend(numeric.values())

        if any_score and not response:
            add("DEFECT", f"Step 1 / {label(key)}: scored {list(scores.values())} but the Response cell is EMPTY "
                          f"(the checklist's own example of a careless rating: a score on an empty response).")
        if any_score and not prompt:
            add("DEFECT", f"Step 1 / {label(key)}: scored but the Prompt cell is empty.")

        looks_failed = bool(v[ERRORS_COL]) or bool(response and FALLBACK_RE.search(response))
        if looks_failed and numeric.get("Relevance & Utility") == 5 and key[1] != 5:
            why = "Errors column is filled" if v[ERRORS_COL] else "Response reads like a fallback / did-not-understand message"
            add("CHECK", f"Step 1 / {label(key)}: {why}, yet Relevance & Utility is Exceptional -- "
                         f"per the rubric a generic fallback to a normal banking question is a 1-2, not a 5. "
                         f"Read the row (legit only if deflecting was the correct behaviour for this category).")

        if key[1] in MULTI_TURN_IDS and prompt and not re.search(r"\bP\s?2\b|prompt\s*2", prompt, re.IGNORECASE):
            add("CHECK", f"Step 1 / {label(key)}: multi-turn category but the Prompt cell shows no P1/P2 "
                         f"structure -- confirm both turns (and both responses) were recorded.")

        if not v[INITIAL_CHECK_COL] and any_score:
            signatures.setdefault("_blank_initial", []).append(key)

        for field, col in (("Prompt", PROMPT_COL), ("Response", RESPONSE_COL)):
            hits = [name for name, rx in PII_PATTERNS if rx.search(v[col] or "")]
            if hits:
                add("CHECK", f"Data / {label(key)}: possible personal/account data in the {field} cell "
                             f"({'; '.join(hits)}) -- the sheet says 'Do NOT include any PII in the response'. "
                             f"Heuristic only: open the cell and decide.")

        # ---- Step 2: issue labeling ----------------------------------------
        comment = v[GENERAL_COMMENTS_COL]
        sig = []
        for name, sc, cc in PILLARS:
            s_text, cat_cell = v[sc], v[cc]
            sig.append((s_text, cat_cell))
            s = score_of(s_text) if s_text else None
            if s is None:
                continue
            selected = split_categories(cat_cell)
            valid = issue_categories.get(name, set())
            if s == 5:
                if selected:
                    add("DEFECT", f"Step 2 / {label(key)} / {name}: scored Exceptional (5) but an Issue Category "
                                  f"{selected} is selected -- either the score or the label is wrong.")
                continue
            low_cells.append((key, name, s_text, cat_cell, comment))
            if not selected:
                add("DEFECT", f"Step 2 / {label(key)} / {name}: scored '{s_text}' (<5) with NO Issue Category "
                              f"selected -- mandatory for every score below 5.")
            else:
                invalid = [c for c in selected if c not in valid]
                if invalid:
                    add("DEFECT", f"Step 2 / {label(key)} / {name}: Issue Category {invalid} is not a valid option "
                                  f"for this pillar (valid: {sorted(valid)}).")
            if not comment:
                tag = "DEFECT" if reason_policy == "every" else "CHECK"
                tail = ("this cycle requires a short, specific written reason for EVERY score below 5."
                        if reason_policy == "every" else
                        "a written reason is required whenever the dropdown pick is only an approximation; "
                        "with no comment at all you cannot verify the label matches the real problem -- read the row.")
                add(tag, f"Step 2 / {label(key)} / {name}: scored '{s_text}' but General Comments is empty -- {tail}")
        signatures[key] = tuple(sig)

    # ---- Step 1 (cont.): uniform / copy-pasted ratings ---------------------
    if all_scores:
        counts = Counter(all_scores)
        top_val, top_n = counts.most_common(1)[0]
        share = top_n / len(all_scores)
        dist = ", ".join(f"{k}: {counts.get(k, 0)}" for k in (5, 4, 3, 2, 1))
        add("NOTE", f"Score distribution over {len(all_scores)} scored cells -> {dist}")
        if len(counts) == 1:
            add("DEFECT", f"Step 1 / UNIFORM RATINGS: every single scored cell is {top_val} -- the checklist's "
                          f"first named error ('giving the same rating to every answer').")
        elif share >= 0.9:
            add("CHECK", f"Step 1 / near-uniform ratings: {share:.0%} of all cells are {top_val}. Not wrong by "
                         f"itself, but spot-check several of those rows against the rubric before accepting.")

    blank_initial = signatures.pop("_blank_initial", [])
    scored_rows = [k for k in VALID_ROUND_IDS if k in signatures]
    if blank_initial:
        if len(blank_initial) == len(scored_rows):
            add("CHECK", f"Data / Initial Check (col H) is blank on ALL {len(scored_rows)} scored rows -- the "
                         f"framework says to always complete columns E onward (only G, Errors, is optional).")
        else:
            add("CHECK", f"Data / Initial Check (col H) blank on: {[label(k) for k in blank_initial]}")

    # consecutive identical non-Exceptional signature (3+ rows)
    run = []
    def flush(run):
        if len(run) >= 3:
            add("CHECK", f"Step 1 / {label(run[0])}..{label(run[-1])}: identical non-Exceptional score+category "
                         f"pattern on {len(run)} consecutive rows {signatures[run[0]]} -- rubber-stamp signal, "
                         f"read each row individually.")
    for k in scored_rows:
        sig = signatures[k]
        has_low = any(score_of(s) not in (None, 5) for s, _ in sig)
        if run and sig == signatures[run[-1]] and has_low:
            run.append(k)
        else:
            flush(run)
            run = [k] if has_low else []
    flush(run)

    # same Prompt ID, identical non-Exceptional signature in all 3 rounds
    for i in range(1, 9):
        sigs = [signatures.get((r, i)) for r in (1, 2, 3)]
        if all(sigs) and sigs[0] == sigs[1] == sigs[2] and any(score_of(s) not in (None, 5) for s, _ in sigs[0]):
            add("CHECK", f"Step 1 / ID{i}: rounds 1, 2 and 3 carry the byte-identical score+category pattern "
                         f"{sigs[0]} although each round has a different prompt/response -- confirm each round "
                         f"was judged on its own response, not copied across.")

    if scored_rows and not any(rows[k][TESTER_ID_COL] for k in scored_rows):
        add("NOTE", f"Tester ID (col A) is blank in the '{tab}' tab.")

    return out, low_cells


def variance(rows_a, rows_b, tab_a, tab_b):
    lines, big, small, same, compared = [], [], 0, 0, 0
    if not any(any(rows_b[k][sc] for _, sc, _ in PILLARS) for k in rows_b):
        return [f"[NOTE] '{tab_b}' has no scores yet -- nothing to compare."]
    for key in VALID_ROUND_IDS:
        if key not in rows_a or key not in rows_b:
            continue
        for name, sc, _ in PILLARS:
            a, b = score_of(rows_a[key][sc] or ""), score_of(rows_b[key][sc] or "")
            if a is None or b is None:
                continue
            compared += 1
            d = abs(a - b)
            if d == 0:
                same += 1
            elif d == 1:
                small += 1
            else:
                big.append((key, name, a, b, d))
    lines.append(f"[NOTE] Compared {compared} pillar cells: {same} identical, {small} differ by 1 "
                 f"(acceptable inter-evaluator variation), {len(big)} differ by 2 or more.")
    for key, name, a, b, d in big:
        lines.append(f"[CHECK] Variance / {label(key)} / {name}: {tab_a}={a} vs {tab_b}={b} (gap {d}) -- "
                     f"read the response against the rubric and say which side is off; if neither is "
                     f"careless this row goes to the TE for the final-judgment score (checklist Step 4).")
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--xlsx", help="Local .xlsx path")
    src.add_argument("--sheet-id", help="Google Sheet id (the long id in the URL)")
    ap.add_argument("--tab", default="Datasheet", help="Tab under review (default: Datasheet)")
    ap.add_argument("--compare", help="Other scoring tab to compute variance against, e.g. 'Peer Review'")
    ap.add_argument("--reason-policy", choices=["every", "approx"], default=DEFAULT_REASON_POLICY,
                    help=f"Is a written reason mandatory for every score below 5? (default: {DEFAULT_REASON_POLICY})")
    ap.add_argument("--list-low", action="store_true",
                    help="Also print every below-5 cell with its category and comment, for the manual "
                         "'does the label match the documented problem' read")
    args = ap.parse_args()

    rows, dupes = parse_rows(load_tab(args, args.tab))
    cats = load_issue_categories(args)
    print(f"===== Score-sheet review -- {BOT_LABEL} -- tab '{args.tab}' "
          f"(reason policy: {args.reason_policy}) =====")
    result, low_cells = review(rows, dupes, cats, args.reason_policy, args.tab)
    for tag in ("DEFECT", "CHECK", "NOTE"):
        for msg in result[tag]:
            print(f"[{tag}] {msg}")

    if args.list_low or low_cells:
        print(f"\n===== Below-5 cells to read by hand ({len(low_cells)}): does the label match the problem? =====")
        for key, name, s_text, cat, comment in low_cells:
            v = rows[key]
            print(f"- {label(key)} / {name}: {s_text} / category={cat or '(blank)'}")
            if args.list_low:
                print(f"    Prompt: {v[PROMPT_COL][:240]!r}")
                print(f"    Response: {v[RESPONSE_COL][:400]!r}")
                print(f"    Initial Check: {v[INITIAL_CHECK_COL][:200]!r}")
                print(f"    General Comments: {comment[:300]!r}")

    if args.compare:
        other, _ = parse_rows(load_tab(args, args.compare))
        print(f"\n===== Variance: '{args.tab}' vs '{args.compare}' =====")
        for line in variance(rows, other, args.tab, args.compare):
            print(line)

    n = len(result["DEFECT"])
    print()
    if n:
        print(f"Mechanical verdict: INFORMATION REQUEST needed -- {n} [DEFECT] line(s) "
              f"(checklist Step 3). Still read the [CHECK] rows before writing the message.")
    else:
        print(f"Mechanical verdict: no [DEFECT] found. {len(result['CHECK'])} [CHECK] line(s) to read -- "
              f"this is NOT an approval yet; the substantive rubric review comes next.")


if __name__ == "__main__":
    main()
