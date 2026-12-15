# NinjaOne UI cheat-sheet (qa4.engineering-env.ninja)

## URLs (hash routes)
- Device overview: `#/deviceDashboard/<id>/overview`
- Activities: `#/deviceDashboard/<id>/activities/all` — refresh = navigate to overview then back (page caches). 200 rows/page; older rows on page 2 (`>` arrow at ~(266,266) in a 1480-wide frame). Date range default "Last week".
- File browser: `#/deviceDashboard/<id>/tools/fileBrowser` → breadcrumb `logs\`. Logs dir `C:\ProgramData\NinjaRMMAgent\logs` (Windows), `/Applications/NinjaRMMAgent/programdata/logs` (Mac). Subfolders: `WPM` (NinjaWPM json traces), `Orbit` (3PP engine).
- OS patches lists: menu Patching → OS patches → Pending/Approved/Rejected/Installed/Failed → `#/deviceDashboard/<id>/osPatches/rejected`. Software: `#/deviceDashboard/<id>/software/rejected` (clear the "Install type: Patch" filter to see everything; sortable "Reboot required" column).
- Policy editor: `#/editor/policy/<policyId>/<tab>` — tabs `conditions-tab`, `os-patch-management-tab`, `software-patch-management-tab`, scheduled automations, etc.

## Menus that are flaky
- The device **Patching ▾** menu opens reliably only on a freshly loaded page by clicking it at its coordinate, then hovering the sub-item (Software patches / OS patches), then clicking the leaf. If it toggles closed, navigate to another device URL and retry.
- **Run ▶** (next to device name): find the `Run` button ref and click it → Automation / Patching (Software scan, Software update, OS scan, OS update) / Maintenance mode / Reboot. Confirm dialog "Run automation?" → Run.
- Patch row "…" → Approve → "Approve for this device" (device-level override; remember to revert).

## Policy editor
- Save button top-right (~(1468,78) in 1515 frame). Toast "Success - changes may take a few minutes to apply".
- **MFA**: "Verify MFA" modal appears on many saves → ask the user to type the code. Not every save asks.
- Dropdowns (Schedule: On system startup / Daily / Weekly / Monthly / Custom / None): click the field, click the option.
- Checkboxes under schedule: *Run scan immediately, if missed* / *Apply immediately* / *Run update immediately, if missed* / *Pre-stage updates*.
- **Time picker**: click the time field → popover with up/down arrows for hour / minute / AM-PM. Clicking arrows one by one is slow; do it by script on the arrow element:
  ```js
  // after the picker is open; (528,625) = minute-up arrow, (528,692) = minute-down, (482,625) = hour-up in a 1515x784 frame
  const sx=innerWidth/1515, sy=innerHeight/784;
  const btn=document.elementFromPoint(528*sx,625*sy).closest('button,[role=button],a,div');
  for(let i=0;i<N;i++){btn.click(); await new Promise(r=>setTimeout(r,60));}
  [...document.querySelectorAll('input')].map(i=>i.value).filter(v=>/M$/.test(v))  // read back e.g. "06:35 PM"
  ```
  Then click outside (1250,500) to close. Coordinates shift with frame size — take a screenshot first.
- Time zone: "Local device time" (device is UTC on the Windows VM) vs "+07 - Asia/Saigon". Pick what the step says.

## File download
Hover the row, click "…" at the far right (x≈1475), click **Download** (first menu item, ~32px below). File lands in `~/Desktop` (duplicates get ` (1)`). The list can be stale: click the refresh icon (~(1452,306)) first; a stale size still downloads the current file. Poll `~/Desktop` with a short loop.

## QA mode
Append `?mode=qa` before the hash: `https://qa4.engineering-env.ninja/?mode=qa#/deviceDashboard/<id>/overview` → **QA** button (QA Device Actions): Get logs, Resend all, Restart agent, Restart agent in DEBUG mode, Disable DEBUG mode (Restart), Enable Payloads.

## Misc
- "Update application?" modal after a deploy → "Update now" (reloads, lands on system dashboard).
- Device status line: "Online", "Offline N minutes" (proves device off), "Needs attention".
- Activities date column is in the **UI time zone** (user = UTC+7); agent logs are **UTC** on the Windows VM, Mac logs print both Local and UTC.
