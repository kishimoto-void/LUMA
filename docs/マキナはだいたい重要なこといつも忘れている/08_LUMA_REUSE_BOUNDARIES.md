# LUMA Reuse Boundaries — What May Transfer and What Must Stay Separate

**Status:** Non-normative guidance for future design review  
**Relationship:** Must be read alongside the current LUMA roadmap and Phase 0 inventory.

## 1. Why this boundary document exists

The recovered repositories contain potentially useful concepts, but they were created for different problems and under different assumptions.

LUMA must not absorb those assumptions merely because terminology overlaps.

The current LUMA roadmap explicitly requires source classification before migration and says no runtime, adapter, persistence layer, or other component should be inferred from conceptual documents alone.

## 2. Candidate reuse categories

| Category | Candidate | Initial stance |
|---|---|---|
| Process principle | Observation separate from judgment | Study for compatibility |
| Data principle | Provenance on derived information | Strong candidate for design review |
| State principle | Explicit unknown / unavailable / invalid states | Strong candidate for design review |
| Governance | Human confirmation before durable persona updates | Strong candidate, subject to existing LUMA contracts |
| Audit | Append-only operation / decision trace | Candidate if a concrete requirement exists |
| Testing | Modular deterministic analyzers | Candidate for a test utility, not automatically runtime |
| Exploration | TPC / T2 Drift and Diffusion | Research-only until experimentally justified |
| Analysis | T3 Pull / Drip / Mirror | Research-only until implemented and tested |
| Capsule identity | Hash-A / Hash-B / Hash-A0 family | Reference only until compatibility review |
| Thresholds | 0.20 / 0.15 values | Do not import as LUMA-wide constants |

## 3. LUMA constraints that remain authoritative

Unless the project owner explicitly changes them, retain the current LUMA roadmap boundaries:

- Host LLM remains responsible for substantive reasoning, generation, tools, capabilities, permissions, and platform safety.
- LUMA must not claim an independent Runtime unless one is implemented and separately specified.
- Persona Core and Rollindex retain distinct responsibilities.
- Gamma and Delta must not be collapsed into generic memory or interest scores.
- Temporary conversation context must not silently become a stable persona trait or preference.
- Missing, unavailable, partial, undecided, and unknown information remain distinguishable.
- Structural validation PASS is not proof of live Host behavioural success.
- Test fixtures, planned tests, mock results, and live Host results are different evidence classes.
- Existing G01–G25 gaps are not closed by this research archive.

## 4. Specific non-transfer rules

### Drift is not persona growth

TPC Drift is an exploratory deviation parameter. It must not be treated as a user preference, personality trait, identity feature, or stable memory update.

### T3 correspondence is not persona equivalence

A Mirror or ≌ relation between two outputs does not authorize a merge of persona facts or resource entries.

### Hash names are not interchangeable

Hash-A, Hash-B, Hash-A0, and Hash-P were used in different repositories and for different payload boundaries. Never reuse a name or hash role without an explicit contract.

### Human snapshot is not automatically durable memory

A human-triggered research snapshot and a user-approved persistent persona update are different operations. They need different schemas and consent semantics.

### Analyzer output is not trusted fact

A T3 Analyzer may emit a structural candidate. It must not silently become a trusted persona assertion or a validator verdict.

## 5. Possible integration pattern — only if justified later

A cautious future pattern could be:

\`\`\`text
Host conversation
  ↓
Temporary observation
  ↓
Provenance + uncertainty labeling
  ↓
Candidate persona/resource update
  ↓
Conflict and boundary validation
  ↓
User confirmation where required
  ↓
Commit to the appropriate LUMA resource
\`\`\`

A research-only Drift / T3 tool could sit outside this path and produce candidate annotations, but it must not have write authority over stable persona data by default.

## 6. Required gate before any adoption

Before adopting any recovered mechanism into LUMA, record:

1. Which concrete LUMA requirement it addresses.
2. The source repository and source revision.
3. Whether the candidate is code, schema, prompt, concept, or experimental result.
4. What changes are required to fit LUMA's existing contracts.
5. What new risks or responsibilities it introduces.
6. How it will be tested without claiming more than the evidence supports.
7. Whether the project owner has approved the change.

Until this gate is satisfied, the mechanism remains an archive candidate.

## 7. Additional second-pass non-transfer rules

### 7.1 Gamma / Delta are overloaded names

The following are different concepts and must not be merged by name:
- Capsule Gamma: time/project/topic address.
- C2E/LUMA Gamma: topic/issue/context address/index.
- CLAY Personalization Gamma: resource discover/resolve/reference handoff.
- Capsule Delta: closed-word state update.
- C2E/LUMA Delta: reasoning / interpretation / update history.
- CLAY Personalization Delta: snapshot observe/compare/reconcile.
- LRP PLPDelta: typed transition payload for reasoning-state deltas.

A cross-system adapter may be proposed later, but it must preserve the source and target semantics explicitly.

### 7.2 Evidence record is not a truth engine

LRP Evidence and CLAY evidence schema are record formats. A content hash, source string, confidence value, or evidence_ref does not prove:
- source authenticity;
- independence of two sources;
- semantic correctness;
- authorization to access the referenced content;
- calibration of a confidence value.

### 7.3 Safety topology is not live safety enforcement

CLAY's topology validator checks a declared graph. It does not control a real host's permissions, hardware interlock, external tool execution, or risk engine. Do not reuse its PASS as a safety certification.

### 7.4 Emotional simulation is not user-state measurement

IRIS, EmotionalVoid, Hollowmind, and EArk use simulation variables, heuristic sentiment, geometrical features, attractor/residue state, and narrative mapping. They are not calibrated psychological measures. Do not write their values into stable user facts or Persona Core.

### 7.5 Physics-style kernels are not automatically concierge runtime requirements

VGE, voidCORE, GNAI, hubCORE and hubCUBE are useful mathematical or execution experiments. LUMA should not acquire vector dynamics, JAX, Numba, particle systems, or an emotional physics runtime without a specific validated requirement.

### 7.6 RCP and multi-model consensus are not truth arbitration

A role rotation / reasoner-observer round design does not make outputs independent. Shared prompts, inputs, retrieval, tool results, and correlated model errors must be retained as dependencies.

### 7.7 Snapshot integrity is not complete replay or rollback

Hash-A checks a defined Capsule payload; Hash-B checks a separate mutable payload; RoleplayEngine Hash-A0 checks a saved initial value; DCK dual hash classifies changes; LRP Evidence hashes its payload. They are different contracts. None should be described as generic tamper-proof history without separate evidence.

### 7.8 No direct migration from source review

The second pass found several code-level issues in the old repositories. Therefore, any migration should be from a freshly designed and tested LUMA contract, not from copying the old file and patching it opportunistically.
