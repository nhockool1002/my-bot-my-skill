---
name: Outlook_Regression_Issue_Triage
description: Triage bug reports (Issues) on uTest for the Harvey.ai Outlook add-in regression cycles that run against the MAIN (pre-production) build — test cycle family "Harvey AI - Regression (Main) - Outlook Classic (Windows) - <date>", product "Harvey.ai - Outlook Add-in", e.g. cycle #568572. Given a platform.utest.com test cycle link (or specific issue links/IDs), this skill reads the cycle Overview and its attachments (Known Issues workbook, main-manifest.xml) through uTest's own JSON API, pulls every issue with its linked test-case step, opens each issue's video/screenshots in the browser and verifies frame by frame that the evidence was really recorded on the MAIN add-in (task pane titled "Harvey (main)", host main.harvey.engineering) and really shows the claimed behaviour, checks it against the Known Issues workbook's three tabs (Open / Won't Fix / Recently Fixed), the cycle's scope rules and every other issue in the cycle, then classifies each one as Recommend Pending Approval, Recommend Pending Rejection (Known Issue / DUP / OOS / WAD / Wrong environment), Info Requested, or Escalate to TE — always with a frame-cited summary, a bilingual Vietnamese/English message for anything needing tester action, and a bilingual TE summary. Never approves, rejects or sends anything itself. Use proactively whenever the user pastes a Harvey Outlook Regression test cycle or issue link and asks to "triage issue", "duyệt issue", "chấm bug", "kiểm tra tính hợp lệ", "check môi trường MAIN" — even without naming this skill.
---

# Harvey Outlook Regression (Main) — Issue Triage

## Hard rules

1. **Recommend only.** Verdicts are written "Recommend: …". Never click
   Approve / Reject / Request Info on uTest, never call the endpoints
   behind them, never post a message — even if the user says "thực hiện" /
   "approve these". That is the TE's/TTL's own click. Ambiguous → ask.
2. **No verdict without watching the evidence.** The MAIN-environment
   check and the "does the video show what the report says" check both
   require looking at frames. A verdict based on the written report alone
   is not a verdict for this cycle family.
3. **Never open the credential documents** linked from Setup Instructions
   (1Password share, Harvey credentials, Harvey MFA). Triage doesn't need
   them.

## What this skill is for

Harvey's Outlook add-in is regression-tested on Outlook Classic for
Windows against the **Main** build before it ships. Testers run scripted
test cases (TC-01…TC-11, `FN:` and `AI:` suites) and file a bug from the
failing step. As TTL (Nhut Nguyen) you need, per issue: is it real, is it
in scope, is it already known, **was it actually reproduced on Main**, and
is the report complete enough to forward to the client.

Read `references/outlook_regression_domain_notes.md` before the first
issue — it holds the Main markers, scope rules, the known-issue rows that
have already come up, and the test-case-vs-product conflicts.

## Inputs

- A cycle link `https://platform.utest.com/testcycles/<cycleId>/` (default
  queue: every issue with status **New**), or explicit issue links/IDs
  (triage exactly those, whatever their status).
- A logged-in TTL browser session. Not logged in → say so and ask the user
  to sign in; never enter credentials.

## Step 0 — Open the cycle

Navigate a tab to the cycle URL, wait for the SPA to render, confirm the
header shows the cycle name and `TTL Status: TTL`. Install the
`__strip`/`__show` helpers from `references/api_reference.md` — the JS
tool's return value is too short to carry real data.

## Step 1 — Overview + attachments (once per cycle, every run)

1. `GET /api/testcycles/<id>/details?testCycleInstructionTypeIds=1`. Read
   `name`, `productVersion`, `releaseURLs`, `inScope`, `outScope`,
   `setupInstructions`, `issueReportingInstructions`,
   `teamContactInformation`, `customFields` (note the `Harvey Environment`
   options and when each was created/archived) and `genericAttachments`.
2. Confirm it is a Main cycle: name contains "(Main)" and/or
   `releaseURLs` includes `main.harvey.engineering`. If it is a Prod
   cycle, stop and tell the user — this skill's environment rule would be
   inverted.
3. **Known Issues workbook** (`Harvey_Outlook_Known_Issues_Applause_*.xlsx`):
   download it via the Overview attachment link and dump all tabs (READ
   ME, Open Known Issues, Known Limitations-Wont Fix, Recently Fixed).
4. **`main-manifest.xml`**: open it and read `DisplayName`,
   `ProviderName`, `SourceLocation` — these define this cycle's Main
   markers. Expect `Harvey (main)` / `main.harvey.engineering`; if the
   manifest says something else, the manifest wins over the domain notes.
5. `OutlookConfig.mp4` is a setup walkthrough — skim only if a setup
   question comes up.

## Step 2 — Issue list = queue + duplicate corpus

`GET /api/bugs?DisplayStart=0&iDisplayLength=1000&includeKnownIssues=true&resolved=true&testCycleId=<id>`.
Queue = rows with status New (or the IDs given). Corpus = every row,
including `isKnownIssue: true` ones and already-triaged ones.

## Step 3 — Full detail per queued issue

For each: `GET /api/bugs/<id>`, `/messages?includeDeleted=false`,
`/reproductions`. Then follow `sourceTestRunResultAssociation` to
`GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false`
and read the linked step's real instruction and expected result — the
report's "Expected" is often a paraphrase, and the step tells you whether
the tester tested what the case asked.

## Step 4 — Watch the evidence (mandatory)

Open each video in a second tab and sample frames as described in
`references/api_reference.md` ("Viewing attachments"). For every issue
record three things:

1. **Environment** — the task-pane title in the frames where the bug
   happens. `Harvey (main)` → MAIN confirmed (quote the timestamp). Another
   add-in name → wrong environment. Title not visible → cannot confirm.
   The ribbon and the `Harvey Environment` field are **not** evidence
   (domain notes §1).
2. **Behaviour** — does the video show the report's "Actual Result", on
   the steps the report lists? Describe what you saw in your own words.
   Sample densely around the decisive moment before concluding either way.
3. **Completeness** — screenshot present (mandatory for all bugs); MP4
   present for Functional/Performance, under 5 minutes, focused; DevTools
   Network tab visible for Performance bugs; document attached when the
   bug depends on one.

## Step 5 — Known issue / duplicate / scope / WAD

- **Known Issues workbook**: match on behaviour, not keywords. Open tab or
  Won't-Fix tab match → Known Issue (cite the Linear ID and quote the
  row). Recently-Fixed match → read the row: a regression of a fix is a
  *valid* bug (ask the tester to reference the Linear ID); a report of the
  row's now-intended behaviour is WAD.
- **Same-cycle duplicates**: compare trigger + broken behaviour against
  every other row from Step 2. Ignore the UI's "similar issues" hint.
  Check `reproductions` — a later tester should have +1'd, not refiled.
- **Scope**: quote the exact Overview sentence for any OOS call (native
  Outlook compose window, Vault, Mac / New Outlook / OWA, external sites,
  beta OS, security testing).
- **Test case vs product**: if the step's expected result contradicts a
  Known-Issues row or the product's evident current design, do not pick a
  side — Escalate to TE with both quotes.

Judgment patterns and worked examples: `references/triage_heuristics.md`.

- **Earlier-cycle bugs and other testers' runs**: pull every submitted
  run of the cycle and scan `actualResult` for bug IDs and `/issues/`
  links from previous cycles, and look at how other testers' runs of the
  same test case behaved. A new bug can duplicate an earlier-cycle bug the
  workbook never lists, and a behaviour one tester reports can fail to
  reproduce for another (domain notes §3–4; heuristics, "Corrections").

## Step 6 — Classify

| Verdict | When |
|---|---|
| **Recommend: Pending Approval** | MAIN confirmed on video, behaviour shown matches the report, in scope, not known, not a duplicate. May carry report-quality edits (list them). |
| **Recommend: Pending Rejection – Known Issue** | Matches an Open / Won't-Fix row or an `isKnownIssue` bug. Cite ID + row text. |
| **Recommend: Pending Rejection – DUP** | Same defect as an earlier bug in the cycle. Cite the ID. |
| **Recommend: Pending Rejection – OOS** | Falls under a named Overview out-of-scope rule. Quote it. |
| **Recommend: Pending Rejection – WAD** | Behaviour is the documented/intended design. Cite the source. |
| **Recommend: Pending Rejection – Wrong environment** | Evidence shows a non-Main add-in and the tester cannot/does not re-record. |
| **Info Requested** | Environment not provable from the evidence, video doesn't show the claimed behaviour, mandatory artifact missing, or the description misstates what the video shows. Ship with a drafted message. |
| **Escalate to TE** | Valid per the test case but likely intended per the Known Issues workbook / current design (or vice-versa). Give both citations and your lean. |

Missing screenshot / wrong `Harvey Environment` value / typo in `Account
used` alone do not change an otherwise valid bug's verdict — they become
edit requests bundled into one message per tester.

## Step 7 — Output (always all four parts, in Vietnamese with English alongside where marked)

1. **Environment table** — one row per issue: ID, tester, marker seen +
   timestamp, `Harvey Environment` field value, MAIN ✅ / ❌ / ❓.
2. **Triage table** — ID, title, verdict, evidence-cited summary (what the
   video shows, the test-case step, the KI row or Overview sentence).
3. **Messages to testers** — one per tester (group that tester's issues),
   `| Tiếng Việt | English |` table per
   `references/message_templates.md`. Check `messages` first; don't re-ask.
4. **TE summary** — one bilingual message: counts per bucket, the
   Escalate items with both citations, anything a human should re-check.

Then stop. Nothing is sent, nothing is approved.
