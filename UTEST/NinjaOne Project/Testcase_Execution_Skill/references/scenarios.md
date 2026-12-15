# Scenario recipes (proven on cycle #568651)

T = scheduled time. Device clock = UTC; UI = UTC+7. Use T = now + 3…5 min (enough for save + MFA + agent pickup ~1–2 min).

## A. Missed Run — makeup ON (PATCH-11353 step 1, scan or update)
1. Policy: target schedule Daily T, *Run … immediately, if missed* = ON; other schedule None; *Apply immediately* off. Screenshot policy. Save (+MFA).
2. VM: `findstr` until `Next Scheduled … (T)` appears → `net stop ninjarmmagent & time /t` before T. Zoom-screenshot (schedule line + stop time).
3. After T: Activities screenshot — "Offline N minutes", no job at T.
4. At ≥ T+6 min: `sc start ninjarmmagent & time /t`, screenshot.
5. Activities: Started/Complete right after restart (screenshot). Download new agent log → excerpt (`Missed schedule…`, `Make up missed schedule… Will attempt to run`, `Created Job`, `makeupMissed:true`).

## B. Missed Run — makeup OFF (step 2)
Same as A with the checkbox OFF. Expect `Should Make Up… Updates[false]` / `Scans[false]`, `Not making up missed schedule…, will compute next time`, next time = tomorrow, **no job, no started/stopped activity**. "Skipped" activity exists only for OS patching (3PP not implemented) — say so in the comment.
Second part: new schedule T2 with device ON, makeup still OFF → job runs on time at T2 (screenshot Started).

## C. Reboot required + missed (step 3)
1. Policy schedule Daily T, makeup ON.
2. Apply a reboot-required patch: device → Patching → OS patches → Rejected → row "…" → Approve → *Approve for this device*; Run ▶ → Patching → OS update. If it fails (-1001 timeout) → `reg add …\RebootRequired /f` (user-approved simulation) — state this in comment.
3. Confirm schedule in log → `net stop` before T. Screenshot Activities after T (Offline, nothing).
4. At ≥ T+10 min: `time /t & shutdown /r /t 5`. Reconnect RDP later.
5. Activities: "Rebooted" then exactly ONE job (scan or update). Log: one `Created Job`; WPM folder only `RebootFlagOnly` (screenshot file browser `logs\WPM\`).

## D. Simultaneous scheduled jobs (PATCH-9505, Mac/Win)
OS scan and Software scan Daily at the same T. Evidence per step: policy screenshot + Activities rows **OS Patching Scan Started/Complete** and **Software Patching Scan Started/Complete** at T (red boxes) + log lines `Running a scheduled OS scan` / `Running a scheduled 3PP scan` / `status[COMPLETED] result[SUCCESS]`. Steps with Schedule = None: log shows no schedule; Activities show no scan around T.

## E. Automation permission (PATCH-9461)
Scheduled automation running "Software patch scan/apply" against a policy with software patching **Enabled** vs **Disabled**:
- Enabled + Scan → `Automation started software patch scan` then scan activities.
- Enabled + Apply → `Automation started software patch update`.
- Disabled + Scan/Apply → FAILURE "… not allowed".
Expected text in the test says "Run Software patch …" but the real message has no "Run" — note it in the comment. Make sure *Apply immediately* is OFF and other schedules are None, otherwise a scan produces an extra update.

## F. Agent restart during scan (PATCH-11308)
1. Device overview with QA mode: `https://qa4.engineering-env.ninja/?mode=qa#/deviceDashboard/<id>/overview` — a **QA** button appears next to Notes/Related (QA Device Actions: Get logs, Resend all, **Restart agent**, Restart agent in DEBUG mode, …). The menu toggles shut easily: open it by JS `button[aria-label*="QA Device Actions"].click()` then click the item.
2. Run ▶ → Patching → Software scan (or OS scan). Poll Activities until **Scan Started** (≈2 min after Start Requested on the Win VM).
3. Immediately QA → Restart agent (screenshot the open menu first, red box on *Restart agent*; remove the cursor from the image).
4. Log: old log `Restarting agent due to WAMP restart invocation` + `SoftwarePatchMgmtAgentWorker did not finish join`; new log `Got a request from a scan that was started before the agent went offline...` + job `FAILURE/COMPLETED` message `Agent went offline during software patch scan. Job stopped; start a new scan.` (`agent_act_3pp_scan_interrupted_2`).
5. Activities ~2–3 min later: *Software Patching Scan Complete – Agent went offline during software patch scan…*. Test text says "…marking this job aborted. Please run a scan." → Pass with a one-line wording note.
Fallback restart: CMD `net stop ninjarmmagent & sc start ninjarmmagent`, or services.msc → NinjaRMMAgent → Restart.

## G. Condition "Patch Last Installed" (PATCH-11274)
- Policy → Conditions → Add → *Patch Last Installed*: defaults OS / 30 days, days 1–120, optional *Ninja Update Engine only* (not for 3PP). Set patch type Software, reset interval 90 s; name updates on save.
- 3PP needs ≥1 installed product in policy *Software* tab with Manual/Manual.
- Disable Software patching → wait 2 min → no trigger. Enable + schedule scan +15 min, manual scan → condition triggers ≤3 min after scan; disable again → no trigger and scheduled scan doesn't run.
- Failure part: approve a patch, make it fail with `references/fail_patch_methods.md` (Windows 3PP: `<patch_UID>.apply.fail` with `{"Errors":[{"code":"-19"}]}`), apply → condition triggers, patch in Failed list and stays Approved, device health status set, log shows FAILED.
- Step about language (`${language}`): change Administration → Technicians → own profile → Display → Language, verify, **change back to English at clean-up**.

## Invalid-run checklist (redo if any is true)
- Agent stopped before the log showed the new T.
- Restarted ≤ 5 min after T.
- Policy changed while the agent was stopped (agent takes the new future time on start → no makeup).
- A job from a previous attempt was still IN_PROCESS (wait for its Complete / "Agent went offline during … Job stopped").
