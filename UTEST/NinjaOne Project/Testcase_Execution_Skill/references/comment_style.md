# uTest step comments — English, short

Format: 2–5 short sentences / lines. What was configured → what happened (with device time) → proof location. No reasoning essays, no "as per expected result…".

Examples (from accepted runs):

**Missed run, makeup ON**
```
Policy B Software patching: Scan = None, Update = Daily 5:32 PM (device time, UTC), Run update immediately if missed = ON.
Agent log confirmed schedule (17:32:00Z) before stopping agent at 5:29 PM.
While device off: no update job in Activities nor agent log.
Agent started 5:46 PM (14 min late): "Missed schedule ... more than five minutes" / "Make up missed schedule ... Will attempt to run" + Created Job. Update Started 12:48 AM -> Complete 12:50 AM.
Policy JSON uses makeupMissed:true.
```

**Makeup OFF**
```
Update Daily 6:00 PM, Run update immediately if missed = OFF. Agent stopped 5:56 PM, started 6:06 PM.
Log: Updates[false], "Not making up missed schedule ..., will compute next time". No job/started/stopped activity. Skipped activity is OS-only (not implemented for 3PP).
New schedule 6:16 PM (makeup OFF): update started on time at 6:16 PM.
```

**Simulation disclosed**
```
KB5124010 (reboot required) apply failed (-1001 NinjaWPM execution timeout) -> pending reboot simulated via reg add ...\RebootRequired.
Restart 6:45 PM (10 min after schedule): only ONE job after reboot (Update 6:48 -> 6:50); WPM wrote RebootFlagOnly only, no NinjaWPM scan.
```

Mismatch with expected wording → one line: `Note: actual message is "Automation started software patch scan" (no "Run").`
