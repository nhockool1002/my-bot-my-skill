# uTest API reference — Harvey Outlook Regression

Same internal API family as the AuthorsFirst and Harvey Multiturn skills.
Everything below was exercised against cycle **#568572** on 2026-12-15 from
a logged-in TTL tab with `fetch(url, {credentials:'include'})` — no API
key. It is uTest's own internal API and can change without notice; if a
call 404s/403s or its shape stops matching, fall back to the rendered UI
and re-discover from the network tab.

This file is shared verbatim by `Outlook_Regression_Issue_Triage` and
`Outlook_Regression_Testcase_Triage`.

## Reading large responses back out of the page

The JavaScript tool truncates its return value at roughly 1,000
characters, far too small for an Overview or nine bug reports. Render the
text into the page and read it with the page-text tool instead:

```js
window.__strip = h => { const e = document.createElement('div'); e.innerHTML = h || ''; return e.innerText; };
window.__show  = t => { let a = document.getElementById('__dump');
  if (!a) { a = document.createElement('article'); a.id = '__dump'; a.style.whiteSpace = 'pre-wrap'; document.body.prepend(a); }
  a.textContent = t; return t.length; };
```

Build one big string, call `window.__show(text)`, then `get_page_text` on
the tab (it prefers the `<article>` element). Reload the tab when done to
drop the dump. This only touches your own tab's DOM, never uTest data.

## Cycle Overview

```
GET /api/testcycles/<cycleId>/details?testCycleInstructionTypeIds=1
```

`data` fields that matter (HTML strings unless noted):

- `name`, `productName`, `productVersion` (e.g. `"2026.12.10 (Main)"`),
  `releaseURLs` (array, e.g. `["main.harvey.engineering"]`) — the first
  cross-check that this really is a Main cycle.
- `inScope`, `outScope`, `setupInstructions`, `issueReportingInstructions`,
  `teamContactInformation`, `ttlInstructions` (empty on #568572),
  `specialInstruction` / `testCaseInstructions` (null on #568572).
- `customFields[]` — the bug form's custom fields with their `options[]`
  (`name`, `archived`, `createDate`, `lastChangeDate`). Read the
  `Harvey Environment` options here: which value exists and when it was
  added tells you whether an old bug *could* have picked `Main`.
- `genericAttachments[]` — `{id, fileName, storageUrl}` for the cycle's own
  attachments. On #568572: the Known Issues `.xlsx`, `OutlookConfig.mp4`
  (setup walkthrough), `main-manifest.xml` (the Main add-in manifest).
- `remainingBugs`, `payout`, `testCyclePermissions` — informational.

Known Issues are **not** a field: `outScope` points at the attached
workbook and at the Issues tab.

## Issues

```
GET /api/bugs?DisplayStart=0&iDisplayLength=1000&includeKnownIssues=true&resolved=true&testCycleId=<cycleId>
```

`data.rows[]` (+ `totalResults`). Use the **list row** for: `id`,
`subject`, `testerName`, `bugStatusDescriptor.name`,
`bugSeverityDescriptor.name`, `bugTypeDescriptor.name`,
`bugFrequencyDescriptor.name`, `isKnownIssue`, `createDate`,
`numberOfReproducers`, `hasHadInfoRequested`, `expectedResult`, `result`,
`testCaseOther` (the "Action Performed" steps).

```
GET /api/bugs/<bugId>
```

`data` — on this project the **detail object does not repeat**
`testerName` or the status/severity/type descriptors (they come back
`undefined`); keep them from the list row. What the detail adds:

- `environments[].description` (e.g. `"Windows 11 Pro - Chrome"`).
- `customFields[]` — `{fieldName, displayValue}`: `Type`, `Account used`,
  `Harvey Environment`, `Test Case name`, `Document/s attached`.
- `attachments[]` — `{id, fileName, fileSize}`.
- `sourceTestRunResultAssociation` — `{testRunResultId, testCaseId,
  testCaseLocator.name, testRunStepId, testCaseStepId}`: the exact test-run
  **step** this bug was filed from (null if filed standalone). Follow it to
  read the step's real expected result — testers often paraphrase it.
- `latestRecommendation` — null until a human triaged it; when present it
  is authoritative unless you have concrete contrary evidence.

```
GET /api/bugs/<bugId>/messages?includeDeleted=false
GET /api/bugs/<bugId>/reproductions
```

`messages.data[]` — `{userName, userRole, message, createDate}`; always
read before drafting an Info Request. `reproductions.data[]` — one entry
per "+1"; only the count was needed so far (entry field names not yet
confirmed on this project — inspect before relying on them).

## Test-case runs

```
GET /api/testruns/results?DisplayStart=0&iDisplayLength=1000&testCycleId=<cycleId>
    &approvalStatusId[]=1..6  &testRunResultStatus[]=1..11      (repeat the param for each value)
```

`data.data[]`, `data.totalItems` (169 on #568572). Row fields:
`testRunResultId` (**the run ID — `id` is null on list rows**),
`testCaseName`, `testCaseId`, `testRunResultStatusDescriptor.name`
(Passed / Failed / New / Started / Unclaimed),
`approvalStatusDescriptor.name`, `failedStepNumber`, `submitDate`,
`environmentDescription`, `numberOfMessages`. `testerName` may be null on
list rows — the detail call has it.

```
GET /api/testruns/results/<testRunResultId>?markMessagesAsRead=false
```

`data.{testRunResult, testCase, messages}`. In `testRunResult`:
`testerLocator.name`, `environmentDescription`, `slotDescription` (for
FN:/AI: suites it names the suite and its member cases),
`testRunResultStatusDescriptor.name`, `approvalStatusDescriptor.name`,
`failedStepNumber`, and `steps[]`:

- `id` (matches a bug's `sourceTestRunResultAssociation.testRunStepId`),
  `stepNumber`, `testRunResultStatusDescriptor.name` (Passed / Failed /
  **Completed** — instruction-only steps with no expected result),
  `actualResult`, `comment`, `bugsCount`, `stepLinkedBugs`, `attachments[]`.
- `testCaseStepName` — **for TC-01…TC-11 this is the instruction**
  ("Open Harvey.", "Click Draft a reply."); the INSTRUCTION module is
  empty or "-".
- `testCaseStepModules[]` — find the instruction/expected result by
  property rather than by type name: the module that has `.instruction`,
  the module that has `.expectedResult`, and the
  `MINIMUM_REQUIRED_ATTACHMENTS` module (`.minNumberOfAttachments`,
  `.attachments[]`). **For FN:/AI: cases the single step's `.instruction`
  holds the whole numbered procedure and `.expectedResult` a bulleted
  list.**

## Viewing attachments (cycle docs, bug evidence, step evidence)

Every attachment resolves through
`https://platform.utest.com/services/links/v1/internal/<attachmentId>?.<ext>`,
which redirects a logged-in browser to a presigned S3 URL.

- `fetch()` from the uTest tab fails (CORS on the S3 hop), and the browser
  tools refuse to return the redirected URL's query string — so **do not
  plan on `curl`-ing evidence**. View it in the browser instead.
- Open a **second tab** (keep the uTest tab for API calls) and `navigate`
  it to the link. `navigate` must be its own call — a batch stops when the
  tab lands on the S3 origin. After that, batch freely.
- **Images / XML** render in the tab: screenshot it, or read the XML with
  `new XMLSerializer().serializeToString(document)` and pull out
  `DefaultValue="..."` attributes (strip `?…` query strings before
  returning anything).
- **Video (MP4)** plays in the tab. Drive it with JS and screenshot
  frames:

  ```js
  const v = document.querySelector('video'); v.pause(); v.muted = true;
  await new Promise(r => { if (v.readyState >= 1) r(); else v.onloadedmetadata = r; });
  v.controls = false; v.style.width = '100vw'; v.style.height = '100vh';
  window.__f = async p => { const v = document.querySelector('video'); v.pause();
    const t = p <= 1 ? p * v.duration : p;            // fraction of the video, or seconds
    v.currentTime = t; await new Promise(r => { v.onseeked = r; });
    await new Promise(r => setTimeout(r, 250)); return Math.round(t) + '/' + Math.round(v.duration); };
  ```

  Then alternate `await window.__f(x)` and a screenshot. Start with ~6
  frames spread over the video (first and last at full scale so the pane
  title is legible, the rest at scale 0.6), then **add frames densely
  around the moment the bug is supposed to happen** — a sparse sample can
  land between the click and its result and make a real bug look absent,
  or the reverse.
- **Files the browser cannot render (.xlsx)**: clicking the attachment's
  link on the cycle Overview page downloads it to the browser's download
  folder (the user's Desktop on the TTL's machine, not `~/Downloads` —
  search for the file name rather than assuming). Copy it into a fresh
  scratch directory and dump it with `python3 -I` + `openpyxl`
  (`data_only=True`, every sheet). Tell the user a file was downloaded.

### Contact sheets — the fast way to review many attachments

Navigating a second tab to each attachment costs two round trips per file.
For a batch (60–100 runs, hundreds of files) build a contact sheet **inside
the uTest tab** instead: `<img>` and `<video>` elements may point straight
at the same-origin link `/services/links/v1/internal/<id>?.<ext>` — media
elements follow the redirect to S3 without CORS — so several attachments,
or several moments of one video, fit in a single screenshot.

```js
window.__sheet = async (cells, cols = 2) => {
  let o = document.getElementById('__ov');
  if (!o) { o = document.createElement('div'); o.id = '__ov';
    o.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:#fff;display:grid;gap:2px';
    document.body.appendChild(o); }
  o.innerHTML = ''; o.style.gridTemplateColumns = `repeat(${cols},1fr)`;
  o.style.gridTemplateRows = `repeat(${Math.ceil(cells.length / cols)},1fr)`;
  return JSON.stringify(await Promise.all(cells.map(c => new Promise(done => {
    const d = document.createElement('div'); d.style.cssText = 'position:relative;overflow:hidden;background:#222;min-height:0';
    const lab = document.createElement('div');
    lab.style.cssText = 'position:absolute;left:0;bottom:0;background:#ff0;color:#000;font:11px monospace;padding:1px 3px;z-index:2';
    const to = setTimeout(() => { lab.textContent += ' TIMEOUT'; done('timeout ' + c.id); }, 25000);
    let el;
    if (/^(mp4|mov|webm)$/.test(c.ext)) {
      el = document.createElement('video'); el.muted = true; el.preload = 'auto';
      el.onloadedmetadata = () => { const t = c.t <= 1 ? c.t * el.duration : c.t;
        lab.textContent = `${c.label} ${c.id} @${Math.round(t)}/${Math.round(el.duration)}s`;
        el.currentTime = Math.min(t, el.duration - 0.2); };
      el.onseeked = () => { clearTimeout(to); setTimeout(() => done(Math.round(el.duration)), 200); };
    } else if (/^(png|jpe?g|gif|webp)$/.test(c.ext)) {
      el = document.createElement('img'); lab.textContent = `${c.label} ${c.id}`;
      el.onload = () => { clearTimeout(to); done('img'); };
    } else { el = document.createElement('div'); el.textContent = '(non-media .' + c.ext + ')'; el.style.color = '#fff';
      lab.textContent = `${c.label} ${c.id}`; clearTimeout(to); setTimeout(() => done('skip'), 10); }
    el.onerror = () => { clearTimeout(to); lab.textContent += ' ERR'; done('err ' + c.id); };
    el.style.cssText += ';width:100%;height:100%;object-fit:contain';
    if (el.tagName !== 'DIV') el.src = `/services/links/v1/internal/${c.id}?.${c.ext}`;
    d.append(el, lab); o.appendChild(d);
  }))));
};
```

Build one flat `cells` list for the whole batch — an image is one cell, a
video is four cells at `t = 0.08, 0.4, 0.7, 0.97` — each labelled
`"<runId> <tester> s<step>"`, then page through it four cells at a time
(2×2) with `__sheet(cells.slice(i*4, i*4+4))` followed by a full-scale
screenshot. Five or six pages fit in one batched call. Verified on #568572:
at 2×2 the pane title `Harvey (main)` / `Harvey (US)` is legible; at 3×2 it
is not reliably so. Remove `#__ov` when done.

Limits to state in the report: four frames are a sample, not the video —
a cancel click, a Wi-Fi toggle or an Undo can fall between frames. When
the verdict hinges on one moment, add cells at explicit second offsets
(`t > 1` is read as seconds) before concluding. A cell that returns
`timeout` was **not reviewed**; say so rather than assuming it is fine.

### Step attachments (confirmed)

`steps[].attachments[]` and the `MINIMUM_REQUIRED_ATTACHMENTS` module's
`attachments[]` overlap — de-duplicate by `id`. Entries carry `id` and
`fileName`; take the extension from `fileName`. FN:/AI: steps have
`minNumberOfAttachments = 1`; TC-xx steps have no minimum, and testers
often attach one video to the last step that covers the earlier ones.
