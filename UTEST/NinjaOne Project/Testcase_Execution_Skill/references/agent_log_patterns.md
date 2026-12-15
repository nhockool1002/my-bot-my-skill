# Agent log lines that prove things (NinjaOne agent 17.0.x)

Windows VM logs are in **UTC**. Mac logs print `…Z-Local, …Z-UTC`.

## Schedule received / computed
```
3PPWRK [WindowsPMUtils.cpp:709] Next Scheduled 3ppUpdateTime:3PP Update time is expected at: 1797273300 (2026-12-14T18:35:00Z) UTC
3PPWRK [WindowsPMUtils.cpp:709] Next Scheduled 3ppScanTime:3PP Scan time is expected at: ...
WPMWRK [WindowsPMUtils.cpp:754] Next Scheduled nextUpdateTime:WPM update time is expected at: ...   (OS patching)
Mac:   OSPATC [pm_utilities.cc:44] Next Scheduled nextOSScanTime:OS Scheduled Scan time is expected at: <Local>, <UTC>
       THIRDP [pm_utilities.cc:44] Next Scheduled next3PPScanTime:3PP Scheduled Scan time ...
```
`:709` (I) = newly computed; `:754` (D) = currently stored. A schedule set to **None** shows no such line for that worker (or epoch 0 / 1970 in "Next Scan Time").

## Run-if-missed flag (policy → agent)
```
PatchMgmtSettings.cpp:400] Should Make Up Missed Schedules: Enabled[true] Updates[true] Scans[true] ...   (3PP)
PatchMgmtSettings.cpp:309] Should Make Up Missed Schedules: Enabled[true] Updates[true] Scans[true]       (WPM)
```
Policy JSON (`Mapping: agent/config/softwarePatchManagement to: {...}`) contains `"scanSchedule":{... "makeupMissed":true ...}` / `"updateSchedule":{... "makeupMissed":true, "scheduleHour":17, "scheduleMinute":32, "scheduleType":"DAILY" ...}` — the **new `makeupMissed` prop** the test cases ask to confirm (not the old `makeupMissedScan`). Extract with:
`sed -n <line>p log | grep -oE '"makeupMissed":true,[^{]{0,250}"scheduleType":"DAILY"'`

## Missed run
```
WindowsPMUtils.cpp:772] Missed schedule for 3ppUpdateTime:3PP Update by more than five minutes...
WindowsPMUtils.cpp:775] Make up missed schedule 3ppUpdateTime:3PP Update is enabled. Will attempt to run.
WindowsPMUtils.cpp:777] Not making up missed schedule 3ppUpdateTime:3PP Update, will compute next time.
job.cpp:61] Created Job: [AGTJOB:<uid>::SoftwarePatchMgmtAgentWorker.cpp:1022:...]
```
**5-minute rule**: if the agent comes back ≤ 5 min after the scheduled time it simply runs on time — no "Missed schedule" line → not a missed-run test. Restart at T + 6 min or later.

## Reboot / post-reboot scan
```
RegistryUtility.cpp:430] Detected Pending Reboot From SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired.
WindowsTools.cpp:1887] OS Reboot required: true
MonitoringAgentWorker.cpp:3695] Previous pending reboot: true
WindowsPatchManagement.cpp:175] First run after reboot detected, attempting to update server dataspecs!
WindowsPMUtils.cpp:887] WPM TRACING: Writing SUBMIT.RebootFlagOnly.D1.H0      <- reboot flag only, NOT a scan
"No pending reboot found"                                                     <- key cleared
```
"Only one scan after reboot": count `Created Job` after the reboot (should be 1) and check `logs\WPM\` — a real NinjaWPM scan writes `NinjaWPM_<ts>.SUBMIT.Regular.*.json`; only `RebootFlagOnly` = no extra scan.

## Mac specifics
```
ospatchworker_mac.cc:194] scan_should_start[true], utc_now >= next_scan_time[true], ... makeup_missed_scans[false]
ospatchworker_mac.cc:199] Running a scheduled OS scan...
thirdpartypatchworker_mac.cc:229] Dump patch schedule time info: CurrentTime[...], NextScanTime[...], NextApplyTime[...], Ready to Scan[true]
thirdpartypatchworker_mac.cc:239] Running a scheduled 3PP scan...
commonutils.cpp:1564] [AGTJOB:...] status[COMPLETED] result[SUCCESS]
```

## OS update failure seen on the VM
`OS patch update failed to complete. Timeout reached while waiting for the update to complete. Error: [-1001 NinjaWPM execution timeout.]` — happened for KB5129195 and KB5124010. Report it to the user; simulate the reboot requirement instead (user-approved).
