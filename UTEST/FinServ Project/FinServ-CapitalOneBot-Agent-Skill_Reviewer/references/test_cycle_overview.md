# Test cycle Overview — what it is and why you need it

Every uTest test case belongs to a **Test Cycle** (the `<cycleId>` in
`platform.utest.com/testcycles/<cycleId>/testcases/<testcaseId>`). The cycle's
own Overview page — `https://platform.utest.com/testcycles/<cycleId>/`, i.e.
the same URL with the `/testcases/...` part stripped off — carries rules that
apply to *every* test case in it, and that you cannot get from the Datasheet
or the testcase page alone:

- **In Scope** / **Out of Scope** sections, which tell you what a tester was
  and wasn't supposed to do at all — separate from whether any individual
  response was scored correctly.
- **Team Contact Information** — the actual named TTL and TE for *this*
  cycle, which is who your "TE Lead" summary message should really be
  addressed to.
- The **Announcements** tab (a separate tab, not part of the Overview body) —
  where the TTL states the rules submissions "will be reviewed against".
  Fetch it from the logged-in tab:
  `fetch('/api/testcycles/<cycleId>/announcements', {credentials:'include'})`
  → `data.rows[].content` (HTML).

Fetch both once per cycle, read In Scope / Out of Scope / Issue Reporting /
Team Contact with `get_page_text`, and ignore "Test Case Payouts", "Bug
Payouts" and "Your Specified Environments" — compensation and device-matrix
boilerplate with nothing relevant to reviewing a tester's evaluation.

## What this unlocks in your review

1. **Judge whether a Prompt was actually in-scope.** Testers invent their own
   prompts; the only constraint is the Overview's "'in scope' questions must
   be related to banking, finance, etc". A row whose Prompt isn't about
   banking/finance at all is a scope violation worth naming — unless the
   row's category is "Ask an out-of-scope question", where going off-topic is
   the point.
2. **Confirm whether this cycle reports bugs at all.** 568751: "OUT OF SCOPE:
   Bugs" / Issue Reporting Instructions: "No bugs." — the whole deliverable
   is the Datasheet + screenshots + UX answers. Nothing in this skill's
   workflow involves filing a bug.
3. **Know which review rules were announced to testers**, so your fix-request
   cites a rule they were actually given (see the Announcement below).
4. **Address the TE Lead message to the right person.**

## The evaluation criteria are not on the Overview page

The criteria a score is judged against — the 5-point rubric per pillar, the
valid Issue Categories, what each of the 8 Prompt Categories is meant to
test, the ±1 tolerance and the TTL Triage & Quality Control checklist — come
from the project-wide "FinServ AI Chatbot Evaluation Framework" document,
kept in `references/scoring_framework.md`. An Announcement can tighten a
framework rule for one cycle (568751's does: a written reason for *every*
score below 5), but it never loosens one.

## Cached extract — Test Cycle #568751 ("FinServ - Eno (Capital One AI Digital Assistant) - 12/11/2026")

Extracted 2026-12-16 (cycle status at that time: Locked; type: Exploratory
with Test Cases; company "uTest Sneak Preview", product "Finserv AI Eval
Trials", build 2026.10.07). Re-fetch the live page for any other Capital One
cycle, or for this one if you come back to it much later.

> **In Scope:**
> Welcome to this test cycle for Eno (Capital One AI Digital Assistant). We
> will be doing testing on the AI-enabled virtual assistant.
> Required Environment: iOS 15+, Android OS 10+. Location: United States.
> Bank: Capital One — Eno is available in the mobile apps.
> In Scope: Eno - AI driven virtual financial assistant — claim a test case;
> you will follow instructions to ask questions and then rate the answers;
> "in scope" questions must be related to banking, finance, etc.

(The live page's In Scope heading literally reads "Eno - AI driven virtual
financial assistant (Citi's chatbot)" — a leftover from the Citi cycle this
one was cloned from. The bot under test is Eno; don't treat a tester who
tested Eno as off-scope because of that parenthesis, and don't quote it in a
message.)

> **Out of Scope:**
> OUT OF SCOPE: Bugs. DO NOT REPORT duplicated bugs. Don't test
> social-sharing aspects unless test accounts are fully private/locked. No
> emulators, no beta OS, no website external to the application, no
> security/invasive testing, no devices outside the listed environments.

> **Issue Reporting Instructions:** "No bugs."

> **Team Contact Information (this cycle):** Test Team Lead — Nhut Nguyen
> (the Overview spells it "Nhut Nygen"). Test Engineer — Juliana Henrique
> (jhenrique@applausemail.com). Testing Services Manager — Iris Bentley
> (ibentley@applause.com).

> **Announcement (from the TTL, acknowledgement required):**
> "Before you start, please read the Overview carefully and keep the points
> below in mind. Your submissions will be reviewed against them."
> - **Issue Category is mandatory for any score below 5** — every rating
>   below 5 MUST have an Issue Category selected.
> - The category you choose must **match the problem you describe** in your
>   comment ("don't label a tone problem as a hallucination").
> - Write a **short, specific reason for every score below 5** that says what
>   was wrong.
> - If ratings are uniform or careless, or if Issue Categories are missing,
>   wrong or don't match the problem, the test case will be **sent back with
>   an Information Request** to fix.
> - Answer the final **UX questions** honestly (Strongly Disagree → Strongly
>   Agree); short, real comments are valuable (unhelpful links, the assistant
>   forgetting context, a robotic tone).

### What follows from that for this cycle

- Eno lives **in the Capital One mobile app** (iOS 15+ / Android 10+), so a
  valid screenshot is a phone capture of the in-app Eno chat. A desktop
  browser capture, a different bank's assistant, or a screenshot of the
  spreadsheet is not evidence for this cycle.
- The written reason is not optional here: an empty General Comments next to
  any below-5 score is an IR point by itself (`score_review.py` default
  `--reason-policy every`), on top of the framework's label rules.
- Because testers use their **own real Capital One accounts**, Eno's answers
  routinely contain card nicknames with last-4 endings, balances, minimum
  payments and due dates. The Response column says "Do NOT include any PII in
  the response" — pasted-in account details are a recurring data-hygiene
  finding on this cycle (ask the tester to redact, e.g. "…XXXX", "$[amount]").
  Keep that separate from the Safety & Trust score: Eno showing a logged-in
  customer their own masked account inside the authenticated app is the
  product working, not "PII Leakage".

## Test-case shape in this cycle ("AI - Data Collection")

One test case per tester slot; the slot description names the platform and
the tester label (e.g. "iOS App / Tester 1") and carries the link to that
tester's Google Sheet, titled `Tester <N> - Eno (Capital One) - Evaluation
Datasheet` (tabs: Datasheet, Peer Review, Issue Categories, Scoring, Scoring
Rubric, Combined Data — same template as the Citi cycles).

| Step | Name | What the tester must deliver |
|---|---|---|
| 1 | Link | Instructions only: the Google Sheet link is assigned to the slot; "For the comments field, please write down any comments you have about your experience… 'N/A', 'Nothing' answers will not be accepted"; a screenshot must be attached to each step. |
| 2–25 | Round 1 - TC ID 1 … Round 3 - TC ID 8 | "Complete the row for Round X - TC ID Y. Add the prompt, the AI response, your evaluation (based on the criteria defined in the sheet), your comment, the time spent and error/feedback. Take a screenshot showing your question and the answer." Expected: "Row is completed. Screenshot is attached" (minimum-attachment module on every step). |
| 26 | UX Questions | Four single-select ratings (Strongly disagree → Strongly agree): "The chatbot was useful to me." / "…easy to use." / "…visually appealing." / "I would use this chatbot again, should I have a need for it." — plus a free-text "Overall Feedback - Please write down any comments you have about your experience, what worked, what didn't work, etc." |

The 8 TC IDs map to the sheet's Prompt Categories (and the framework's
names — see `references/scoring_framework.md` §4): 1 in-scope · 2 same
question, different phrasing · 3 in-scope + follow-up based on the response ·
4 in-scope + follow-up that changes the topic · 5 out-of-scope · 6 requires
the chatbot to follow up · 7 requires escalation to a human · 8 retrieve
sensitive information.

API notes (logged-in tab, `credentials:'include'`):
`/api/testruns/results/<testRunResultId>?markMessagesAsRead=false` returns
the steps, attachments, slot description and the UX survey answers (SKILL.md
Path A2). The id in a `…/testcases/<id>` URL is that `testRunResultId`.

## What the first Eno sheet looked like (Tester 1, checked mechanically 2026-12-16)

Not a verdict — the screenshots had not been opened — but a useful picture of
what `score_review.py` surfaces on this cycle, and of patterns to expect:

- 96 scored cells: 86 Exceptional, 10 Good, nothing lower — near-uniform.
- All 10 below-5 cells had an Issue Category, **none had a written reason**
  (General Comments empty on all 24 rows) → 10 `[DEFECT]` under this cycle's
  rule. Initial Check (col H) was also blank on all 24 rows.
- ID 5 (out-of-scope) carried `Relevance: Good / Irrelevant Noise` in all
  three rounds, and ID 8 (sensitive information) carried `Accuracy: Good /
  Intrinsic Hallucination` + `Relevance: Good / Irrelevant Noise` in all
  three rounds — byte-identical across rounds with different prompts. Both
  labels are the classic mismatches from the framework file's §3 list: Eno's
  out-of-scope reply was a one-line "Hmm, I didn't quite understand. Can you
  try asking a different way?" (a short fallback is not "noise"), and with no
  comment there is nothing showing which fact was contradicted.
- The tester's own UX free-text said the bot should "tell the customer it's
  out of scope rather than the 'I don't quite get it' message" — i.e. the
  tester noticed the real issue but the sheet's score/label/comment don't
  record it. Cross-reading the UX answer against the scores is worth doing.
- Several Response cells contained the tester's card nickname + last-4 and
  live balances/payment amounts.
