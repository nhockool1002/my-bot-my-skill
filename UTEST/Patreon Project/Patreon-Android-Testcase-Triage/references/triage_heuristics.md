# Triage heuristics — Patreon (Android) test-case run verdicts

Generalized principles for turning step-by-step evidence into one of this
project's two verdicts. Re-check specifics (in-scope components, OOS rules,
device/OS eligibility) against the current cycle's own Overview every time —
don't assume facts from one cycle, or from
`patreon_android_domain_notes.md`, carry over unchanged to the next cycle.

## Recommend: Pending Approval

Every step's instruction was genuinely followed, the required attachment(s)
meet the stated minimum **and**, once actually opened, convincingly show the
claimed Expected Result on an in-scope Android device — not just "an
attachment of the right app" but specifically the state/value/outcome the
Expected Result names. Nothing contradicts the Overview's in-scope component
list or out-of-scope rules. Still write a concrete summary citing what you
checked — "Step 1: video at 0:42 shows the Collections tab created with name
'Test Collection', device confirmed Samsung Galaxy S23 Ultra / Android 16 via
the About-phone screenshot at 0:05" is a useful Pending Approval summary;
"Pass, looks fine" is not.

## Recommend: Request More Info

Use this whenever the submission is genuinely ambiguous — you cannot
responsibly call it a clean approval without the tester clarifying or adding
something, but you also don't have a confirmed reason to flag it as broken:

- Attachment count meets `minNumberOfAttachments`, but once opened, the
  images/video don't actually show the claimed state clearly (key field/
  toggle isn't visible or legible, the device/OS shown doesn't match the
  slot's own requirement and it's unclear why).
- A step's `comment`/`actualResult` is blank or too generic ("done", "ok")
  to tell what was actually performed, even though an attachment exists.
- A **DRM step** whose video doesn't clearly show whether the external-
  recording method was actually used, or where the DRM content's visibility
  can't be confidently judged either way from what was submitted.
- The claimed main-flow activity is close to a scope boundary the Overview
  draws (e.g. unclear whether a bug/finding involves only one specific
  post/creator, or whether a Lens-feature finding is actually a crash) and
  you can't tell from the evidence alone.
- Device/OS eligibility is close to the Overview's stated minimum for that
  brand and it's unclear from the evidence which exact OS version was
  running.

## Flag for TTL — don't force a bucket

Reserve this for when the evidence is not merely unconvincing but
*affirmatively wrong*: an attachment clearly reused from an unrelated
step/run, a screenshot of a different app/site entirely, evidence that
directly contradicts the written `actualResult`, or a confirmed, clear-cut
Overview scope/eligibility violation (e.g. the device is a deprioritized
brand running below the Overview's stated minimum OS version, or a
non-crash Lens-feature issue, or the comment states a bug was found on one
specific creator/post only). Name the exact contradiction and cite the
Overview rule; let the TTL decide whether this is a rejection, not this
skill.

## Before calling evidence "wrong device" — check `slotDescription`, not `environmentDescription`

Identical caution as every sibling skill, carried over because it caused a
real false-positive on a different project before (and recurred repeatedly
on the Web cycle too): `environmentDescription` is the tester's own
registered hardware profile, not necessarily what this particular run/slot
was assigned. Always judge evidence against `slotDescription` (the run's
authoritative requirement). If, after checking `slotDescription`, there's
still a genuine mismatch — note it as a flagged observation for the TTL, and
only let it independently lower the verdict if the rest of the evidence is
otherwise genuinely questionable too, not on its own.

## DRM steps are the one case where "normal" evidence looks wrong

Every other step on this project should show clean in-app screen-recorded or
screenshotted evidence. DRM-specific steps are the deliberate exception: the
Overview requires an **external** camera/second device recording (screen
recorders legitimately black out DRM content). Don't apply the usual "is
this a clean screen recording" bar to a DRM step's video — instead check
that it's recognizably an external-device recording of the screen/TV
actually showing (or correctly not showing, per the Expected Result) the
protected content.

## Cross-reference multiple attachments on the same step

When a step's Expected Result is about something happening *over time*, read
any visible clock/timestamp/state across all attachments on that step and
confirm they tell one coherent story, same as the Web skill. Two attachments
that are individually plausible but don't actually connect is a Request More
Info case, not a silent Pending Approval.

## A note on step status vs. instruction content

A step's `INSTRUCTION`/`EXPECTED_RESULT` text is authored once and shared by
every tester who runs this test case — it is not itself evidence about this
particular submission. Only the step's own `actualResult`, `comment`, and
attachments (both `step.attachments` and the `MINIMUM_REQUIRED_ATTACHMENTS`
module's own `attachments[]`) tell you what *this* tester actually did.
