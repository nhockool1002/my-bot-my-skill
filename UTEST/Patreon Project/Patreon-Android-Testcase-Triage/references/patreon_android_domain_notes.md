# Patreon (Android) domain notes

Snapshot of this project's Overview as read on cycle #568223
("Patreon (Android) - Regression & Exploratory 12/04/2026", read 2026-12-09,
ran 12/05–12/06/2026, build 126.51.0 (14), status Locked). The Overview can
change cycle to cycle — **always re-fetch it live (SKILL.md Step 1) rather
than trusting this file**; this exists to give fast context on what kind of
rules to expect, not as a source of truth to cite directly in a verdict.

## Environment scope — Android only, this is NOT a Web/mWeb cycle

- This is an **Android-only** cycle — if a specified environment lists an
  iOS device, that's a stale/incorrect entry; do not select/credit it.
- Android Tablets: Android 8.0+.
- Android Phones — brand-specific minimums: Samsung Galaxy & Z series
  Android 10.0+; Google Pixel series Android 10.0+; Motorola/Asus/OnePlus/
  others Android 9.0+; Xiaomi/Oppo/VSmart and other less-common models are
  explicitly **deprioritized** (not necessarily disqualified, but flagged as
  lower priority — check the current Overview's exact wording per cycle).
- Build under test: a specific numbered beta APK attached to the cycle
  (`app-beta-release.apk`), version shown in-app (e.g. 126.51.0 (14)).

## Credentials (2026-12-09 snapshot — same account family as the Web/iOS cycles)

`qatest+video1@patreon.com`, `qatest+video2@patreon.com`,
`qatest+videoteam1@patreon.com`, `qatest+videoconsumer1@patreon.com`,
`qatest+videoconsumer2@patreon.com` — needed specifically to see the native
video feature. Do not change these accounts' passwords/usernames. Only
creator accounts may be used for messaging; never message real creators.
Credentials change over time — treat this list as historical context,
re-read the live Overview for the current set.

## In-scope components

This project's Overview enumerates a long, granular component taxonomy (not
just a handful of "main flows" like the Web cycle) — among them: Search,
Settings (creator + member), Login & Sign-up, Chat, Creator Mode (Mobile),
Creator World (Mobile)/Collections, Comments, Launcher, Navigation,
Notifications, Play Tab, Studio (Mobile), 2FA, Account Switcher (Mobile),
Age Verification, Annual Membership, Badges, Blocking, Brand, Campaign
Pausing, Catalog Monetization, Content Mod Notifications, Content Previews,
Content Reporting, Cookie Consent, Creator Account Management, Creator
Onboarding, Creator Plans, Device Verification, Direct Messaging, Discord
Integration, Disputes & Chargebacks, Drops, Email Service/Verification, Free
Trials, Library, Live Audio, Live Video, Location Selection, Logged Out Post
Page/Website, Media Players, Membership Cancellation Flow/Settings,
Moderator Hub, New Fandom Creator Page, Notification Feed, Patreon oAuth,
Patron Profile, Payments, Post Editor, Post Reactions, Post Viewer,
Post-level Suspension, Post-pledge Experience, Recommendations, Posts, Shops,
Social Linking/Sharing, Sparks, Special Offers, Spotify, Team Accounts, Tier
Editor, Tier Pricing/Repricing, User Payment Settings, User Reporting, User
Settings (+ Account/Basics/Auth subtypes), Vanity URLs, Vimeo, Waitlist,
Post Cards, Quips. (Checkout (Web) is listed too but is a Web-only
component — not actually testable from the Android app; a test case
touching it on this cycle would itself be a scope flag.)

**Component split to remember**: issues about editing/managing/creating
posts from the creator side belong to **"Post Editor"**, not
**"Creator Mode (Mobile)"** (reserved for creator-mode usability
specifically). Subset features (chat/DM/post editing/etc.) from the creator
side of the app still fall under their own niche components, not lumped
into Creator Mode.

## Out-of-scope rules

- Impersonate menu option must not be used for testing.
- Bugs reproducible only with one specific post/creator are out of scope.
- **Lens feature**: only crash issues are in scope (any other Lens finding is
  OOS).
- **Do NOT make any purchases** during testing.
- Standard uTest OOS criteria apply (duplicates, unreproducible <2x, no
  evidence, UX/usability-only, user-generated crashes, social-sharing
  artifacts left behind, emulators, beta OS/browser, external websites,
  security/invasive testing, boundary testing, active ad-blockers,
  unsanctioned VPN use).
- Performance-related issues (screen load time regressions, jittery
  scrolling) **are** explicitly reportable — don't treat a performance
  comment as automatically OOS/UX-only on this project.

## Required evidence for bug reports (context for judging test-case evidence quality too)

- Screenshots: the issue itself (problem area outlined in red), the app
  build version, device name + OS, network info (performance issues only,
  via Speedtest).
- Video: must clearly demonstrate repro steps, moderate length, mic + media
  audio both muted.
- **Android/iOS cycles specifically require a Device-about screenshot AND an
  App-build screenshot** (Web/mWeb cycles only need the device screenshot,
  no build screenshot) — per the TTL Instructions section, re-confirmed as
  current guidance as of this cycle.
- Logs mandatory only for Crash or Performance issues.

## DRM testing — the one place where the "normal" evidence rules invert

- Must use the specific DRM test post linked in the cycle Overview — not a
  standard Patreon-hosted video (no DRM encryption, invalidates the test).
- Must use an **external recording device** (secondary phone/camera) — the
  built-in screen recorder legitimately captures a black screen for DRM
  content due to OS-level protection. Both the casting device and the
  TV/Receiver screen must be visible in the external recording's frame.
- See `triage_heuristics.md`'s "DRM steps" section — do not flag this kind
  of evidence as suspicious just because it looks like a phone-camera
  recording of a screen; that's correct for DRM steps specifically.

## TTL Instructions (same company-wide guidance seen on the Web/iOS cycles too, not Android-specific)

- Bug rejections (WAD/Other/DNFI) need a real, specific reason — not
  boilerplate like "seems WAD"; always attempt repro first and +1 if
  reproducible.
- **Quips** bugs must use the Quips component, not Post Editor.
- **Post Editor** bugs get a dedicated cross-platform repro-thread process:
  post `iOS/Android #<id> Post Editor - <issue>` in the team channel, check/
  attempt repro on the *other* platform (or mWeb if found on both), and
  record the repro result in-thread.

## Bonus structure (same as Web/iOS cycles)

- MVT top-3 scorer bonus ($15/$10/$5), needs ≥1 approved issue.
- $2 "+1 reproduction" bonus for the first 2 valid reproducers per bug —
  same-platform +1 required, **except Post Editor bugs**, which require the
  *opposite* platform or mWeb.

## Team

Test Team Leads for this cycle (2026-12-09): John Mikheil, Fatima Mohammed,
Prashant Mishra, **Nhut Nguyen** (this skill's usual operator) — same 4-TTL
roster as the Web and iOS cycles. TEs: Miguel González, Avinashsingh (EST).
TSM: Matthew Shipps. Always prefer the live `teamContactInformation` from
Step 1 over this list when addressing a summary.

## Domain quirk

This cycle was shared as a `my.utest.com` link rather than the usual
`platform.utest.com` — confirmed the same backend/API, same session; see
`api_reference.md`'s domain note. Keep output links on whichever domain the
user's own link used.
