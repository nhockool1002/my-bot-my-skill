# Triage heuristics — Patreon (Web) test-case run verdicts

Generalized principles for turning step-by-step evidence into one of this
project's two verdicts. Re-check specifics (in-scope flows, OOS rules,
environment scope) against the current cycle's own Overview every time —
don't assume facts from one cycle, or from
`patreon_web_domain_notes.md`, carry over unchanged to the next cycle.

## Recommend: Pending Approval

Every step's instruction was genuinely followed, the required attachment(s)
meet the stated minimum **and**, once actually opened, convincingly show the
claimed Expected Result — not just "an attachment of the right app" but
specifically the state/value/outcome the Expected Result names. Nothing
contradicts the Overview's in-scope flows or out-of-scope rules. Still write
a concrete summary citing what you checked — "Step 1: schedule dialog shows
28 Nov 2026 15:22 set at tester-clock 15:16; second screenshot at
tester-clock 15:22 shows the post live on the feed tagged 'New · Just now' —
times are consistent with the claimed schedule-then-publish behavior" is a
useful Pending Approval summary; "Pass, looks fine" is not.

## Recommend: Request More Info

Use this whenever the submission is genuinely ambiguous — you cannot
responsibly call it a clean approval without the tester clarifying or adding
something, but you also don't have a confirmed reason to flag it as broken:

- Attachment count meets `minNumberOfAttachments`, but once opened, the
  images/video don't actually show the claimed state clearly (e.g. the
  "after" screenshot's timestamp doesn't match the scheduled time, a key
  field/toggle isn't visible or legible, the account/environment shown
  doesn't match the slot's own requirement and it's unclear why).
- A step's `comment`/`actualResult` is blank or too generic ("done", "ok")
  to tell what was actually performed, even though an attachment exists.
- The claimed main-flow activity is close to a scope boundary the Overview
  draws (e.g. unclear whether a post/action involves only one specific
  post/creator, which this project's Overview calls out of scope) and you
  can't tell from the evidence alone.
- Environment/slot mismatch that's real but you can't tell if it's a genuine
  problem or an allowed substitution — ask rather than guess.

## Flag for TTL — don't force a bucket

Reserve this for when the evidence is not merely unconvincing but
*affirmatively wrong*: an attachment clearly reused from an unrelated
step/run, a screenshot of a different app/site entirely, evidence that
directly contradicts the written `actualResult`, or a confirmed, clear-cut
Overview scope violation (e.g. the comment states a bug was found on one
specific creator/post only — which Overview explicitly calls out of scope —
or a Lens-feature issue that isn't a crash). Name the exact contradiction
and cite the Overview rule; let the TTL decide whether this is a rejection,
not this skill.

## Before calling evidence "wrong device" — check `slotDescription`, not `environmentDescription`

Identical caution as the sibling skills, carried over because it caused a
real false-positive on a different project before: `environmentDescription`
is the tester's own registered hardware profile, not necessarily what this
particular run/slot was assigned. Always judge evidence against
`slotDescription` (the run's authoritative requirement). If, after checking
`slotDescription`, there's still a genuine mismatch (slot explicitly says
Desktop and the evidence is plainly mobile-only UI, or vice versa for a
Desktop-only slot) — note it as a flagged observation for the TTL, and only
let it independently lower the verdict if the rest of the evidence is
otherwise genuinely questionable too, not on its own.

## Cross-reference multiple attachments on the same step

When a step's Expected Result is about something happening *over time*
(scheduling, a delayed effect, a state change after an action), don't judge
attachments in isolation — read any visible clock/timestamp/state across all
of them and confirm they tell one coherent story. Two attachments that are
individually plausible but don't actually connect (inconsistent times, show
different content than each other) is a Request More Info case, not a silent
Pending Approval just because "both screenshots look like the right app."

## A note on step status vs. instruction content

A step's `INSTRUCTION`/`EXPECTED_RESULT` text is authored once and shared by
every tester who runs this test case — it is not itself evidence about this
particular submission. Only the step's own `actualResult`, `comment`, and
attachments (both `step.attachments` and the `MINIMUM_REQUIRED_ATTACHMENTS`
module's own `attachments[]` — check both, see `api_reference.md`) tell you
what *this* tester actually did.
