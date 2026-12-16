---
name: Outlook_Regression_Testcase_Triage
description: Triage submitted test-case executions on uTest for the Harvey.ai Outlook add-in regression cycles that run against the MAIN (pre-production) build — test cycle family "Harvey AI - Regression (Main) - Outlook Classic (Windows) - <date>", product "Harvey.ai - Outlook Add-in", e.g. cycle #568572 (TC-01…TC-11 scenario cases plus the "FN:" functional and "AI:" AI-output suites). Input is one or more platform.utest.com test-case run links (`.../testcycles/<cycleId>/testcases/<testRunResultId>`), or a cycle link when the user explicitly asks for all submitted runs. For each run this skill pulls the full step detail through uTest's own JSON API, opens the step evidence in the browser and verifies that it was recorded on the MAIN add-in (task pane titled "Harvey (main)", host main.harvey.engineering) on Outlook Classic for Windows, checks every Passed step against its expected result and every Failed step against its linked bug, the Known Issues workbook (Open / Won't Fix / Recently Fixed) and the known test-case-vs-product conflicts, then classifies the run as Recommend Pending Approval, Info Requested, Recommend Pending Rejection, or Escalate to TE — with a step-cited summary and a bilingual Vietnamese/English IR message draft for anything needing tester action. Never approves, rejects or sends anything itself. Use proactively whenever the user pastes Harvey Outlook Regression test-case links and asks to "triage testcase", "duyệt testcase", "chấm testcase", "kiểm tra testcase", "check môi trường MAIN" — even without naming this skill.
---

# Harvey Outlook Regression (Main) — Testcase Triage

Sibling of `Outlook_Regression_Issue_Triage` (same cycle family, same
references) and modelled on `Harvey_Multiturn_Feature_Testcase_Triage`.

> Provenance: written 2026-12-15 from cycle #568572's Overview and
> attachments; exercised 2026-12-16 on all 156 submitted runs of that cycle
> (305 attachments, 108 videos) using the contact-sheet method in
> `references/api_reference.md`. The patterns that pass surfaced are in
> `references/triage_heuristics.md` — read its last section before a batch.

## Hard rules

1. **Recommend only.** Never click Approve / Reject / Request Info, never
   call their endpoints, never post a message. Verdicts read
   "Recommend: …"; IR messages are drafts for the TTL to send.
2. **Triage only what was asked.** Pasted run links → exactly those runs.
   The whole cycle only when the user says "all" / "toàn bộ" / "cả cycle";
   then skip Unclaimed / New / Started runs.
3. **Environment must be proven from the evidence**, not assumed from the
   cycle name, the run's `environmentDescription`, or the tester's word.
4. **Never open the credential documents** linked from Setup Instructions.

## Before the first run

Read `references/outlook_regression_domain_notes.md` (Main markers, scope,
known-issue rows, test-case-vs-product conflicts, test-case inventory) and
`references/api_reference.md` (endpoints, the `__show` read-back helper,
how to view attachments and step through videos).

## Step 0 — Browser + login

Navigate a tab to one of the given links; confirm it renders the cycle and
`TTL Status: TTL`. Not logged in → ask the user to sign in; never enter
credentials.

## Step 1 — Cycle context (once per cycle)

`GET /api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1` →
scope, out-of-scope, issue-reporting rules, `releaseURLs`,
`genericAttachments`. Confirm it is a Main cycle. Dump the Known Issues
workbook (all tabs) and read `main-manifest.xml`'s `DisplayName` so you
know the exact pane title to look for. Pull the cycle's bug list once
(`/api/bugs?...testCycleId=<id>`) — Failed steps will point into it.

## Step 2 — Run detail

`GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false`.
Note which family the case belongs to, because the shape differs:

- **TC-01…TC-11**: many steps; the action is in `testCaseStepName`;
  instruction-only steps are status `Completed` with no expected result
  (nothing to verify there beyond "it was done"); the others carry an
  expected result.
- **FN: / AI:** suites: one step whose instruction is a numbered procedure
  and whose expected result is a bullet list — **every bullet is a
  separate thing to verify**.

Read `messages` before anything else: if a TTL/TE already asked for
something, check whether it was done instead of re-asking.

## Step 3 — Verify each step

For every step with an expected result:

1. **Evidence exists** — attachments meet
   `MINIMUM_REQUIRED_ATTACHMENTS.minNumberOfAttachments`; the cycle has
   `attachmentsRequired: true`.
2. **Evidence is on Main** — open it; the Harvey task-pane title must read
   `Harvey (main)` (or the manifest's current `DisplayName`). Also sanity
   check Outlook **Classic** on **Windows** (the "Try the new Outlook"
   toggle is visible and *off*; Windows taskbar/title bar) — New Outlook,
   OWA and Mac are out of scope. One clear frame per step is enough for a
   Pass; a Fail needs the full sequence.
3. **Evidence shows the expected result** — for a Passed step, each clause
   of the expected result should be visible or reasonably implied. A Pass
   whose screenshot shows an error banner, the wrong email, or a different
   test case's screen is not a Pass.
4. **Honest N/A handling** — testers write things like "email did not
   contain an attachment" and mark Passed. If the step is conditional
   ("If the email has attachments…") that's acceptable; if the step
   unconditionally requires it (TC-04 step 4 "What's in the attachment on
   that email?"), the step was not executed → Info Requested to redo it
   with a suitable email.
5. **Actual result contradicts the status** — e.g. TC-04 step 3 marked
   Passed with actual "new window opens, however Harvey does not retain
   the thread": a deviation noted on a Pass. Decide whether it violates
   the step's expected result (then it should be Failed + bug or +1) or is
   an unrelated observation (then ask the tester to move it to a bug or
   drop it).

For every **Failed** step:

6. **A bug is linked or referenced** — `bugsCount`/`stepLinkedBugs`, or an
   `actualResult` naming a bug ID ("+1 #7336957 …"). A bare Fail with no
   bug and no known-issue reference → Info Requested.
7. **Known issue?** — compare with the workbook:
   - Open / Won't-Fix match (e.g. *FN: Network Loss Mid-Stream* vs
     EMB-4169): the Fail is legitimate **but no new bug should be filed**;
     the actual result should cite the Linear ID. A new bug filed for it
     is the problem — flag it and point to the Issue-triage verdict.
   - Recently-Fixed row describing intended behaviour (TC-06 step 4 vs
     EMB-4552) or a known conflict from domain notes §4 → **Escalate to
     TE**: the tester followed the test case; the test case may be stale.
8. **Bug's own triage** — if the linked bug has a verdict (from
   `Outlook_Regression_Issue_Triage` or `latestRecommendation`), the step
   should be consistent with it: a bug headed for rejection as WAD/Known
   Issue usually means the step result or its wording needs revisiting.
9. **+1 hygiene** — when the actual result says "+1 #<id>", check that
   bug's reproductions count went up; if not, ask the tester to actually
   add the +1 on the bug.

Finally: the run's overall status and `failedStepNumber` must agree with
the steps.

More patterns: `references/triage_heuristics.md`.

## Step 4 — Classify

| Verdict | When |
|---|---|
| **Recommend: Pending Approval** | Every verifiable step checked on Main evidence; Passes show the expected result; Fails are backed by a valid bug / +1 / known-issue citation; overall status consistent. |
| **Info Requested** | Evidence missing or doesn't show the pane title; a step skipped or N/A'd where it wasn't optional; Fail without a bug reference; "+1" not actually added; status and actual result disagree. Draft the IR. |
| **Recommend: Pending Rejection** | Evidence from a non-Main add-in, New Outlook/OWA/Mac, or another run; evidence contradicts the claimed result across the run; core steps not executed. |
| **Escalate to TE** | The only blocker is a test-case-vs-product conflict or a Fail on a Won't-Fix item where the TE must say how such steps should be marked. |

## Working a large batch

- "The first N" means the cycle's Test Cases list as the TTL sees it:
  sorted by run ID descending. If the count the user gives does not match
  what the API returns for the stated filter, ask which runs they mean
  before reviewing evidence — the API pass is cheap, the evidence pass is
  not.
- Pull every run's detail first and read all `actualResult`/`comment`
  text across the batch before opening any evidence: tester notes show
  which behaviours are contested and which earlier bugs are being cited.
- Review evidence with contact sheets, check the pane title on **every**
  attachment, and keep a one-line note per run as you go.
- The TTL's own runs are in the list. Review them, but report them in
  their own table — the TTL cannot triage their own work.
- After the batch, compare runs of the same test case across testers and
  report contested behaviours as groups for the TE (heuristics, last
  section), and re-check any issue verdicts those runs bear on.

## Step 5 — Output (every batch)

1. **Triaged table** — tester, test case, run ID, MAIN ✅/❌/❓ (with the
   marker + where you saw it), verdict, step-cited summary.
2. **IR / rejection drafts** — one per run that needs one,
   `| Tiếng Việt | English |`, per `references/message_templates.md`.
3. **Batch summary** — counts per bucket, the Escalate items with both
   citations, and anything not verified (say so plainly).

Then stop. Nothing is sent, nothing is approved.
