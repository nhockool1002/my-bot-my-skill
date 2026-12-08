# Patreon (Web) domain notes

Snapshot of this project's Overview as read on cycle #567404
("Patreon (Web) - Regression & Exploratory - 11/27/2026", 2026-12-08). The
Overview can change cycle to cycle — **always re-fetch it live (SKILL.md
Step 1) rather than trusting this file**; this exists to give fast context
on what kind of rules to expect, not as a source of truth to cite directly
in a verdict.

## Environment scope

- Test devices: Desktop and mWeb browsers only (no native app).
- OS in scope: Mac 14+, Windows 10+, iPhone, Android.
- Browsers: Chrome/Firefox/Safari prioritized.
- A test case titled "Web - ..." run on an iPhone/Safari slot is normal —
  that's mWeb, in scope. Don't flag mobile-Safari evidence as "wrong
  platform" just because the test case name says "Web".

## In-scope main testing flows

1. **Post consumption** — open/view posts, play native audio/video, play
   Vimeo/YouTube embeds in the post viewer, image-gallery tap-through,
   polls, embed-post links, downloading post attachments.
2. **Post creation/editing** — create/edit/delete posts and drafts, set
   tiers, schedule posts.

Only **high-severity bugs tied to these main flows** are in scope for bug
reporting — not directly this skill's concern (test-case triage, not issue
triage), but relevant context: a test case whose steps probe something
outside these flows, or a step whose comment describes a clearly
low-severity/cosmetic finding being treated as if it blocked the test case,
is worth a second look against Step 5 of SKILL.md.

## Out-of-scope rules worth knowing for test-case evidence review

- Bugs reproducible only with one specific post/creator are out of scope —
  if a test case's own evidence/comment centers on one specific post/creator
  as if that's the generalizable finding, that's a scope flag.
- Lens feature: only crash issues are in scope.
- Minor UI/functional bugs are out of scope this cycle; only high-severity,
  main-flow-related findings matter.
- Standard uTest OOS criteria apply (duplicates, unreproducible, no
  evidence, UX/usability-only, user-generated crashes, social-sharing,
  emulators, beta OS/browser, external websites, security/invasive testing,
  boundary testing, active ad-blockers, unsanctioned VPN use).

## Component note relevant to Post Editor confusion

Issues/behavior around editing/managing/creating posts from the creator side
belong to the **"Post Editor"** component, not "Creator Mode (Mobile)" (that
one is reserved for creator-mode usability specifically). Not directly a
test-case triage concern, but useful context if a test case's linked bug
needs checking.

## Test accounts referenced in the Overview (2026-12-08 snapshot)

`qatest+video1@patreon.com`, `qatest+video2@patreon.com`,
`qatest+videoteam1@patreon.com`, `qatest+videoconsumer1@patreon.com`,
`qatest+videoconsumer2@patreon.com` — only creator accounts may be used for
messaging; never message real creators. Credentials change over time — treat
this list as historical context, re-read the live Overview for the current
set before judging whether a run used an allowed account.

## Team

TTLs for this project (as of 2026-12-08): John Mikheil, Fatima Mohammed,
Prashant Mishra, **Nhut Nguyen** (this skill's usual operator). TEs: Miguel
González, Avinashsingh (EST). TSM: Matthew Shipps. Always prefer the live
`teamContactInformation` from Step 1 over this list when addressing a
summary.
