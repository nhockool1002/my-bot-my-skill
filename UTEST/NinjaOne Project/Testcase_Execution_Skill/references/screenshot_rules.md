# Screenshot rules (STRICT — user requirement)

> "Hình chụp từ thanh địa chỉ trở xuống, không có khung cam và label *Claude is working here*, và không có thao tác chuột (màu cam) trong ảnh."

Every image uploaded to uTest must satisfy ALL of:
1. **Starts at the browser address bar** (URL visible — proves which page/device/policy).
2. **No orange frame** around the page, **no "Claude is working here" pill**, no "Claude started debugging this browser" bar.
3. **No mouse traces**: no orange click ripples/drag marks, no cursor over content (hover the cursor to the bottom-right corner, e.g. `(1478,808)` / `(1510,780)` before the shot).
4. Width ≥ 1000 px (take screenshots at scale 1 — a 0.6-scale capture produced a 909 px file once).
5. Shows the exact thing the step proves (policy fields saved, the Activities rows with times, log file list…). Red boxes for emphasis are fine.

## Why a composite
- `mcp__claude-in-chrome__computer screenshot (save_to_disk)` → **clean page** but **no address bar**.
- `mcp__computer-use__app_screenshot` of the Chrome window (scale 1) → has the **address bar**, but the page area carries the orange frame + label.
- So: take the URL strip from the window capture and stack it on the clean page capture → `scripts/compose_screenshot.sh`.

## Recipe
1. Make the tab you need the **active tab of the Chrome window** (if the user is on another tab, `navigate` the active tab — the one shown in `app_screenshot` — to the target URL, then navigate it back afterwards).
2. Hover cursor to the corner, `computer screenshot save_to_disk:true` (scale 1) → `page.jpg` (path printed in the tool result, under `tool-results/`).
3. `request_access` Google Chrome (read tier is enough) once per turn, `app_list_windows`, `app_screenshot window_id=<the window showing that tab>` (scale 1) → `win.jpg`. Check in the image that the URL is the right one.
4. `scripts/compose_screenshot.sh win.jpg page.jpg StepN_XX_<what>.png [x:y:w:h ...]` (boxes in page.jpg coordinates).
5. `python3 -I scripts/check_screenshot.py StepN_*.png` → must print `OK`.
6. `Read` the PNG and eyeball it (right URL, right rows, nothing cut).

Address-bar strips can be reused for later shots **only if the URL is identical** (same device id / same policy tab). Different page ⇒ new window capture.

## VM / CMD evidence
For the Windows VM (Remote Desktop Manager, full-screen control) use `computer_batch` `zoom` on the CMD window region with `save_to_disk:true` after moving the mouse to the screen corner. These have no address bar by nature → check with `check_screenshot.py --no-addressbar`. Run `cls` before the command so the shot shows only relevant output, and append `& time /t` so the device time is in the image.

## Never upload
- Raw `app_screenshot` images (orange frame).
- Viewport-only images without URL.
- Images with modal dialogs (MFA, "Update application?") or toasts covering data — close them first.
