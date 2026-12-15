# Test wording → evidence TTL accepts

| Expected result text | Evidence to attach |
|---|---|
| "Target policy schedule should reflect on target device … both in Ninja UI and Ninja Agent logs … should explicitly log when it has scheduled the job" | Policy screenshot (saved values) + log line `Next Scheduled … expected at: <T>` (CMD findstr zoom and/or excerpt) |
| "While target device was off … should NOT show in the Activities panel NOR Agent logs" | Activities screenshot taken after T showing *Offline* and no job at T |
| "After target device was rebooted … if completed … should show success. Otherwise verified by Agent logs" | Activities Started + Complete rows (Successful/Failed counts) + log excerpt with `Make up missed schedule…` + `Created Job` |
| "It should NOT show … Also started/stopped activity should NOT be seen" (makeup off) | Activities after restart with no job + log `Not making up missed schedule…` |
| "An activity indicating the job was skipped" | Only implemented for OS patching; for 3PP state "not implemented for 3PP" (the step itself says so) |
| "A scan or apply should use the new makeupMissed prop" | Excerpt of policy JSON with `"makeupMissed":true` in scanSchedule/updateSchedule |
| "Post-reboot scan should not be run at the same time as a scheduled missed scan / only one NinjaWPM scan log" | Activities after reboot (one job) + log `Created Job` count = 1 + WPM folder screenshot (only RebootFlagOnly) |
| "BOTH jobs should execute successfully" (simultaneous) | One Activities screenshot with both Started/Complete pairs boxed + log COMPLETED/SUCCESS lines |
| Any step with a triggered job | **Always** a screenshot of the actual triggered job in Activities (TTL rejects log-only proof) |
