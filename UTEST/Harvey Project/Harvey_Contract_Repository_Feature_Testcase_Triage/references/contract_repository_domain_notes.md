# Harvey Contract Repository — domain notes

Captured from three sources while building this skill, all dated around
2026-12-01: the "Contract Repository Dogfood" test-plan PDF (last edited
2026-11-19, by Kunal Baweja), a screen recording demoing the "Sync a vault"
flow (2026-12-01, against `localhost:3000/contract-intelligence`, a dev/
staging build), and a weekly FN (Field/Feature Notification?) sync recording
between Applause and Harvey (2026-12-01, ~7:43). **Treat this file as a
snapshot, not a source of truth** — always re-read the live cycle's own
Overview/known-issues text (Step 2 of SKILL.md) for the cycle actually being
triaged; this feature was still in active dogfooding as of this writing
(not yet a locked uTest cycle), so flags, known bugs, and scope can change
quickly.

## Feature under test

Harvey's Contract Intelligence product (`https://main.harvey.engineering/
contract-intelligence` in production) is splitting its single "Contracts"
view into two tabs:

- **Pipeline** (renamed from "Contracts") — pre-signature lifecycle stages.
- **Repository** — post-signature contracts (Executed, Inactive only).

On top of the split, three further capabilities are gated and under test:

- **Ask Harvey agent** — agentic natural-language search over contracts.
- **Full-text search** on extracted metadata (governing law, counterparty
  name, etc.), available on both tabs.
- **Saved Views**.
- **Create Review Tables** from contract spaces (noted as "in development"
  in the dogfood doc).

### Feature flags (Statsig gates — verify current state before testing)

1. `contracting_enable_repository` — enables the Pipeline & Repository tab
   split.
2. `contracting_enable_contract_intelligence_agent` — enables Ask Harvey.
3. `contract_intelligence_review_tables` — enables the Create Review Table
   button.

### Permissions

- `use:contract_intelligence`
- `client_admin:contract_intelligence`

A run that fails purely because one of the above flags/permissions wasn't
enabled in the tester's environment is an environment/setup issue, not a
product defect — check this before accepting a Fail at face value, and ask
(Info Request) if it's unclear whether the right flag was on.

## In-progress (Pipeline) tab

1. Lists contracts in pre-signature lifecycle stages; regular navigation
   and uploads work.
2. **Uploading a contract here routes and runs a review.**
3. Testers can change a contract's lifecycle stage.
4. Changing the lifecycle stage to **Executed** or **Inactive** moves the
   contract over to the **Repository** tab.
   - Changing to **Executed** specifically prompts the tester to **confirm
     the final contract version and the execution date** before the move
     completes (see "Changing phase to Executed" below — demoed on the FN
     sync recording).
5. Full-text search by extracted metadata (governing law, counterparty
   name, etc.).
6. **Ask Harvey agent**:
   - Search & retrieve contracts by counterparty, lifecycle stage,
     governing law, etc.
   - Ask deeper questions about underlying clauses/documents from the
     searched/filtered contracts.
   - **Known friction point (dogfood doc):** the agent asks the user to
     attach the underlying vault as a Knowledge Source (KS) before it can
     answer deeper document-content questions — this is a recognized rough
     edge in the flow, not necessarily a new bug on its own.

## Repository tab

1. Lists contracts in **post-signature** lifecycle stages only: Executed
   and Inactive. (Confirmed explicitly on the FN sync: "repositories should
   contain only contracts that are in this either executed phase or
   inactive phase.")
2. Regular navigation and uploads work.
3. **Uploading a contract here does NOT route or run a review** — instead
   the UI asks the tester to **confirm the signing date**. The assumption
   for this tab is that contracts arriving here are already signed.
4. Changing a contract's lifecycle stage back to a **pre-signature** stage
   shows a **warning message modal** (moving a contract out of Repository
   is a deliberate, warned action).
5. Full-text search by extracted metadata (governing law, counterparty
   name, etc.) — same as Pipeline.
6. **Ask Harvey agent** — same capability and same known friction point
   (vault-as-KS attachment) as on the Pipeline tab.
7. **Sync a vault** — the primary intended path for bringing already-signed
   contracts into Harvey in bulk (see dedicated section below). Two sync
   modes:
   - New files only.
   - All existing files and new files.

## Changing phase to Executed (demoed on FN sync recording)

Manually moving a contract from a pre-signature stage to **Executed**:

1. Tester changes the lifecycle/phase field to Executed (also works for
   Inactive).
2. The UI then asks the tester to select the **version of the document
   that is final** — either:
   - Choose an existing document already in the document list, or
   - **Upload a new document** to use as the final version (for a case
     where the final signed copy hasn't been captured yet).
3. Save.
4. The chosen document is then shown/tagged as the **final** version in the
   document list, and this also shows when opening the document as a
   preview.

A run testing this flow should verify both sub-paths (choosing an existing
doc vs. uploading a new one as final) and that the "final" tag appears
consistently in both the list and the preview after Save.

## Sync a vault (demoed on screen recording, confirmed as primary onboarding
path on FN sync recording)

Entry point: Repository tab → **"Sync a vault"** button (single button,
confirmed on the FN sync recording — "there's a single [sync] button").

Flow, via a **"Choose a vault"** modal:

- **Pick an existing vault** from a list showing vault name, file count,
  and query count (e.g. an "Executed contracts backfill test" vault with 6
  files), then **Choose**. Files already in that vault (and their detected
  document type, e.g. "Indenture") can be browsed before confirming.
- **Or "Create vault"** — creates a new vault, which the tester then
  populates by uploading local files (demoed via the native macOS Finder
  file picker) before the sync proceeds.

After a sync completes, the synced contract(s) appear directly in the
**Repository** list (not In-progress — consistent with Repository uploads
not running a review) with extracted metadata already populated in the
columns: **Counterparty**, **Contract type** (e.g. NDA), **Assignee**,
**Expiration date**, **Renewal date** (shown as "—" when not applicable/not
yet extracted).

Purpose, per the FN sync recording: this is meant as an easy onboarding path
for clients who already have a backlog of signed contracts and want to
bring them into Harvey without going through the review pipeline — upload
to a vault, then sync that vault into the Repository.

## Ask Harvey / natural-language query capability (FN sync recording)

The Ask Harvey / Contract Intelligence agent unlocks natural-language
queries expected to:

- Have a basic understanding of contract phases/status and counterparties.
- Retrieve documents/information corresponding to each contract.
- Answer surface-level questions reliably, e.g. "what was the most recent
  contract executed", "tell me about [counterparty]" — these were
  demonstrated working.

**Known gap as of the 2026-12-01 FN sync:** when asked to go deeper and
actually **pull/quote real document content** from a specific file (e.g.
"tell me about the first document in [counterparty]"), the agent did
**not** reliably answer — this did not behave as expected during the live
demo. The team's working theory was a **missing/disabled feature flag**,
to be confirmed with Kunal, rather than a fundamental capability gap — the
agent is expected to eventually pull real document contents, not just
interface-level status fields.

**Decision made on the call:** hold off on testing this specific
"pull-real-document-content-via-agent" capability until the flag status is
confirmed (expected to be resolved around the next day) — but all other
parts of the Contract Repository feature (tab split, phase changes, sync a
vault, full-text search, review tables, surface-level Ask Harvey queries)
should continue to be tested normally; the team was not otherwise behind
schedule or blocked.

If a test-case run specifically targets pulling document content via Ask
Harvey and fails, **check the live cycle's current known-issues text
first** — if the flag is confirmed fixed/enabled by the time you triage,
treat a genuine failure as a new defect candidate; if it's still
unconfirmed or known-broken, this is an Info Request (ask the tester/TTL to
confirm current flag status) rather than an automatic Fail-to-new-bug.

## Create Review Tables

1. Multi-select contracts (checkbox selection in the Repository/Pipeline
   list).
2. Click **"Create Review Table"** in the toast that appears at the bottom
   of the screen.
3. Add columns to the review table.
4. Each selected contract is listed as a **vault section**; each file from
   that contract's vault becomes an **independent row** in the review
   table.

**Product decision (recorded in the dogfood doc):** Review Tables created
this way are explicitly **not** required to show up on the Contract
Intelligence page itself — "Do we need to show these Review tables on CI? —
No for now." A test case asserting Review Tables should appear there is
out of scope / based on a stale expectation.

### Known limits (not bugs — Pass when a run hits these and behaves per the limit)

1. **Max 10,000 files per review table.**
2. **Max 25 files per file group** (i.e. per contract space/vault pulled
   into the table).

A run reporting either limit as a defect, without the behavior actually
diverging from "stops/caps at the limit as documented", is itself the
defect in the submission (misreported known-limit → Pending Rejection per
`triage_heuristics.md`), unless the evidence shows the cap was *not*
enforced (e.g. more than 25 files from one contract space appeared), which
would be a genuine new defect.
