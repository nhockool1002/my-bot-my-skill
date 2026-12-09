# uTest Test Case run API reference — Patreon (Android)

Confirmed 2026-12-09 on cycle #568223 — same internal API family and
response shapes as the Patreon (Web) skill's own `api_reference.md` (not
duplicated field-by-field here where identical; only what's new or worth
re-confirming for this project/platform is spelled out below). Same auth
model throughout: `fetch(url, {credentials:'include'})` against the open
tab's own origin, no separate key. uTest can change this internal API
without notice; fall back to the UI if anything here stops matching.

## Domain note — `my.utest.com` vs `platform.utest.com`

This cycle was given to the user as a `my.utest.com` link, not
`platform.utest.com` (used by every other Patreon/AuthorsFirst/Harvey cycle
seen so far). Confirmed 2026-12-09: the exact same `/api/...` endpoints
respond identically (200, same JSON shape) from the `my.utest.com` origin —
it's just a different front-end hostname for the same backend/session.
**Don't navigate away from whichever domain the user's link/open tab is
already on** — call the API relative to that origin and build output links
using that same domain, so the links you hand back actually match what the
user pasted.

## Full test-case run list for a cycle

```
GET /api/testruns/results?DisplayStart=0&iDisplayLength=1000&testCycleId=<cycleId>
    &approvalStatusId[]=1&approvalStatusId[]=2&approvalStatusId[]=3&approvalStatusId[]=4&approvalStatusId[]=5&approvalStatusId[]=6
    &testRunResultStatus[]=1&testRunResultStatus[]=2&testRunResultStatus[]=3&testRunResultStatus[]=4&testRunResultStatus[]=5
    &testRunResultStatus[]=6&testRunResultStatus[]=7&testRunResultStatus[]=8&testRunResultStatus[]=9&testRunResultStatus[]=10&testRunResultStatus[]=11
```

Response shape: `{ data: { totalItems, data: [...] } }` (`.data.data`).
Confirmed working on cycle #568223 — returned 158 rows (139 Passed, 6
Failed, 8 Unclaimed, 5 New/Started; of the 145 submitted rows, 108 still
`Pending`, 49 already `Pending Approval`, 1 `Info Requested` as of
2026-12-09 — this project's cycles run much larger than the Web cycle's
~41 total rows, plan for multi-batch triage). `testerName` was `null` on
every row in list form (use the detail call's `testerLocator.name`
instead). Key fields same as the sibling skills: `testRunResultId` (= the ID
in the testcase URL), `testCaseName`, `testRunResultStatusDescriptor.name`
(`New`/`Started`/`Passed`/`Failed`/`Unclaimed`), `approvalStatusDescriptor.name`
(`Pending` by default before any TTL recommendation/TE action), `submitDate`
(epoch ms).

## Full step detail for one run

```
GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false
```

Response: `{ data: { testRunResult: {...}, testCase, attachments, messages, ... } }`.
`testRunResult` carries: `slotDescription` (HTML, the run's actual
requirement — on this project, names the specific Android device model + OS
version, e.g. `"<ul><li>Device: Samsung Galaxy S23 Ultra</li><li>OS: Android
16</li>...</ul>"`), `environmentDescription` (tester's own registered device
profile — **do not** judge evidence against this, same warning as every
sibling skill), `testerLocator: {id, name}`, `steps[]`.

Each entry in `steps[]` — identical shape to the Web skill's reference:
`stepNumber`, `testCaseStepName`, `testRunResultStatusDescriptor.name` (this
step's own Pass/Fail), `actualResult`, `comment`, `bugsCount`,
`attachments[]` (general step evidence — check both this **and** the
module's own, same caution as the Web skill), `testCaseStepModules[]` —
`INSTRUCTION` (`.instruction`, HTML), `EXPECTED_RESULT` (`.expectedResult`,
HTML, optional `.options[]`), `MINIMUM_REQUIRED_ATTACHMENTS`
(`.minNumberOfAttachments` int + its own `.attachments[]`:
`{fileName, fileSize, fileType, id, storageUrl, createDate, ...}`,
`storageUrl` already given as
`https://<domain>/services/links/v1/internal/<id>?.<ext>`, resolve via a
logged-in `navigate` the same as any other uTest attachment).

## Cycle Overview

```
GET /api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1
```

`data.{inScope, outScope, testCaseInstructions, issueReportingInstructions,
ttlInstructions, teamContactInformation}` — identical shape to every sibling
skill. Confirmed working on cycle #568223 (and from the `my.utest.com`
origin specifically).

## Saving a TTL "Recommendation" (same payload as AuthorsFirst/Web — not independently re-POSTed here)

```
POST /api/testruns/results/<testRunResultId>/recommendation
Headers: Content-Type: application/json, X-XSRF-TOKEN: <value of the XSRF-TOKEN cookie>
Body: {"approvalStatusId": 4, "comment": ""}
```

The dialog itself (Approve/Reject radio + "TTL Comment (customer facing)" +
"Save Recommendation") is the same UI component across every Patreon cycle.
The actual POST call and its `approvalStatusId: 4 → "Pending Approval"`
behavior were confirmed on the AuthorsFirst project only — treat this
endpoint as *likely* identical here (same platform, same UI component) but
prefer the UI dialog (click-driven, per the Web skill's established
ref-based click pattern) unless/until independently verified for this
project via a real network-request capture.

## "Request More Info" — UI action only, no safe direct-API path documented

The `Request More Info` button (distinct from the `Recommendation` dropdown)
opens a dialog: a free-text "Comments to send to Tester" box, a warning that
*"Proceeding will revert any Recommendation on this test case result"*, and
a "Send Request" submit button. This is a real, stateful, tester-facing
action — never clicked during discovery, per this skill's Hard Rule. Draft
the message text for the user; let the user (or an explicit in-the-moment
instruction to actually send this one) drive the actual click.
