# Test cycle Overview — Capital One / Eno peer review

**Status when this file was written (2026-12-16):** the Eno *data-collection*
cycle #568751 exists and had just locked; its testers' sheets already contain
an empty `Peer Review` tab. The Eno *peer-review* cycle (the counterpart of
the Citi "FinServ - Reviewers (Citi Bank - AI Digital Assistant)" cycle
#566836) had **not been created yet**, so its id, exact name, Announcement
and step wording are unknown. When the user gives you its URL, fetch its
Overview (`https://platform.utest.com/testcycles/<cycleId>/`) and its
Announcements
(`fetch('/api/testcycles/<cycleId>/announcements', {credentials:'include'})`)
before judging anything, and prefer what they say over this file.

## What is already known — data-collection cycle #568751

"FinServ - Eno (Capital One AI Digital Assistant) - 12/11/2026" (company
"uTest Sneak Preview", product "Finserv AI Eval Trials").

> **In Scope:** testing Eno, Capital One's AI-enabled virtual assistant, in
> the Capital One mobile apps (iOS 15+ / Android 10+, United States). Claim a
> test case, follow instructions to ask questions and then rate the answers;
> "in scope" questions must be related to banking, finance, etc.
> **Out of Scope / Issue Reporting:** Bugs — "No bugs."
> **Team Contact Information:** Test Team Lead — Nhut Nguyen. Test Engineer —
> Juliana Henrique (jhenrique@applausemail.com). Testing Services Manager —
> Iris Bentley (ibentley@applause.com).

> **Announcement (rules submissions "will be reviewed against"):**
> - Issue Category is mandatory for any score below 5.
> - The category must match the problem described in the comment ("don't
>   label a tone problem as a hallucination").
> - Write a short, specific reason for every score below 5.
> - Uniform or careless ratings, or missing / wrong / mismatched Issue
>   Categories → the test case is sent back with an Information Request.
> - Answer the final UX questions honestly, with real comments.

These were announced to the *original* testers. The Evaluation Framework
(`references/scoring_framework.md` §6) applies the label rule to the peer
reviewer as well ("a selected issue label from both the original tester and
the peer reviewer"), so this skill holds the peer reviewer to the same rules
by default — confirm against the peer-review cycle's own Announcement.

Each tester's sheet is a Google Sheet titled `Tester <N> - Eno (Capital One)
- Evaluation Datasheet`, linked from the slot description (obfuscated
`platform.utest.com/docs/...` redirect), with tabs Datasheet · Peer Review ·
Issue Categories · Scoring · Scoring Rubric · Combined Data. `Combined Data`
already lays out Original Scoring (H–L), Peer Review Scoring (M–Q),
`Disagreements` (R) and Final Scoring (S–W).

## What the framework itself says about peer review (bank-independent)

- Peer review starts only after the original participant has finished.
- The peer reviewer reviews the **recorded** responses and does **not**
  interact with the bot, re-run the query or generate a new response — no
  Capital One account is needed.
- They complete the same scoring (4 pillars: score + issue types, plus
  General Comments) in the `Peer Review` tab; Round / ID / Prompt Category /
  Prompt / Response are pre-populated from the original tester.
- ±1 point between the two evaluators is acceptable; **±2 or more is
  reviewed** by the TTL, and the TE writes the final score.
- A reviewer cannot review their own original submission.

## Reference shape — the sibling Citi peer-review cycle #566836

Expect the Eno one to look the same unless its Overview says otherwise. Each
test case was titled "AI - Peer Review", assigned to one tester (the
**reviewer**), whose "SLOT DESCRIPTION" named which *other* tester's sheet
they were reviewing (e.g. "Peer Review for Tester 10") and linked to it. The
step instructions read:

> There is a link assigned to your Peer slot. Open the PEER REVIEW tab in
> your sheet. You CANNOT claim a peer slot of a test case you completed (you
> cannot review your own original submission). You will review the RECORDED
> responses captured by the tester — you don't need to ask the bot the same
> questions again. Your review is based on Columns E and F.
>
> Expected results: Columns I-Q are completed for all 3 rounds of questions.

The reviewer's result attachment was the sheet's `.xlsx` export, but the live
Google Sheet is the thing to check — it is what the reviewer edited and what
the TTL would open to re-verify a complaint.
