---
name: Patreon-iOS-Testcase-Triage
description: Triage submitted test-case run executions on uTest for the "Patreon (iOS)" Regression & Exploratory test cycles (iPhone/iPad, iOS/iPadOS 17+). Given one or more uTest test-case links (platform.utest.com or my.utest.com) or a test-cycle link covering all of them, this skill logs in, pulls the cycle's Overview rules and the run's full step-by-step detail straight from uTest's own JSON API (falling back to the rendered UI only if the API is unreachable), opens every required attachment/video to verify it actually proves the step's Expected Result on a real iOS/iPadOS device (not just that something was attached), checks it against the Overview's in-scope component list and out-of-scope rules (incl. DRM screen-recording behavior, iOS Reduce-Transparency accessibility regressions, and device/build-screenshot requirements specific to iOS), and classifies each submitted run into Pending Approval or Request More Info — always with a concrete per-step-cited reason, always with a ready-to-send bilingual (Vietnamese/English) message when more info is needed, and always with a final bilingual TE/TTL summary plus a plain link list of every Pending Approval test case. Sibling skill to Patreon-Android-Testcase-Triage and Patreon-Web-Testcase-Triage (same client, same two-bucket verdict philosophy, iOS-specific evidence/scope differences only). Use this proactively whenever the user pastes a Patreon (iOS) test cycle or test-case URL and asks to "triage testcase", "chấm testcase", "duyệt testcase", "kiểm tra testcase Patreon iOS" — even without naming this skill.
---

# Patreon iOS Testcase Triage

## Hard rule — recommend only, never action it on uTest yourself

This skill produces **recommendations**, never final platform actions.
Verdicts are called **"Recommend: Pending Approval"** and **"Recommend:
Request More Info"** everywhere in this skill's output (table, messages, TE
Lead summary) — never just "Approved"/"Sent", to keep it unambiguous that
nothing has actually been actioned on uTest unless the user explicitly says
so in the moment.

Concretely:
- **Never** click the real "Approve"/"Reject" radio inside the
  `Recommendation → Add` dialog, and **never** click **"Send Request"** inside
  the `Request More Info` dialog — even once the message text is drafted and
  pasted in. Sending that message notifies the tester for real and (per the
  dialog's own warning) *reverts any existing Recommendation on the run* —
  this is a real, stateful action on someone else's work, not a draft.
- This holds **even if the user's message sounds like direct authorization in
  the moment** — e.g. "thực hiện Pending Approval luôn", "gửi RMI cho tester
  đi" — unless they are asking you to click that exact control right now for
  this exact run; default to drafting and asking, not clicking.
- The only output of a triage run is the verdict table + messages + final
  link lists (Step 8). Nothing on uTest itself should change as a result of
  running this skill unless the user explicitly confirms a specific click.
- See `[[feedback_utest_never_approve]]` — this is a standing rule across all
  uTest triage skills in this repo, not unique to this one.
- Separately, if the user does ask to actually save a Recommendation for a
  named batch of run IDs: before touching any run, diff the requested ID
  list against this skill's own triaged verdicts. If any requested ID was
  triaged Request More Info (or flagged), stop and ask the user to confirm
  before approving it — don't silently comply with a bulk-approve request
  that would contradict your own evidence-based findings for some of the
  IDs in it.

### The one platform action this skill MAY take: the "Recommendation" feature

uTest's `Recommendation → Add` dialog (same UI component confirmed across
every Patreon cycle checked so far — Web #567404, Android #568223, this iOS
cycle) is a separate, safer feature from the real Approve/Reject buttons: it
has its own Approve/Reject radio plus an optional "TTL Comment (customer
facing)" field and a "Save Recommendation" button. This sets the run's
`approvalStatusDescriptor` to a distinct **Pending Approval**/
pending-rejection recommendation state, not a final TE sign-off. The
underlying API call (`POST /api/testruns/results/<id>/recommendation` with
`{"approvalStatusId":4,"comment":""}` + `X-XSRF-TOKEN` header) was directly
confirmed safe and idempotent on the sibling Android project — see
`references/api_reference.md`.

Only use this — via the UI dialog or the confirmed API call — when the user
explicitly asks to record/save the recommendation on the platform itself, as
opposed to just asking for the triaged table/messages.

## What this skill is for

Each Patreon (iOS) Regression & Exploratory cycle is driven by test cases: a
tester claims a slot on a real/registered iPhone or iPad (iOS/iPadOS 17+),
works through one or a few steps (instructions, expected result, a
`MINIMUM_REQUIRED_ATTACHMENTS` requirement — video or screenshot(s) proving
the testing), marks the step Pass/Fail, and submits. Before a TTL/TE can act
on a batch of submissions, each one needs a verdict: did the tester actually
do what the step asked, on an in-scope iOS/iPadOS device, and is the attached
evidence real and does it actually demonstrate the Expected Result (not just
"a screenshot of something")? → **Pending Approval**. Is something missing,
unclear, or not quite convincing enough to call confidently either way? →
**Request More Info**.

Two-bucket workflow, same as the sibling Web/Android skills (not the
three-bucket Pending Approval/Information Request/Pending Rejection pattern
used by the AuthorsFirst/Harvey skills). If a run's evidence looks clearly
**fabricated, reused from elsewhere, or a flat contradiction** of what's
claimed (not just "unconvincing" or "incomplete") — don't force it into
either bucket. Say so explicitly as a flagged case for the TTL's own call,
citing exactly what's wrong, instead of quietly approving it or softening it
into an RMI ask. This is the one exception to the two-bucket rule.

## Inputs you accept

1. One test-case link:
   `https://<platform.utest.com|my.utest.com>/testcycles/<cycleId>/testcases/<testRunResultId>`.
2. Several such links at once, pasted together (one per line or comma/space
   separated) — triage all of them in one pass.
3. A test-cycle link alone (`.../testcycles/<cycleId>/` or
   `.../testcycles/<cycleId>/testcases`) — pull every submitted
   (`Passed`/`Failed`) run in that cycle via Step 2's API call and triage all
   of them, unless the user names specific testers/test-case names to narrow
   to. **This project's cycles run large** (confirmed 185 total rows / 182
   submitted on cycle #568230, with 83 still raw `Pending` as of 2026-12-10)
   — when a bare cycle link resolves to a large pending queue, triage it in
   batches (report back after each batch, same pattern as the Web/Android
   skills) in place rather than trying to open every attachment in a single
   pass.
4. A logged-in tester session in the Browser pane. If the user hasn't
   specified which runs, default to every submitted run; skip `Unclaimed` and
   not-yet-submitted (`New`/`Started`) runs same as the sibling skills.

## API-first, UI as fallback

Confirmed 2026-12-10 on cycle #568230: this project's iOS cycles are served
by the exact same internal JSON API family as the Web/Android/AuthorsFirst
skills (`/api/testruns/results`, `/api/testruns/results/<id>`,
`/api/testcycles/<cycleId>/details`), and it works identically from either
front-end domain (`my.utest.com`/`platform.utest.com` are just hostnames for
the same backend). Same `fetch(url, {credentials:'include'})` pattern, same
response shapes. **Always try the API calls first**; only fall back to
driving the rendered UI if a call 404s, 403s, or its shape no longer matches
`references/api_reference.md`.

## Step 0 — Open the cycle/test case and confirm login

Load the built-in-browser skill if you haven't already this session, then
`navigate` to the given link (whatever domain the user pasted). If it
redirects to a sign-in page, tell the user and ask them to sign in in the
Browser pane — never guess or enter credentials yourself. Wait a moment
after navigation before reading anything — this is a client-rendered SPA and
content is empty for the first instant.

## Step 1 — Pull the cycle's Overview rules via API

```js
const res = await fetch('/api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1', {credentials:'include'});
const d = (await res.json()).data;
JSON.stringify({inScope: d.inScope, outScope: d.outScope, testCaseInstructions: d.testCaseInstructions, ttlInstructions: d.ttlInstructions, teamContactInformation: d.teamContactInformation});
```

Re-fetch every time, even if you've triaged this cycle before this session —
TTLs update the Overview over time (see
`references/patreon_ios_domain_notes.md` for what was true as of 2026-12-10,
but treat it as a snapshot, not current truth). You need this for Step 5's
scope checks (in-scope components, out-of-scope rules, required device/build
evidence) and for addressing the final summary to the real contact name.
**Fallback:** `navigate` to the cycle's Overview tab and read it with
`get_page_text`.

## Step 2 — Resolve which runs to triage

- **Given one or more test-case links directly:** each URL's last path
  segment is the `testRunResultId` — go straight to Step 3 for each.
- **Given a bare cycle link:** pull the full run list —

```js
const base = '/api/testruns/results?approvalStatusId%5B%5D=1&approvalStatusId%5B%5D=2&approvalStatusId%5B%5D=3&approvalStatusId%5B%5D=4&approvalStatusId%5B%5D=5&approvalStatusId%5B%5D=6'
  + '&iColumns=15&iDisplayLength=1000&iDisplayStart=0&iSortCol_0=0&iSortingCols=1&sColumns=&sEcho=1&sSortDir_0=desc&testCycleId=<cycleId>'
  + '&testRunResultStatus%5B%5D=1&testRunResultStatus%5B%5D=2&testRunResultStatus%5B%5D=3&testRunResultStatus%5B%5D=4&testRunResultStatus%5B%5D=5'
  + '&testRunResultStatus%5B%5D=6&testRunResultStatus%5B%5D=7&testRunResultStatus%5B%5D=8&testRunResultStatus%5B%5D=9&testRunResultStatus%5B%5D=10&testRunResultStatus%5B%5D=11';
const res = await fetch(base, {credentials:'include'});
const rows = (await res.json()).data.data;
JSON.stringify(rows.map(r => ({testRunResultId: r.testRunResultId, testCaseName: r.testCaseLocator?.name, status: r.testRunResultStatusDescriptor.name, approvalStatus: r.approvalStatusDescriptor?.name, submitDate: r.submitDate})));
```

  Skip every row with `status === 'Unclaimed'`. Skip `New`/`Started` (not
  submitted — note the count for context, not a verdict). Of the remaining
  `Passed`/`Failed` rows, only queue ones with `approvalStatus === 'Pending'`
  (or `undefined`) for a fresh verdict — rows already `Pending
  Approval`/`Info Requested`/etc. have already been triaged (by this skill, a
  TTL directly, or in parallel by another TTL on this project's 4-person
  team — confirmed to happen concurrently on the Android cycle) and should be
  left alone unless the user asks you to re-review them specifically. Always
  re-query live rather than trusting a remaining-count estimate carried over
  from a previous session/memory note — multiple TTLs work these cycles at
  the same time.

## Step 3 — Pull full step-by-step detail per queued run

```js
const res = await fetch('/api/testruns/results/<testRunResultId>?markMessagesAsRead=false', {credentials:'include'});
const tr = (await res.json()).data.testRunResult;
```

For each entry in `tr.steps[]` you get the tester's actual submission
alongside the original spec — see `references/api_reference.md` for the full
field reference. Also pull `tr.slotDescription` (the run's actual
requirement — on this project this names the specific iPhone/iPad model + OS
version the slot was claimed against) and `tr.testerLocator.name` (tester's
display name — not reliably present in the list call). Use
`j.data.testCase.name` for the test-case display name, not `.title`
(the latter is `undefined`).

## Step 4 — Open and actually look at the evidence, every time

This project's test-case steps are evidence-driven (not written survey
answers), so **always resolve and open every required attachment** before
calling a verdict — don't just compare attachment count to
`minNumberOfAttachments` and stop there. For each attachment: `navigate` to
its `storageUrl` (`.../services/links/v1/internal/<id>?.<ext>`), confirm it
redirects to a real, viewable S3 image/video, and read it — for video,
`javascript_tool` to seek (`document.querySelector('video')`, mute, seek to
several time offsets) rather than trusting the first frame alone, same
technique as the sibling skills.

Judge each attachment against the step's own `EXPECTED_RESULT` text, not just
against "did they attach something that looks like the right app screen."
Cross-reference timestamps/visible state across multiple attachments on the
same step when the Expected Result is about something happening over time.

**iOS-specific evidence checks** (see `references/patreon_ios_domain_notes.md`
for the live Overview text these come from):
- Required screenshots must show the issue itself, the **app build version**,
  and the **device name + OS** — same Android/iOS-only evidence bar as the
  sibling Android skill (Web/mWeb cycles only need the device screenshot).
- **A faint blue dot/ring appearing wherever the tester taps, visible in a
  screen recording, is expected behavior on the latest iOS debug builds**
  ("Show Touches When Recording" in the debug menu) — **do not** flag this as
  a visual bug; the Overview explicitly calls this out as expected and
  disable-able by the tester, not a defect.
- **DRM-related steps ("New App - DRM Validation" or similarly named)**: the
  Expected Result itself (re-confirm live per cycle, don't assume unchanged)
  explicitly states the video playback area should appear **blacked out or
  blank** in a screen recording — made with the device's own native screen
  recorder *or* a third-party tool (QuickTime, Loom) — while the rest of the
  UI stays visible; on some devices the frozen first frame (not pure black)
  is also acceptable per the Expected Result's own wording. This is the
  opposite of every other step on this project — do not treat a blacked-out
  video area as "broken recording" or ask the tester to re-record. Embedded
  videos (YouTube/Vimeo), Quips, and video previews are explicitly
  **excluded** from this blackout requirement — a non-blacked-out embedded
  video is not itself a mismatch. Unlike the Android project's DRM steps, the
  iOS Overview text sampled so far (cycle #568230) does **not** require an
  external secondary-camera recording for the base DRM-validation steps —
  re-check per cycle whether a casting/Chromecast-equivalent (AirPlay)
  variant with that requirement exists before assuming either way.
- **"iOS Reduce Transparency - <Area> Loading/Sending" test cases**: these
  verify a specific iOS Accessibility setting doesn't break app loading.
  Check the test case's own `preconditions` field (not just the steps) — it
  states the setting must be enabled via iOS Settings → Accessibility →
  Display & Text Size → Reduce Transparency. A Pending Approval verdict here
  should ideally have evidence (an Accessibility-settings screenshot, or the
  tester's own stated setup) that this precondition was actually met, not
  just that the chat/comments/thread loaded — if there's no indication the
  setting was ever turned on, that's a Request More Info case, not an
  automatic approval.
- A specified environment reporting **iOS/iPadOS below 17** (e.g. an iPhone
  7 Plus on iOS 15.8.2, or anything older) is below this cycle's stated
  minimum — flag as an eligibility concern per Step 5, don't silently credit
  it as in-scope.
- Performance-related claims (load time, scroll jitter) called out as
  reportable in the Overview — if a step's comment describes a performance
  observation, check whether it's substantiated (e.g. a visibly slow load in
  the video) rather than just asserted.

See `references/triage_heuristics.md` for the full verdict criteria and
`references/patreon_ios_domain_notes.md` for this project's specific
in-scope components, out-of-scope rules, and environment/device scope to
check evidence against.

## Step 5 — Check scope and environment

- Does the step's evidence/claimed action fall inside the Overview's
  **in-scope components** (Step 1 — this project's list is long and granular,
  essentially the same company-wide taxonomy as the Web/Android cycles; see
  `references/patreon_ios_domain_notes.md` for the snapshot, but re-check the
  live Overview for anything ambiguous)?
- Does the run's environment fit the Overview's **iPhone/iPad, iOS/iPadOS
  17+** scope (see `references/patreon_ios_domain_notes.md`)? Check
  `slotDescription`, not `environmentDescription`, for what *this run* was
  actually supposed to test — same recurring caution as every sibling skill;
  stale/bogus `environmentDescription` values (e.g. an Android or
  desktop-browser string on what is actually an iOS-only cycle) are a known
  pattern, not automatically a real mismatch.
- A test case claimed against an out-of-eligibility device (iOS/iPadOS below
  17) is a real scope flag — check the claimed device against the Overview's
  eligibility rule, not just "is it an iPhone/iPad."
- **Do NOT select/credit any Android device** if one appears in a specified
  environments list — this is an iOS-only cycle, same inverse of the
  Android skill's own "exclude iOS" rule.

## Step 6 — Classify every queued run

| Verdict | When |
|---|---|
| **Recommend: Pending Approval** | The step(s) were genuinely followed, required attachment(s) present and — having actually opened them (Step 4) — convincingly show the claimed Expected Result on an in-scope iOS/iPadOS device, nothing violates the Overview's scope rules (Step 5). Write a concrete summary citing exactly what the evidence showed, not just the label. |
| **Recommend: Request More Info** | Required attachment(s) missing or present but not actually conclusive once opened (doesn't clearly show the expected state, a Reduce-Transparency step never shows the precondition was actually set, device/OS shown doesn't match the slot's own requirement and it's unclear why), a step's `comment`/`actualResult` is blank or too vague to tell what was done, or scope/environment is unclear enough to need the tester's own clarification rather than a guess. |
| **Flag for TTL — do not force a bucket** | Evidence is plainly fabricated, reused, or directly contradicts the claimed result, or a clear Overview scope/eligibility violation is confirmed (e.g. claimed on an OS version the Overview explicitly excludes). Say so explicitly with the specific evidence/rule cited; this is the TTL's own call, not an automatic Request More Info or Pending Approval. |

## Step 7 — Draft the Request More Info message (never send it yourself)

For every **Request More Info** run, draft the message per
`references/message_templates.md`: a `| Tiếng Việt | English |` table, one
row, complete ready-to-send text citing the exact step and what's missing or
unconvincing, plus the concrete action needed from the tester. Check the
run's `numberOfMessages`/existing Messages tab first — don't re-ask something
already asked and awaiting a reply.

## Step 8 — Always produce the full output together

Every triage pass ends with all of these, every time:

1. **Triaged result table** — one row per run: tester, test case name,
   **direct link** (same domain the cycle link was given on —
   `https://<domain>/testcycles/<cycleId>/testcases/<testRunResultId>`),
   verdict, evidence-cited summary (cite step number + what the attachment
   showed, incl. device/OS when relevant).
2. **Message(s)** for every Request More Info run (Step 7).
3. **Final TE/TTL summary** — bilingual, one consolidated message: how many
   runs triaged this pass (and how many remain Pending in the cycle, if this
   was a partial batch — re-query live rather than estimating), headline
   breakdown (X Pending Approval, Y Request More Info, Z flagged), one short
   paragraph per non-empty bucket naming the specific test cases/testers, and
   anything a human should double-check themselves.
4. **Pending Approval link list** — a plain list containing **only** the
   direct test-case links of runs classified Pending Approval this pass,
   nothing else — this is a separate, standalone deliverable the user asks
   for every time, built to be copy-pasted as-is.

Keep all four internally consistent — every claim in a message or summary
must trace back to a row in the triaged table, and the link list in #4 must
exactly match the Pending Approval rows in #1.

Stop there. Do not click Save Recommendation / Send Request on uTest for any
of these runs, even the Pending Approval ones, unless the user explicitly
asks you to action a specific one right now — see the Hard Rule above.
