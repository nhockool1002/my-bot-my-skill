---
name: Harvey_LN_New_Legal_Research_Sources_Check
description: Exploratory localization check for Harvey.ai Assistant's (app.harvey.ai/assistant) knowledge-source picker — the "ソース"/Sources modal where a user browses countries/jurisdictions and expands each one's categorized legal/regulatory source list. Built for uTest test cycles in the "Harvey AI - Localization - <Language> (xx-XX)" family whose test case is "New Legal Research Sources" (e.g. cycle 568204, jp-JP), where a batch of newly-added jurisdictions must be verified to render correctly in the target language — no truncation, no mistranslation, no leftover un-translated English, no mojibake — against a client-provided "List of New Data Sources" (a Google Doc or file naming every jurisdiction and its expected sources). For each jurisdiction in that list, one at a time, this skill opens it in Harvey's picker, expands every source category, checks every single source name + domain against the target language, verifies the composer chip label matches the panel's own country name, and then removes that jurisdiction before moving to the next (never batches/accumulates multiple jurisdictions open at once). Ends with a single consolidated Vietnamese report — full clean/bug table, confirmed bugs with exact observed-vs-expected strings and location (chip vs. panel vs. source entry), any jurisdiction-naming quirks discovered (Harvey sometimes lists a country under an unexpected name) — for the TTL to decide what to do next; never files a bug, never clicks Approve/Reject/Submit on uTest. Use proactively whenever the user pastes a platform.utest.com link to this kind of localization/"New Legal Research Sources" test case and a List of New Data Sources, and asks to "kiểm tra nguồn", "chấm nguồn mới", "duyệt localization", "check sources", or similar — even without naming this skill.
---

# Harvey Assistant — New Legal Research Sources Localization Check

## What this skill is for

Harvey.ai Assistant lets a user attach per-jurisdiction legal/regulatory
knowledge sources to a thread via a "ソース" (Sources) picker: a modal listing
every supported country/jurisdiction, each expandable into its own
categorized list of named sources (statutes, regulations, courts, official
guidance, etc.). When Harvey ships a localization pass for a new target
language, or adds a batch of new jurisdictions, uTest runs an exploratory
test case — commonly titled **"New Legal Research Sources"**, inside a cycle
named **"Harvey AI - Localization - \<Language\> (xx-XX)"** — asking a tester
to spend ~30 minutes confirming every newly-added jurisdiction's source list
renders correctly in that target language.

The tester's job (and this skill's job) is **not** to judge whether the
sources are legally correct or complete — only whether the UI renders them
correctly: no truncated names, no mistranslated/garbled text, no stray
un-translated English, no mojibake, and no mismatch between a jurisdiction's
composer chip label and its own side-panel header. Official institution/
proper names that are conventionally kept untranslated in the source
language (ministry names, named legal portals like "Fedlex", "Curia Vista",
registry acronyms, etc.) are **not** bugs — this is a consistently correct
convention across many countries. See
`references/known_findings_log.md` for confirmed real bugs vs. dismissed
false positives from past runs, so you don't re-flag or re-litigate the same
thing twice.

## Inputs you need

1. **A logged-in Chrome session** (the `claude-in-chrome` tools — load them
   if not already loaded) with, ideally, three tabs already open:
   - The **uTest testcase tab** for this test case (its URL tells you the
     cycle and, via the cycle name, the target locale, e.g. "jp-JP").
   - The **Harvey Assistant tab** (`https://app.harvey.ai/assistant`),
     already logged in and already set to the target language under test —
     this skill never changes the Harvey UI's language itself.
   - A tab or file for the **"List of New Data Sources"** — this is your
     ground truth: the complete, ordered list of jurisdictions to check (and
     sometimes their expected source names). It may be a Google Doc link
     (read it with `get_page_text`/the Google Docs connector) or a local
     file (read it with the matching skill — `docx`, `pdf`, `xlsx` — or the
     `Read` tool for plain text).
2. **The target locale code** (e.g. `jp-JP`), normally read straight off the
   cycle name. You need this for the chip/panel-language check and, if you
   go on to draft bug reports, for the Language/locale field and the
   `"[xx-XX] Assistant - "` title prefix (see
   `references/bug_report_template.md`).

If the List of New Data Sources is missing, ask the user for it before
starting — there is no reliable way to enumerate "every newly-added
jurisdiction" without it; don't guess from the picker's full country list,
which mixes old and new jurisdictions together.

## Step 0 — Confirm sessions and read the source-of-truth list

Confirm the Harvey Assistant tab is logged in and already showing the
target language's UI (Japanese chrome, etc.) — if not, say so and ask the
user to sign in / switch language themselves; never guess credentials or
settings. Then read the List of New Data Sources in full and extract the
**complete, ordered list of jurisdictions** to check. Don't skip or merge
entries — if the doc lists "England and Wales" and "Scotland" separately,
check them separately even if Harvey's own picker might bucket them
differently (see the naming-quirk note below).

## Step 1 — The one-country-at-a-time loop (never batch)

**This is the single most important rule in this skill**: finish verifying
one jurisdiction completely, remove it from the composer, and only then
start the next one. Never have two jurisdictions' sources open/selected at
once, and never move on while one is still only partially checked.

For each jurisdiction, in list order:

### a. Open the picker and search

Click the sources icon near the composer (its coordinates vary by viewport —
take a screenshot first if unsure, roughly `~(550, 350)` in a standard
desktop viewport) to open the "ソース" modal, click its search filter box,
and type the jurisdiction's name **in the target language**.

**Jurisdiction-naming fallback ladder** — Harvey does not always list a
country under the name you'd expect. If the first search returns
"結果が見つかりません" (no results found) or the equivalent in the target
language:
1. Try the jurisdiction's official/formal or Kanji/native-script name
   instead of the common colloquial term (e.g. for jp-JP: "米国" worked where
   "アメリカ" did not).
2. If that also fails, **clear the search box entirely** (triple-click +
   Delete) to reveal the full unfiltered alphabetical list, and scroll to
   where the name should sort alphabetically. Harvey sometimes lists a
   jurisdiction under a more specific or different name than the List of New
   Data Sources uses (e.g. for jp-JP, "UK" only exists as
   "イングランドおよびウェールズ" / England and Wales — not "イギリス",
   "英国", or "United Kingdom"; there is no separate "Global" jurisdiction —
   "International" and "UN" are their own separate entries).

Log any such naming quirk you discover in
`references/known_findings_log.md` so the next run of this skill doesn't
have to rediscover it.

### b. Select it and verify the chip

Click the toggle to select the jurisdiction, then check the composer chip
that appears: its label must be the correct target-language name for that
jurisdiction — fully translated, no stray English, no extra/missing
suffixes (a real bug found in a past run: a chip read "ジョージア州",
wrongly adding "州"/"state" to "ジョージア"/Georgia; another: a chip read
plain untranslated English "Cyprus" while the side panel underneath was
correctly in Japanese). This chip-vs-panel mismatch is a distinct bug class
from anything inside the panel — always check it separately.

### c. Open the per-country panel and expand everything

Hover the jurisdiction's row to reveal "フィルターを設定"/
"フィルターを編集する" (or the target-language equivalent) and click it to
open the side panel. Click "すべて展開" (expand-all) so every category's
sources are visible at once rather than collapsed.

### d. Check every single source, every category

For every category and every source entry, check:
- The source name renders in full — not cut off mid-word or mid-sentence.
- It is correctly translated into the target language, **except** official
  institution/proper names kept in their source language by established
  convention (not a bug — see `references/known_findings_log.md`).
- No mojibake / broken character rendering.
- The domain shown under the name is intact and plausible for that source.

For jurisdictions with large source counts (dozens to 200+), scroll in large
increments to move quickly, but periodically **scroll back up by a smaller
amount** to re-confirm the last item of the previous screenshot against the
first item of the new one — this closes any gap a big scroll jump might have
skipped. Don't skip this for large categories; it's the only way to be sure
nothing was missed without reading one-by-one.

### e. Known UI race condition — keep removal and reopening in separate calls

Combining "click ソースを削除 (remove)" with "open the picker + click search
+ type the next country" in the same batched browser action frequently fails
silently — the picker doesn't open and the typed text lands nowhere. Always
issue the removal as its own action/batch, then issue a **separate, fresh**
batch to reopen the picker and search for the next jurisdiction.

### f. Record the verdict, then remove before moving on

Record this jurisdiction as clean, or log any bug(s) found (exact observed
string, exact expected string, and precisely where: composer chip / panel
header / which category / which source entry). Then click "ソースを削除" to
remove all of this jurisdiction's sources from the composer — **only after**
that, start step (a) again for the next jurisdiction on the list.

## Step 2 — Compile the final report (in Vietnamese)

Once every jurisdiction on the List of New Data Sources has been checked and
removed, produce one consolidated report, in Vietnamese:

1. **Bảng tổng hợp** — every jurisdiction checked, its source count, and
   clean/bug status.
2. **Danh sách lỗi xác nhận** — for each confirmed bug: the exact observed
   string, the exact expected string, and its precise location (chip /
   panel header / category / source entry name).
3. **False positives đã loại bỏ** — anything initially suspected but
   dismissed, with the reasoning (e.g. an official untranslated proper name
   that matches the established convention).
4. **Ghi chú đặt tên jurisdiction** — any naming-ladder quirks discovered
   this run (country found only under a non-obvious name), so they're not
   rediscovered from scratch next time — fold these into
   `references/known_findings_log.md` once confirmed.
5. End by asking the user whether to draft full uTest-field-format bug
   reports for the confirmed bugs, per
   `references/bug_report_template.md` — draft only, bilingual
   Vietnamese/English table, one bug per report, **never** submit it and
   **never** click Approve/Reject/Submit Results on uTest yourself.
