# Patreon (iOS) domain notes

Snapshot of this project's Overview as read on cycle #568230
("Patreon (iOS) - Regression & Exploratory 12/04/2026", read 2026-12-10,
ran 12/05–12/06/2026, build 126.51.0 (7), status Locked). The Overview can
change cycle to cycle — **always re-fetch it live (SKILL.md Step 1) rather
than trusting this file**; this exists to give fast context on what kind of
rules to expect, not as a source of truth to cite directly in a verdict.

## Environment scope — iOS/iPadOS only, this is NOT an Android/Web cycle

- This is an **iOS-only** cycle — if a specified environment lists an
  Android device, that's a stale/incorrect entry; do not select/credit it.
- Devices: iPhones and iPads, **iOS/iPadOS 17 and above** only — no
  brand-tiered minimums like the Android project (just one flat version
  floor across all Apple devices).
- A specified-environments list can still contain clearly ineligible rows
  (e.g. an iPhone 7 Plus on iOS 15.8.2, or an iPhone 5C on iOS 10.0) — these
  predate the 17+ floor and should not be credited as in-scope if a run is
  actually claimed against them.
- Build under test: a specific Firebase-distributed beta build (link given
  in the Overview's "TEST URLS" section), version shown in-app (e.g.
  126.51.0 (7)).
- **Special note for screen recordings on the latest iOS debug builds**: a
  faint blue indicator appears wherever the tester taps. This is expected
  (disable-able via shake-to-open debug menu → UI Options → "Show Touches
  When Recording") — do not flag it as a visual defect.

## Credentials (2026-12-10 snapshot — same account family as the Web/Android cycles)

`qatest+video1@patreon.com`, `qatest+video2@patreon.com`,
`qatest+videoteam1@patreon.com`, `qatest+videoconsumer1@patreon.com`,
`qatest+videoconsumer2@patreon.com` — needed specifically to see the native
video feature. Do not change these accounts' passwords/usernames. Only
creator accounts may be used for messaging; never message real creators.
Credentials change over time — treat this list as historical context,
re-read the live Overview for the current set.

## In-scope components

Same long, granular, company-wide component taxonomy as the Android/Web
cycles (not a separate iOS-specific list) — among them: Search, Settings
(creator + member + Account/Basics subtypes), Login & Sign-up, Chat, Creator
Mode (Mobile), Creator World (Mobile)/Collections/Creator World Editor,
Comments, Launcher, Navigation, Notification Feed/Notifications, Play Tab,
Studio (Mobile), 2FA, Account Switcher (Mobile), Age Verification, Annual
Membership, Badges, Blocking, Brand, Campaign Pausing, Catalog Monetization,
Content Mod Notifications, Content Previews, Content Reporting, Cookie
Consent, Creator Account Management, Creator Onboarding, Creator Plans,
Device Verification, Direct Messaging, Discord Integration, Disputes &
Chargebacks, Drops, Email Service/Verification, Free Trials, Library, Live
Audio, Live Video, Location Selection, Logged Out Post Page/Website, Media
Players, Membership Cancellation Flow/Settings, Moderator Hub, New Fandom
Creator Page, Patreon oAuth, Patron Profile, Payments, Post Editor, Post
Reactions, Post Viewer, Post-level Suspension, Post-pledge Experience,
Recommendations, Posts, Shops, Social Linking/Sharing, Sparks, Special
Offers, Spotify, Team Accounts, Tier Editor, Tier Pricing/Repricing, User
Payment Settings, User Reporting, User Settings (+ Account/Basics subtypes),
Vanity URLs, Vimeo, Waitlist, Post Cards, Quips, Multi-show podcasting.

**Component split to remember**: issues about editing/managing/creating
posts from the creator side belong to **"Post Editor"**, not **"Creator Mode
(Mobile)"** (reserved for creator-mode usability specifically). Subset
features (chat/DM/post editing/etc.) from the creator side of the app still
fall under their own niche components, not lumped into Creator Mode.

## Out-of-scope rules

- Impersonate menu option must not be used for testing.
- Bugs reproducible only with one specific post/creator are out of scope.
- **Do NOT make any purchases** during testing (unless the test case itself
  requires it).
- Standard uTest OOS criteria apply (duplicates, unreproducible <2x, no
  evidence, UX/usability-only, user-generated crashes, social-sharing
  artifacts left behind, emulators, beta OS/browser, external websites,
  security/invasive testing, boundary testing, active ad-blockers,
  unsanctioned VPN use). **Note the tension**: the standard OOS list
  excludes "beta OS" issues, yet this cycle's own test-case suite includes an
  explicit "iPhone / iPad Build Verification (iOS 27 Dev/Public)" test case —
  treat an in-scope, TTL-assigned beta/dev-OS test case as an intentional,
  narrow exception to the general beta-OS OOS rule, not a contradiction to
  flag; re-confirm against the live Overview/test-case instructions if ever
  unclear.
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

- Confirmed via the live test case ("New App - DRM Validation", cycle
  #568230, 2026-12-10): testers attempt to screen-record a native Patreon
  video (feed, post page, or picture-in-picture) using the device's own
  screen recorder, QuickTime, Loom, or other common tools — including
  mini-player pop-out/hide tricks meant to try to circumvent the block.
  **Expected Result is that the video playback area appears blacked out or
  blank in the recording** (or, on some devices, frozen on the first frame)
  while the rest of the UI stays visible. Do not flag this as "broken
  evidence" or ask for a re-record — it is the correct, expected outcome.
- Explicitly **excluded** from the blackout requirement: embedded videos
  (YouTube, Vimeo), Quips, and video previews — these are not Patreon-native
  DRM content, so a normal (non-blacked-out) recording of one of these is
  not itself a mismatch.
- Unlike the Android project's documented DRM notes (which call for an
  **external** secondary-camera recording, at least for a casting/TV
  scenario), the iOS DRM-validation steps sampled so far rely on on-device
  screen recording/third-party tools directly — re-verify per cycle whether
  an AirPlay/casting-specific DRM variant with an external-recording
  requirement exists before assuming either way.

## "iOS Reduce Transparency" test-case family — unique to this platform

A set of test cases named `iOS Reduce Transparency - <Area> Loading/Sending`
(seen areas so far: Chat Channel, Chat Threads, Post Comments, Main Chat
Message, Thread Message) regression-test a specific iOS Accessibility
setting:
- **Precondition** (check the test case's own `preconditions` field, not
  just its steps): "Reduce Transparency" must be enabled via iOS Settings →
  Accessibility → Display & Text Size, on an iOS 17.x+ device, logged into
  an account with Chats access.
- **Goal**: confirm the named area (a chat channel/thread, comments, a sent
  message) still loads/sends correctly with that setting on — i.e. it
  doesn't come up empty or get stuck loading.
- Evidence should ideally show (or the tester should state) that the
  precondition was actually met — a Pending Approval purely on "the chat
  loaded fine" without any indication Reduce Transparency was ever turned on
  is a judgment call toward Request More Info, since the whole point of the
  test case is that specific setting's effect.

## TTL Instructions (same company-wide guidance seen on the Web/Android cycles too, not iOS-specific)

- Bug rejections (WAD/Other/DNFI) need a real, specific reason — not
  boilerplate like "seems WAD"; always attempt repro first and +1 if
  reproducible.
- **Quips** bugs must use the Quips component, not Post Editor.
- **Post Editor** bugs get a dedicated cross-platform repro-thread process:
  post `iOS/Android #<id> Post Editor - <issue>` in the team channel, check/
  attempt repro on the *other* platform (or mWeb if found on both), and
  record the repro result in-thread. On this iOS cycle specifically, a
  Post Editor bug's +1 must come from Android or mWeb, not another iOS run.

## Bonus structure (same as Web/Android cycles)

- MVT top-3 scorer bonus ($15/$10/$5), needs ≥1 approved issue.
- $2 "+1 reproduction" bonus for the first 2 valid reproducers per bug —
  same-platform +1 required, **except Post Editor bugs**, which require the
  *opposite* platform or mWeb.

## Team

Test Team Leads for this cycle (2026-12-10): John Mikheil, Fatima Mohammed,
Prashant Mishra, **Nhut Nguyen** (this skill's usual operator) — same 4-TTL
roster as the Web and Android cycles. TEs: Miguel González, Avinashsingh
(EST). TSM: Matthew Shipps. Always prefer the live `teamContactInformation`
from Step 1 over this list when addressing a summary.

## Scale

Confirmed 2026-12-10 on cycle #568230: 185 total rows (170 Passed, 12
Failed, 2 Unclaimed, 1 Started); of the 182 submitted rows, 102 already
`Pending Approval`, 83 still raw `Pending` (untriaged) — similar large scale
to the sibling Android project, plan for multi-batch triage rather than a
single pass.
