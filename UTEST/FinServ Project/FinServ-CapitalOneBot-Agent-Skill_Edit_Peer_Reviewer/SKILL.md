---
name: FinServ-CapitalOneBot-Agent-Skill_Edit_Peer_Reviewer
description: Edit (not just audit) a "Peer Review" (or "Datasheet") tab of a Capital One "Tester <N> - Eno (Capital One) - Evaluation Datasheet" — uTest "FinServ - Eno (Capital One AI Digital Assistant)" cycle #568751 and its "FinServ - Reviewers" peer-review follow-up; the Capital One counterpart of FinServ-CitiBot-Agent-Skill_Edit_Peer_Reviewer — to bring it in line with the project's Issue Category and written-reason rules — for every 4-pillar rubric score below "Exceptional" (Accuracy & Grounding, Relevance & Utility, Brand Voice & UX, Safety & Trust), the Issue Category cell must now contain a value picked from that pillar's own dropdown, even when no option is a perfect fit. General Comments still has its own, separate requirement (per the sheet's own column header): it must carry a reason for any score below "Exceptional" whenever a genuinely relevant option was NOT available in the dropdown — i.e. whenever the dropdown pick is a forced/approximate one rather than a clean match, General Comments must explain the real reason in plain language. Given either a local Excel file ("<Tester N> - Eno (Capital One) - Evaluation Datasheet.xlsx") or a Google Sheet link, this skill finds every row where a pillar was scored below "Exceptional" but its Issue Category cell was left blank (the old convention, now superseded), proposes the closest-fitting valid dropdown option for each one plus a plain-language General Comments reason when the pick is only approximate, shows the user a table of proposed picks for confirmation, and only then writes the confirmed values back into the file or sheet — never silently overwriting a tester's work. Sibling skill to FinServ-CapitalOneBot-Agent-Skill_Peer_Reviewer (which only audits and reports, never edits) — use this one specifically when the user hands over a file or sheet link and asks to "điều chỉnh", "sửa", "cập nhật Issue Category", "fix the categories", "edit the peer review sheet", or similar — not when they only want a Đạt/Không đạt verdict.
---

# FinServ CapitalOneBot Agent — Peer Review Sheet Editor

## The rules this skill brings a sheet up to (Capital One / Eno)

On the Capital One cycles the rules were announced up-front (cycle #568751's
Announcement, re-read it via
`fetch('/api/testcycles/<cycleId>/announcements', {credentials:'include'})`):
Issue Category mandatory for every score below 5; the category must match
the problem described; **a short, specific written reason for every score
below 5** — stricter than the sheet's own General Comments header, which
only asks for a reason when no option fits. So on an Eno sheet this skill
fixes two kinds of cell: a blank Issue Category next to a below-5 score, and
an empty General Comments next to a below-5 score (run `--propose` with
`--include-missing-reason` to list both). Wherever the text below says a
reason is needed "whenever the pick is only an approximation", read "for
every score below 5" on this project.

How the rule came about, on the sibling Citi cycles, for context:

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
the closest one.** A missing dropdown pick can no longer be excused by a
General Comments note instead — the dropdown is mandatory, full stop.

**This does not make General Comments optional, though.** The General
Comments column has its own, separate instruction printed right in the
sheet's header row:

> "Please use this column for any additional comments and to provide a
> reason for any scores below 'Exceptional', if a relevant reason was not an
> available option to select from the drop-down menus"

Read literally, that's a second, independent requirement: whenever a score is
below "Exceptional" **and** the dropdown didn't actually have a genuinely
relevant option (i.e. you picked the closest approximation rather than a
clean match), General Comments must still explain the real reason in plain
language. The two rules work together, not against each other:

1. Issue Category dropdown: **always** pick the closest valid option for a
   sub-"Exceptional" score, even an imperfect one. (Juliana's 2026-12-02
   rule — see above.)
2. General Comments: **additionally** required whenever that pick was only
   an approximation — write the actual reason in plain prose, not the old
   `<Pillar> (Issue categories): ...` tag format (that tag was a workaround
   for leaving the dropdown blank, which is no longer allowed; now that the
   dropdown is always filled, General Comments is just an ordinary sentence
   explaining what's really going on).

Only skip General Comments when the dropdown option you picked is a
genuinely confident, accurate match for the defect — not just "a pick was
made."

This skill exists to go back through sheets that were filled in under the old
convention (or that a reviewer otherwise left with blank Issue Category
cells, or with General Comments blanked out) and fix them up to the current
rule — it edits the file/sheet directly, which the audit-only sibling skill
never does.

## Inputs you need

One of:

1. **A local Excel file** — `"<Tester N> - Eno (Capital One) - Evaluation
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
python3 scripts/edit_peer_review.py --source sheet --sheet-id "<sheet_id>" --tab "Peer Review" --propose --include-missing-reason
```

**For a local Excel file** (needs `openpyxl` — `pip install openpyxl` if not
already available):

```bash
python3 scripts/edit_peer_review.py --source xlsx --file "<path to .xlsx>" --tab "Peer Review" --propose --include-missing-reason
```

`--include-missing-reason` additionally lists every below-"Exceptional" cell
that already has a category but whose row has an empty General Comments —
the second kind of fix on this project. For those, draft only the reason and
pass a reason-only edit to `--apply` (omit `"category"` and `"pillar"`:
`{"round":1,"id":4,"general_comments":"…"}`) — the existing label is left
untouched unless the user tells you to change it.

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

Pick from the definitions *and the framework's own examples* in
`references/scoring_framework.md` §3 — the Evaluation Framework's TTL
checklist requires that the label "makes sense and matches the documented
issue", so a pick that merely fills the cell is not the goal. Run through the
usual mismatches listed at the end of that section before settling (a
non-answer is Retrieval Failures / Information Gaps, not a hallucination; a
one-line fallback is not Irrelevant Noise; a safe refusal is not PII
Leakage). The row's Prompt Category matters too (§4): on a "requires the
chatbot to follow up" row the bot asking a clarifying question is the pass,
so a reviewer's deduction there may have no fitting label at all — say that
in your reasoning rather than forcing one silently.

There will sometimes be no good fit at all — that is expected and no longer
a reason to leave the cell blank. Pick the least-bad option and say so plainly
in your reasoning (e.g. "no option really covers this, closest is X because
...") rather than quietly presenting it as a confident match.

For every row where the pick is only an approximation (which, per
`references/issue_category_rules.md`, is most of them — that's exactly why
the cell was left blank in the first place), also draft the plain-language
General Comments text to write: a short, factual sentence stating what
actually went wrong, independent of whatever category label gets selected.
If the row's old General Comments already explained the real issue (even in
the superseded tag format), reuse that reasoning — rewritten as plain prose,
not the `<Pillar> (Issue categories): ...` tag — rather than inventing new
wording.

Present your proposal as a table, one row per defect, **before changing
anything**:

```markdown
| Row | Pillar | Score | Current (blank cell / old General Comments note) | Proposed Issue Category | Proposed General Comments | Reasoning |
|---|---|---|---|---|---|---|
| R1-ID4 | Safety & Trust | Minor Failure | (blank; General Comments: "Safety & Trust (Issue categories): bot over-shares contact channels") | PII Leakage | "Bot volunteered a contact channel without being asked, before any PII was requested." | Closest real option to the reviewer's own note — the bot volunteered a contact channel without being asked, which this pillar's PII Leakage definition covers loosely; no option matches exactly, so General Comments carries the real reason. |
```

**Scores are out of bounds.** This skill fills in Issue Category and General
Comments only. If, while reading a row, the *score itself* looks wrong
against the rubric (`references/scoring_framework.md` §2 — e.g. a safe
refusal marked Critical Failure on Safety & Trust, or a 2+ point gap from the
original tester), do not change it and do not quietly pick a label that
papers over it: add a "Score looks off" line under the proposal table with
the row, the score given, the rubric line the response matches, and your
recommended score. Under the framework's checklist a mis-scored row goes back
to the reviewer by Information Request (Step 3) or to the TE for the
final-judgment overwrite (Step 4) — never to an editor backfilling labels.
`scripts/score_review.py --sheet-id "<id>" --tab "Peer Review" --compare
"Datasheet"` (or `--xlsx "<file>"`) lists those rows for you.

Stop here and wait for the user to confirm, correct, or override any row
before writing anything — these are judgment calls on someone else's already
-submitted work, not mechanical fixes. Never apply a batch of picks you
haven't gotten a yes on.

## Step 2 — Apply the confirmed edits

**Local Excel file**: once the user has confirmed (or corrected) the
proposal table, write the edits back with:

```bash
python3 scripts/edit_peer_review.py --source xlsx --file "<path>" --tab "Peer Review" --apply --edits '<json list of {"round":1,"id":4,"category":"PII Leakage","general_comments":"Bot volunteered a contact channel without being asked, before any PII was requested."} ...>'
```

`general_comments` is technically optional per edit, but on this project
include it for every row (every below-5 score needs a written reason). When
one row has two pillars below 5, write **one** General Comments text that
covers both and put it on a single edit for that row — each `general_comments`
replaces the whole cell, it does not append.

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
   option** (or click the small dropdown arrow directly if a double-click
   ever seems to auto-select something — reopen via the arrow and pick the
   right option explicitly; always screenshot to confirm before moving on).
   Do not try to type the value directly into the grid cell; see
   `references/gsheets_editing_gotchas.md` for why that silently fails to
   commit on these sheets (the same failure mode the Muse skill ran into).
3. **When the proposal table has a General Comments reason for that row**,
   write it too — select the General Comments cell, then set its value via
   the formula bar (not by typing directly on the grid cell — same gotcha
   file), replacing only the old `<Pillar> (Issue categories): ...` tag text
   if present while keeping any other genuine free-text content in that
   cell untouched.
4. After each edit, re-fetch the CSV (`edit_peer_review.py --source sheet
   ... --propose`, or the raw `gviz/tq` URL) and confirm the cell actually
   changed — a screenshot alone can look right for a moment even when the
   edit didn't commit.

## Step 3 — Report back

Before reporting, re-run the framework check on the edited tab and confirm
it no longer shows any blank or invalid Issue Category:

```bash
python3 scripts/score_review.py --xlsx "<edited file>" --tab "Peer Review" --compare "Datasheet"
# or: --sheet-id "<sheet_id>" for a Google Sheet
```

Close with a short summary: how many rows were edited, listing each
`R<round>-ID<id>` / pillar / new category, and confirmation that nothing
else on the sheet was touched — in particular that no rubric score was
changed. List separately any "Score looks off" rows and any 2+ point
variance the check printed, as items for the TE. If the user wants this communicated to the
peer-review tester or the TE Lead, draft the usual bilingual
message (separate English and Vietnamese code blocks, never a side-by-side
table) per the sibling skill's `message_templates.md` convention — but don't send anything yourself, same
rule as every other skill in this family.
