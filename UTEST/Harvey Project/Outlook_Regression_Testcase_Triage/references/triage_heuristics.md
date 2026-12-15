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
