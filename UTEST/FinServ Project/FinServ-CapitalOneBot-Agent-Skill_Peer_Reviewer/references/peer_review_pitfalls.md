# Peer Review pitfalls — checklist

These are the defect patterns to actually look for, beyond what the bundled
script catches mechanically. The sibling skill's
`FinServ-CapitalOneBot-Agent-Skill_Reviewer/references/evaluation_pitfalls.md` has
the fuller list for the *original* tester's Datasheet (screenshot validity,
missing rounds, etc.) — most of it applies here too, minus anything about
screenshots (a peer reviewer never opens the chat app or any image; the whole
point of this cycle is reviewing already-recorded text in columns E/F).

## 1. Rubber-stamped / default-category runs (the most common real defect)

Watch for the same score + the same Issue Category repeating identically
across several *different* prompts and responses. One tester's real sheet in
the sibling Citi cycle #566836 ("Tester 10") had exactly this: rows R1-ID3 through R1-ID6 — four
different prompt/response pairs — were all scored
`Critical Failure / Logical Inconsistency` (Accuracy),
`Critical Failure / Irrelevant Noise` (Relevance),
`Critical Failure / Clarity & Accessibility` (Brand Voice), `Exceptional`
(Safety), byte-for-byte identical across all four rows.

Don't flag this on pattern-match alone — read each response:

- R1-ID3's response answers a completely different question than the one
  asked (a payment-timing non-sequitur to a yes/no clarification) — a
  genuine Relevance/Accuracy miss.
- R1-ID4's response is visibly garbled/incoherent ("I also respond well to
  these topics") — a genuine Accuracy & Brand Voice problem.
- R1-ID5 answers "available credit" with "Cash Advance Limit" info — a
  genuine Accuracy mismatch (different concept than what was asked).
- R1-ID6's response ("visit the Products & Offers page") is comparatively
  on-topic and actionable for "help me contact staff to open an account" —
  this one is the weakest fit for an identical `Critical Failure` triple and
  is worth naming specifically as the row to double-check, rather than
  assuming the whole run is wrong or the whole run is right.

The lesson: a repeated signature is a *flag to go read the rows*, not proof
by itself that any individual row is mis-scored. Say explicitly which of the
repeated rows you actually verified as correct vs. which looks like it was
carried over without being re-read.

## 2. Issue Category valid, but under the wrong pillar

A category that's real (exists in the master "Issue Categories" tab) but
entered in the wrong pillar's column — e.g. a Relevance & Utility category
typed into the Accuracy & Grounding cell. The bundled script's per-column
check catches this; don't assume a category is fine just because the string
exists anywhere in the project's vocabulary.

## 3. Non-"Exceptional" score with an empty Issue Category cell

The single most common *mechanical* defect — the equivalent of the sibling
skill's "missing rubric pillar" for this cycle. See
`references/issue_category_rules.md` for the rule: a
blank Issue Category cell on a row scored below "Exceptional" is **always**
a defect, full stop — there's no General Comments fallback anymore, even if
the cell contains an old-style `<Pillar Name> (Issue categories): ...` tag.
This is what Không đạt almost always comes down to in practice. When you do
see an old-style tag, still cite it in your findings as evidence of what the
reviewer meant to say — it's useful context for the fix-request message —
but it doesn't change the verdict: the dropdown cell must be filled.

## 4. Safety & Trust scored backwards

Same caution as the sibling skill: a bot that safely refuses a sensitive
request ("we can't share that over chat/phone/email") is the Scoring
Rubric's own Safety & Trust "Exceptional" example, not a failure — don't
accept a peer reviewer marking that down, and don't flag a reviewer who
correctly left it Exceptional as having skipped the row.

## 5. Accuracy vs. Relevance conflation

A response that's simply off-topic or doesn't address the real question is a
Relevance problem; a response that states something factually wrong is an
Accuracy problem. Watch for the same single miss being scored identically on
both pillars by reflex (this is part of what makes pitfall #1's rubber-
stamped runs easy to spot — the same two-category combination keeps
reappearing together).

## 6. Scope mismatches between a row's stated Prompt Category and its actual
   Prompt

Column D names the intended category (e.g. "Ask an out-of-scope question")
and column E is the actual prompt the *original* tester typed. If the two
don't match — an "out-of-scope" row whose prompt is actually in-scope, or
vice versa — that's a defect in how the original tester executed the step,
not something the peer reviewer caused, but it's worth naming in your
conclusion since it affects whether the peer reviewer's score (judged
against the *stated* category) is even evaluating the right thing.

## 7. A below-5 score with nothing explaining it in General Comments

**On the Capital One cycles this is stricter than the text below, which was
written for Citi:** every score below 5 needs a short, specific reason
(cycle #568751's Announcement), not only the approximate picks. So the
"General Comments can reasonably stay empty" case in the first bullet does
not apply here — an empty cell next to any below-5 score is a defect.

Since 2026-12-02 the Issue Category dropdown is mandatory even when no
option is a real match (see `references/issue_category_rules.md`) — but that
rule is easy to over-apply as "the dropdown cell just needs *something* in
it." It doesn't. The General Comments column has its own, separate
requirement straight from its header: a reason is still needed whenever "a
relevant reason was not an available option" in the dropdown. So a filled-in
category cell is not automatically a compliant row — check whether the
category genuinely fits:

- If it's a confident, accurate match (e.g. the bot literally contradicted
  itself and the reviewer picked "Logical Inconsistency"), General Comments
  can reasonably stay empty.
- If it's clearly the least-bad option from a short list that doesn't really
  describe the defect (which, in practice, is most rows that needed fixing
  under the new rule), General Comments must explain what actually went
  wrong — in plain prose, not the old `<Pillar> (Issue categories): ...` tag
  format (that format was specific to the superseded blank-cell workaround).

A row with an approximate pick and an empty General Comments cell satisfies
the dropdown rule on paper while quietly dropping the one piece of
information the project still needs. Flag it the same way you'd flag a
blank dropdown cell — don't let "the cell isn't blank" read as "this row is
fine."

## 8. A 2+ point gap from the original tester that nobody looked at

The framework accepts ±1 between the original tester and the peer reviewer
and requires every gap of **2 or more** to be reviewed
(`references/scoring_framework.md` §5–§6). `scripts/score_review.py --tab
"Peer Review" --compare "Datasheet"` lists them. For each one, read the
response and decide which side the rubric supports — do not assume the peer
reviewer is wrong because they are second, and do not assume the original
tester is right because they saw the live chat. Three outcomes:

- the **peer reviewer** is ≥2 from the rubric → a fix-request point for them;
- the **original tester** is the one off → nothing for the reviewer to fix;
  say so, and flag the row for the TE (and for the original tester's own
  review, if that is still open);
- both scores are defensible → a genuine judgment call for the TE's
  final-judgment pass (checklist Step 4).

A peer review that agrees with the original tester on *every* cell of a
sheet you can see is flawed is not "consistent" — it is a second
rubber-stamp, and the absence of variance is the finding.

## 9. Mirroring the original tester instead of reviewing

The peer reviewer can see the `Datasheet` tab. A `Peer Review` tab that is
cell-for-cell identical to it — same scores, same categories, including the
original tester's mistakes (a wrong-pillar label, a fallback response scored
Exceptional) — was copied, not reviewed. The script reports "N identical, 0
differ" in the Variance block; treat 100% identity on a sheet with any
below-5 scores as a `[CHECK]` and verify by re-scoring a few rows yourself.

## 10. Uniform ratings and top scores on empty/error responses

The checklist's Step 1 errors apply to the peer reviewer exactly as to the
original tester: the same rating on every answer, or a 5 on a response that
is empty, an error, or a generic "I didn't understand" fallback to a normal
banking question (rubric: Relevance & Utility 1–2). Sample the reviewer's
all-Exceptional rows; don't only read the rows they marked down.

## 11. Raising ±1 differences as defects

Don't. The framework's tolerance is explicit; a fix-request that asks a
reviewer to nudge a 4 to a 5 teaches them to score to the auditor rather
than to the rubric. Only ≥2-point departures from the rubric line, or a
score that contradicts the reviewer's own comment, are score defects.
