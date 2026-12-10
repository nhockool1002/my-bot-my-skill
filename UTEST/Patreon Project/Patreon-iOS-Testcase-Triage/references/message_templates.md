# Message templates

Same convention as every other uTest triage skill in this repo: every triage
run ends with the triaged table plus ready-to-send messages, each as a
Markdown table with a Vietnamese column and an English column, full
ready-to-send prose per cell (no "Dear ..."/greeting needed), no bullet
fragments to assemble later. Every claim names the test case, the tester, and
the specific step number/field that drove the finding.

## Message to the tester — one per run classified Request More Info

Check the run's existing Messages tab / message count before drafting —
don't re-ask something already sent and awaiting a reply.

Structure: one sentence naming the test case and that it needs a bit more
before it can be approved; then the specific step and exactly what's
missing/unclear (cite the Expected Result, the device/OS requirement, the
Reduce-Transparency precondition, or the specific attachment issue); then the
concrete action needed from the tester; one short closing line.

```markdown
## Tin nhắn — Gửi Tester <Name> (Test Case "<name>", Run #<testRunResultId>)

| Tiếng Việt | English |
|---|---|
| <full Vietnamese message text> | <full English message text> |
```

## Final TE/TTL summary — one per triage pass, covering every triaged test case in that pass

Always a compression of the triaged table, never a fresh re-analysis.
Address it using the real contact name from the cycle's
`teamContactInformation` when the context calls for naming someone specific.

Structure:
- First line: which cycle, how many runs were triaged this pass (and how
  many remain `Pending`/skipped as Unclaimed/still New-Started in the whole
  cycle — re-query live for this, don't estimate — as context for planning
  the next batch on this project's large cycles), plus the headline
  breakdown ("X Pending Approval, Y Request More Info, Z flagged for TTL
  review").
- One short paragraph per non-empty bucket, naming the specific test
  case(s) + tester(s).
- Call out anything flagged for the TTL's own read (see
  `triage_heuristics.md`'s "Flag for TTL" section) as its own short section —
  never silently folded into either bucket.
- Last line: what's needed next (e.g. "messages drafted above are ready to
  send to the N testers in Request More Info once you confirm; Pending
  Approval runs are listed separately below; M runs remain Pending in this
  cycle for a future batch").

```markdown
## Summary — Gửi <TTL/TE name> (Test Cycle #<cycleId>)

| Tiếng Việt | English |
|---|---|
| <full Vietnamese summary text> | <full English summary text> |
```

## Pending Approval link list — standalone, every triage pass

A plain list, nothing else — no table, no tester names, just the direct
links (on whichever domain the cycle link used), one per line, in the same
order as the triaged table:

```markdown
## Pending Approval — link list

- https://<domain>/testcycles/<cycleId>/testcases/<testRunResultId>
- https://<domain>/testcycles/<cycleId>/testcases/<testRunResultId>
```
