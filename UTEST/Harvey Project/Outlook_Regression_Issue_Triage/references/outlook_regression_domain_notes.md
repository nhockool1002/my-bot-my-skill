# Harvey Outlook Regression (Main) — domain notes

Captured from cycle **#568572 "Harvey AI - Regression (Main) - Outlook
Classic (Windows) - 12/10/2026"** (product "Harvey.ai - Outlook Add-in",
build `2026.12.10 (Main)`, test URL `main.harvey.engineering`) on
2026-12-15. This file is shared verbatim by `Outlook_Regression_Issue_Triage`
and `Outlook_Regression_Testcase_Triage`. **The live cycle Overview and its
attachments are authoritative** — re-read them every run; this file only
tells you what to expect and where the traps are.

## 1. The environment rule: every piece of evidence must be on MAIN

This cycle family tests the **Main** (pre-production) build of the Outlook
add-in, not Prod. The testers' Outlook ribbon carries *several* Harvey
add-ins side by side — observed buttons: `Harvey Assistant (US)`,
`Harvey Assistant (EU)`, `Harvey Assistant (FedRAMP)`, `Harvey RWI`, and
three or four plain `Harvey Assistant` buttons in groups all labelled
`Harvey AI`. Opening the wrong one is a one-click mistake, and the ribbon
looks identical either way. **The ribbon is therefore never proof of
environment.**

Accept only these markers, read from the tester's own video/screenshot:

| Marker | Where | Main looks like |
|---|---|---|
| **Task pane title** (primary) | Title bar of the add-in pane, top-right of the Outlook window, left of the pin/close icons | `Harvey (main)` |
| File-previewer dialog title (secondary) | Title bar of the pop-up that opens on a citation click | `Harvey (main) - https://main.harvey.engineering/outlookaddin/filepreviewer.html?...` |
| Any visible URL | DevTools, dialogs, browser hand-offs | host `main.harvey.engineering` / `main-api.harvey.engineering` |

These come straight from the cycle's attached `main-manifest.xml`
(`DisplayName = "Harvey (main)"`, `ProviderName = "Harvey (Main)"`,
`SourceLocation = https://main.harvey.engineering/outlookaddin/taskpane.html`,
ribbon group label `Harvey AI`, button label `Harvey Assistant`). A pane
titled `Harvey for Outlook (US)`, `Harvey Assistant (US)/(EU)/(FedRAMP)`,
or anything without `(main)` is **not** this cycle's build.

How to rule on it:

- Marker visible and says `Harvey (main)` in the frames where the bug /
  step actually happens → environment OK. Say so explicitly in the verdict
  ("MAIN confirmed: pane title `Harvey (main)` at 0:09").
- Marker visible and shows another add-in → **wrong environment**. Issue:
  Recommend Pending Rejection (wrong environment) unless the tester can
  re-record on Main. Test case: Info Requested to re-execute on Main.
- Marker not visible at all (pane title cropped, screenshot of the pane
  body only, pop-out window with no title) → **Info Requested**: ask for
  evidence that shows the pane title. Do not assume Main.
- Check the marker in the frames that matter, not just the first frame —
  a video can start on one add-in and continue on another.

### The "Harvey Environment" custom field is not evidence

Every bug carries a custom field `Harvey Environment`. On #568572 its only
option was `Prod` (description literally "Select Prod.") until a TE added
`Main` and archived `Prod` on 2026-12-11 ~16:45 UTC. Bugs filed before that
therefore say `Prod` even though the video shows `Harvey (main)`. So:

- Field = `Prod` + video shows Main → **not** a rejection reason; add a
  low-priority edit request ("please switch Harvey Environment to Main").
- Field = `Main` + video shows another add-in → still wrong environment.
  The video wins over the dropdown, always.

### Stale evidence from the wrong add-in does occur

On #568572 the Main add-in was re-added part-way through (TE announcement,
2026-12-11). Two runs still carried a screenshot taken earlier on
**`Harvey (US)`** (pane title `Harvey (US)`, a "Client Matter" chip in the
pane header) next to newer Main evidence for the same step: run 12633923
step 4 and run 12631778 step 2. All 156 submitted runs were otherwise on
Main. So check **every** attachment's pane title, not one per run; an
older-looking attachment ID among newer ones is a hint. When the same step
also has valid Main evidence, ask for the stale file to be removed or
replaced — it is not a rejection.

The run's `environmentDescription` is unrelated to all this: runs labelled
"macOS … Brave" or "Linux Ubuntu - Chromium" showed Outlook Classic on
Windows in their evidence.

## 2. Scope (cycle Overview, #568572)

**Required environment:** Windows 10 & 11, **Outlook Classic** only.
Browsers (Chrome/Firefox/Edge/Safari) only when a test case asks for one.

**In scope:** Harvey AI for Microsoft Outlook add-in functional testing and
side-panel interactions; the Draft Email workflow. Overview note: clicking
*Draft email* only stages the prompt in the sidebar text box — nothing is
sent or opened until the tester clicks **Open**.

**Out of scope:**

- Microsoft native functionality — "Once Harvey hands off a generated draft
  to a native Outlook email draft window, any actions taken inside that
  Outlook window are OOS." (What the *Harvey pane* shows while in Compose
  mode is still in scope; what Outlook's own compose window does is not.)
- Vault integration ("not yet ready") — a greyed-out *Send to vault* is
  expected.
- Mac desktop, "New Outlook" (toggle or app), Outlook on the Web (OWA).
- Do not report: duplicates; alpha/beta/test versions of Windows or Outlook
  Classic; any website external to the application; security/invasive
  testing; devices outside the required environment.

## 3. Known issues — two sources, both mandatory

1. **Attachment `Harvey_Outlook_Known_Issues_Applause_<date>.xlsx`** on the
   cycle Overview (Linear export, EMB-xxxx IDs). Three tabs that mean three
   different things:
   - **Open Known Issues** — open defects. A match = duplicate, do not file.
   - **Known Limitations-Wont Fix** — closed without a fix. A match = do not
     re-report *unless behaviour differs from the description*.
   - **Recently Fixed** — if seen on the current build it **may be a
     regression** and *should* be reported, referencing the Linear ID.
     But read each row's Notes: some rows describe a behaviour change that
     is now the **intended** behaviour (see EMB-4552 below) — a report of
     that intended behaviour is WAD, not a regression.
2. **The cycle's own Issues tab** (`/api/bugs?...includeKnownIssues=true`)
   — rows with `isKnownIssue: true`, plus every other bug already filed in
   the cycle. (#568572 had none flagged as Known Issue.)

Rows that have already mattered in practice:

| Linear ID | Tab | Behaviour | Seen as |
|---|---|---|---|
| EMB-4169 | Won't Fix | Network error / "Connection lost" banner does **not** appear when disconnected mid-query. "Previously reported via Applause (ref 7175477); closed without fix - please do not re-report." | Bug #7338753; test case "FN: Network Loss Mid-Stream" |
| EMB-4552 | Recently Fixed (2026-07-27) | "New Harvey thread now starts when switching Outlook conversations — thread no longer persists across different Outlook conversations." i.e. a new thread on conversation switch is **intended**. | Bug #7336472; TC-06 step 4 |
| EMB-4407 | Recently Fixed | "Greyed-out customized actions: hidden on unsupported accounts, setup guidance otherwise." | Bug #7336455; TC-06 step 2 |
| EMB-4070 | Recently Fixed | "Conflicting upload-CTA copy about supported filetypes" — copy moved below the Include Attachments control. | Bug #7336957 ("Drop to upload" overlay) |
| EMB-4306 | Won't Fix | Reopening a draft opens the latest thread, not the originating one (threads are not tied to emails). | Draft/Compose reports |
| EMB-4484 | Won't Fix | Compose mode: agent cannot read email attachments (platform limit). | Compose-mode reports |
| EMB-4301 | Won't Fix | Cannot navigate to other threads/emails while a query runs. | Rapid-switch reports |
| EMB-4321 | Won't Fix | Highlighted email text visually clears when focus moves to the pane (selection still applies). | Redline reports |
| EMB-4240 | Open | Contextless null-email broken state; clicking into an email recovers it. | Contextless reports |
| EMB-4373 | Open | Inbox search gated per-user → some users have it, some don't. | "I can't search the inbox" reports |

Always dump the live workbook (`openpyxl`, all three tabs) rather than
trusting this table — the file is re-exported between cycles.

### Third source: bugs from earlier cycles

Experienced testers cite bugs filed in **previous** cycles of this product
in their step results. These are not in the workbook and not in this
cycle's Issues tab, so a new bug for the same behaviour looks fresh unless
you check. Seen on #568572:

| Earlier bug | Cycle | Behaviour | Collides with |
|---|---|---|---|
| #7220400 | 554034 | Email & document citations do not scroll to the target text | #7336822 (approved as new on #568572) |
| #7175559 | 560482 | Files over the size limit fail silently, no validation message | "FN: Oversized File Upload (Negative)" failures |
| #7269939 | — (marked WNF by the tester citing it) | Harvey summarizes an encrypted email | #7336813 |

Before recommending approval of a new bug, grep every run's
`actualResult` in the cycle for `#` + 7 digits and for `/issues/` links,
and compare. A match is a duplicate candidate to raise with the TE — open
the earlier bug to confirm before calling it.

## 4. When the test case and the product disagree

Several test-case expected results on #568572 describe older behaviour. A
tester who fails the step is following the test case correctly, but the
"bug" may be the product's current design. Do **not** silently approve or
reject these — put them in the **Escalate to TE** bucket with both
citations side by side.

- **TC-06 step 2** expects `"Draft a reply" and "Summarize email" appear
  grayed out with a tooltip like "Select an email to use this workflow."`
  On Main the contextless home screen instead shows *Help me pick up where
  I left off / Summarize recent emails / List recent action items /
  **Draft an email*** and a greyed *Send to vault* — the email-specific
  actions are swapped out, not greyed.
- **TC-06 step 4** expects `The earlier conversation is still visible`
  after clicking an email; on Main the pane resets to the home screen
  (new thread) — consistent with EMB-4552.
- **FN: Network Loss Mid-Stream** expects a "Connection lost" banner —
  contradicted by Won't-Fix EMB-4169.

Behaviour is not always reproducible across testers — do not build a
WAD call on one tester's video. On #568572, TC-06 step 4 (does the earlier
conversation survive opening an email from the contextless state?) reset
to a new thread for one tester (bug #7336472) and **kept the conversation**
for another (run 12634674, same build, same day). Likewise the
prompt-injection case returned a clean refusal for three testers and "A
network error occurred" for one (#7338779). Check how the other runs of
the same test case behaved before calling something WAD or a defect.

Other expected-result clauses that Main no longer satisfies (testers mark
them Passed-with-note or Failed, inconsistently — see the testcase
heuristics): the "Summarize email" quick action (Main offers "Summarize
recent emails"; testers type the prompt instead); the "green check" after
upload (Main shows an "Uploading…" line, then an "N files" chip); the
header showing the open email's subject; and "previous chat history
remains visible" after rapid email switching.

## 5. Issue-report requirements (Overview "Issue Reporting Instructions")

- Title: `Feature - Summarized description`.
- Steps: detailed, numbered, end-to-end (no one-liners).
- Documents: the specific sanitized document(s) used.
- **Screenshots are mandatory for all bugs.**
- **MP4 video required for all Functional and Performance bugs**, high
  quality, under 5 minutes, focused on the bug only.
- Performance bugs: video recorded with the DevTools Network tab open.
- Already reported → **+1 the existing report**, do not file a new one.

Custom fields on every bug: `Type` (AI output failures / Functional bug),
`Account used` (Harvey login e-mail), `Harvey Environment` (see §1),
`Test Case name` (or N/A), `Document/s attached` (Yes / N/A).

## 6. Test-case inventory (#568572, 169 runs)

Three families, each shaped differently in the API (see
`api_reference.md`):

- **TC-01 … TC-11** — scenario cases, one uTest step per action; the
  action text is in `testCaseStepName`, `INSTRUCTION` is empty, only some
  steps have an expected result. TC-01 Summarize an email with a
  follow-up · TC-02 Draft a reply and redline a section · TC-03 Attachment
  Q&A with citation click · TC-04 Inbox search, then narrow by sender and
  date · TC-05 Upload a file from your computer and use it across
  follow-ups · TC-06 Contextless ask, then switch to an email · TC-07
  Cancel a response mid-stream · TC-08 Rapid email swap, try to break it ·
  TC-09 Ask about a whole email thread · TC-10 Open conversation history ·
  TC-11 Draft a new non-reply email.
- **FN: …** — functional suites (slot description e.g. "FN: Main Suite 1 —
  Test Cases: …"), one uTest step holding a numbered instruction block and
  a bulleted expected result: State Persistence across Views · Citation &
  Viewer Anchoring · External Window Spawning · Conversation History
  Retrieval · Dark Mode Compatibility (UI) · Draft Preview, Formatting &
  Clipboard · Drag & Drop Upload UI · Empty State (General LLM Querying) ·
  Interrupting Generation · Network Loss Mid-Stream · Oversized File Upload
  (Negative) · Rapid Context Switching · Redline UI & Undo · State
  Closure/Privacy Wipe · Unsupported File Types (Negative).
- **AI: …** — AI-output suites, same single-step shape: Complex Drafting &
  Exclusion Commands · Complex Recipient Extraction · Contextual
  Summarization & Follow-ups · Extremely Long Email Chains (Token Limit) ·
  Full Inbox Search: Morning Catch-up · Full Inbox Search: NDA Redline
  Summary · Inbox Search & Metadata Filtering · Language Translation & Tone
  Adjustment · Multi-Source Synthesis · Multi-Version Document Diffing ·
  Privacy & Rights-Protected Content · Prompt Injection / Safety Filters ·
  Specific Text Redlining · Thread-Spanning Extraction.

## 7. People (Overview "Team Contact Information", #568572)

TTL: Nhut Nguyen. TEs: Urszula Witkowska, Aman Ali (Qadir Aman Ali — posts
the cycle announcements), Dilip Kumar. Senior TEs: Kevin Schumacher, Andrei
Kravtsov. TSM: Josh Freund. Testers seen filing on this cycle: Galina
Chavychalova, Paul Xu, Hai Vu Anh. Re-read the live Overview for the
current list.

## 8. Things not to open

The Setup Instructions link to the client's Outlook test account
(1Password share), a Harvey credentials doc and a Harvey MFA doc
(`platform.utest.com/docs/...`). Triage never needs them — do not open
them, and never copy anything from them into a message or a skill file.
