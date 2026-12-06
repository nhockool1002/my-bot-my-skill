# Known findings log — Harvey Assistant source localization checks

A running record of confirmed bugs, dismissed false positives, and
jurisdiction-naming quirks discovered across past runs of this skill. Check
here first before flagging something — it may already be a known, resolved,
or deliberately-correct pattern. Add to this file (grouped by locale) after
every run that finds something new, so future runs don't rediscover it from
scratch.

## jp-JP (Japanese) — cycle 568204, "New Legal Research Sources"

### Confirmed bugs

- **Georgia** — composer chip rendered **"ジョージア州"** (wrongly adding the
  "州" state/prefecture suffix) instead of the correct **"ジョージア"**. "州"
  is appropriate for US states but not for a country name.
- **Cyprus** — composer chip showed entirely untranslated English
  **"Cyprus"**, while the side panel underneath it was correctly localized
  into Japanese. A chip-vs-panel mismatch, not a panel-content bug.
- **Taiwan** — a source name in the panel, **"金融監督委員会"**, was missing
  a character compared to the correct **"金融監督管理委員会"** (missing
  "管理").

### Dismissed false positives

- **Australia** — an initial suspicion was raised and later withdrawn after
  closer verification; not a real bug. (Specific reasoning not retained from
  that run — re-verify independently rather than assuming either way if
  Australia comes up again.)

### Jurisdiction-naming quirks (picker search)

- **United Kingdom** — searching "イギリス" (common term), "英国" (Kanji),
  and "United Kingdom" (English) all return "結果が見つかりません" (no
  results). The UK is listed only as **"イングランドおよびウェールズ"**
  (England and Wales), sorted alphabetically between イタリア (Italy) and
  インド (India) in the unfiltered list.
- **United States** — searching "アメリカ" (common term) returns no results;
  **"米国"** (Kanji, formal term) succeeds.
- There is no separate **"Global"** jurisdiction in Harvey's picker.
  "International" and "UN" exist as their own separate entries — don't
  conflate them or assume one implies the other is also covered.

### Correct-by-convention (not bugs) — kept untranslated

Official institution/proper names consistently kept in their source
language across many countries — this is a deliberate, correct convention,
not inconsistent localization:

- Swedish ministry names
- Spanish/Portuguese regional gazette names
- Swiss "Fedlex", "Curia Vista", "SILGENEVE"
- Slovak "Register partnerov verejného sektora (RPVS)"

### Fully clean jurisdictions checked this cycle (no bugs found)

Slovakia (9 sources), Spain (57), Sweden (94), Switzerland (59), UAE (19),
England and Wales/UK (61), US (225 — categories: 法令・法規 54, 規則 58,
連邦法 4, 連邦規則制定 3, 大統領令 1, 州議会 43, 裁判所および審判所の判決・
決定 3, 公式ガイダンスおよび解釈 46, その他 15), Uzbekistan (2), Venezuela
(14).

## Add new locales below as this skill is run against other languages

Keep each locale's section self-contained — a naming quirk or bug found in
jp-JP does not necessarily apply to another target language, though the
general bug *classes* (chip-vs-panel mismatch, truncation, stray
untranslated English, extraneous suffix) are worth checking everywhere.
