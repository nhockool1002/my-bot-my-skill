# Intentionally failing patches / scans (QA environments only)

Source: internal doc "NinjaWPM (Includes 3PP) Functionality to enable QA to intentionally fail patches for testing purposes" (user-provided PDF `How_To_Fail_Patches_Scan.pdf`) + Linux `chattr` trick from TTL Djordje Vukmir (Slack, May 2026).
Works **only in QA environments** (qa4.engineering-env.ninja qualifies). Applies to 3PP and OS patching on Windows, Mac, Linux.

**Golden rules**
- Keep **only one** `.fail` file in the folder at a time (e.g. never `scan.fail` + `apply.fail` together) — otherwise unexpected results.
- The target patch must be **approved** (and for 3PP be an installer or an update of a product actually installed).
- Note every file you create; **delete it at clean-up** (and `chattr -i` on Linux) — leftover fail files break later test cases.
- Tell the user and the TTL comment that the failure was simulated with the QA fail mechanism.

## Windows 3PP (OPSWAT, CATALOG, WINGET)
- Folder: `C:\ProgramData\NinjaRMMAgent\NinjaWPM\.fail\` (note the leading dot; create with `mkdir .fail`).
- Find `<patch_UID>` of the target product in `C:\ProgramData\NinjaRMMAgent\policy\policyagent.patches.WINDOWS.X86_64.json`.
- File name: `<patch_UID>.apply.fail` — **only Install (apply) can be failed for Windows 3PP**.
- Content for **OPSWAT / CATALOG** (must contain an error code):
  ```json
  { "Errors": [ { "code": "-19" } ] }
  ```
- Content for **WINGET**:
  ```json
  { "Errors": [ { "code": "101", "key": "QA_ERR_KEY", "message": "Test failure" } ] }
  ```
- NinjaWPM patches for Microsoft products follow the **Windows OS** procedure below.

## Windows OS (NinjaWPM)
Folder: `%PROGRAMDATA%\NinjaRMMAgent\NinjaWPM\.fail\`. File content = **only** a hex Windows Update error code (e.g. `0x80240001`), nothing else.

| Goal | File name | Example code |
|---|---|---|
| Fail every scan | `scan.fail` | `0x80240001` |
| Fail apply – download phase | `download.fail` | `0x8024402F` |
| Fail apply – install phase | `install.fail` | `0x80242006` |
| Fail one patch – download | `<patch_id>.download.fail` or `<KB>.download.fail` | `0x8024402F` |
| Fail one patch – install | `<patch_id>.install.fail` or `<KB>.install.fail` | `0x80070BC9` |
| Fail catalog download only (still downloads from Windows) | `<patch_id>.download.catalog.fail` | |
| Fail cache-server download only | `<patch_id>.download.cache.fail` | |
| Fail download everywhere (cache + catalog + Windows) | all three: `.download.cache.fail`, `.download.fail`, `.download.catalog.fail` | |
| Fail rollback | `<patch_id>.rollback.fail` | `0x80240012` |
| Fail patch history | `history.fail` | `0x80240003` |

Activity shows e.g. "Patch management scan FAILED to complete. ERROR: Windows communication error ... [Windows error code: 0x80240001 ...]"; failed patch appears under OS Patches → Failed with the code.

## macOS (OS + 3PP)
- 3PP folder: `/Applications/NinjaRMMAgent/programdata/NinjaWPM/.fail`
- OS folder: `/Applications/NinjaRMMAgent/programdata/patch/data/.fail`
- Create missing dirs with `sudo mkdir -p ...`; folder is hidden in Finder (Shift+Cmd+.).
- `patch_id` (3PP) in `NinjaRMMAgent/programdata/policy/ws.agent.patches.OSX.X86_64.json`.
- File: `<patch_id>.apply.fail`, content:
  ```json
  { "Errors": [ { "code": "101", "key": "QA_ERR_KEY_NOT_USED", "message": "Qa Err Message 101" } ] }
  ```

## Linux OS
### A. Fail file
- Folder: `/opt/NinjaRMMAgent/programdata/NinjaWPM/.fail` (create NinjaWPM dir if missing; some builds use `/opt/NinjaRMMAgent/programdata/patch/data/.fail` — check which one exists).
- File `<patch_id>.apply.fail`, content:
  ```json
  { "Errors": [ { "code": "101", "key": "NOT_USED_IN_MAC", "message": "Qa Err Message 101" } ] }
  ```
### B. Lock the binary with `chattr` (TTL-recommended, works on Ubuntu/RHEL)
Example Ubuntu patch `xxd 2:9.1.0016-1ubuntu7.12` (Pending list):
```bash
which xxd                                   # 1. locate the file -> /usr/bin/xxd
sudo chattr +i /usr/bin/xxd                 # 2. lock main binary (immutable)
sudo chattr +i /lib/x86_64-linux-gnu/libc.so.6   # 3. (optional) lock an important linked lib (see `ldd /usr/bin/xxd`)
lsattr /usr/bin/xxd /lib/x86_64-linux-gnu/libc.so.6   # 4. verify: an 'i' must appear
```
RHEL example: `dnf repoquery --list "libX11-xcb 1.7.0-9.el9"` → `sudo chattr +i /usr/lib64/libX11-xcb.so.1.0.0` → `ls -l` to check.
Then approve + apply the patch → it fails. **After testing:** `sudo chattr -i <each file>` and re-check with `lsattr` (no 'i'). Locking libc can break other packages — unlock immediately after the evidence is captured.

## Creating the file on the Windows VM
- Easiest: write the file locally on the Mac, then upload it with NinjaOne File Browser (`+ Add` → upload) into `C:\ProgramData\NinjaRMMAgent\NinjaWPM\.fail\` (create the folder first with `+ Add` → folder, or CMD `mkdir c:\programdata\ninjarmmagent\ninjawpm\.fail`).
- Or CMD (one char per key via `scripts/vm_keys.py`): `echo 0x80240001> c:\programdata\ninjarmmagent\ninjawpm\.fail\scan.fail` (no space before `>`; content must be the code only). JSON content needs braces — prefer the upload route.
- Clean-up: `del c:\programdata\ninjarmmagent\ninjawpm\.fail\*.fail` and verify the folder is empty.
