# Message templates — Outlook Regression Testcase Triage

Drafts only — the TTL (Nhut Nguyen) reviews the Vietnamese and English
wording and sends from the run's Messages tab himself. Markdown table,
Vietnamese column + English column, complete prose per cell, no greeting.
Name the test case, the run ID and the step number(s); quote the expected
result or the Known-Issues row that drove the ask; end with the concrete
action. Read the run's `messages` first — never repeat a pending ask.

## IR message — one per run in Info Requested / Pending Rejection

```markdown
## Tin nhắn IR — Gửi Tester <Name> (Test Case "<name>", Run #<testRunResultId>)

| Tiếng Việt | English |
|---|---|
| <nội dung đầy đủ> | <full text> |
```

Building blocks:

- **Main not provable** — "The evidence for step <n> does not show the
  Harvey task-pane title, so we cannot confirm the step was executed on
  the Main build. Please attach a screenshot/video where the pane title
  `Harvey (main)` is visible."
- **Wrong add-in / platform** — "The evidence for step <n> shows
  `<title seen>` / New Outlook / OWA, which is out of scope for this
  cycle. Please re-execute on Outlook Classic with the `Harvey (main)`
  add-in and update the step."
- **Step not executed** — "Step <n> ('<step text>') is marked Passed with
  the note '<tester's note>'. The step requires <condition>; please
  repeat it with <a suitable email/file> and update the result."
- **Fail without a bug** — "Step <n> is Failed but no bug is linked and no
  existing report is referenced. Please link the bug you filed, or +1 the
  existing report and put its ID in the actual result."
- **Fail on a known issue** — "Step <n> fails because of a known
  limitation (<EMB-id>: '<row text>'). Please reference that ID in the
  actual result; no new bug is needed for it."
- **+1 not found** — "Step <n> says '+1 #<id>' but the bug shows no
  reproduction from you. Please add the +1 with your evidence on the bug
  itself."
- **Observation on a Pass** — "Step <n> is Passed but the actual result
  notes '<text>'. If this is a defect please file/+1 it and reference the
  ID; otherwise please remove the note."

## Batch summary — one per batch

```markdown
## Tóm tắt triage — <N> test case run(s), Cycle #<cycleId>

| Tiếng Việt | English |
|---|---|
| <nội dung> | <text> |
```

First line: counts per bucket and the environment result ("N/N verified
on `Harvey (main)`"). Then one line per run (test case · tester · run ID ·
verdict). Then the **Escalate to TE** items, each quoting the test-case
expected result next to the conflicting Known-Issues row. Last line: what
was not verified and what is needed next.
