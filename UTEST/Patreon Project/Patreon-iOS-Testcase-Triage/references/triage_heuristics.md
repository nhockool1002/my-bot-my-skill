# Triage heuristics — Patreon (iOS) test-case run verdicts

Generalized principles for turning step-by-step evidence into one of this
project's two verdicts. Re-check specifics (in-scope components, OOS rules,
device/OS eligibility) against the current cycle's own Overview every time —
don't assume facts from one cycle, or from `patreon_ios_domain_notes.md`,
carry over unchanged to the next cycle.

## Recommend: Pending Approval

Every step's instruction was genuinely followed, the required attachment(s)
meet the stated minimum **and**, once actually opened, convincingly show the
claimed Expected Result on an in-scope iOS/iPadOS device — not just "an
attachment of the right app" but specifically the state/value/outcome the
Expected Result names. Nothing contradicts the Overview's in-scope component
list or out-of-scope rules. Still write a concrete summary citing what you
checked — "Step 1: video at 0:18 shows the app switched to Dark Mode with
black backgrounds throughout, device confirmed iPhone 14 Pro Max / iOS
26.7.1 via the slot description" is a useful Pending Approval summary; "Pass,
looks fine" is not.

## Recommend: Request More Info

Use this whenever the submission is genuinely ambiguous — you cannot
responsibly call it a clean approval without the tester clarifying or adding
something, but you also don't have a confirmed reason to flag it as broken:

- Attachment count meets the minimum, but once opened, the images/video
  don't actually show the claimed state clearly (key field/toggle isn't
  visible or legible, the device/OS shown doesn't match the slot's own
  requirement and it's unclear why).
- A step's `comment`/`actualResult` is blank or too generic ("done", "ok")
  to tell what was actually performed, even though an attachment exists.
- An Expected Result names **multiple distinct sub-requirements** (e.g. "(3)
  App looks good on Tablet devices (4) App looks good in Dark Mode") and the
  evidence only covers some of them — don't average this into an approval;
  call out exactly which sub-requirement is unmet.
- A **DRM step** whose video doesn't clearly show whether the playback area
  was actually blacked out/blank, or where it's ambiguous whether the
  recorded video was genuinely Patreon-native (vs. one of the excluded
  embedded/Quips/preview categories).
- An **"iOS Reduce Transparency"** step whose evidence never indicates the
  Reduce Transparency precondition was actually enabled.
- The claimed main-flow activity is close to a scope boundary the Overview
  draws (e.g. unclear whether a bug/finding involves only one specific
  post/creator) and you can't tell from the evidence alone.
- Device/OS eligibility is close to the Overview's 17+ floor and it's
  unclear from the evidence which exact OS version was running.
- A tester self-marks a step **Passed**, but the attached evidence visibly
  contradicts the step's own Expected Result (e.g. a required UI element is
  plainly absent in every frame sampled) — especially when a *different*
  tester's correctly-marked **Failed** run on the same test case is already
  substantiated by an Approved/Known-Issue bug covering the identical gap.
  Don't silently approve a Pass that the evidence doesn't support just
  because the same underlying issue is already a Known Issue elsewhere —
  ask the tester to confirm/correct the step result instead.

## Flag for TTL — don't force a bucket

Reserve this for when the evidence is not merely unconvincing but
*affirmatively wrong*: an attachment clearly reused from an unrelated
step/run, a screenshot of a different app/site entirely, evidence that
directly contradicts the written `actualResult`, or a confirmed, clear-cut
Overview scope/eligibility violation (e.g. the device is running an iOS/
iPadOS version below the Overview's stated 17+ floor, or the comment states a
bug was found on one specific creator/post only). Name the exact
contradiction and cite the Overview rule; let the TTL decide whether this is
a rejection, not this skill.

## Before calling evidence "wrong device" — check `slotDescription`, not `environmentDescription`

Identical caution as every sibling skill, carried over because it caused a
real false-positive on a different project before (and recurred repeatedly on
the Web and Android cycles too): `environmentDescription` is the tester's own
registered hardware profile, not necessarily what this particular run/slot
was assigned. Always judge evidence against `slotDescription` (the run's
authoritative requirement). If, after checking `slotDescription`, there's
still a genuine mismatch — note it as a flagged observation for the TTL, and
only let it independently lower the verdict if the rest of the evidence is
otherwise genuinely questionable too, not on its own.

## DRM steps are the one case where "normal" evidence looks wrong

Every other step on this project should show clean, fully-visible in-app
screen-recorded or screenshotted evidence. DRM-validation steps are the
deliberate exception: the Expected Result itself calls for a blacked-out or
blank playback area in the recording, while the rest of the UI stays
visible. Don't apply the usual "is this a clean, fully-visible recording" bar
to a DRM step's video — a black/blank video region there is *correct*, not a
recording failure. Remember the carve-outs: embedded (YouTube/Vimeo) videos,
Quips, and video previews are **not** expected to black out.

## Reduce Transparency steps need their precondition actually shown, not just the outcome

The whole point of an "iOS Reduce Transparency - ..." test case is that a
specific Accessibility setting is on while the named area still loads
correctly. A video/screenshot that shows the area loading fine, with nothing
indicating Reduce Transparency was ever enabled, hasn't actually tested what
the test case claims to test — lean Request More Info rather than a silent
approval in that situation.

## Cross-reference multiple attachments on the same step

When a step's Expected Result is about something happening *over time* (or
has multiple named sub-parts), read any visible clock/timestamp/state across
all attachments on that step and confirm they tell one coherent, complete
story, same as the Web/Android skills. Two attachments that are individually
plausible but don't actually connect — or that cover only part of a
multi-part Expected Result — is a Request More Info case, not a silent
Pending Approval.

## A note on step status vs. instruction content

A step's `INSTRUCTION`/`EXPECTED_RESULT` text is authored once and shared by
every tester who runs this test case — it is not itself evidence about this
particular submission. Only the step's own `actualResult`, `comment`, and
attachments (both `step.attachments` and the `MINIMUM_REQUIRED_ATTACHMENTS`
module's own `attachments[]`) tell you what *this* tester actually did.
