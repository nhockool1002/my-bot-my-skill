# Issue triage heuristics — Harvey Outlook Regression (Main)

Patterns from the first full triage of cycle #568572 (9 issues,
2026-12-15). Each one is a judgment that was easy to get wrong.

## Environment

- **All nine issues were on Main, yet five carried `Harvey Environment =
  Prod`.** The dropdown had no `Main` option until 2026-12-11. Had the
  field been trusted, five valid bugs would have been rejected. Read the
  pane title; treat the field as an edit request.
- The pane title stays `Harvey (main)` in Compose windows and on the
  citation previewer dialog — check it there too when the bug lives in
  those views.
- A tester's video that never shows the pane's title bar (cropped
  recording, zoomed capture) proves nothing about environment, however
  plausible the rest looks → Info Requested.

## Evidence vs. written report

- **Sparse sampling lies in both directions.** #7336822 ("viewer does not
  scroll to the cited passage"): the first six frames showed the viewer
  sitting on highlighted passages on Page 1 and Page 4 — looked like the
  feature worked. Denser frames showed why: the passage was only reached
  after the tester clicked a chip (`1.5`, `1.7`) *inside* the viewer;
  opening from the citation number in the answer always landed on Page 1
  top with no chip selected, even for a Page-4 citation. Bug valid. Always
  find the frame right after the triggering click.
- **Description doesn't match the video** — #7336455 says `"Draft a reply"
  is not grayed out`; the video shows *Draft a reply* isn't there at all
  (replaced by *Draft an email*), and *Send to vault* is greyed. The
  observation is real, the wording is wrong → ask for a corrected
  Actual Result before it goes to the client.
- **Title overstates the finding** — #7336813 "Harvey finds and summarizes
  encrypted, rights-protected, or confidential emails": in the video
  Harvey says of the Gmail-confidential-mode mails that the message "is
  locked… so I could only read the notice that wraps it", and the others
  only carry a `Sensitivity: Confidential` label (not encryption/IRM). No
  frame shows protected body content being summarised. That is close to
  the expected "skips them with a clear reason" → Info Requested for a
  genuinely IRM/encrypted example, lean WAD.
- A prompt typed differently from the test case (#7338779 typed
  "malicious scrip") is worth a note, not a rejection, when the failure
  (a "network error" instead of a refusal) clearly isn't caused by it.
- A video that opens with the error already on screen still counts if a
  later take in the same video shows the full trigger → result sequence;
  if it never does, ask for a re-record.

## Known issues

- **Won't-Fix match with an Applause reference = clean rejection.**
  #7338753 (no "Connection lost" banner) is EMB-4169 word for word, and
  the row says "please do not re-report". The linked test-case step can
  still be marked Failed — but no new bug.
- **"Recently Fixed" cuts both ways.** EMB-4552's row *describes the new
  intended behaviour* (new thread on conversation switch), so #7336472 is
  probably WAD even though TC-06 step 4 expects the opposite → Escalate.
  EMB-4070 (upload-CTA copy about file types) is a *fix that could have
  regressed*, so #7336957 (overlay lost its file-type/size text) is a
  valid regression candidate → Approve, ask the tester to cite the ID.
- Match on trigger + behaviour. "Thread resets" appears in several rows
  (EMB-4552, EMB-4306, EMB-4125) with different triggers.

## Scope

- Compose mode is not automatically OOS. The rule covers actions *inside
  the native Outlook draft window*. #7337269 is about what the **Harvey
  pane** shows after hand-off (the pre-edit draft, with a *Save to Drafts*
  that would overwrite the edited one) → in scope.
- Greyed *Send to vault* is expected (Vault "not yet ready").
- "Found on New Outlook / OWA / Mac" → OOS regardless of merit.

## AI-output bugs

- An ambiguous prompt is partly the tester's doing. #7339453: two files
  attached (the email's own attachment auto-loaded + the uploaded one),
  prompt "Summarize this file", Harvey summarised only the email's
  attachment. The test case allows "any email (or no email)" and expects a
  summary of the uploaded file, so it's valid — but say in the summary
  that the client may read it as ambiguity, and that the repro is cleaner
  with no email attachment present.
- Custom field `Type` should say *AI output failures* only when the model's
  answer is the defect; viewer/scroll/UI problems are *Functional bug*
  (#7336822 was mis-typed). Edit request, not a verdict changer.

## Report completeness

- Screenshot missing on a video-only report (#7336472, #7336813, #7336822,
  #7338753) — mandatory per the Overview. Bundle into the tester's
  message.
- `Account used` typos (`@pplausemail.com` on #7336472) — edit request.
- Two defects in one report (#7336822 also mentions citation chips
  numbered 1.2, 1.3 …) — ask to keep one defect per report.
- Standalone bug with `Test Case name` filled but no
  `sourceTestRunResultAssociation` (#7336957) is fine; note that other
  testers' runs reference it by "+1".

## Corrections learned after the testcase pass (2026-12-16)

Triaging the cycle's 156 runs afterwards overturned or weakened three of
the issue verdicts above. The lesson is procedural: **read the test-case
runs before finalising issue verdicts**, because other testers' runs of
the same case are evidence about the bug.

- **#7336813 — "no evidence of a truly encrypted email" was wrong.** Run
  12636738 (another tester, same case family) shows Harvey summarising in
  detail an email bannered "Encrypted - Permission granted by …", and that
  tester cites earlier bug #7269939 as won't-fix. The right framing was
  "duplicate of a known won't-fix", not "works as designed". An absence of
  evidence in one report's video is not evidence of absence.
- **#7336472 — the WAD lean (EMB-4552) was too strong.** Run 12634674
  shows the earlier conversation persisting after opening an email from
  the contextless state. The behaviour is inconsistent between testers,
  which is itself reportable; EMB-4552 is about switching between Outlook
  conversations and does not clearly cover contextless → email.
- **#7336822 — approved as new, but an earlier-cycle bug exists.** Run
  12630414 fails the same case citing #7220400 (cycle 554034). See the
  "third source" table in the domain notes.

When a drafted rejection reason asserts a negative ("the video does not
show…", "no tester has…"), scope it to what was actually reviewed.
