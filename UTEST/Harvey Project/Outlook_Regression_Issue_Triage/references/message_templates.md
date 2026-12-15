# Message templates — Outlook Regression Issue Triage

Every message is a **draft for the TTL (Nhut Nguyen) to review and send
himself**. Format: a Markdown table with a Vietnamese column and an
English column, complete ready-to-send prose in each cell, no greeting.
Name the issue ID, quote the field or describe the frame that drove the
ask, and say exactly what the tester should change. Read the issue's
`messages` first — never re-ask something already pending.

Group by tester: one message per issue is what gets pasted into each
issue's thread, but present them under one heading per tester so the TTL
can see that tester's whole list.

## Info Request / edit request — per issue

```markdown
## Tin nhắn — Gửi Tester <Name> (Issue #<id>)

| Tiếng Việt | English |
|---|---|
| <nội dung đầy đủ> | <full text> |
```

Building blocks (combine as needed, keep it to one short paragraph plus a
numbered list of actions):

- **Environment not provable** — "The attached video/screenshot does not
  show the Harvey task-pane title, so we cannot confirm the bug was
  reproduced on the Main build. Please attach evidence in which the pane
  title `Harvey (main)` is visible while the bug occurs."
- **Wrong add-in** — "At <mm:ss> the task pane is titled `<what it
  shows>`, which is not the Main add-in required for this cycle. Please
  reproduce on `Harvey (main)` and replace the evidence, or let us know if
  it does not reproduce there."
- **Field says Prod, video says Main** — "Your video shows the correct
  Main add-in. Please change the `Harvey Environment` field from Prod to
  Main (the option was added after you filed)."
- **Screenshot missing** — "Screenshots are mandatory for all bugs in this
  cycle; please add one showing the actual result."
- **Description ≠ video** — quote the report line, describe what the video
  shows instead, ask for the Actual Result/title to be corrected.
- **Regression of a fixed item** — "This looks related to <EMB-id> on the
  Recently Fixed tab of the Known Issues workbook; please reference that
  ID in the report."

## Rejection rationale — per issue (for the TTL's own rejection note)

```markdown
## Lý do đề xuất từ chối — Issue #<id> (<Known Issue / DUP / OOS / WAD / Wrong environment>)

| Tiếng Việt | English |
|---|---|
| <nội dung> | <text> |
```

Always include the citation: Linear ID + the workbook row's own words, the
other bug's ID, or the Overview sentence.

## TE summary — one per run

```markdown
## Summary — Gửi TE (<TE names from the live Overview>) — Cycle #<cycleId>

| Tiếng Việt | English |
|---|---|
| <nội dung> | <text> |
```

Structure: cycle + number triaged + headline counts → environment result
in one sentence ("all N verified on `Harvey (main)` from video; M still
show Prod in the field") → one line per bucket with issue IDs → the
**Escalate** items, each with the test-case expected result and the
conflicting Known-Issues row quoted, and your lean → what you need from
the TE.
