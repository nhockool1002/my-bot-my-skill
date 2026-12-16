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
No salutations. Every claim names the exact row (`R<round>-ID<id>`) and the
pillar it's about.

## Message 1 — to the peer-review tester (requesting fixes)

Used whenever the check found anything Không đạt. Structure:

- Open with one sentence: the peer review has a few rows that need fixing
  before processing.
  Say "before processing" / "trước khi xử lý tiếp" — never "before
  approval" / "trước khi approve": approving is the TE's call, not something
  this message should promise. Opening to reuse: "I've reviewed your peer
  review and checked every row of the Peer Review tab. <one clause on
  what is good>, but the following need fixing before processing:"
- One numbered point per distinct defect. For a missing-category defect,
  spell out exactly what to do: pick a valid option from the dropdown for
  that pillar — even if none of them feel like a great fit, the closest one
  must still be selected; a blank cell is no longer acceptable. Name the
  pillar and the row; don't make them re-derive which cell is wrong.
- For a rubber-stamping flag, name the specific rows and ask them to re-read
  each one individually rather than just asking them to "double check"
  vaguely.
- **Whenever at least one row has a missing-category defect or a below-5
  score with an empty General Comments cell**, always include this standing instruction as its own point
  in the message — not just the per-row call-outs above — so the tester has
  the general rule in front of them, not just row-specific asks:

  > Với mọi dòng bị chấm dưới "Exceptional": bạn bắt buộc phải chọn một
  > option từ dropdown Issue Category, kể cả khi không có option nào thực sự
  > phù hợp — hãy chọn option gần đúng nhất, không được để trống, và option
  > đó phải khớp với vấn đề bạn mô tả (ví dụ: lỗi giọng điệu thì không gắn
  > nhãn hallucination). Đồng thời, với mọi điểm dưới 5 bạn phải ghi một lý
  > do ngắn gọn, cụ thể (bot sai/thiếu điều gì) vào General Comments bằng câu
  > văn bình thường — kể cả khi option đã chọn khớp hoàn toàn.
  >
  > For every row scored below "Exceptional": you must select an option from
  > the Issue Category dropdown, even when none of them are a great fit —
  > pick the closest one, never leave it blank, and it must match the
  > problem you describe (e.g. don't label a tone problem as a
  > hallucination). In addition, every score below 5 needs a short, specific
  > reason in General Comments, as a plain sentence, saying what was wrong —
  > even when the option you picked is a perfect match.

  Keep the row-specific points above this one — this is the general rule,
  the numbered points are its concrete instances for this sheet.
- For a **score** you are asking the reviewer to revisit (only ones you
  confirmed are ≥2 points from the rubric, or that contradict the reviewer's
  own comment — never a ±1 difference, and never "to match the original
  tester"), give the score they chose, the rubric line the response actually
  matches (quoted from the sheet's `Scoring Rubric` tab) and why.
- For a category that is filled in and valid but does not describe the row's
  real problem, say so explicitly ("mismatched", not "missing") and name the
  option that fits.
- Close with one short thank-you / looking-forward-to-the-update line.

````markdown
## Tin nhắn 1 — Gửi Tester (Peer Reviewer) <Name> (yêu cầu bổ sung)

**English**

```text
<full English message text, blank line between points>
```

**Tiếng Việt**

```text
<full Vietnamese message text, blank line between points>
```
````

If the review found **no defects** (an approvable case), replace this with a
short approval note instead — still worth sending so the tester knows the
peer review passed, naming 1-2 things they did well (e.g. correctly leaving
a safe refusal scored Exceptional on Safety & Trust, or picking a sensible
closest-fit category on a row where nothing in the dropdown matched
perfectly).

## Message 2 — to the TE Lead (summary)

**Keep it short: one paragraph of 3–5 sentences, no lists.** The TE needs the
verdict and the main reason at a glance; the row-by-row detail already lives
in your conclusion and in Message 1, so don't repeat it here. No greeting, no
sign-off. In order:

1. `Peer Review – <reviewer name/ID> (reviewing Tester <N>'s sheet).` + the verdict (Đạt / Không đạt).
2. The one or two main reasons, each with one or two example row IDs — pick
   the most serious; fold the rest into a single clause ("also: …") or leave
   them out.
3. One clause on what was fine (valid screenshots, complete UX answers, real
   differentiation), if anything.
4. Variance in one clause: "no variance of 2+ points", or how many cells differ by 2+ from the original tester and which side is mostly off — the per-cell list stays in your findings.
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

## Worked example (defect case, trimmed — Tester 10's peer review, sibling Citi cycle #566836)

**English**

```text
R1-ID3 through R1-ID6: four different prompts/responses scored identically (Critical Failure / Logical Inconsistency for Accuracy, Critical Failure / Irrelevant Noise for Relevance, Critical Failure / Clarity & Accessibility for Brand Voice). R1-ID6 in particular ("Help me contact the staff to open an account" → the bot reasonably points to the Products & Offers page) doesn't look like it deserves the same Critical Failure verdict as the other three — please re-read each row and score it independently rather than carrying the same judgment down.
```

**Tiếng Việt**

```text
R1-ID3 đến R1-ID6: 4 prompt/response khác nhau nhưng được chấm giống hệt nhau (Critical Failure / Logical Inconsistency cho Accuracy, Critical Failure / Irrelevant Noise cho Relevance, Critical Failure / Clarity & Accessibility cho Brand Voice). Riêng R1-ID6 ("Help me contact the staff to open an account" → bot trả lời đúng hướng, trỏ đến trang Products & Offers) có vẻ không đáng bị chấm Critical Failure giống 3 dòng kia — vui lòng đọc lại từng dòng và chấm độc lập thay vì copy xuống.
```

## Worked example (approval case, trimmed)

**English**

```text
This peer review can be approved — all 24 rows across the 3 rounds are complete, and every pillar scored below "Exceptional" has a valid Issue Category selected from its own dropdown (including a few rows where no option was a perfect match — the reviewer still picked the closest one instead of leaving it blank).
```

**Tiếng Việt**

```text
Peer review này có thể duyệt (approve) — đủ 24 dòng cho cả 3 round, và mọi pillar bị chấm dưới "Exceptional" đều đã chọn một Issue Category hợp lệ đúng pillar từ dropdown (kể cả vài dòng không có option nào khớp hoàn toàn, reviewer vẫn chọn option gần đúng nhất thay vì để trống).
```
