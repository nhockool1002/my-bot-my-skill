# uTest bug report template — Harvey localization source checks

Use this only when the user explicitly asks to draft bug reports for
confirmed findings. Draft only — never click Submit on uTest, and never
change an Approval/Rejection status yourself. Each confirmed bug gets its
own, separate report — never combine two distinct findings into one.

## Required fields (exact uTest field names — fill every one)

- **Issue Title** — prefixed `"[xx-XX] Assistant - "` (the target locale
  code from the cycle name, e.g. `[jp-JP] Assistant - ...`). Shorten the
  rest of the title if the combined string would exceed uTest's character
  limit for this field; keep the prefix intact.
- **Type** — normally "Localization" / "Functional" per this test case's own
  categories; follow whatever the cycle's Overview/Issue Reporting
  Instructions specify.
- **FREQUENCY** — typically "Always" for a rendering bug reproduced once and
  stable on reload; only mark otherwise if you actually saw inconsistent
  behavior across repeated checks.
- **PRIORITY** / **Severity** — a cosmetic localization string bug (wrong
  suffix, untranslated chip, missing character) is usually low/medium — use
  judgment per the cycle's own severity guidance; never inflate.
- **SOURCE** — how it was found (exploratory testing against the List of New
  Data Sources).
- **Component** — the specific UI area, e.g. "Assistant - Sources picker" /
  "Knowledge source composer chip" / "Sources side panel".
- **MY ENVIRONMENTS** — the browser/OS/locale environment actually used for
  the check.
- **Action Performed** — the precise repro steps: which jurisdiction, which
  search term used, which panel/category, what was clicked.
- **Recommended String** — the exact string that should have rendered
  (expected/correct localization).
- **Actual String** — the exact string that did render (the bug).
- **Error Message** — leave blank unless the UI surfaced one; this is a
  rendering/localization defect, not a thrown error, in most cases.
- **Bug summary** — one or two sentences: what's wrong, where, and why it's
  wrong (what the correct localized form should be and on what basis — e.g.
  "州" is a Japanese suffix for US states/prefecture-level divisions and
  does not apply to a country name).
- **Language/locale** — the target locale code (e.g. `jp-JP`).
- **Bug category** — pick from uTest's own fixed dropdown list for this
  cycle; do not invent a category.
- **Source string en-US** — the English-source-of-truth string this
  localized string is translating, where known/available.
- **Additional Environment Info** — anything else relevant (which exact
  screen/panel, viewport size if it affected what was visible).
- **Attachments** — the screenshot(s) proving the observed string; attach
  the zoomed/cropped view when it makes the exact character difference
  legible.

## Output format

Always present the drafted bug as a `| Tiếng Việt | English |` markdown
table — the full report content in both languages, side by side — for the
user to review before they themselves submit it on uTest. Never submit it
yourself. If the user confirms multiple bugs in one turn, give one complete
table per bug, clearly separated and labeled by jurisdiction.
