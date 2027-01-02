# Recovered Research Lineage Map

**Status:** Non-normative reconstruction  
**Inspection baseline:** Public repository contents inspected on 2027-01-01  
**Purpose:** Preserve relationships without falsely treating every repository as a direct version successor.

## 1. High-level map

The repositories represent several parallel experiments around state, identity constraints, exploration, transformation, and observation.

\`\`\`text
Capsule / AXIOM family
  ├─ Capsule-Roleplay / MIN3
  │    └─ identity constraints + mutable updates + indexes + snapshots
  ├─ Axis-Capsule
  │    └─ layered axes + sealed parent + observation/correction + handoff
  ├─ Instant-Axis
  │    └─ lightweight / transient interface-oriented capsule use
  └─ CapsulehumanMAS
       └─ minimal directional observation + human-triggered snapshots
          └─ Conductor skeleton (ProblemSpec transport; no autonomous judge)

Exploration family
  └─ TPC / TPC1
       ├─ incomplete frame and controlled drift
       ├─ heterogeneous LLM exploration
       └─ drift / expansion / comparison / human inspection
            ↓
          T2
       └─ problem-mediated exploration protocol
            Material → Scale → Drift → ≌C → Hypothesis
            → Diffusion → Convergence → Field / Residual
            ↓
          T3
       └─ Asymmetric Mirror Toybox
            Pull / Drip / Mirror / Difference / Failure / Unknown / Trace
\`\`\`

This is a conceptual map, not a proven Git ancestry graph. Shared vocabulary or similar concepts do not establish direct code inheritance.

## 2. Chronological anchors

| Approximate date | Repository / event | What the chronology supports |
|---|---|---|
| 2026-09-07 to 2026-09-09 | RoleplayEngine / Capsule-Roleplay work | Early roleplay and capsule/runtime separation experiments |
| 2026-09-11 to 2026-09-12 | Axis-Capsule and Instant-Axis activity | Layered capsule and lightweight interface experiments |
| 2026-09-21 | CapsulehumanMAS commits | A later compact capsule + Conductor prototype |
| 2026-10-08 to 2026-10-09 | CHIMERA repository activity | TPC/T2/T3 materials and construction notes consolidated |

Dates are based on the inspected GitHub history and prior repository review. They are chronological anchors only; they do not prove one repository was copied from another.

## 3. Different problem families

### Capsule family

The Capsule family mainly asks:

- What information is immutable?
- What can change during interaction?
- Which changes require human approval?
- How are identity constraints protected?
- How are facts, updates, addresses, and snapshots separated?
- How can a Host LLM use a compact external structure without the capsule claiming to be the Host?

### TPC / T2 / T3 family

The exploration family mainly asks:

- What happens when a problem is transformed before answering?
- Can controlled drift delay premature convergence?
- Can expansion and contraction be made explicit?
- What structures remain comparable across different representations?
- What is lost during compression or representation change?
- Can intermediate states, failures, and unknowns be preserved for later analysis?

These two families can inform one another, but they solve different primary problems. A persona capsule is not an exploration protocol, and an exploration Toybox is not a persona identity store.

## 4. Important boundary

Do not infer that T3 supersedes Capsule, or that CapsulehumanMAS is the final form of Axis-Capsule.

A safer description is:

- Capsule repositories are related experiments with different invariants and trade-offs.
- TPC/T2/T3 are a separate exploration and observation line.
- Some mechanisms may be reusable across families, but their semantics must remain local to the target system.

## 5. Potential shared principles

The following ideas recur in different forms:

1. Keep observation separate from judgment.
2. Avoid silently equating related-but-different states.
3. Preserve provenance and unresolved information.
4. Keep human intervention explicit for consequential commitment.
5. Distinguish a proposed mechanism from a tested mechanism.
6. Prefer inspectable intermediate states over opaque end-to-end claims.

These are candidate design principles, not proof that the implementations are equivalent.

## 6. Open lineage questions

- Which TPC1 revision produced the exact 15% drift template?
- Was the 0% / 5% / 15% comparison executed, and where are the original transcripts?
- Which T2 structures were actually derived from TPC1.5 versus designed later?
- Did T3 originate from observed T2 shortcomings, or was it a parallel conceptual redesign?
- Which Capsule features were intended to be reused by CHIMERA, if any?

Until primary sources answer these questions, preserve them as unknown.

## 7. Additional research families recovered on 2027-01-01

The wider repository set adds several parallel families. They should not be represented as one linear version chain.

### 7.1 AXIOM Framework protocol line

Axiom-Framework contains ACP / PLP Capsule / DCK implementations and specifications, plus LRP reasoning-transition structures and an RCP design document.

This line focuses on:
- integrity boundaries and dual-hash classification;
- canonical serialization and golden vectors;
- typed reasoning primitives and transition histories;
- evidence provenance and derived-from relationships;
- replay / fork / rollback;
- multi-model roles and consensus design.

The LRP implementation is a separate protocol experiment from Capsule min3. Its typed DeltaAction / DeltaKind is not the same meaning as C2E Delta.

### 7.2 CLAY Personalization line

CLAY Personalization v0.4.3 extends the earlier CLAY/Top Mold work into:
- Request Envelope 1.2 and adapter context preparation;
- Gamma resource discovery / resolve / reference handoff;
- Delta snapshot capture / compare / reconcile;
- non-delegable Safety Plane topology;
- multi-model collaboration guidance;
- outcome and iteration review contracts.

Most of these are declarative contracts or in-memory reference modules. The package explicitly excludes persistent user profile storage, autonomous learning, live model orchestration, remote connectors, and live Safety Plane enforcement.

### 7.3 C2E Persona and Personalization proposal line

C2E v0.9-draft keeps Persona Core, Axis, Rollindex, Host responsibilities, and boundary terminology separate. A Personalization Engine proposal and three-theory skeleton were added as non-normative proposals. The v0.2 skeleton recommends a Host-only baseline and a qualitative evidence ledger before adding one formal theory at a time.

### 7.4 Emotional / observation simulation line

IRIS, EmotionalVoidCore, Hollowmind, and EArk explore internal state simulation, observers, interpretation, narrative rendering, re-interpretation, residue, and recovery. These do not establish psychological validity and are not direct concierge runtimes.

### 7.5 Vector / triad / execution-kernel line

VGE, voidCORE, ldc-triad-core, GNAI-Core, hubCUBE, hubKernel, and hubCORE explore difference fields, vector dynamics, solver boundaries, external command control, archives, and delayed state transitions.

These are separate engineering experiments. Their shared mathematical or module vocabulary does not prove shared source lineage or equivalent semantics.

## 8. Expanded relationship rule

The newly inspected repositories do not change the rule in §4: shared names and similar diagrams are not proof of direct inheritance. The correct record is a set of related research families with overlapping design concerns and materially different runtime contracts.
