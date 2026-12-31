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
