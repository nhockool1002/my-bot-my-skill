# uTest Test Case run API reference — Patreon (Web)

Confirmed 2026-12-08 on cycle #567404, test case #12581928 — same internal
API family and response shapes as the AuthorsFirst Testcase Triaging skill's
own `api_reference.md` (not duplicated field-by-field here where identical;
only what's new or worth re-confirming for this project is spelled out
below). Same auth model throughout: `fetch(url, {credentials:'include'})`
against the open tab's own origin, no separate key. uTest can change this
internal API without notice; fall back to the UI if anything here stops
matching.

## Full test-case run list for a cycle

```
GET /api/testruns/results?DisplayStart=0&iDisplayLength=1000&testCycleId=<cycleId>
    &approvalStatusId[]=1&approvalStatusId[]=2&approvalStatusId[]=3&approvalStatusId[]=4&approvalStatusId[]=5&approvalStatusId[]=6
    &testRunResultStatus[]=1&testRunResultStatus[]=2&testRunResultStatus[]=3&testRunResultStatus[]=4&testRunResultStatus[]=5
    &testRunResultStatus[]=6&testRunResultStatus[]=7&testRunResultStatus[]=8&testRunResultStatus[]=9&testRunResultStatus[]=10&testRunResultStatus[]=11
```

Response shape: `{ data: { totalItems, data: [...] } }` (`.data.data`).
Confirmed working on cycle #567404 — returned 41 rows. `testerName` was
`null` on every row in list form in this cycle (use the detail call's
`testerLocator.name` instead — see below). Key fields same as the sibling
skill: `testRunResultId` (= the ID in the testcase URL), `testCaseName`,
`testRunResultStatusDescriptor.name` (`New`/`Started`/`Passed`/`Failed`/
`Unclaimed` — filter the triage queue on this), `approvalStatusDescriptor.name`
(`Pending` by default before any TTL recommendation/TE action),
`submitDate` (epoch ms).

## Full step detail for one run

```
GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false
```

Response: `{ data: { testRunResult: {...}, testCase, attachments, messages, ... } }`.
`testRunResult` carries, among many fields (full list dumped during
discovery — see below): `slotDescription` (HTML, the run's actual
requirement — e.g. `"<ul><li>User Level: Creator</li><li>Environment: iPhone
or iPad</li>...</ul>"`), `environmentDescription` (tester's own registered
device profile — **do not** judge evidence against this; see the sibling
skill's documented warning, it applies here identically), `testerLocator:
{id, name}` (use this for the tester's display name, not the list call's
`testerName`), `steps[]`.

Each entry in `steps[]`:
- `stepNumber`, `testCaseStepName`
- `testRunResultStatusDescriptor.name` — this step's own Pass/Fail
- `actualResult`, `comment`, `bugsCount`, `attachments[]` (general step
  evidence; confirmed empty array `[]` on a step whose evidence instead lived
  entirely under the step's `MINIMUM_REQUIRED_ATTACHMENTS` module — **always
  check both** `step.attachments` and the module's own `.attachments`, don't
  assume evidence is only in one place)
- `testCaseStepModules[]` — `INSTRUCTION` (`.instruction`, HTML),
  `EXPECTED_RESULT` (`.expectedResult`, HTML, optional `.options[]`),
  `MINIMUM_REQUIRED_ATTACHMENTS` (`.minNumberOfAttachments` int + its own
  `.attachments[]` — confirmed shape:
  `{fileName, fileSize, fileType, id, storageUrl, createDate, ...}`,
  `storageUrl` already given as
  `https://platform.utest.com/services/links/v1/internal/<id>?.<ext>`,
  resolve via a logged-in `navigate` + read `location.href` the same as any
  other uTest attachment).

Confirmed example (test case #12581928, "Web - Schedule Post", 1 step):
`minNumberOfAttachments: 1`, tester submitted 2 image attachments
(`IMG_3271.jpeg`, `IMG_3276.png`) under `MINIMUM_REQUIRED_ATTACHMENTS`, step
`attachments: []` (nothing at the step level itself) — meets the minimum,
but always still open the files (Step 4 of SKILL.md) rather than stopping at
the count.

## Cycle Overview

```
GET /api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1
```

`data.{inScope, outScope, testCaseInstructions, issueReportingInstructions,
ttlInstructions, teamContactInformation}` — identical shape to the sibling
skills. Confirmed working on cycle #567404.

## Saving a TTL "Recommendation" (same payload as AuthorsFirst — not independently re-POSTed here)

```
POST /api/testruns/results/<testRunResultId>/recommendation
Headers: Content-Type: application/json, X-XSRF-TOKEN: <value of the XSRF-TOKEN cookie>
Body: {"approvalStatusId": 4, "comment": ""}
```

The dialog itself (Approve/Reject radio + "TTL Comment (customer facing)" +
"Save Recommendation") was visually confirmed present and identical in shape
on this project's test-case page (2026-12-08). The actual POST call and its
`approvalStatusId: 4 → "Pending Approval"` behavior were confirmed on the
AuthorsFirst project only — treat this endpoint as *likely* identical here
(same platform, same UI component) but verify via a real network-request
capture before relying on it directly for this project; prefer the UI dialog
until then. See SKILL.md's Hard Rule section for when this is appropriate to
use at all.

## "Request More Info" — UI action only, no safe direct-API path documented

The `Request More Info` button (distinct from the `Recommendation` dropdown)
opens a dialog: a free-text "Comments to send to Tester" box, a warning that
*"Proceeding will revert any Recommendation on this test case result"*, and
a "Send Request" submit button. This is a real, stateful, tester-facing
action — not inspected further than the dialog's own fields (never clicked
Send Request during discovery, per this skill's Hard Rule). Draft the
message text for the user; let the user (or an explicit in-the-moment
instruction to actually send this one) drive the actual click.
