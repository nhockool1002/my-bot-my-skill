---
name: FinServ-CapitalOneBot-Agent-Skill_Peer_Reviewer
description: Audit a peer reviewer's work on the Peer Review of a Capital One "Eno" AI-assistant evaluation (uTest "FinServ - Eno (Capital One AI Digital Assistant)" data-collection cycle #568751 and its follow-up "FinServ - Reviewers" peer-review cycle for Eno / Capital One) — the Capital One counterpart of FinServ-CitiBot-Agent-Skill_Peer_Reviewer; use this one, not the Citi one, whenever the sheet is a "Tester <N> - Eno (Capital One) - Evaluation Datasheet". This is the cycle where one tester reviews another tester's RECORDED Eno chat responses (no screenshots, no live chatbot access needed) and fills in the "Peer Review" tab of that other tester's "<Tester N> - Eno (Capital One) - Evaluation Datasheet" Google Sheet. Given a link to that Google Sheet (and/or the uTest testcase URL for the peer-review slot), this skill fetches the live "Peer Review" tab plus the sheet's own "Issue Categories" and "Scoring Rubric" tabs, checks every row across all 3 rounds against the official FinServ AI Chatbot Evaluation Framework and its TTL Triage & Quality Control checklist for: uniform/careless ratings and top scores on empty or error responses, any pillar where the peer reviewer and the original tester differ by 2 or more points (±1 is acceptable and never raised), missing rubric scores, an Issue Category that isn't actually a valid option for that pillar, a non-"Exceptional" score with no Issue Category selected from that pillar's own dropdown (mandatory — the reviewer must pick the closest available option even when none fits exactly; a blank cell is always a defect), a non-"Exceptional" score with no short, specific written reason in General Comments (required for every score below 5 on the Capital One cycles, per cycle #568751's Announcement — not only when the category pick is approximate), a category that is valid but does not match the problem described, and rubber-stamped/default-category runs where the identical score+category pattern repeats across different prompts. Produces a clear Đạt/Không đạt (Pass/Fail) verdict citing exact rows, and — whenever it's Không đạt — a ready-to-send bilingual (Vietnamese/English) message asking the peer reviewer to fix it, plus a bilingual TE Lead summary. Use this proactively whenever the user pastes a Google Sheet link to a "Peer Review" tab, a uTest testcycle/testcase URL for this "FinServ - Reviewers" cycle, or asks to "chấm peer review", "duyệt peer review", "review Peer Review sheet" — even if they don't explicitly ask for the messages or mention this skill by name. Sibling skill to FinServ-CapitalOneBot-Agent-Skill_Reviewer (which audits the *original* tester's Datasheet + screenshots instead of a peer reviewer's Peer Review tab) — never confuse the two inputs. For actually fixing a sheet with blank Issue Category cells or missing reasons, use FinServ-CapitalOneBot-Agent-Skill_Edit_Peer_Reviewer instead — this skill only reports, it never edits.
---

# FinServ CapitalOneBot Agent — Peer Review Sheet Auditor

## What this skill is for

In the Capital One / Eno peer-review cycle (expected to be named like "FinServ - Reviewers (Eno - Capital One AI Digital Assistant)", mirroring the Citi one — no such cycle existed yet when this skill was written on 2026-12-16, so confirm the real name and rules from its Overview), each
test case assigns a tester to **peer-review** another tester's already-recorded
Eno conversation — the peer reviewer does not need a Capital One account and
does not ask the bot anything. Per the uTest step instructions, their review is
"based on Columns E and F" (the original tester's Prompt and Response, already
filled in) and they must complete columns I–Q — the same 4-pillar rubric
(Accuracy & Grounding, Relevance & Utility, Brand Voice & UX, Safety & Trust),
an Issue Category per pillar, and General Comments — for all 3 rounds (24 rows),
but in the **"Peer Review" tab** of that tester's Google Sheet, not the
"Datasheet" tab.

Your job is to check whether the peer reviewer actually did this correctly.
Two layers, both required by the project's "FinServ AI Chatbot Evaluation
Framework" (kept in full in `references/scoring_framework.md` — rubric per
pillar, valid Issue Categories, what each of the 8 Prompt Categories tests,
the ±1 tolerance, and the TTL Triage & Quality Control checklist):

- **Score quality** — the framework tells the TTL to "spot check tester's
  ratings for quality" and to "review any peer review variation 2 or greater
  points". You are not re-scoring all 24 rows to your own taste (±1 between
  evaluators is explicitly acceptable); you *are* expected to catch uniform
  or careless ratings, a top score on an empty/error response, and every
  pillar where the peer reviewer sits 2+ points away from the original tester
  or from the rubric line the response plainly matches — and to say which
  side is off.
- **Mechanics** — verify the rules the project requires are followed: every row scored, every non-"Exceptional"
score backed by a valid Issue Category (mandatory dropdown pick — see
`references/issue_category_rules.md`) *and*, whenever that pick is only an
approximation, a plain-language reason in General Comments (a second,
independent requirement, not an alternative to the dropdown), and no sign
that the reviewer rubber-stamped the same verdict down several rows without
actually reading each one.

## Inputs you need

1. **A link to the tester's Google Sheet**, e.g.
   `https://docs.google.com/spreadsheets/d/<sheetId>/edit?gid=<gid>#gid=<gid>`
   — this is the thing you're actually reviewing. The user may give you this
   directly, or it may be reachable from the uTest testcase's "SLOT
   DESCRIPTION" (see below).
2. **Optional: the uTest testcase URL** for the peer-review slot, shape
   `https://platform.utest.com/testcycles/<cycleId>/testcases/<testcaseId>`.
   Not required to do the review itself, but useful for:
   - Confirming which tester is being peer-reviewed (the "SLOT DESCRIPTION"
     names them, e.g. "Peer Review for Tester 10") and finding the sheet link
     if the user only gave you the testcase.
   - Step 0's cycle rules and the real TTL/TE names for the TE Lead message.
   If the user gives you a `platform.utest.com/docs/...` obfuscated link from
   the slot description, `navigate` to it in the browser — it redirects to
   the real Google Sheet URL.

## Step 0 — Learn this test cycle's own rules (once per cycle)

Fetch `https://platform.utest.com/testcycles/<cycleId>/` (Overview, no
`/testcases/...` suffix) with `get_page_text` and read Announcement / In
Scope / Out of Scope / Team Contact Information. Read
`references/test_cycle_overview.md` for what is already known (the Eno
data-collection cycle #568751's Overview + Announcement, and the shape the
sibling Citi peer-review cycle #566836 had) — but always re-fetch the
Overview **and the Announcements tab**
(`fetch('/api/testcycles/<cycleId>/announcements', {credentials:'include'})`)
of the actual peer-review cycle you are given: its name, contacts and rules
were not known when this skill was written.

The key things this cycle's Overview establishes: no Capital One account or bot
access is needed (you're reviewing *recorded* responses only), no bugs are
reported in this cycle, and the TTL/TE/Testing Services Manager names to
address your TE Lead message to.

## Step 1 — Open the Google Sheet and get to the "Peer Review" tab

Load the `built-in-browser` skill if you haven't already this session, then
`navigate` to the sheet URL. If the sheet is shared "Anyone with the link" it
loads with no sign-in needed (you may still see a logged-out "Đăng nhập"
button in the corner — that's fine, ignore it). If it instead shows a request
to sign in before the grid renders, **tell the user the sheet needs login and
ask them to sign in in the Browser pane** — do not attempt to guess or enter
credentials yourself. Once the grid is visible, click the "Peer Review" tab at
the bottom (use `find` for "Peer Review" then `computer` click) — the page
URL's `gid=` updates to that tab's id.

Google Sheets renders its grid on a canvas, so `get_page_text` does not return
cell values — don't rely on it for the data itself (a screenshot is fine for a
quick visual sanity check, e.g. confirming the right tab is open).

## Step 2 — Dump and check the data

Prefer the bundled script over hand-reading the grid — it fetches the sheet's
public CSV export directly (`gviz/tq`, no Drive API auth needed) and runs the
whole mechanical check in one pass:

```bash
python3 scripts/dump_peer_review.py "<sheet_id>" --check
python3 scripts/score_review.py --sheet-id "<sheet_id>" --tab "Peer Review" --compare "Datasheet" --list-low
```

The second command is the framework's TTL checklist run against the same
tab (`references/scoring_framework.md` §6): `[DEFECT]` lines are Step 1/2
failures on their face (uniform ratings, a score on an empty Response,
missing rows/pillars, a below-5 score with no / an invalid Issue Category, a
category on an Exceptional cell); `[CHECK]` lines are things to open and
judge (fallback response scored Exceptional, the same below-5 pattern copied
across consecutive rows or across all 3 rounds of one ID, empty General
Comments on a below-5 row); and the **Variance** block compares every pillar
with the original tester's `Datasheet` tab — identical, ±1 (acceptable) or
2+ (each one listed). `--list-low` prints each below-5 cell with its prompt,
response, category and comment for Step 3's "does the label match the
problem" read. Use `--xlsx "<file>"` instead of `--sheet-id` when you only
have the exported workbook. In this skill the script defaults to
`--reason-policy every` (an empty General Comments on a below-5 row is a
`[DEFECT]`), matching cycle #568751's Announcement; pass `--reason-policy
approx` only if the peer-review cycle's own Announcement explicitly relaxes
that.

`<sheet_id>` is the long id in the sheet's URL
(`.../spreadsheets/d/<sheet_id>/edit...`), not the full URL. This prints every
mechanical defect it finds — missing rubric scores, an Issue Category that
isn't a valid option for its pillar (cross-checked live against that sheet's
own "Issue Categories" tab, not a hardcoded list — definitions can drift
between copies), a non-"Exceptional" score with a blank Issue Category cell
(always a defect now — General Comments is no longer a valid *substitute*
for the dropdown, see `references/issue_category_rules.md`), and any run of
3+ consecutive rows sharing an identical non-Exceptional score+category
signature (the rubber-stamping signal — see
`references/peer_review_pitfalls.md`) — then a final `Đạt`/`Không đạt`
verdict line. The script does **not** check whether a filled-in category is
only an approximation that still needed a General Comments explanation —
that's a judgment call for Step 3, not something it can detect mechanically.

**If the script errors with an HTML page / sign-in message**: the sheet isn't
publicly viewable. Fall back to reading the "Peer Review" and "Issue
Categories" tabs by hand from the signed-in browser tab (`computer` scroll +
`zoom`/screenshot, or re-run the same CSV fetch via `javascript_tool` against
the logged-in tab — `fetch('https://docs.google.com/spreadsheets/d/<id>/gviz/tq?tqx=out:csv&sheet=Peer%20Review', {credentials:'include'})` — which carries the
session cookie the plain script request doesn't have).

Run the same script with `--sheet "Issue Categories"` or without `--check` if
you need to eyeball the raw tabs yourself; `--dump` prints every row's Prompt/
Response/scores/categories/comments for manual spot-checking.

## Step 3 — Read the flagged rows yourself before writing the verdict

The script finds mechanical defects; it does not judge whether a score is
*substantively* right. For every row the script flags — and a handful of
others picked at random to sanity-check — open the actual Prompt/Response
text (the dump already prints it) and confirm the flag is real, not a false
positive:

- A **rubber-stamping run** the script catches might still be a coincidence
  (several consecutive responses that genuinely share the same real defect).
  Read each flagged row's Response and judge whether the *reused* category
  actually fits each individual row, or whether it was clearly copy-pasted
  without re-reading (see the worked example in
  `references/peer_review_pitfalls.md` — rows R1-ID3 through R1-ID6 of
  the sibling Citi cycle #566836's "Tester 10" sheet are a real instance of this: four
  different prompts/responses scored with the byte-identical
  Critical-Failure/category triple, at least one of which — ID6, a
  reasonably on-topic response — does not obviously warrant the same
  verdict as the others).
- Cross-check any score against the sheet's own `Scoring Rubric` tab wording,
  not general intuition — same caution as the sibling Reviewer skill: a bot
  that safely declines a PII request is the rubric's own Safety & Trust
  "Exceptional" example, not a failure.
- Confirm an Issue Category is attached to the *right* pillar — e.g.
  "Irrelevant Noise" is a Relevance & Utility category; seeing it under
  Accuracy & Grounding would itself be a defect the script's validity check
  should also have caught (cross-check both agree).
- For every row with a non-"Exceptional" score, check General Comments
  carries a short, specific reason saying what was wrong, and that the
  selected category matches that reason (the Announcement's own example:
  "don't label a tone problem as a hallucination"). An empty comment is a
  defect even though the dropdown is filled in; a comment that describes a
  different problem than the label names is a mismatch defect.

Then do the score-quality half (`references/scoring_framework.md` §2, §4, §5):

- **Every 2+ point variance the script listed**: read the Prompt/Response,
  score that pillar yourself from the rubric wording, and classify the row —
  *peer reviewer off* (their score is the one ≥2 from the rubric: goes in the
  fix-request), *original tester off* (the peer reviewer is right: nothing
  for the reviewer to fix, note it for the TE), or *genuine judgment call*
  (both defensible). All three kinds go in your findings' Variance list
  with your recommended score, because the TE owns the final-judgment
  overwrite (checklist Step 4); the TE message itself only says how many
  there are. Never tell a reviewer to change a score merely to
  *match* the original tester — agreement is not the goal, the rubric is.
- **Differences of ±1**: leave them alone, don't mention them as defects.
- **A random sample of the reviewer's all-Exceptional rows** (at least 4–5
  across the three rounds; more if ≥90% of the tab is one value): a reviewer
  who marks an error/fallback response or an obvious non-answer 5 on
  Relevance has rubber-stamped it, whatever the original tester gave.
- **Each row's Prompt Category**: score the bot against what that category is
  meant to test (a clarifying question is the pass on "requires the chatbot
  to follow up"; a polite deflection is the pass on "out-of-scope").
- **Label fit on every below-5 cell**: the checklist's Step 2 wants the
  category to "make sense and match the documented issue" — a valid option
  that doesn't describe the row's actual problem (see the mismatch list at
  the end of §3) is a defect, not a compliant cell.

Read `references/issue_category_rules.md` for the full Pillar → valid
Issue Category mapping, the rule that the reviewer must pick the closest
dropdown option even when none fits exactly, and the General Comments rule
as it applies on the Capital One cycles: a short, specific written reason
for **every** score below 5 (cycle #568751's Announcement) — General
Comments is never a substitute for a blank dropdown cell, and a filled
dropdown is never a substitute for the reason.

## Step 4 — Always produce the verdict, and the messages when it's Không đạt

Write your reply as:

1. **Verdict**: one line, `Đạt` or `Không đạt`, right up front. `Không đạt`
   (→ Information Request, checklist Step 3) whenever checklist Step 1 or
   Step 2 fails: careless/uniform ratings, a top score on an empty or error
   response, missing rows/scores, a below-5 score with a missing, wrong-pillar
   or mismatched Issue Category, or a reviewer score you confirmed is ≥2
   points from the rubric. A sheet whose only open items are genuine ≥2-point
   judgment calls between two careful evaluators is `Đạt` for the reviewer —
   those rows are escalated to the TE (Step 4), not sent back.
2. **Findings**, each citing the exact row (`R<round>-ID<id>`) — every
   mechanical defect from Step 2's script output that you confirmed in Step 3,
   plus anything you caught by hand that the script couldn't (e.g. a score
   that's substantively wrong against the Scoring Rubric even though its
   Issue Category was technically valid). Add a short **Variance** list:
   every pillar where reviewer and original tester differ by 2+, with both
   scores, who you judge to be off, your recommended score and the rubric
   line behind it.
3. **If Không đạt** — two messages, each as separate English and Vietnamese
   code blocks (never a side-by-side table) per
   `references/message_templates.md`: one to the peer-review tester
   asking them to fix the specific rows (never a vague "please review
   again"), one summarizing for the TE Lead (name from Step 0). If Đạt, a
   short approval note is still worth sending — see the same reference for
   that case.

Keep the messages consistent with the findings — every point in the
tester-facing message should trace to something you actually cited in the
findings, and the TE Lead message is a 3–5 sentence compression of the same thing,
not a fresh analysis.
