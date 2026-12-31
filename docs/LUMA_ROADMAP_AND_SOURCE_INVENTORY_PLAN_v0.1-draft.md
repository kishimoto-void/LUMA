# LUMA — Roadmap and Source Asset Inventory Plan
## v0.1-draft | 2026-12-31

**Status:** Initial planning draft. Not an implementation specification, release plan, or approval to migrate every legacy C2E file.

## 1. Purpose

LUMA is the independent continuation of the former C2E (Character Concierge Engine) work in the CLAY repository.

The immediate objective is not to copy the entire C2E directory into LUMA. It is to establish an evidence-based development and verification path:

1. identify what currently exists;
2. distinguish executable assets from documents, schemas, fixtures, and proposals;
3. determine what is reusable, needs adaptation, is obsolete, or must remain in CLAY as history;
4. establish a minimal testable baseline;
5. run low-cost structural and mock tests before spending on live Host/API experiments.

This document is an initial roadmap. The source inventory and technical conclusions must be reviewed independently before being treated as settled.

## 2. Current repository baseline

At the time of this draft:

- Repository: `kishimoto-void/LUMA`
- Default branch: `main`
- Visibility: public
- Current tracked content: `README.md` only
- LUMA implementation/runtime: not yet established
- LUMA test harness: not yet established

The former C2E source remains in `kishimoto-void/CLAY/c2e/`. Its README describes C2E v0.9-draft as a conceptual design draft, states that structural validation exists, and explicitly distinguishes structural validation from live Host behavioural validation.

The C2E manifest declares 94 files excluding the manifest. This is an inventory claim to verify against the exact source revision before migration; it is not proof that all 94 files are active or equally authoritative.

## 3. Non-negotiable boundaries

LUMA must preserve the following principles unless the project owner explicitly approves a change:

- The Host LLM remains responsible for substantive reasoning, generation, tools, capabilities, permissions, and platform safety.
- LUMA does not claim an independent Runtime unless one is actually implemented and separately specified.
- Persona Core and Rollindex have distinct responsibilities. Expression resources must not silently take ownership of identity, facts, or reasoning.
- Gamma is a topic/issue/context address or index; Delta is reasoning and update history. Do not collapse them into generic memory or interest scores.
- Temporary conversation context must not silently become a stable persona trait or preference.
- Missing, unavailable, partially supplied, undecided, and unknown information must remain distinguishable.
- A structural Validator PASS is not evidence of live Host behavioural success.
- A test case, planned test, mock result, and live Host result are different evidence classes.
- No G01–G25 gap may be marked closed or passed without explicit acceptance criteria and supporting evidence.

## 4. Roles and review model

| Role | Responsibility |
|---|---|
| Project owner | Final decisions on scope, architecture, acceptance, licensing, and release |
| Nexus / ChatGPT | Source inventory, test strategy, technical review, failure-mode design, documentation integration |
| Kurokawa-san | Independent technical inspection, feasibility review, implementation/test review, challenge to assumptions |
| Muse / other reviewers | Independent review and counterarguments where useful |

Reviewers must record disagreement and uncertainty rather than silently harmonizing conclusions. No reviewer may approve a project-owner decision on the owner's behalf.

## 5. Roadmap

### Phase governance — stop, hold, and proceed are all valid outcomes

The phases below are an ordered investigation plan, not a commitment to build every proposed component or to reach release. Each phase is a decision gate. Completing a phase does not automatically authorize the next phase, implementation, migration, API expenditure, or release.

At every phase gate, record one of these outcomes:

- **Proceed:** the exit evidence is sufficient and the next phase has a defined purpose.
- **Proceed with limits:** continue only with explicit scope restrictions, unresolved risks, and a review date.
- **Hold:** pause because evidence, resources, dependencies, or an owner decision are missing. The work may resume when the blocking condition is resolved.
- **Stop / descope:** make an affirmative decision that the proposed work is unnecessary, infeasible, disproportionate, or not justified by the evidence. Record the reason and the scope being stopped or removed. Stop is not a synonym for “not enough information”; use Hold when the decision is deferred pending evidence.

A Hold or Stop is a legitimate project result, not a failure to complete the roadmap. Do not create work merely to keep the phase sequence moving. The project owner retains final authority over scope and consequential decisions; reviewers provide evidence and challenge assumptions, not substitute approval. Record the rationale and any material disagreement so the decision remains understandable later; the decision record need not be a separate document when an existing PR, review, or phase report already captures it. If a potentially decision-relevant item is intentionally omitted as immaterial, add a brief reason when that omission could otherwise make the decision difficult to reconstruct.

Each phase gate must record only what is needed to make the decision traceable: evidence examined, material exit conditions met or unmet, unresolved risks or disagreements, relevant cost/resource implications, the recommended outcome, and who made the decision. Use a concise note or link to existing evidence where possible; do not require a new repetitive form or duplicate records merely to satisfy this list. When relying on links, prefer stable commit-pinned or versioned references for material evidence; retain enough identifying context in the gate note to locate the evidence if a link later moves or becomes unavailable. This is a traceability safeguard, not a requirement to duplicate canonical documents. A phase must not be marked complete merely because its tasks were attempted.

### Phase 0 — Establish source baseline

**Goal:** know exactly what is present before moving anything.

Tasks:
- Record the exact CLAY commit SHA and LUMA commit SHA used for the audit.
- Enumerate all files under `CLAY/c2e/`.
- Compare the tree against `c2e/manifest.json`, including file count, paths, byte sizes, and SHA-256 values where feasible.
- Identify active canonical documents, derived guides, historical references, proposals, reports, fixtures, schemas, validators, and executable code.
- Record missing references, stale paths, duplicated definitions, and version conflicts.
- Confirm whether the current C2E Validator can run from a clean checkout and record exact command, environment, exit code, and output.

**Exit condition:** an inventory report with source revision, evidence, classifications, and unresolved questions. No migration is implied by inventory completion.

**Gate decision:** proceed to Phase 1 only if the source revision and inventory evidence are sufficiently traceable. If manifest discrepancies or inaccessible assets prevent reliable classification, hold and resolve those issues first. If the inventory reveals that a proposed LUMA continuation has no justified reusable or testable scope, recommend stopping or redefining the project rather than manufacturing a baseline.

### Phase 1 — Independent technical review

**Goal:** challenge the inventory and identify what can genuinely be tested.

Tasks:
- Ask Kurokawa-san to independently inspect the source tree and the Phase 0 inventory.
- Compare findings with the Nexus review.
- Classify each candidate asset as:
  - reusable as-is;
  - reusable after adaptation;
  - reference-only / historical;
  - duplicate or superseded;
  - unresolved / owner decision required.
- Separate implemented behaviour from conceptual responsibilities and documentation claims.
- Identify missing code, adapters, persistence, or interfaces without assuming they are required.

**Exit condition:** a reconciled inventory with disagreements and owner decisions explicitly listed.

**Gate decision:** proceed to Phase 2 only when the minimum viable scope is supported by source evidence and material disagreements are either resolved or explicitly carried as constraints. If independent review finds no worthwhile or feasible first test surface, hold, descope, or stop.

### Phase 2 — Define the minimum LUMA testable baseline

**Goal:** build the smallest honest test surface, not a speculative full runtime.

Candidate work:
- Define the package layout and dependency policy.
- Select only the schemas, fixtures, and validator components needed for the first tests.
- Establish deterministic test fixtures and expected outcomes.
- Define evidence labels: static inspection, structural test, unit test, mock test, simulated Host test, and live Host test.
- Decide what the first executable component actually is. Do not create an adapter/runtime merely because a conceptual document mentions a layer.

**Exit condition:** a small, reproducible baseline with documented inputs, outputs, commands, and known limitations.

**Gate decision:** proceed to Phase 3 only if the selected baseline answers a concrete question at proportionate cost. If no executable component or contract can be justified, do not create placeholder code or a speculative runtime; revise the scope or stop.

### Phase 3 — Low-cost structural and mock testing

**Goal:** detect deterministic failures without calling a paid LLM API.

Test areas, where supported by actual code/contracts:
- manifest and file integrity;
- schema validity and invalid input handling;
- missing, partial, malformed, and unknown resources;
- reference resolution and broken references;
- Persona Core / Rollindex responsibility boundaries;
- Gamma / Delta separation;
- temporary context not promoted to stable identity;
- conflict and precedence handling at the documented interface;
- error reporting and safe failure behaviour.

Mock tests may verify interfaces, state transitions, routing, and deterministic contract behaviour. They cannot prove that a real LLM will consistently preserve persona, reason correctly, or behave naturally.

**Exit condition:** reproducible test report, including failures, skipped tests, and untestable claims.

**Gate decision:** proceed to Phase 4 only if the mock/structural results expose a specific live-Host question that cannot be answered more cheaply. Passing mock tests is not, by itself, a reason to spend on API tests. If failures invalidate the selected contract, return to design or stop the affected work.

### Phase 4 — Blind and simulated Host comparisons

**Goal:** compare Host behaviour under controlled conditions.

- Establish a Host-only baseline.
- Establish a LUMA-loaded condition using the same task and comparable context.
- Keep test prompts, model/version, settings, and evaluation criteria recorded.
- Blind the evaluator to condition labels where practical.
- Separate observable output quality from assumptions about hidden memory or internal state.
- Use a clean/unpersonalized session only as a controlled test condition; do not claim it is equivalent to a fully isolated model.

**Exit condition:** paired comparison report with limitations and disagreements.

**Gate decision:** proceed to Phase 5 only if the comparison is sufficiently controlled to justify a live API experiment. Record whether blinding was actually maintained and any cues that may have revealed condition labels. If the comparison is confounded or inconclusive, improve the method, hold, or stop; do not treat an inconclusive comparison as positive evidence.

### Phase 5 — Live API and durability testing

**Goal:** test behaviours that mocks cannot establish.

- Select the minimum set of high-value cases.
- Use a dedicated API key and explicit cost controls.
- Record model/version, parameters, prompts, context, token usage, and exact transcripts.
- Define maximum spend, stop conditions, retry policy, and abort criteria before execution.
- Run a continuous-session durability test only after lower-cost checks are stable.
- Treat one long run as exploratory evidence, not statistical proof of reproducibility.

**Exit condition:** reproducible live-test record and a decision on whether further testing is justified.

**Gate decision:** execute only after the owner has approved the test question, budget ceiling, data handling, and abort criteria. Stop when the question is answered, the ceiling is reached, or safety/data-integrity conditions are violated. Do not expand the experiment merely because budget remains. A negative or inconclusive result may justify redesign or stopping rather than another test cycle.

### Phase 6 — Migration and release decision

**Goal:** move only assets whose role and status are understood.

- Migrate selected canonical documents, schemas, fixtures, and executable code with provenance.
- Preserve links to the original CLAY/C2E source revision.
- Do not silently rename historical records or rewrite old conclusions as LUMA decisions.
- Re-run validation after migration.
- Publish a release only after scope, licensing, safety, documentation, and test evidence are reviewed.

**Exit condition:** owner-approved migration/release decision. Completion of earlier phases does not automatically authorize release.

**Gate decision:** migration and release are separate approvals. The owner may approve a limited migration without approving a public release, or decide that no migration/release is warranted. Do not interpret a successful test run as automatic release authorization.

## 6. Minimum documentation set for LUMA

Create or adopt documents only when they serve a distinct purpose. Avoid parallel sources of truth.

| Document | Purpose | Timing |
|---|---|---|
| `README.md` | Project entry point, status, links, limitations | Exists; revise after inventory |
| `docs/SOURCE_INVENTORY.md` | Exact C2E source assets, hashes/revisions, classification, provenance | Phase 0 |
| `docs/ARCHITECTURE_AND_BOUNDARIES.md` | LUMA/Host/Persona Core/Rollindex/Gamma/Delta responsibilities and exclusions | Phase 1–2; derive from canonical sources |
| `docs/TEST_STRATEGY.md` | Test levels, evidence classes, scope, non-goals, acceptance principles | Phase 2 |
| `docs/TEST_MATRIX.md` | Requirement-to-test mapping, case IDs, status, evidence links | Phase 2–3 |
| `docs/TEST_ENVIRONMENT.md` | Supported Python/runtime versions, dependencies, setup and commands | When executable tests exist |
| `tests/fixtures/` | Controlled valid/invalid inputs and expected outputs | Phase 2–3 |
| `tests/` | Deterministic unit, schema, contract, and mock tests | Phase 2–3 |
| `docs/TEST_REPORTS/` | Immutable run records, results, failures, environment, evidence | Phase 3 onward |
| `docs/DECISION_LOG.md` | Owner decisions, rationale, alternatives, date, affected sources | As decisions arise |
| `CHANGELOG.md` | User-visible changes and migration history | Before meaningful implementation changes |
| `LICENSE` | Explicit project licensing | Before external distribution or reuse |

Do not create all files as empty placeholders. Add each document when its content can be grounded.

## 7. Initial test classification

| Test class | Can establish | Cannot establish by itself |
|---|---|---|
| Static/source inspection | What code and documents exist; obvious inconsistencies | Runtime correctness |
| Schema/structural validation | Shape, required fields, package integrity | Semantic correctness or Host behaviour |
| Unit/contract tests | Deterministic function and interface behaviour | Real model judgement |
| Mock Host tests | Adapter flow, response handling, error paths, contract compliance under controlled responses | Genuine LLM persona stability or reasoning quality |
| Simulated Host tests | Behaviour under a scripted or stubbed Host boundary | General live-model reliability |
| Live Host/API tests | Observed behaviour for specified model/configuration and cases | Universal cross-model guarantees |
| Blind comparison | Reduces evaluator expectation bias | Removes all confounds or proves causality automatically |

## 8. Risks and controls

- **Premature migration:** copying all C2E files may carry obsolete or conflicting material into LUMA. Control: classify before migration.
- **False confidence from mocks:** deterministic stubs can pass while live Host behaviour fails. Control: label evidence by test class.
- **Documentation proliferation:** multiple competing specifications can recreate the current complexity. Control: one canonical source per concern and a decision log.
- **Unclear runtime scope:** conceptual layers may be mistaken for executable modules. Control: require code and interface evidence before claiming implementation.
- **Unbounded API costs:** repeated exploratory calls can consume budget without resolving a question. Control: predeclare cost limits and stop conditions.
- **Reviewer convergence:** reviewers may repeat the same assumptions. Control: independent first-pass reviews and explicit disagreement records.
- **Premature gap closure:** planned or mock tests may be mistaken for live validation. Control: preserve evidence class and acceptance authority.

## 9. Open questions requiring owner decisions

The following must not be guessed:
- Final LUMA scope: Host-facing design package, executable library, adapter, or a staged combination.
- Whether LUMA remains ChatGPT-oriented initially or targets multiple Hosts.
- Which C2E assets are normative for the first LUMA baseline.
- Data ownership, consent, correction, deletion, and persistence policy.
- Fragment scope and whether it belongs in the initial baseline.
- Licensing and commercial-use policy.
- Acceptance authority and release criteria.

## 10. Immediate next actions

1. Complete Phase 0 inventory against pinned repository revisions.
2. Obtain Kurokawa-san's independent review of the inventory and technical feasibility.
3. Compare the independent reviews and record unresolved disagreements.
4. Select the minimum testable baseline.
5. Only then finalize the detailed test matrix and begin implementation.

**Current status:** planning draft only. No C2E assets have been migrated, no LUMA runtime is claimed, no mock tests are claimed as executed, and no validation gaps are closed by this document.
