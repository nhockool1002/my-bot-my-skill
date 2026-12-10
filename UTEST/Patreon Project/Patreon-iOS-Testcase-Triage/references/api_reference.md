# uTest Test Case run API reference — Patreon (iOS)

Confirmed 2026-12-10 on cycle #568230 — same internal API family and
response shapes as the Patreon (Web)/Patreon (Android) skills' own
`api_reference.md` (not duplicated field-by-field here where identical; only
what's new or worth re-confirming for this project/platform is spelled out
below). Same auth model throughout: `fetch(url, {credentials:'include'})`
against the open tab's own origin, no separate key. uTest can change this
internal API without notice; fall back to the UI if anything here stops
matching.

## Full test-case run list for a cycle

```
GET /api/testruns/results?approvalStatusId[]=1&approvalStatusId[]=2&approvalStatusId[]=3&approvalStatusId[]=4&approvalStatusId[]=5&approvalStatusId[]=6
    &iColumns=15&iDisplayLength=1000&iDisplayStart=0&iSortCol_0=0&iSortingCols=1&sColumns=&sEcho=1&sSortDir_0=desc&testCycleId=<cycleId>
    &testRunResultStatus[]=1&testRunResultStatus[]=2&testRunResultStatus[]=3&testRunResultStatus[]=4&testRunResultStatus[]=5
    &testRunResultStatus[]=6&testRunResultStatus[]=7&testRunResultStatus[]=8&testRunResultStatus[]=9&testRunResultStatus[]=10&testRunResultStatus[]=11
```

Response shape: `{ data: { totalItems, data: [...] } }` (`.data.data`).
Confirmed working on cycle #568230 — returned 185 rows (170 Passed, 12
Failed, 2 Unclaimed, 1 Started; of the 182 submitted rows, 102 already
`Pending Approval`, 83 still raw `Pending` as of 2026-12-10 — this project's
cycles run large, same scale as the Android sibling, plan for multi-batch
triage). Key fields: `testRunResultId` (= the ID in the testcase URL),
`testCaseLocator.name` (test-case name in list form), `environmentDescription`
(tester's own registered device profile — do **not** judge evidence against
this, see the sibling skills' same warning), `testRunResultStatusDescriptor.name`
(`New`/`Started`/`Passed`/`Failed`/`Unclaimed`), `approvalStatusDescriptor.name`
(absent/`Pending` by default before any TTL recommendation/TE action),
`submitDate` (epoch ms).

Note: on this endpoint's list rows, prefer `testCaseLocator.name` for the
test-case display name — it was reliably populated, unlike some other
Patreon-cycle list calls where a `testerName`-style field returned `null`.

## Full step detail for one run

```
GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false
```

Response: `{ data: { testRunResult: {...}, testCase, attachments,
testCaseAttachments, productVersion, messages, testCyclePermissions,
testCycleStatusId, isClassicBFV } }`.

`testRunResult` carries: `slotDescription` (HTML, the run's actual
requirement — on this project, names the specific iPhone/iPad model + iOS/
iPadOS version the slot was claimed against), `environmentDescription`
(tester's own registered device profile — **do not** judge evidence against
this), `testerLocator: {id, name}`, `steps[]`.

`testCase` carries the test-case-level metadata: use **`testCase.name`** for
the display name (confirmed field — `testCase.title` is `undefined`, a
mistake made once on the Android sibling skill, don't repeat it here). Also
carries `testCase.preconditions` (HTML) — check this explicitly for test
cases like "iOS Reduce Transparency - ..." where the real setup requirement
(a specific Accessibility toggle) lives in `preconditions`, not in any visible
step instruction.

Each entry in `steps[]`: `number`, `passed` (bool, this step's own Pass/Fail),
`actualResult`, `bugsCount`, `testCaseStepModules[]` — `INSTRUCTION`
(`.instruction`, HTML), `EXPECTED_RESULT` (`.expectedResult`, HTML),
`MINIMUM_REQUIRED_ATTACHMENTS` (`.instruction` as a label, `.attachments[]`:
`{fileName, storageUrl, ...}`, `storageUrl` already given as
`https://<domain>/services/links/v1/internal/<id>?.<ext>`, resolve via a
logged-in `navigate` the same as any other uTest attachment).

A step's `actualResult` sometimes embeds a bug reference (e.g. `"#7174060"`)
even when `bugsCount` is `0` on that step — cross-reference that bug
(`GET /api/bugs/<bugId>`) the same way as the Android/AuthorsFirst skills
when judging a Failed step.

## Cycle Overview

```
GET /api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1
```

`data.{inScope, outScope, testCaseInstructions, issueReportingInstructions,
ttlInstructions, teamContactInformation}` — identical shape to every sibling
skill. Confirmed working on cycle #568230.

## Saving a TTL "Recommendation"

```
POST /api/testruns/results/<testRunResultId>/recommendation
Headers: Content-Type: application/json, X-XSRF-TOKEN: <value of the XSRF-TOKEN cookie>
Body: {"approvalStatusId": 4, "comment": ""}
```

Directly confirmed safe on the sibling Android project (cycle #568223,
2026-12-09): flips `approvalStatusDescriptor` to exactly `{id:4,
name:"Pending Approval"}`, never the real Approved (`id:2`). **Idempotency
note**: calling this a second time on a run that already has a recommendation
returns `409 {"detailMessage":"testcase.result.recommendation.not.allowed"}`
— this is harmless (the recommendation is already saved), not a real
failure; always re-verify via a GET on the run before treating a 409 as an
error or retrying. Only call this when the user explicitly asks to save
recommendations for named run(s) — never as part of a plain triage pass.

## "Request More Info" — UI action only, no safe direct-API path documented

The `Request More Info` button (distinct from the `Recommendation` dropdown)
opens a dialog: a free-text "Comments to send to Tester" box, a warning that
*"Proceeding will revert any Recommendation on this test case result"*, and
a "Send Request" submit button. This is a real, stateful, tester-facing
action — never clicked during discovery, per this skill's Hard Rule. Draft
the message text for the user; let the user (or an explicit in-the-moment
instruction to actually send this one) drive the actual click.
