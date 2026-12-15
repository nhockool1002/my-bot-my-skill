# Controlling the Windows VM (Remote Desktop Manager)

The user opens Remote Desktop Manager (bundle `com.devolutions.remotedesktopmanager`) with the VM session (entry "11 24H2"). You get **full-screen control** for each burst of work.

## Session pattern
1. `request_full_control` (ask again each time after releasing).
2. `open_application "Remote Desktop Manager"` — call it twice if Chrome stays in front (first call may only confirm it is running).
3. `computer_batch [{screenshot scale 0.5}]` to see state. If the session tab is gone (VM rebooted), double-click the "11 24H2" entry in the tree (~(94,361)) and wait ~15 s.
4. Do the keystrokes, zoom-capture evidence, then `release_full_control` so the user gets the screen back.

## Opening an admin CMD
Click the taskbar Search (~(700,766)), press keys `c`,`m`,`d`, wait 2–3 s for results, `ctrl+shift+Return` → UAC dialog → click **Yes** (left button). A Microsoft Teams notification overlay on the right side can block clicks on the search pane — keyboard path avoids it.

## Typing
- `type` does NOT work in the RDP canvas (arrives as "aaaa"). Send **one `key` per character** — generate with `scripts/vm_keys.py '<command>'`.
- Mapping: space→`space`, `:`→`shift+semicolon`, `\`→`backslash`, `*`→`shift+8`, `.`→`period`, `"`→`shift+'`, `&`→`shift+7`, `|`→`shift+\`. `=` cannot be typed, `_` comes out as `-` — avoid both (use `*` wildcards); for file content with braces/JSON upload the file via NinjaOne File Browser instead.
- Always click inside the CMD window first. If a batch fails with "Claude's own window still has keyboard focus" or only the first char lands, take a screenshot, re-click the CMD, retry the rest. Lost keystrokes can land on the desktop and open random apps (WinRAR/Explorer windows) — close them at clean-up.
- Prefix `cls` (separate Return) for clean evidence; suffix `& time /t` to stamp device time.

## Commands used
| Purpose | Command |
|---|---|
| Device "off" | `net stop ninjarmmagent & time /t` (takes 10–25 s; wait for "stopped successfully") |
| Device "on" | `sc start ninjarmmagent & time /t` |
| Check schedule reached agent | `findstr /i 3ppupdatetime:3pp c:\programdata\ninjarmmagent\logs\*NN.log` (NN = latest log index; scan: `3ppscantime:3pp`; OS: `nextscantime:wpm` / `nextupdatetime:wpm`) — never search tokens that also appear in JSON payload lines (e.g. `updates`) or the screen floods |
| Simulate pending reboot | `reg add "hklm\software\microsoft\windows\currentversion\windowsupdate\auto update\rebootrequired" /f` |
| Remove it (clean-up) | `reg delete "hklm\software\microsoft\windows\currentversion\windowsupdate\auto update\rebootrequired" /f` |
| Real reboot | `time /t & shutdown /r /t 5` (RDP session closes; reconnect afterwards) |

The agent log file rotates on every agent start: `NinjaRMMAgent_<UTC start time>.<seq>.log`; the newest seq is the one to search.
