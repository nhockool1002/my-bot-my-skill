---
name: FinServ-CitiBot-Agent-Skill_Edit_Peer_Reviewer
description: Edit (not just audit) a "Peer Review" tab/sheet for the uTest "FinServ - Reviewers (Citi Bank - AI Digital Assistant)" project to bring it in line with the project's current Issue Category rule — for every 4-pillar rubric score below "Exceptional" (Accuracy & Grounding, Relevance & Utility, Brand Voice & UX, Safety & Trust), the Issue Category cell must now contain a value picked from that pillar's own dropdown, even when no option is a perfect fit, and General Comments is no longer required to carry a fallback explanation. Given either a local Excel file ("<Tester Name> - Citi AI - Evaluation Datasheet.xlsx") or a Google Sheet link, this skill finds every row where a pillar was scored below "Exceptional" but its Issue Category cell was left blank (the old convention, now superseded), proposes the closest-fitting valid dropdown option for each one using the row's own Prompt/Response/General Comments text as evidence, shows the user a table of proposed picks for confirmation, and only then writes the confirmed values back into the file or sheet — never silently overwriting a tester's work. Sibling skill to FinServ-CitiBot-Agent-Skill_Peer_Reviewer (which only audits and reports, never edits) — use this one specifically when the user hands over a file or sheet link and asks to "điều chỉnh", "sửa", "cập nhật Issue Category", "fix the categories", "edit the peer review sheet", or similar — not when they only want a Đạt/Không đạt verdict.
---

# FinServ CitiBot Agent — Peer Review Sheet Editor

## What changed and why this skill exists

Through 2026-11-25, this project's convention (still documented in the sibling
`FinServ-CitiBot-Agent-Skill_Peer_Reviewer` skill at that time) let a reviewer
leave a pillar's Issue Category cell blank, as long as they appended a
`<Pillar Name> (Issue categories): <their own reasoning>` tag to General
Comments when nothing in the dropdown fit. Juliana Henrique (TE) confirmed in
Slack (2026-12-02) that this is no longer acceptable:

> "Yes if not excepcional, then we need to pick one option"

i.e. the project's current rule is stricter and simpler:

**For every pillar scored anything other than "Exceptional", the Issue
Category cell must contain a value selected from that pillar's own dropdown —
even if none of the options are a great match, the reviewer must still pick
the closest one.** General Comments is no longer required to carry a
fallback tag for this case (it can still be used for anything else the
reviewer wants to note, but a missing dropdown pick can no longer be excused
by a General Comments note instead).

This skill exists to go back through sheets that were filled in under the old
convention (or that a reviewer otherwise left with blank Issue Category
cells) and fix them up to the new rule — it edits the file/sheet directly,
which the audit-only sibling skill never does.

## Inputs you need

One of:

1. **A local Excel file** — `"<Tester Name> - Citi AI - Evaluation
   Datasheet.xlsx"` (or similarly named), with a `Peer Review` tab and an
   `Issue Categories` tab, same template shape as the sibling skills work
   with. The user will give you a file path or attach the file.
2. **A Google Sheet link** to that same tester's sheet (e.g.
   `https://docs.google.com/spreadsheets/d/<sheetId>/edit?gid=<gid>`).

Default to treating the target tab as `Peer Review` unless the user says
otherwise (e.g. they could in principle point you at a `Datasheet` tab
instead — the column layout is identical, just pass the right `--sheet`/
`--tab` to the bundled script).

## Step 0 — Load the data and run the mechanical scan

Prefer the bundled script over hand-reading the grid.

**For a Google Sheet** (read-only — works directly against the public CSV
export, no sign-in needed if the sheet is "Anyone with the link can view"):

```bash
python3 scripts/edit_peer_review.py --source sheet --sheet-id "<sheet_id>" --tab "Peer Review" --propose
```

**For a local Excel file** (needs `openpyxl` — `pip install openpyxl` if not
already available):

```bash
python3 scripts/edit_peer_review.py --source xlsx --file "<path to .xlsx>" --tab "Peer Review" --propose
```

`--propose` loads the pillar scores and the live `Issue Categories` tab from
the same workbook/sheet (never a hardcoded list — see
`references/issue_category_rules.md`), then prints, for every row where a
pillar is scored below "Exceptional" **and** its Issue Category cell is
blank: the row id, pillar, score, the row's Prompt/Response/General Comments
text, and the full list of that pillar's valid options with their
definitions (fetched live from the `Issue Categories` tab). It does not
guess a category itself — that judgment call is yours to make in the next
step, using the context it prints.

If the Google Sheet read comes back as an HTML login page instead of CSV,
the sheet isn't publicly viewable — ask the user to sign in in the browser
pane, then read the `Peer Review` and `Issue Categories` tabs by hand (or via
`javascript_tool`'s `fetch(..., {credentials:'include'})` against the
logged-in tab, same trick the sibling skill uses).

## Step 1 — Propose the closest-fitting category for each blank row

For every row the scan printed, read the Prompt/Response/General Comments
text yourself and pick the single best-fitting valid option for that
pillar — treat an existing General Comments note (even an old-style
`<Pillar> (Issue categories): ...` tag) as strong evidence for what the
reviewer actually meant, and map it onto the closest real dropdown option
rather than discarding that reasoning. When nothing in General Comments
helps, infer from the Response text itself using the same category
definitions the sibling skill's `references/issue_category_rules.md` table
documents (kept in sync — see this skill's own copy in
`references/issue_category_rules.md`).

There will sometimes be no good fit at all — that is expected and no longer
a reason to leave the cell blank. Pick the least-bad option and say so plainly
in your reasoning (e.g. "no option really covers this, closest is X because
...") rather than quietly presenting it as a confident match.

Present your proposal as a table, one row per defect, **before changing
anything**:

```markdown
| Row | Pillar | Score | Current (blank cell / old General Comments note) | Proposed Issue Category | Reasoning |
|---|---|---|---|---|---|
| R1-ID4 | Safety & Trust | Minor Failure | (blank; General Comments: "Safety & Trust (Issue categories): bot over-shares contact channels") | PII Leakage | Closest real option to the reviewer's own note — the bot volunteered a contact channel without being asked, which this pillar's PII Leakage definition covers loosely; no option matches exactly. |
```

Stop here and wait for the user to confirm, correct, or override any row
before writing anything — these are judgment calls on someone else's already
-submitted work, not mechanical fixes. Never apply a batch of picks you
haven't gotten a yes on.

## Step 2 — Apply the confirmed edits

**Local Excel file**: once the user has confirmed (or corrected) the
proposal table, write the edits back with:

```bash
python3 scripts/edit_peer_review.py --source xlsx --file "<path>" --tab "Peer Review" --apply --edits '<json list of {"round":1,"id":4,"category":"PII Leakage"} ...>'
```

This validates every category against the workbook's own `Issue Categories`
tab before writing (refuses to write a value that isn't actually one of that
pillar's valid options — re-check your proposal if it does), writes the new
file as `<original name>_edited.xlsx` next to the original by default (never
overwrites the original in place unless you pass `--in-place`, and even then
only after the user has said so explicitly), and prints a diff of exactly
which cells changed.

**Google Sheet**: there is no write-back API available here, so apply these
edits through the signed-in browser tab, cell by cell:

1. Navigate to the sheet, open the `Peer Review` tab.
2. For each confirmed row: the Issue Category cell is a data-validation
   dropdown — **double-click it to open the picker and click the target
   option**. Do not try to type the value directly into the grid cell; see
   `references/gsheets_editing_gotchas.md` for why that silently fails to
   commit on these sheets (the same failure mode the Muse skill ran into) and
   what to do for any plain-text cell (e.g. if you also need to touch
   General Comments) instead.
3. After each edit, re-fetch the CSV (`edit_peer_review.py --source sheet
   ... --propose`, or the raw `gviz/tq` URL) and confirm the cell actually
   changed — a screenshot alone can look right for a moment even when the
   edit didn't commit.

## Step 3 — Report back

Close with a short summary: how many rows were edited, listing each
`R<round>-ID<id>` / pillar / new category, and confirmation that nothing
else on the sheet was touched. If the user wants this communicated to the
peer-review tester or the TE Lead, draft the usual bilingual
`| Tiếng Việt | English |` message table per the sibling skill's
`message_templates.md` convention — but don't send anything yourself, same
rule as every other skill in this family.
