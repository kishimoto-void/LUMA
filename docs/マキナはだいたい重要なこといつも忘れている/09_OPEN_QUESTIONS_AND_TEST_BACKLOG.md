# Open Questions and Test Backlog — Recovered Research

**Status:** Unresolved research backlog  
**Rule:** A question is not closed by a plausible explanation. Close it only with source evidence, an explicit owner decision, or a reproducible test result.

## A. Capsule family

### CAP-01 — MIN3 identity default
Does the default \`identity=1.0\` represent intended permissive behaviour, or does it weaken the intended \`0.20\` gate when callers omit the value?

**Evidence needed:** call-site audit and tests for omitted / low / boundary / invalid identity values.

### CAP-02 — MIN7.1 sequence monotonicity
The recent-log length is reused as the event sequence source.

**Test:** run more than ten observations and verify that every observation receives a unique increasing sequence.

### CAP-03 — Hash-A protection scope
Does Hash-A intend to protect only the symbol/core payload, or the broader behaviour, observer rules, and policy?

**Evidence needed:** explicit trust-boundary specification. Do not broaden the existing claim without a new contract.

### CAP-04 — Snapshot provenance
Is matching Hash-A enough to accept a Snapshot, or is origin / authenticity required?

**Evidence needed:** intended threat model and snapshot import rules.

### CAP-05 — MIN7.1 export round trip
Is a restore/import path intentionally absent, or is export incomplete?

**Evidence needed:** later revisions or original design note.

### CAP-06 — Conductor integration
Was Conductor intentionally independent, or was a Capsule adapter planned?

**Evidence needed:** adapter contract or a documented non-goal.

## B. TPC / Drift experiment

### DRIFT-01 — Recover original comparison prompt
Find the exact prompts used for 0%, 5%, and 15%, if they exist.

### DRIFT-02 — Recover transcripts and result ranking
Find original outputs, human evaluations, condition labels, and any winner / tie / inconclusive result.

### DRIFT-03 — Define denominator
What exactly does a Drift percentage measure?

Do not assume token share, branch share, semantic distance, or answer error.

### DRIFT-04 — Operationalize enforcement
How does the prompt or harness make a 5% / 15% condition observably different?

A parameter passed to an LLM is not proof of compliance.

### DRIFT-05 — Separate Drift from expansion/contraction
Compare baseline, Drift-only, expansion-only, and expansion-plus-contraction conditions.

### DRIFT-06 — Define “interesting”
Use separate dimensions such as novelty, relevance, structural value, usefulness, coherence, factual grounding, and traceability.

## C. T2

### T2-01 — Schema status
The State Schema describes a semantic schema, not necessarily a mandatory machine-validated JSON schema.

**Question:** was a machine-readable canonical schema later created?

### T2-02 — ≌C operational criteria
How are correspondence, transferability, incompatibility, residual, and chaos margin actually judged?

### T2-03 — Convergence reproducibility
Can different models or runs apply the same declared convergence criteria with acceptably similar results?

### T2-04 — Results ledger
Which result sections were actually run versus only planned headings?

## D. T3

### T3-01 — Pull Point implementation
What is the minimal state identifier and retrieval contract?

### T3-02 — Drip loss report
Which fields are preserved, transformed, dropped, introduced, or unknown at each step?

### T3-03 — Mirror asymmetry
How are A→B and B→A comparisons recorded separately?

### T3-04 — Trace completeness
Can an operation sequence be replayed or inspected from stored source and target state IDs?

### T3-05 — Analyzer trust
Who creates annotations, how are they sourced, and how are they marked as observed versus inferred?

### T3-06 — Comparison semantics
Should repeated values, order, hierarchy, and event timing be preserved rather than reduced to sets?

### T3-07 — Collatz scope
Ensure experiments remain exploratory visual/structural analysis and are not presented as a proof of the conjecture.

## E. LUMA adoption gates

### LUMA-01 — Concrete requirement
Which LUMA problem, if any, requires one of these mechanisms?

### LUMA-02 — Data boundary
Can the candidate be used without changing Persona Core / Rollindex responsibilities?

### LUMA-03 — Consent and persistence
What prevents a temporary exploratory observation from becoming stable user data?

### LUMA-04 — Testability
What deterministic contract can be tested before a Host API or live model call?

### LUMA-05 — Scope decision
Should a research utility remain a separate tool rather than become part of LUMA's core package?

## Suggested order

1. Recover the original Drift comparison artifacts.
2. Fix or formally disposition the MIN7.1 sequence issue.
3. Define T3's minimal state / operation / trace contract.
4. Decide which ideas are relevant to a concrete LUMA requirement.
5. Only then consider implementation or migration.

## F. Second-pass repository questions

### AXIOM Framework / LRP / DCK
- **AX-DCK-01:** Can an Intent be executed more than once because completion state is not advanced?
- **AX-DCK-02:** What happens if irreversible resource commit fails after Executor success?
- **AX-DCK-03:** Does DCK score actually affect action choice?
- **AX-LRP-01:** Does Evidence hash need to cover source, derived_from, confidence, metadata and timestamp?
- **AX-LRP-02:** How is validation authority / validator version recorded?
- **AX-LRP-03:** Does replay verify every before/after state ID and external dependency?
- **AX-RCP-01:** Is there an executable RCP runtime, beyond the design document?

### CLAY Personalization
- **CP-RT-01:** Does adapter context use real newline characters? `render.py` currently returns a literal backslash+n separator.
- **CP-RT-02:** Which task overlays are actually reachable through mode mapping?
- **CP-DEL-01:** How is Delta reconcile state distinguished from a real host-confirmed activation?
- **CP-SAFE-01:** Which live host component actually enforces the declared Safety Plane?
- **CP-ML-01:** How are shared source dependencies recorded across model outputs?

### Capsule / RoleplayEngine
- **CAP-01:** Can restore accept a snapshot with missing Hash-A keys?
- **CAP-02:** Does gamma_progression failure block commit?
- **CAP-03:** Why does target validation contain `or True`?
- **CAP-04:** What schema/version/sequence constraints apply to snapshots?
- **CAP-05:** Can event/memory tampering or truncation be detected?
- **CAP-06:** Can restore intentionally clear a list to empty?

### IRIS / Emotional models
- **IRIS-01:** Why does Observer omit macro_velocity while Interpreter reads it?
- **IRIS-02:** What sentiment class is used for neutral/unknown input?
- **IRIS-03:** Are compliance lines meant as soft force or hard constraints?
- **HOL-01:** Where is the complete, non-abbreviated Hollowmind core?
- **HOL-02:** Does importance updating work from the default value?
- **EARK-01:** Are simulation conditions paired by independent matched RNG streams?

### Vector / hub systems
- **LDC-01:** Do LatentState and LatentSite contracts agree?
- **LDC-02:** Is residue updated persistently?
- **GNAI-01:** Are unique JAX subkeys used across parameter/state initialization?
- **GNAI-02:** Is the learned graph intentionally dense?
- **HUB-01:** Can hubKernel's Operator name collision break comparisons?
- **HUB-02:** Can purged records be republished and reactivated?
- **HUB-03:** Do journal getters leak mutable internal state?
- **HUB-04:** Does purecore apply dt twice?
- **HUB-05:** Does Numba kernel honor its lag argument?

### C2E Personalization proposal
- **C2E-PE-01:** What concrete failure remains after a qualitative evidence ledger?
- **C2E-PE-02:** What is the canonical User Context owner and deletion propagation rule?
- **C2E-PE-03:** Can any one formal theory improve the baseline enough to justify its overhead?
- **C2E-PE-04:** Can the Host abstain from personalization when no adaptation is useful?

## G. Required cross-system distinctions before adoption

1. Observation is not interpretation.
2. Interpretation is not a fact.
3. Candidate is not accepted state.
4. Reconciliation is not external activation.
5. Hash comparison is not source authentication.
6. Unit test PASS is not live model behavior PASS.
7. Deterministic state update is not byte-identical audit history when timestamps/randomness differ.
8. Human authorization is not automatically a persistence consent policy.
9. Topic locator is not a user preference score.
10. Emotional simulation metric is not a human psychological measurement.

## H. Proposed order for the next technical review

1. Resolve the LUMA-specific meaning of Gamma / Delta using the existing C2E source authority.
2. Identify one concrete LUMA failure that needs evidence lineage or a candidate/commit boundary.
3. Draft only the smallest data contract that handles that failure.
4. Build tests for missing / stale / conflicting / unknown / rejected data before any runtime.
5. Compare against current Host-only behavior.
6. Only after tests show value should an old mechanism be adapted or code migrated.
