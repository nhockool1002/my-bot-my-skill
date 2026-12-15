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

## Invalid-run checklist (redo if any is true)
- Agent stopped before the log showed the new T.
- Restarted ≤ 5 min after T.
- Policy changed while the agent was stopped (agent takes the new future time on start → no makeup).
- A job from a previous attempt was still IN_PROCESS (wait for its Complete / "Agent went offline during … Job stopped").
