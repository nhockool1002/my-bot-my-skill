---
name: NinjaOne_Testcase_Execution
description: Execute (not triage) NinjaOne Patch Management test cases on uTest end-to-end as the TESTER — test cycles like "[NinjaOne] - Patching - Regression - 17.0" on platform.utest.com, environment qa4.engineering-env.ninja. Given a pasted platform.utest.com/testcycles/<id>/testcases/<id> link (often with "thực hiện testcase", "làm testcase này", "tiếp tục testcase sau", "bắt đầu thực hiện"), this skill reads every step, cleans and configures the NinjaOne policy (conditions, OS/Software patching scan/update schedules, Run-if-missed, Apply immediately, approvals), drives the target device (Windows VM via Remote Desktop Manager CMD — stop/start agent, simulate device off/reboot, simulate pending reboot), waits for schedules, verifies outcomes in Activities AND agent logs (missed-run 5-minute rule, makeupMissed, Created Job, post-reboot scan), captures STRICT evidence screenshots (address bar down, no orange Claude frame/label, no mouse traces), downloads raw agent logs, then attaches everything per step, sets Pass/Fail and writes a SHORT English comment — never Submit. Also handles TTL "Info Requested" on these test cases (add the missing evidence without undoing the submission). Use proactively for any NinjaOne patching testcase link or PATCH-xxxx / APPQA-xxxx scheduling, missed-run, simultaneous-jobs, automation-permission test case the user wants executed — even without naming this skill.
---

# NinjaOne — uTest Testcase Execution (tester side)

## What this skill is for

The user is a **tester** on NinjaOne Patch Management regression cycles (e.g. #568651 "[NinjaOne] - Patching - Regression - 17.0"). Each test case (PATCH-9461, PATCH-9505, PATCH-11353, PATCH-11270, PATCH-10163 …) asks to configure a policy, make a patching job happen (or deliberately not happen), and prove it with Ninja UI + agent logs. Your job is to **do the test case for real**, collect evidence the TTL will accept on the first pass, and leave the result ready for the user to review and submit.

Most rework on this project came from three things — read `references/lessons_learned.md` before starting:
1. Evidence that does not show the **actually triggered job** (TTL Info Requested on 12641478).
2. Invalid runs (agent stopped before it received the new schedule; restarted < 5 min after schedule; leftover policy flag like *Apply immediately* producing an extra job).
3. Screenshots with the orange "Claude is working here" frame / mouse click marks, or without the address bar.

## Hard rules (never break)

- **Never Submit, never "Confirm all requested info is added", never Undo Submission unless the user says so.** The user reviews and submits. In Info Requested state you can attach files without undoing.
- **Never click Approve/Reject on uTest** and never auto-send messages to the TTL.
- **MFA**: saving a policy often pops "Verify MFA". Stop and ask the user to enter it ("Đã nhập MFA" → continue). Never generate or type a code — even if the user pastes a TOTP secret; tell them to rotate it.
- **Screenshots — strict** (see `references/screenshot_rules.md`): from the address bar down, no orange frame, no "Claude is working here" label, no orange click/drag marks, no cursor. Always build them with `scripts/compose_screenshot.sh` and gate every file with `scripts/check_screenshot.py` before upload. A file that fails the check is never uploaded.
- **Logs**: attach the raw `NinjaRMMAgent_*.log` (and WPM/Orbit/Patcher logs when relevant) **uncompressed**, plus a short `StepN_log_excerpt.txt` from `scripts/log_excerpt.py`. Never zip.
- **Comments on uTest: English, short, factual** — what was set, what happened, with times. No essays (`references/comment_style.md`). Chat with the user: **Vietnamese**.
- **Before starting**: delete unneeded **conditions** in the policy and make sure no leftover setting (Apply immediately, another schedule, ring) can create jobs that are not part of the test. Tell the user what you changed.
- Only operate the target VM the user opened for you; use CMD only for what the test needs (stop/start agent, findstr logs, reg add for simulated reboot, shutdown /r). Keep a list of every change to clean up at the end (policy schedules/conditions, device-level approvals, registry keys, `.fail` files, `chattr +i` locks, language setting).

## Inputs

1. The uTest testcase URL. Read the steps with `get_page_text` (or `/api/testruns/results/<testcaseId>` from the logged-in tab).
2. The environment (ask only if unknown): NinjaOne `https://qa4.engineering-env.ninja`, device dashboard id (Windows VM e.g. `1858` = IP-0ADC020D, Mac e.g. `1930` = macs-MacBook-Pro.local), policy id (e.g. `271` = NhutNguyen_windows11_policy_B). Device clock is usually **UTC** while the UI shows the user's zone (UTC+7) — always reason in both.
3. A way to act on the device: Remote Desktop Manager session to the VM (user opens it; you get full control), or NinjaOne remote tools.

## Workflow

### Step 0 — Read and plan
- Read every step + expected result. Note per step: policy section (OS patching / Software patching), schedule type (Scan / Update / Apply), Run-if-missed on/off, device on/off timing, what must be proven (Activities row, log line, absence of job).
- Map vague wording to the concrete evidence TTL wants (table in `references/expected_results_map.md`).
- Tell the user the plan in 3–6 bullet lines (Vietnamese), then start. Use timings **+3–5 min** (the user accepts +3; the agent picks up policy fast).

### Step 1 — Prepare policy
- Open `#/editor/policy/<id>/conditions-tab` → delete every condition not needed by the test.
- Open `#/editor/policy/<id>/os-patch-management-tab` / `software-patch-management-tab`; set only the schedules the step needs, everything else **None**; untick *Apply immediately* unless tested.
- Time picker: open it, then click the up/down arrows by script (`references/ninjaone_ui.md` → "Time picker"). Time zone **Local device time** unless the step says System Time/time zone.
- Screenshot the saved policy (this is the "policy configured" evidence). Save → MFA if asked.

### Step 2 — Make sure the agent has the schedule BEFORE you act
- On the device: `findstr /i 3ppupdatetime:3pp c:\programdata\ninjarmmagent\logs\*NN.log` (pattern has no spaces → no quotes) and look for `Next Scheduled … expected at: <new time>`. Use `scripts/vm_keys.py` to build the keystrokes.
- Only after the new time appears, simulate "device off" (`net stop ninjarmmagent & time /t`). Screenshot the CMD showing both the schedule line and the stop time.

### Step 3 — Run the scenario
Patterns that worked (details in `references/scenarios.md`):
- **Missed run, makeup ON**: stop agent before T → wait → screenshot Activities after T (Offline, no job) → start agent at **T + >5 min** (`sc start ninjarmmagent & time /t`) → job Started/Complete in Activities; log `Missed schedule … more than five minutes` + `Make up missed schedule … Will attempt to run` + `Created Job`.
- **Missed run, makeup OFF**: same, expect `Not making up missed schedule … will compute next time`, no job. Then a second schedule with the device on → runs on time.
- **Reboot-required + missed**: approve a reboot-required patch (Rejected list → "Approve for this device") and run OS update; if it fails (`-1001 NinjaWPM execution timeout` is common) simulate with `reg add "hklm\software\microsoft\windows\currentversion\windowsupdate\auto update\rebootrequired" /f` (user allowed). Stop agent before T, `shutdown /r /t 5` at **T + ≥10 min**. Expect exactly one job after reboot, WPM only `SUBMIT.RebootFlagOnly`, no NinjaWPM scan.
- **Agent restart during a scan** (PATCH-11308): start the scan, wait for *Scan Started*, restart via QA mode (`?mode=qa` → QA Device Actions → Restart agent). Expect the job closed as *"Agent went offline during … scan. Job stopped; start a new scan."*
- **Failed patch / failed scan needed** (conditions, health status, Failed list): use the QA fail mechanism — `.fail` files (Windows/Mac/Linux) or `chattr +i` on Linux — exactly as in `references/fail_patch_methods.md`; remove them afterwards.
- **Automation permission / simultaneous jobs / Patch Last Installed condition**: see `references/scenarios.md`.
Restart within 5 min of T = normal on-time run, not a missed run → redo.

### Step 4 — Evidence
- Activities: `#/deviceDashboard/<id>/activities/all`; refresh by navigating overview → activities. Older rows: next page, `scrollIntoView` the row, optional red boxes via compose args.
- Logs: File Browser `#/deviceDashboard/<id>/tools/fileBrowser` → `C:\ProgramData\NinjaRMMAgent\logs` → refresh list → row "…" → Download (lands in `~/Desktop`). Run `scripts/log_excerpt.py`.
- Build every screenshot with `compose_screenshot.sh`, run `check_screenshot.py` (`--no-addressbar` only for VM CMD zooms), then `Read` the final image yourself to confirm the right rows/URL are visible.
- File names say what they prove: `Step3_06_Activities_Rebooted_OneMakeupUpdate_only.png`.
- Keep invalid attempts in a subfolder (`stepN_attempt_invalid/`) — never upload them.

### Step 5 — uTest
- Upload per step via the step's visible `file-input` ref (`find` query `type="file"`), ≤10 MB per call.
- Set Pass/Fail with the step button, add the comment through the "Add / Edit Comment" modal (`references/utest_ui.md` — native value setters are blocked on this page; focus the textarea and use the `type` action).
- Reload and verify: each step `Pass/Fail, Selected`, comment text present, attachment count right. **Do not submit.**

### Step 6 — Report and clean up
Report in Vietnamese: per step result + key evidence + anything simulated (be explicit, e.g. "OS patch lỗi timeout nên giả lập reboot bằng reg add"), invalid runs discarded, and the list of leftover changes (policy schedules, device-level approvals, registry keys, VM windows). Offer to clean up; on "dọn đi" revert in that order and verify.

## Info Requested from TTL
Read `/discussion` (Messages). Typical ask: "missing a screenshot for the actually triggered job". Find the historical rows in the device's Activities (date range Last week, page 2+), compose screenshots with red boxes per step, attach to the steps **without** Undo Submission, reload to verify, and tell the user to press "Confirm all requested info is added" themselves.

## References
- `references/screenshot_rules.md` — strict screenshot recipe + checker.
- `references/ninjaone_ui.md` — URLs, policy editor, time picker, file browser download, menus, MFA.
- `references/vm_control.md` — RDM full control, admin CMD, keystroke rules, commands.
- `references/agent_log_patterns.md` — log lines that prove each expectation.
- `references/scenarios.md` — step-by-step recipes per test type with timings.
- `references/expected_results_map.md` — test wording → evidence.
- `references/utest_ui.md` — attach, pass/fail, comment modal, verify, IR.
- `references/comment_style.md` — short English comment templates.
- `references/fail_patch_methods.md` — QA-only ways to force scan/download/install failures (Windows 3PP/OS, macOS, Linux `.fail` files, Linux `chattr +i`).
- `references/lessons_learned.md` — mistakes already made; read first.

## Scripts
- `scripts/compose_screenshot.sh` — address-bar strip + clean viewport (+ red boxes).
- `scripts/check_screenshot.py` — gate: no orange, address bar present, width ≥ 1000.
- `scripts/log_excerpt.py` — extract scheduling/missed-run/reboot lines + Created Job count.
- `scripts/vm_keys.py` — turn a CMD command into per-key computer_batch actions for RDP.
