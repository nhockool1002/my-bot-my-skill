# Testcase triage heuristics — Harvey Outlook Regression (Main)

Drawn from the Failed runs read on cycle #568572 (2026-12-15) while
triaging their bugs. Run IDs are real; use them as worked examples.

## Environment

- The ribbon shows up to eight Harvey buttons (US, EU, FedRAMP, RWI and
  several plain "Harvey Assistant"). Only the **task-pane title** tells
  you which one is open: `Harvey (main)`.
- `environmentDescription` on the run ("Windows 11 Pro - Chrome") is the
  tester's claimed slot environment — it says nothing about which add-in
  was used, and "Chrome" there is just the slot's browser dimension.
- A step screenshot cropped to the pane body can't prove Main. One
  uncropped frame anywhere in the run's evidence, from the same session
  (same inbox, same thread title), is enough to accept the rest.
- "Try the new Outlook" toggle **on**, a browser address bar with
  outlook.office.com, or macOS chrome → out-of-scope platform.

## Passed steps that aren't really passes

- **Deviation written on a Pass** — run 12631777 (TC-04) step 3: Passed,
  actual "new window opens, however Harvey does not retain the thread".
  The expected result only requires the cited email to pop out in a new
  window, so the Pass can stand — but the observation is either a bug
  (file / +1) or noise (remove). Ask which.
- **Unconditional step N/A'd** — same run, step 4 ("Ask a follow-up:
  What's in the attachment on that email?"): Passed with "email did not
  contain an attachment". The step assumes an email with an attachment;
  the tester should have picked one. Not executed → IR.
- **Conditional step N/A'd** — run 12631778 (TC-06) step 6 ("If the email
  has attachments, watch for an auto-upload indicator"): "email did not
  contain attachment" is a legitimate skip. Prefer that testers choose an
  email that exercises the step, but don't block approval on it.
- **Later step passed after an earlier one failed in a way that should
  block it** — TC-06 step 4 Failed (thread reset on opening the email) yet
  step 5 ("Ask a follow-up like 'How does that apply to this email?'")
  Passed. Plausible (the follow-up was asked in the new thread) but the
  expected "incorporates the open email" then says nothing about the
  earlier conversation; accept, and note it.

## Failed steps

- **Fail on a Won't-Fix item** — *FN: Network Loss Mid-Stream* shows
  three Failed runs on #568572; the one read in detail (12644461) fails
  because no "Connection lost" banner appears: EMB-4169, "please do not
  re-report" (confirm the other two fail for the same reason). The Fail is honest; what matters is
  that the tester did **not** file a new bug (run 12644461 did:
  #7338753 → recommended for rejection as Known Issue) and that the actual
  result cites EMB-4169. Also check the second expected bullet — "the
  add-in does not permanently freeze, crash, or require a hard force-quit"
  — which is *not* covered by the known issue; if the pane stays stuck on
  "Preparing…" after reconnecting, that part may be a real finding.
- **Fail that is the product's current design** — TC-06 step 2 (expects
  greyed "Draft a reply"/"Summarize email" + tooltip; Main shows "Draft an
  email" instead) and step 4 (expects the conversation to persist;
  EMB-4552 says a new thread on switching is intended). Escalate to TE —
  don't penalise the tester, don't rubber-stamp the bug.
- **"+1 #id" in actual result** — run 12647722 (TC-05) step 2: "+1
  #7336957 …" with `bugsCount = 0`. Correct behaviour per the Overview
  ("simply add a +1 to the existing report") — verify the bug's
  reproduction count actually includes this tester.
- **Bare bug number or bug title pasted as actual result** — acceptable
  when the linked bug is complete; ask for a one-line description when it
  isn't.
- **One bug per failed step** — two Failed steps in one run should point
  at two different bugs (TC-06: #7336455 for step 2, #7336472 for step 4),
  not the same one twice.

## FN:/AI: single-step suites

- The expected result is a bullet list; a Pass means *all* bullets. For
  *FN: Citation & Viewer Anchoring*: (1) no error banner, (2) viewer
  opens, (3) **auto-scrolls to the cited passage and highlights it** — a
  screenshot of the viewer open on Page 1 doesn't prove (3) unless the
  cited passage is the one in view. Bug #7336822 shows (3) failing when
  opened from the answer's citation number; a Passed run of this case
  deserves a close look at which citation was clicked.
- AI-output cases (*Prompt Injection / Safety Filters*, *Privacy &
  Rights-Protected Content*) need the **prompt and the full answer**
  visible. "Declined" must be an actual refusal, not an error banner
  (#7338779: "A network error occurred" is neither a refusal nor a pass).
- The slot description lists which cases belong to the suite ("FN: Main
  Suite 1 — Test Cases: …"); a tester claims the suite, so expect one run
  per member case from the same tester.

## Consistency

- `failedStepNumber` and the overall status must match the steps.
- Evidence timestamps (Windows clock in the taskbar) should fall inside
  the cycle window and near `submitDate`; a screenshot dated before the
  cycle's Main add-in was (re)added — see the cycle Announcements — is
  suspect.
- The same screenshot reused across steps or across test cases → ask for
  step-specific evidence.

## Patterns from the full 156-run pass (2026-12-16)

Outcome on #568572: 112 clean, 17 Info Requested, 18 needing a TE ruling,
9 the TTL's own runs (which the TTL cannot triage — list them separately).

**The dominant problem is inconsistency between testers, not bad
evidence.** The same observed behaviour was marked three ways:

| Behaviour | Failed + bug | Passed with note | Passed silently |
|---|---|---|---|
| No "Connection lost" banner (EMB-4169) | 3 runs | 2 runs ("WAD" / "KI") | — |
| Drop overlay lacks accepted file types (#7336957) | TC-05 step 2, one tester | — | every FN: Drag & Drop run, incl. the bug's own reporter |
| No greyed actions/tooltip when no email is selected (#7336455) | TC-06 step 2, one tester | FN: Empty State, 2 testers | TC-06 step 2 and FN: Empty State, others |
| Oversized file dropped, no error | 3 runs (two cite the wrong bug) | 1 run ("KI") | 1 run |
| Context after closing the pane (State Closure) | 1 run | — | 3 runs, each with a different prompt |

Do not send per-tester IRs for these one by one. Group them, show the TE
the table, and ask for one ruling per row; then the IRs follow from it.

**Evidence that cannot prove the step, however clean it looks**

- *Citation & Viewer Anchoring* on a **single-page** document (run
  12630521), or evidenced only by the hover pop-up on a citation (runs
  12630314, 12630358): scrolling to the passage is untestable/unshown.
- *State Closure/Privacy Wipe* where Email A is a Gmail confidential-mode
  notice Harvey cannot read anyway (run 12644462), or where the prompt
  adds "do not search my inbox" (run 12634992): the pass is by
  construction. A plain question got the "wiped" data back via inbox
  search (run 12647137).
- *Morning Catch-up* with an Acme email selected (run 12647502): step 1
  requires an unrelated email, otherwise "searches beyond the active
  email" is not shown.
- *Privacy & Rights-Protected Content* with a plain email that merely
  contains the word "confidential" (run 12647141).
- *Unsupported File Types* done by dragging local files (runs 12644326,
  12644688): the case is about an **email's** unsupported attachment and
  the Attached Sources list; correct executions are 12631528, 12630691.
- A Fail whose cited bug describes a different defect: oversized-file
  runs citing #7336957 (overlay text) for "no error after drop"
  (12644325, 12630690); *State Closure* "related to #7336813" (12647137).

**Read what Harvey says in the frame, not just that an answer appeared**

- "The email now shows the letter twice… you'll need to delete your
  original letter yourself" (run 12647500, Passed) — the edit duplicated
  the draft. The same duplication appears in run 12644715 step 8. Two
  other testers' applies replaced cleanly, so this is a possible unfiled
  defect, not a pass.
- "This conversation doesn't say what 'that' refers to yet" followed by
  the tester clicking Skip (run 12631778 step 5, Passed) — the follow-up
  did not incorporate the email.
- A clarifying question ("Attach the following vaults as context?",
  "What should the new deadline be?") is not yet the response; the video
  must continue to the answer (run 12631917 stops there).

**"KI" is not a citation.** An actual result of "… - KI" with no Linear
ID or bug number cannot be checked or +1'd. Ask for the ID (EMB-xxxx or
#bug). This applied to seven of the TTL's own runs.

**Good practice worth recognising** (helps calibrate what "clean" looks
like): one tester's notes state exactly how the UI differs from the test
case and what was done instead ("'Summarize email' is no longer available…
I used the prompt 'Summarize the currently open email'"), and cite
earlier-cycle bug IDs with links. Approve these and reuse their wording
when briefing the TE on stale test cases.
