# Reusable Mechanisms — Candidate Patterns from Earlier Experiments

**Status:** Candidate inventory only; no automatic adoption into LUMA.

## 1. Strong candidates for further study

### A. Explicit immutable / mutable boundary

Seen in the MIN3 and Axis-Capsule family.

Potential value:
- make core invariants explicit;
- separate identity constraints from mutable observations and updates;
- detect accidental changes to the protected payload.

Condition for reuse:
- define exactly what bytes / fields are protected;
- specify canonicalization and versioning;
- avoid implying that a hash of a small payload seals the whole program.

### B. Provenance-preserving state transitions

Seen in T2's Material / State Schema and T3's Trace direction.

Potential value:
- retain where information came from;
- distinguish input facts, derived material, external information, and emergent hypotheses;
- make transformation history inspectable.

Condition for reuse:
- use stable state and operation IDs;
- record source revision, transformation, and actor;
- preserve uncertainty instead of promoting inference to fact.

### C. Human-triggered commitment

Seen in MIN7.1's human-triggered snapshots and TPC's human conductor.

Potential value:
- prevent generated hypotheses from silently becoming stable state;
- make commitment an explicit user / operator action.

Condition for reuse:
- define what exactly is being committed;
- preserve the pre-commit state and the actor / reason;
- include correction and rollback rules where necessary.

### D. Observation / judgment separation

Seen explicitly in MIN7.1 and in T3's design.

Potential value:
- let one component record directional or structural changes without deciding correctness;
- keep verification and final selection in a separate layer.

Condition for reuse:
- do not label a lexical fixture as a semantic judge;
- give actual validators explicit acceptance criteria;
- ensure the observation layer cannot silently mutate protected identity.

### E. Explicit unknown / failure states

Seen in TPC, T2, and T3.

Potential value:
- distinguish absent information from negative information;
- preserve incompatibility, non-correspondence, unresolved hypotheses, and failed transformations;
- prevent forced completion.

Condition for reuse:
- define missing, unknown, invalid, unavailable, and not-applicable separately;
- ensure all downstream consumers preserve these distinctions.

### F. Modular analyzer boundary

Seen in the T3 Python core.

Potential value:
- independent analyzers can be added and tested separately;
- one analyzer's failure can be isolated;
- different observation methods can be compared.

Condition for reuse:
- version the analyzer contract;
- keep input/output schemas explicit;
- record analyzer identity and errors;
- avoid claiming analyzers exist merely because an extension protocol exists.

## 2. Mechanisms that should not be copied without redesign

| Mechanism | Reason for caution |
|---|---|
| Drift percentage | Percentage denominator and enforcement are not fully defined |
| Lexical Observer | Keyword matching is not semantic understanding |
| \`0.20\` identity gate | Capsule-specific semantics; do not transplant as a LUMA threshold |
| Automatic semantic correspondence | Risks converting analogy into equivalence |
| Mutable state hash | Must define the exact trust and canonicalization boundary |
| T3 set-based diff | Loses ordering and repeated occurrences |
| Prompt-only Conductor | Not an actual orchestrator or Capsule adapter |
| External URL persona loading | Requires integrity, availability, source/version, and trust policy |

## 3. Candidate abstract interfaces

The following are design sketches only, not current LUMA APIs.

\`\`\`text
Observation
  source
  observed_payload
  annotations
  provenance
  timestamp_or_sequence

TransformationRecord
  operation_id
  operator
  input_state_ids
  output_state_ids
  preserved
  altered
  lost
  introduced
  unknown
  operator_version

CommitRecord
  candidate_state_id
  accepted_by
  reason
  source_evidence
  committed_revision

ComparisonRecord
  left_state_id
  right_state_id
  comparison_basis
  relation_status
  matched_features
  differences
  non_correspondences
  uncertainty
\`\`\`

These structures may help make boundaries explicit, but must be reconciled with LUMA's existing contracts before adoption.

## 4. Candidate use in a concierge system

Some patterns may be useful around a Host-facing concierge:
- preserve the source and context of a persona-related observation;
- distinguish current conversation context from a stable preference;
- hold a candidate update pending user confirmation;
- record an unresolved conflict rather than silently selecting one side;
- compare two proposed persona-resource revisions;
- retain an audit trace of why an update was or was not committed.

However, exploration tools should not automatically update Persona Core, stable user facts, or Rollindex resources. Any such bridge requires an explicit consent / validation / correction contract.

## 5. Selection principle

Prefer the smallest mechanism that solves a demonstrated LUMA problem. Do not port an entire Capsule or CHIMERA architecture because its concepts appear compatible.

## 6. Additional candidates from the second repository pass

### G. Typed reasoning transitions and Evidence provenance — AXIOM LRP

Source: `Axiom-Framework/axiomFrameworkRUSTv1.5/lrp/src/lib.rs`.

Concrete fields include:
- EvidenceKind: Fact / Inference / Assumption / Retrieved / Calculated / Observed / ToolResult / Memory / Graph / Tensor / Image / Other.
- Evidence: evidence_id, kind, payload, source, confidence, derived_from, metadata, content_hash, timestamp.
- ReasoningTransition: before_state_id, after_state_id, operation, typed deltas, produced evidence/candidate IDs, parent transition, validation result, experiment condition, timestamp.
- ReasoningSession: initial_state, current_cache, transitions, observer_records, capabilities, contracts, seed, condition.

Candidate value: explicit traceability from evidence to state transition and candidate.

Caution: the current Evidence content_hash hashes payload serialization, not the full Evidence record. Do not claim whole-record integrity.

### H. In-memory hold / stale-base reconciliation — CLAY Personalization

Source: `CLAY Personalization/gamma_index/index.py` and `delta_index/observer.py`.

Concrete mechanisms:
- Gamma immutable entry IDs and version/digest collision rejection.
- explicit CANDIDATE / AVAILABLE / HELD / REJECTED / SUPERSEDED states.
- HoldRecord with question list, preserved refs, revisit trigger, rationale and evidence ref.
- revision-guarded pagination.
- exact-ID resolve with expected resource/version/digest/scope.
- Delta capture → compare → reconcile.
- stale-base acceptance rejection.
- user holds not auto-released by system competition resolution.

Candidate value: retain ambiguous data and prevent stale candidate overwrite.

Caution: the code is in-memory and does not authenticate sources, fetch payloads, persist state, or activate profiles.

### I. Scene / ProposedEvent / SemanticEvent separation — RoleplayEngine

Source: `RoleplayEngine/roleplay_engine.py`.

Candidate value:
- Scene as current work surface, not a transcript.
- ProposedEvent as an uncommitted generated candidate.
- SemanticEvent as a committed or observed event record.
- RelationZeta outside the immutable character core.
- World commit behind explicit authorization.

Caution: public restore and target validation contain incomplete checks; use as a design example, not drop-in implementation.

### J. Observer → Interpretation → Narrator — IRIS

Source: `IRIS/void_iris_roleplay_engine.py`.

Candidate value: ObserverFluidLayer returns measurements; IRISResonanceLayer interprets them; IRISRoleplayNarrator makes Host-facing prose/prompt.

Caution: Observer omits macro_velocity while Interpreter reads it; neutral sentiment defaults to TRUST; CoreComplianceLine exerts soft force rather than hard veto. This is a separation pattern with integration defects.

### K. State-update owner and read-only observer — hubCUBE / hubCORE

Candidate value:
- Force requests a change; Constraint defines the allowed set; Solver alone mutates state.
- explicit RNG in hubCORE purecore.
- delayed event queue.
- separate append journal and active current state.

Caution: implementations still contain mutable state leakage, shallow copy, naming collision, purge/publish lifecycle, and time/replay issues; see document 16.

### L. Theory-on-demand rather than mandatory theory stack — C2E Personalization proposal v0.2

Candidate value:
- establish Host-only baseline;
- add qualitative ledger first;
- add one theory only for a remaining failure;
- report theory views independently;
- allow no-op when no personalization is needed.

Caution: this remains a proposal, not an adopted C2E specification or validated personalization engine.

## 7. Updated selection principle

The strongest reuse candidates are now not entire repositories but small, testable responsibilities:
1. evidence / transition provenance;
2. explicit hold and stale-base protection;
3. one state mutation owner;
4. read-only observation;
5. candidate vs commit distinction;
6. replay conditions and explicit randomness;
7. proportionate no-op / abstention behavior.

Adoption still requires a concrete LUMA requirement and a separately testable contract.
