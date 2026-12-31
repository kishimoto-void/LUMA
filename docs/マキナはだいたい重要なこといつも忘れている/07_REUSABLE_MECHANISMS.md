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
