---
name: Patreon-Android-Testcase-Triage
description: Triage submitted test-case run executions on uTest for the "Patreon (Android)" Regression & Exploratory test cycles. Given one or more uTest test-case links (platform.utest.com or my.utest.com — both serve the same cycle) or a test-cycle link covering all of them, this skill logs in, pulls the cycle's Overview rules and the run's full step-by-step detail straight from uTest's own JSON API (falling back to the rendered UI only if the API is unreachable), opens every required attachment/video to verify it actually proves the step's Expected Result on a real Android device (not just that something was attached), checks it against the Overview's in-scope component list and out-of-scope rules (incl. DRM-testing and device/build-screenshot requirements specific to Android), and classifies each submitted run into Pending Approval or Request More Info — always with a concrete per-step-cited reason, always with a ready-to-send bilingual (Vietnamese/English) message when more info is needed, and always with a final bilingual TE/TTL summary plus a plain link list of every Pending Approval test case. Sibling skill to Patreon-Web-Testcase-Triage (same client, same two-bucket verdict philosophy, Android-specific evidence/scope differences only). Use this proactively whenever the user pastes a Patreon (Android) test cycle or test-case URL and asks to "triage testcase", "chấm testcase", "duyệt testcase", "kiểm tra testcase Patreon Android" — even without naming this skill.
---

# Patreon Android Testcase Triage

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
- Separately, if the user does ask to actually click Approve for a named
  batch of run IDs: before touching any run, diff the requested ID list
  against this skill's own triaged verdicts. If any requested ID was
  triaged Request More Info (or flagged), stop and ask the user to confirm
  before approving it — don't silently comply with a bulk-approve request
  that would contradict your own evidence-based findings for some of the
  IDs in it.

### The one platform action this skill MAY take: the "Recommendation" feature

uTest's `Recommendation → Add` dialog (same UI component confirmed across
every Patreon cycle checked so far — Web #567404, this Android cycle) is a
separate, safer feature from the real Approve/Reject buttons: it has its own
Approve/Reject radio plus an optional "TTL Comment (customer facing)" field
and a "Save Recommendation" button. This sets the run's
`approvalStatusDescriptor` to a distinct **Pending Approval**/
pending-rejection recommendation state, not a final TE sign-off — see
`references/api_reference.md` for the confirmed payload shape.

Only use this — via the UI dialog — when the user explicitly asks to
record/save the recommendation on the platform itself, as opposed to just
asking for the triaged table/messages.

## What this skill is for

Each Patreon (Android) Regression & Exploratory cycle is driven by test
cases: a tester claims a slot on a real/registered Android device, works
through one or a few steps (instructions, expected result, a
`MINIMUM_REQUIRED_ATTACHMENTS` requirement — video or screenshot(s) proving
the testing), marks the step Pass/Fail, and submits. Before a TTL/TE can act
on a batch of submissions, each one needs a verdict: did the tester actually
do what the step asked, on an in-scope Android device, and is the attached
evidence real and does it actually demonstrate the Expected Result (not just
"a screenshot of something")? → **Pending Approval**. Is something missing,
unclear, or not quite convincing enough to call confidently either way? →
**Request More Info**.

Two-bucket workflow, same as the sibling Web skill (not the three-bucket
Pending Approval/Information Request/Pending Rejection pattern used by the
AuthorsFirst/Harvey skills). If a run's evidence looks clearly **fabricated,
reused from elsewhere, or a flat contradiction** of what's claimed (not just
"unconvincing" or "incomplete") — don't force it into either bucket. Say so
explicitly as a flagged case for the TTL's own call, citing exactly what's
wrong, instead of quietly approving it or softening it into an RMI ask. This
is the one exception to the two-bucket rule.

## Inputs you accept

1. One test-case link:
   `https://<platform.utest.com|my.utest.com>/testcycles/<cycleId>/testcases/<testRunResultId>`.
2. Several such links at once, pasted together (one per line or comma/space
   separated) — triage all of them in one pass.
3. A test-cycle link alone (`.../testcycles/<cycleId>/` or
   `.../testcycles/<cycleId>/testcases`) — pull every submitted
   (`Passed`/`Failed`) run in that cycle via Step 2's API call and triage all
   of them, unless the user names specific testers/test-case names to narrow
   to. **This project's cycles run large** (confirmed 158 total rows / 145
   submitted on cycle #568223, vs. ~41 on the Web cycle) — when a bare cycle
   link resolves to a large pending queue, triage it in batches (report back
   after each batch, same pattern as the Web skill's "batch 2" workflow) in
   place rather than trying to open every attachment in a single pass.
4. A logged-in tester session in the Browser pane. If the user hasn't
   specified which runs, default to every submitted run; skip `Unclaimed` and
   not-yet-submitted (`New`/`Started`) runs same as the sibling skills.

## API-first, UI as fallback

Confirmed 2026-12-09 on cycle #568223: this project's Android cycles are
served by the exact same internal JSON API family as the Web/iOS/AuthorsFirst
skills (`/api/testruns/results`, `/api/testruns/results/<id>`,
`/api/testcycles/<cycleId>/details`), **and it works identically from either
front-end domain** — `my.utest.com` and `platform.utest.com` are both just
hostnames for the same backend; use whichever origin the logged-in tab is
actually on, don't force a navigate to the other one. Same `fetch(url,
{credentials:'include'})` pattern, same response shapes. **Always try the
API calls first**; only fall back to driving the rendered UI if a call
404s, 403s, or its shape no longer matches `references/api_reference.md`.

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
`references/patreon_android_domain_notes.md` for what was true as of
2026-12-09, but treat it as a snapshot, not current truth). You need this
for Step 5's scope checks (in-scope components, out-of-scope rules, required
device/build evidence) and for addressing the final summary to the real
contact name. **Fallback:** `navigate` to the cycle's Overview tab and read
it with `get_page_text`.

## Step 2 — Resolve which runs to triage

- **Given one or more test-case links directly:** each URL's last path
  segment is the `testRunResultId` — go straight to Step 3 for each.
- **Given a bare cycle link:** pull the full run list —

```js
const base = '/api/testruns/results?DisplayStart=0&iDisplayLength=1000&testCycleId=<cycleId>'
  + '&approvalStatusId%5B%5D=1&approvalStatusId%5B%5D=2&approvalStatusId%5B%5D=3&approvalStatusId%5B%5D=4&approvalStatusId%5B%5D=5&approvalStatusId%5B%5D=6'
  + '&testRunResultStatus%5B%5D=1&testRunResultStatus%5B%5D=2&testRunResultStatus%5B%5D=3&testRunResultStatus%5B%5D=4&testRunResultStatus%5B%5D=5'
  + '&testRunResultStatus%5B%5D=6&testRunResultStatus%5B%5D=7&testRunResultStatus%5B%5D=8&testRunResultStatus%5B%5D=9&testRunResultStatus%5B%5D=10&testRunResultStatus%5B%5D=11';
const res = await fetch(base, {credentials:'include'});
const rows = (await res.json()).data.data;
JSON.stringify(rows.map(r => ({testRunResultId: r.testRunResultId, testCaseName: r.testCaseName, status: r.testRunResultStatusDescriptor.name, approvalStatus: r.approvalStatusDescriptor.name, submitDate: r.submitDate})));
```

  Skip every row with `status === 'Unclaimed'`. Skip `New`/`Started` (not
  submitted — note the count for context, not a verdict). Of the remaining
  `Passed`/`Failed` rows, only queue ones with `approvalStatus === 'Pending'`
  for a fresh verdict — rows already `Pending Approval`/`Info Requested`/etc.
  have already been triaged (by this skill or a TTL directly) and should be
  left alone unless the user asks you to re-review them specifically.

## Step 3 — Pull full step-by-step detail per queued run

```js
const res = await fetch('/api/testruns/results/<testRunResultId>?markMessagesAsRead=false', {credentials:'include'});
const tr = (await res.json()).data.testRunResult;
```

For each entry in `tr.steps[]` you get the tester's actual submission
alongside the original spec — see `references/api_reference.md` for the full
field reference. Also pull `tr.slotDescription` (the run's actual
requirement — on this project this names the specific Android device model
+ OS version the slot was claimed against) and `tr.testerLocator.name`
(tester's display name — not reliably present in the list call).

## Step 4 — Open and actually look at the evidence, every time

This project's test-case steps are evidence-driven (not written survey
answers), so **always resolve and open every required attachment** before
calling a verdict — don't just compare attachment count to
`minNumberOfAttachments` and stop there. For each attachment: `navigate` to
its `storageUrl` (`.../services/links/v1/internal/<id>?.<ext>`), confirm it
redirects to a real, viewable S3 image/video, and read it — for video,
`javascript_tool` to seek (`document.querySelector('video')`, mute, seek to
several time offsets) rather than trusting the first frame alone, same
technique as the Web skill.

Judge each attachment against the step's own `EXPECTED_RESULT` text, not just
against "did they attach something that looks like the right app screen."
Cross-reference timestamps/visible state across multiple attachments on the
same step when the Expected Result is about something happening over time.

**Android-specific evidence checks** (see
`references/patreon_android_domain_notes.md` for the live Overview text
these come from):
- Required screenshots must show the issue itself, the **app build version**,
  and the **device name + OS** — for a test-case step (not just a bug
  report), the same device/build proof is good practice to expect when the
  step's own Expected Result depends on a specific device/OS behavior; if
  there's real doubt about which device ran a step, check for an "About
  phone"/build-info screenshot among the attachments before concluding
  mismatch.
- **DRM-related steps**: the Overview requires testers to use an **external**
  recording device (second camera/phone) for DRM playback, not the Android
  built-in screen recorder (which legitimately captures a black screen for
  DRM content due to OS-level protection). Do **not** treat a DRM step's
  video evidence as suspicious just because it looks like an external/phone-
  camera recording of a screen (occasionally with a bit of frame/bezel
  visible) — that is the *correct*, expected evidence format for this
  specific case, the opposite of every other step on this project.
- Performance-related claims (load time, scroll jitter) called out as
  reportable in the Overview — if a step's comment describes a performance
  observation, check whether it's substantiated (e.g. a visibly slow
  load in the video) rather than just asserted.

See `references/triage_heuristics.md` for the full verdict criteria and
`references/patreon_android_domain_notes.md` for this project's specific
in-scope components, out-of-scope rules, and environment/device scope to
check evidence against.

## Step 5 — Check scope and environment

- Does the step's evidence/claimed action fall inside the Overview's
  **in-scope components** (Step 1 — this project's list is long and
  granular; see `references/patreon_android_domain_notes.md` for the
  snapshot, but re-check the live Overview for anything ambiguous)? A run
  that passes its own steps but is clearly testing something the Overview
  marks out of scope (e.g. Lens feature non-crash behavior) is not a clean
  approval.
- Does the run's environment fit the Overview's **Android-only** device/OS
  scope (see `references/patreon_android_domain_notes.md`)? Check
  `slotDescription`, not `environmentDescription`, for what *this run* was
  actually supposed to test — same recurring caution as every sibling skill;
  stale/bogus `environmentDescription` values (e.g. an iOS or desktop-browser
  string on what is actually an Android-only cycle) are a known pattern, not
  automatically a real mismatch.
- A test case claimed against an out-of-eligibility device (an OS version
  below the Overview's stated minimum for that brand, or a deprioritized
  brand like Xiaomi/Oppo used past what the rules allow) is a real scope
  flag — check the claimed device against the Overview's eligibility rules,
  not just "is it Android."

## Step 6 — Classify every queued run

| Verdict | When |
|---|---|
| **Recommend: Pending Approval** | The step(s) were genuinely followed, required attachment(s) present and — having actually opened them (Step 4) — convincingly show the claimed Expected Result on an in-scope Android device, nothing violates the Overview's scope rules (Step 5). Write a concrete summary citing exactly what the evidence showed, not just the label. |
| **Recommend: Request More Info** | Required attachment(s) missing or present but not actually conclusive once opened (doesn't clearly show the expected state, a DRM step didn't actually use the required external-recording method and the result is ambiguous, device/OS shown doesn't match the slot's own requirement and it's unclear why), a step's `comment`/`actualResult` is blank or too vague to tell what was done, or scope/environment is unclear enough to need the tester's own clarification rather than a guess. |
| **Flag for TTL — do not force a bucket** | Evidence is plainly fabricated, reused, or directly contradicts the claimed result, or a clear Overview scope/eligibility violation is confirmed (e.g. claimed on a brand/OS combination the Overview explicitly excludes). Say so explicitly with the specific evidence/rule cited; this is the TTL's own call, not an automatic Request More Info or Pending Approval. |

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
   was a partial batch), headline breakdown (X Pending Approval, Y Request
   More Info, Z flagged), one short paragraph per non-empty bucket naming the
   specific test cases/testers, and anything a human should double-check
   themselves.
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
