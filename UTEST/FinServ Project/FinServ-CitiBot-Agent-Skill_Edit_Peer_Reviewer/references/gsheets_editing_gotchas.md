# Google Sheets editing gotchas (browser automation)

Learned the hard way on this project's sibling Muse skill, and directly
relevant here since Step 2 of `SKILL.md` edits a live tester sheet cell by
cell through the browser pane.

## Typing directly into a selected grid cell can silently fail to commit

Selecting a cell (via the Name Box or a direct click) and then typing a value
with simulated keystrokes does **not** reliably commit the edit — the cell
can silently stay at its old value even though the keystrokes appear to type
successfully and no error shows on screen. This has happened both on a
dropdown-validated cell and on a plain free-text cell.

**What reliably works instead:**

- **Dropdown / data-validation cell** (this is what the Issue Category cell
  always is): double-click the cell to open its picker, then click the
  target option in the list. Never try to type the option's text directly.
- **Plain free-text cell** (e.g. if you also need to touch General Comments):
  click into the **formula bar** input (the `fx` row near the top) first,
  then type the value, then press Return. Typing straight after selecting the
  cell on the grid itself is the part that's unreliable.

## Always re-verify after every edit

Re-fetch the sheet's CSV export (or re-run
`scripts/edit_peer_review.py --source sheet ... --propose` — a row that was
fixed will stop appearing in the output) after each cell edit, rather than
trusting the screenshot. A reverted/uncommitted edit can still *look* correct
in a screenshot taken right after typing.

## Never batch-edit without per-row confirmation

Apply one row's edit, verify it, then move to the next — don't click through
a whole list of proposed fixes first and verify at the end. If an edit
silently failed to commit partway through a long sequence, you want to catch
it immediately rather than after re-confirming a dozen rows you assumed were
fine.
