# Capsule Design Family — Recovered Comparison

**Status:** Non-normative technical summary  
**Scope:** Capsule-Roleplay / MIN3, Axis-Capsule, Instant-Axis, CapsulehumanMAS / MIN7.1, and Conductor.

## 1. Summary comparison

| Design | Main focus | Key structure | Human / Host boundary |
|---|---|---|---|
| Capsule-Roleplay / MIN3 | Preserve identity constraints while allowing controlled mutable updates | Hash-A, Hash-B, Gamma, Delta, IS, pending, Eta | Human approval path exists; Host writes through constrained packets |
| Axis-Capsule | Layered constraint and observation architecture | Axis0–Axis4, Hash-A0, Gamma pins, Delta, Eta, Hash-P | Parent seal constrains child layers; Host handoff is represented as a separate axis |
| Instant-Axis | Lightweight use of an externally defined capsule | Interface / external character reference | A thin use pattern, not a replacement for a full core |
| CapsulehumanMAS / MIN7.1 | Minimal directional observation without scoring or automatic convergence | Hash-A, Observer, State, Observation, Snapshot | Human-triggered snapshots; Observer is explicitly not a judge |
| Conductor | Translate human intent into a constrained problem specification | ProblemSpec, Action, prompt rendering | Transport skeleton; it does not decide correctness or execute a MAS loop |

These are not interchangeable implementations.

## 2. Capsule-Roleplay / MIN3

Source: [Capsule-Roleplay](https://github.com/kishimoto-void/Capsule-Roleplay)

The README and \`axiom_min3.py\` describe a capsule with separated immutable and mutable concerns.

Observed structure:

- Alpha / Beta / facts are treated as immutable core material under Hash-A.
- Gamma is an address structure associated with time, project, and topic.
- Delta represents updates.
- Hash-B is used for integrity of mutable Δ / IS / pending state; it is not the same boundary as Hash-A.
- Eta and \`gate()\` mediate whether writes are rejected, queued for human handling, or permitted.
- Snapshot / restore and ingest paths are present in the implementation.
- Restore does not simply trust every persisted field; closed-word and packet constraints are applied.

Important numeric boundary:

- \`gate()\` returns no write when identity is below \`0.20\`.
- The \`identity\` argument defaults to \`1.0\` in relevant APIs. A caller that omits it therefore does not activate the low-identity block.
- This is a real decision threshold in this implementation, not a display value.

Interpretation: MIN3 is comparatively feature-rich, but its numeric gate depends on how callers populate the identity argument. The default is therefore part of the effective security / policy surface.

## 3. Axis-Capsule

Source: [Axis-Capsule](https://github.com/kishimoto-void/Axis-Capsule)

The architecture is layered:

- **Axis0:** immutable α / β constraint-worldview and Hash-A0.
- **Axis1:** Gamma addressing, index structures, Delta updates, and citation / pin mechanisms.
- **Axis2:** observation and correction behaviour, including Eta-related direction.
- **Axis3:** incomplete frames, analogy, holes, and exploratory construction.
- **Axis4:** an LLM handoff / execution window.
- **Persona:** Hash-P binds persona material to the Axis0 parent boundary.

Source code and README include:
- parent-child integrity checks (child layers rely on the Axis0 parent);
- rules that prevent observation from rewriting or resealing the immutable core;
- finite identity values constrained to a documented range, with NaN / infinity / boolean rejection;
- explicit Gamma pin requirements for certain write and recall operations;
- correction directions such as hold, nudge, pull, and halt.

The \`0.20\` value appears in identity / force-related guards. It should not be interpreted as the same thing as TPC's 15% drift allowance.

Interpretation: Axis-Capsule broadens the capsule from a compact identity/update store into a layered architecture for constraints, observation, analogy, and Host handoff. That increases expressive power but also increases the number of cross-layer invariants that require testing.

## 4. Instant-Axis

Source: [Instant-Axis](https://github.com/kishimoto-void/Instant-Axis)

This repository was reviewed as a lightweight, interface-oriented AXIOM capsule use pattern.

The documented intent is to use an externally located character definition and a minimal interface rather than reproduce the whole capsule core. It should be treated as a transient / thin-wrapper experiment unless a complete lifecycle, disposal mechanism, or stronger persistence contract is demonstrated by the source.

It is not evidence that an external URL automatically provides semantic validation or reliable persona interpretation.

## 5. CapsulehumanMAS / MIN7.1

Source: [CapsulehumanMAS](https://github.com/kishimoto-void/CapsulehumanMAS)

MIN7.1 intentionally removes many forms of numerical judgment.

Its documented rules include:

1. Hash-A is immutable.
2. Observer measures direction; it is not a judge.
3. The directional observation values are \`+≌\`, \`-≌\`, and \`∅\`.
4. \`≌\` is not a score, confidence, distance, similarity, progress, quality, or correctness value.
5. There is no automatic convergence.
6. There is no automatic acceptance.
7. Snapshots are explicitly human-triggered.
8. Recent observations are logging, not accumulated strength.
9. State is kept to text plus direction.
10. Hash-A tampering is detectable.

The code includes a deterministic lexical Observer example. It is explicitly a test implementation, not semantic truth.

The \`RECENT_LIMIT = 5\` value is a log capacity, not a confidence or quality threshold.

## 6. Conductor

Source: [conductor.py](https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/conductor.py) and [Conductor guide](https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/conductorGuide0.1.md)

Conductor defines:
- a small Action vocabulary (expand, contract, verify, question);
- a ProblemSpec carrying action, target, context, constraint, and question;
- prompt rendering for an LLM.

Its role is explicitly limited: transport a human-defined problem to a usable prompt shape, not act as a judge or intelligence engine.

The inspected implementation does not automatically read or mutate a Capsule instance. Its current state is a manually supplied string; no integrated multi-agent execution loop is demonstrated.

## 7. Key design contrast

The most important distinction is not version number but policy stance:

- MIN3 / Axis-Capsule include gates, indexes, update management, and correction machinery.
- MIN7.1 deliberately removes scoring and automatic convergence, leaving directional observation and explicit human commitment.
- Conductor further separates problem framing from evaluation.

This may represent a useful alternative design branch rather than a simple upgrade path.

## 8. What this document does not claim

- No repository is declared the universal or final Capsule.
- Similar names do not establish direct inheritance.
- A defined class does not prove the complete intended behaviour is tested.
- A snapshot mechanism does not by itself prove long-term persistence or trustworthy provenance.
- No Capsule component is approved for LUMA migration by this summary.
