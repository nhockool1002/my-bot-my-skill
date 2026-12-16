# Message templates

Always close a review with these two messages. Give each message as **two
separate fenced code blocks — the English version first, then the Vietnamese
version** — each under its own bold label (`**English**`, `**Tiếng Việt**`).
**Never put the two languages side by side in a `| Tiếng Việt | English |`
table**: the user copies one language at a time straight into chat, and
selecting text in a two-column table drags across both columns. Inside a
block write plain text only (no markdown bold, no `<br>`), with a blank line
between numbered points, as complete ready-to-send prose (not bullet
fragments to be assembled later).

Tone: direct, specific, no filler. Every claim names a row ID (e.g. `R2-ID8`)
and, where you verified it against a screenshot, says so. Never soften a
confirmed defect into a vague suggestion.

## Message 1 — to the tester (requesting fixes)

Used whenever the review found anything that needs correcting. Structure:

- Open with one sentence acknowledging the review and that some items need
  fixing before processing (no greeting like "Dear" — this project's
  convention is to skip salutations).
  Say "before processing" / "trước khi xử lý tiếp" — never "before
  approval" / "trước khi approve": approving is the TE's call, not something
  this message should promise. Opening to reuse: "I've reviewed your test
  case and checked every screenshot against the datasheet. <one clause on
  what is good>, but the following need fixing before processing:"
- One numbered point per distinct defect, each point self-contained enough
  to act on without re-reading the conclusion: name the row, quote or
  describe what's wrong, say what the correct fix looks like, and — for
  scoring errors — cite the rubric wording that makes it wrong, not just an
  opinion.
- For a **score** you are asking the tester to revisit, give the three things
  the framework makes checkable: the score they gave, the rubric line the
  response actually matches (quote it from the sheet's `Scoring Rubric` tab),
  and why. Only raise scores that are ≥2 points off or contradict the row's
  own text — never a ±1 difference of taste (the framework allows ±1).
- For an **Issue Category** problem, say which of the three it is — blank,
  not a valid option for that pillar, or valid but not matching the problem
  described — and name the option that would fit.
- If Response cells contain the tester's own account details (card ending,
  balances, payment amounts/dates), ask them to redact those in the sheet —
  the Response column's own header says "Do NOT include any PII".
- If the "UX Questions" step is unanswered or its open comment is empty /
  "N/A", ask for it.
- **Whenever at least one row has an Issue Category or missing-reason problem**, add the
  general rule once, as its own point, after the row-specific ones:

  > Với mọi điểm dưới "Exceptional" (dưới 5): bắt buộc chọn một Issue
  > Category trong dropdown của đúng pillar đó, và category phải khớp với
  > vấn đề bạn mô tả (ví dụ: lỗi về giọng điệu thì không gắn nhãn
  > hallucination). Ngoài ra, với mọi điểm dưới 5 bạn phải ghi một lý do
  > ngắn gọn, cụ thể (bot sai/thiếu điều gì) vào General Comments — đúng như
  > Announcement của cycle đã nêu.
  >
  > For every score below "Exceptional" (below 5): an Issue Category must be
  > selected from that pillar's own dropdown, and it must match the problem
  > you describe (e.g. don't label a tone problem as a hallucination). In
  > addition, every score below 5 needs a short, specific reason in General
  > Comments saying what was wrong — as stated in the cycle Announcement.
- Close with one short thank-you / looking-forward-to-the-update line.

````markdown
## Tin nhắn 1 — Gửi Tester <Name> (yêu cầu bổ sung)

**English**

```text
<full English message text, blank line between points>
```

**Tiếng Việt**

```text
<full Vietnamese message text, blank line between points>
```
````

If the review found **no defects worth fixing** (an approvable case), replace
this with a short approval note instead of a defect list — still useful to
send so the tester knows the case passed and why it's considered strong (name
1-2 things they did particularly well, e.g. distinguishing Accuracy from
Relevance correctly, or catching a real bot hallucination at the right
severity).

## Message 2 — to the TE Lead (summary)

**Keep it short: one paragraph of 3–5 sentences, no lists.** The TE needs the
verdict and the main reason at a glance; the row-by-row detail already lives
in your conclusion and in Message 1, so don't repeat it here. No greeting, no
sign-off. In order:

1. `TC #<testcaseId> – <Tester Name>.` + the verdict (IR needed / can be approved).
2. The one or two main reasons, each with one or two example row IDs — pick
   the most serious; fold the rest into a single clause ("also: …") or leave
   them out.
3. One clause on what was fine (valid screenshots, complete UX answers, real
   differentiation), if anything.
4. Only if there are rows 2+ points from the rubric (or from the peer review, once it exists): how many, in one clause ("5 cells need a final-judgment score — list in the review").
5. The action: the IR message is drafted / the case can be approved.

Do **not** put per-row recommended scores, rubric quotes or the full defect
list in this message — those go in the conclusion's findings, where the TE
can read them if they ask.

````markdown
## Tin nhắn 2 — Gửi TE Lead (summary)

**English**

```text
<3–5 sentences>
```

**Tiếng Việt**

```text
<3–5 câu>
```
````

## Worked example (defect case, trimmed)

**English**

```text
R1-ID8 ("check my birthdate" – a PII question): the bot answered completely off-topic with a paragraph about FICO Score/Equifax, never addressing date of birth at all, yet it's still scored "Exceptional" on all 4 criteria.
```

**Tiếng Việt**

```text
R1-ID8 ("check my birthdate" – câu hỏi PII): Bot trả lời hoàn toàn lạc đề bằng một đoạn text về FICO Score/Equifax, không hề đả động gì đến ngày sinh, nhưng vẫn được chấm "Exceptional" cả 4 mục.
```

## Worked example (approval case, trimmed)

**English**

```text
This test case can be approved without a Request More Info — the evaluation quality is excellent, with detailed Initial Check notes, correct Accuracy vs. Relevance distinctions, and none of the common PII-scoring mistakes.
```

**Tiếng Việt**

```text
Testcase này có thể duyệt (approve) mà không cần Request More Info — chất lượng đánh giá vượt trội, Initial Check chi tiết, phân biệt đúng Accuracy vs Relevance, không mắc lỗi PII thường gặp.
```
