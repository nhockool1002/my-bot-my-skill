# Triage heuristics — test-case run verdicts

Generalized principles for turning step-by-step evidence into a verdict for
a Harvey Contract Repository run. Re-check specifics (which behaviors are
currently "known issues"/"known limits", which feature flags are enabled,
what's in/out of scope) against the current cycle's own Overview and
`contract_repository_domain_notes.md` every time — this feature was still
being actively dogfooded as of this skill's authoring, and a note captured
for one day's build may be stale by the next.

## Pending Approval

Every instruction in every step was genuinely followed (not just "something
was filled in"), required evidence meets the stated minimum **and you have
actually opened every attachment — every image, and every video (by
watching it or sampling its frames) — of every step in the batch, not only
the ones that looked ambiguous or decisive from the text** — and what you
saw genuinely shows the claimed Harvey Contract Intelligence /
Repository / Vault UI action (the right contract, tab, phase, search
result or row count — never assumed from the attachment count or file name
alone), any Failed step is either a genuine new
defect backed by real evidence or a correct match to a known issue/known
limit marked Pass, and nothing violates scope. Still write a concrete
summary citing what you checked — "steps 1–3 followed per instructions;
step 2's upload correctly triggered the signing-date prompt (Repository
tab, not a review) per domain notes; step 4's Fail correctly reports that
sync hit the 25-files-per-contract-space limit and stopped as documented,
marked Pass with no bug filed" is a valid Pending Approval summary even
though step 4 mentions a limit — the limit itself was correctly handled as
expected behavior.

## Info Requested

Use when the submission is genuinely ambiguous — you cannot responsibly call
it either Approval or Rejection without the tester clarifying something:

- A step's `MINIMUM_REQUIRED_ATTACHMENTS` count isn't met, but the written
  `actualResult`/`comment` otherwise reads like the step was actually done —
  could be an upload that failed to attach, not necessarily fabrication.
- A Failed step's `actualResult` is a bare bug ID with no description and no
  visible confirmation (via `messages[]`, `bugsCount`, or `stepLinkedBugs`)
  that the tester +1'd the bug and attached evidence to it.
- A step tests the **Ask Harvey document-content pull** capability and
  fails, but you can't confirm from the live cycle's current known-issues
  text whether the relevant feature flag is confirmed enabled or still
  known-broken as of the 2026-12-01 FN sync — ask the tester/TTL to confirm
  current flag status rather than guessing either way.
- A step reports hitting the 10,000-file or 25-file limit, but it's unclear
  from the evidence whether the cap was actually enforced correctly (e.g.
  no screenshot of the final count) — ask for the missing confirmation
  rather than assuming either way.
- A step's `comment` suggests the tester couldn't actually exercise the
  scenario the instruction describes, or tested the wrong tab (e.g. expected
  a review to trigger on a Repository-tab upload, which is Pipeline
  behavior, not Repository's) yet the step is marked Pass or Fail
  inconsistently with that confusion — ask which tab/flow was actually
  exercised before accepting the result at face value.
- The run's overall status and an individual step's status disagree in a
  way that isn't obviously explainable.
- **Before drafting**, check `messages[]` — if this exact point was already
  raised by a TTL and the tester replied "Done" without enough detail to
  confirm it, the message should ask for the specific missing confirmation,
  not repeat the original ask verbatim.

## Pending Rejection

Use when what was submitted doesn't hold up once actually checked:

- An attachment that's supposed to prove a step was clearly reused, is a
  screenshot of something other than the Harvey Contract Intelligence /
  Repository / Vault UI, or plainly contradicts the written `actualResult`
  — open every screenshot, never trust the filename alone.
- A required step was skipped entirely (blank `actualResult`, no
  attachment, no comment) while the run was still submitted as complete.
- A Fail clearly matches a cycle known issue or a **documented known limit**
  (max 10,000 files/review table, max 25 files/contract space) and should
  have been marked Pass with no new bug — submitting it as a blocking Fail
  is itself the defect in the run.
- A Fail reports the **Ask Harvey vault-as-Knowledge-Source friction point**
  (a known, already-documented rough edge in the dogfood doc) as if it were
  a brand-new, previously unknown defect, with no indication it behaves any
  differently than documented.
- The tester's own actions, per their steps/comments, fall outside this
  feature's scope (e.g. asserting Review Tables must appear on the Contract
  Intelligence page itself — explicitly decided "No for now" per the
  product discussion in the dogfood doc) and were reported as if in-scope.
- The tester confused Pipeline and Repository tab behavior (e.g. expected an
  upload on the Repository tab to trigger a review, or expected a Pipeline
  upload to ask for a signing date) and reported the *correct*,
  tab-appropriate behavior as a defect.

## A note on step status vs. instruction content

A step module's `INSTRUCTION`/`EXPECTED_RESULT` text is authored once and
shared by every tester running that test case — it is not itself evidence of
anything about this particular submission. Only the step's own
`actualResult`, `comment`, and `attachments[]` tell you what *this tester*
actually did. Don't confuse the spec with the submission when reading the
JSON.

## A note on known-issue and known-limit matches

A Fail matching a known issue, a documented limit, or a known friction
point is not automatically wrong to report — the question is always
whether the submitted *result* (Pass/Fail) matches what the known-issue/
known-limit rule says it should be, not "did something unexpected happen"
in the abstract. A behavior that is working exactly as documented (e.g. the
sync correctly stopping at 25 files) is Pass; a behavior that diverges from
what's documented (e.g. more than 25 files getting synced anyway) is a
genuine new defect worth a Fail, even though it touches the same area.

## A note on feature-flag-driven ambiguity

Because this feature was still being actively dogfooded (flags toggled
day to day, at least one capability — Ask Harvey's document-content pull —
had an open, unconfirmed gap as of 2026-12-01), a Fail on a gated capability
is more likely than usual to be an environment/flag-state question rather
than a clean product defect or a clean known-issue match. When in doubt
between "this is a confirmed known issue" and "this might just be a flag
that wasn't enabled for this tester", default to Info Requested and ask,
rather than guessing at either Pending Approval or Pending Rejection.
