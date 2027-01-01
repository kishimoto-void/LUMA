# LUMA Research Archive — Recovered Design Notes

**Created:** 2027-01-01  
**Status:** Non-normative research archive / first-pass reconstruction  
**Scope:** Earlier Capsule / AXIOM experiments and the CHIMERA TPC → T2 → T3 research line.

## Purpose

This archive preserves potentially reusable ideas, technical findings, open questions, and experimental intentions recovered from earlier repositories and conversation-based recollection.

It is deliberately separate from LUMA's normative design and implementation baseline.

> **Nothing in this archive is automatically an approved LUMA requirement, architecture decision, migration target, or implementation claim.**

The archive is intended to prevent useful ideas from being lost while LUMA's own scope and testable baseline remain evidence-led.

## Reading map

| Document | Purpose |
|---|---|
| [01 — Lineage map](01_RESEARCH_LINEAGE_MAP.md) | Chronological and conceptual relationship between the repositories |
| [02 — Capsule designs](02_CAPSULE_DESIGN_FAMILY.md) | Comparison of MIN3, Axis-Capsule, Instant-Axis, and CapsulehumanMAS |
| [03 — Capsule technical findings](03_CAPSULE_TECHNICAL_FINDINGS.md) | Concrete implementation boundaries, bugs, and unresolved risks |
| [04 — CHIMERA overview](04_CHIMERA_TPC_T2_T3_OVERVIEW.md) | TPC, T2, and T3 concepts and their differences |
| [05 — Drift-rate experiment](05_DRIFT_RATE_EXPERIMENT_RECOVERY.md) | Reconstructed 0% / 5% / 15% experiment and evidence limits |
| [06 — T3 implementation gap](06_T3_DESIGN_IMPLEMENTATION_GAP.md) | T3 design versus the currently visible Python core |
| [07 — Reusable mechanisms](07_REUSABLE_MECHANISMS.md) | Candidate mechanisms worth considering elsewhere |
| [08 — LUMA boundaries](08_LUMA_REUSE_BOUNDARIES.md) | What may or may not transfer into LUMA |
| [09 — Open questions and backlog](09_OPEN_QUESTIONS_AND_TEST_BACKLOG.md) | Questions that must be answered before reuse or implementation |
| [10 — Source register](10_SOURCE_REGISTER.md) | Repository and document references |

## Evidence labels

This archive uses the following labels:

- **Source-confirmed:** directly supported by a file or implementation inspected in the cited repository.
- **Conversation recollection:** recovered from the project owner's recollection; not independently confirmed by a surviving experiment record.
- **Inference:** a plausible interpretation of multiple sources, but not an explicit source statement.
- **Proposal:** a suggested next step, not an existing design or implementation.
- **Unknown:** the source material does not currently settle the question.

These labels must not be collapsed. In particular, an experimental template is not an executed experiment, and a data field is not proof that the associated behaviour is implemented.

## Relationship to LUMA Phase 0

LUMA's current roadmap requires source-baseline work and explicit classification before migrating prior assets. This archive follows that principle:

1. preserve original project names and source links;
2. keep reconstructed notes distinct from original source files;
3. do not silently import old components into LUMA's architecture;
4. do not convert an old proposal into a current LUMA requirement;
5. retain uncertainty and conflicting interpretations.

The archive does not replace the existing LUMA roadmap, source inventory, or Phase 0 evidence records.

## Maintenance rule

When a source repository is re-examined, update the relevant note with:
- repository revision or inspection date;
- exact file path;
- what changed in the interpretation;
- whether the claim is source-confirmed, recollection, inference, or proposal.

Do not rewrite historical uncertainty as certainty merely because a later design adopts a similar idea.

## Second research pass — expanded archive (2027-01-01)

The second pass expands this archive beyond the initial Capsule / CHIMERA material. It records AXIOM Framework protocols, CLAY Personalization, C2E's personalization proposal, RoleplayEngine, IRIS and emotional-dynamics experiments, and hub/vector systems.

| Document | Purpose |
|---|---|
| [11 — AXIOM Framework DCK / LRP / RCP](11_AXIOM_FRAMEWORK_DCK_LRP_RCP_TECHNICAL_REVIEW.md) | Dual Hash classification, DCK execution-control gaps, LRP evidence/transition/replay model, RCP design-only status |
| [12 — CLAY Personalization v0.4.3](12_CLAY_PERSONALIZATION_V043_GAMMA_DELTA_RUNTIME.md) | Concrete runtime path, Gamma/Delta algorithms, Safety Plane boundaries, code-level findings |
| [13 — Capsule / RoleplayEngine deep dive](13_CAPSULE_ROLEPLAYENGINE_TECHNICAL_DEEP_DIVE.md) | Capsule data boundaries, Scene/Event/Zeta, commit rules, restore and validation defects |
| [14 — IRIS / EmotionalVoid / Hollowmind / EArk](14_IRIS_EMOTIONALVOID_HOLLOWMIND_EARK_RESEARCH.md) | Observer/interpreter split, concrete field mismatch, sentiment bias, re-interpretation, residue and recovery experiments |
| [15 — Vector / Triad / GNAI](15_VECTOR_TRIAD_LDC_GNAI_RESEARCH.md) | VGE hypotheses, voidCORE equations, LDC interface/RNG gaps, GNAI PRNG and graph attention |
| [16 — hub systems](16_HUBCUBE_HUBKERNEL_HUBCORE_SYSTEM_REVIEW.md) | Force/Constraint/Solver, kernel command boundary, journal issues, purecore and delayed events |
| [17 — C2E Personalization Engine](17_C2E_PERSONALIZATION_ENGINE_THREE_THEORY_AND_BOUNDARY.md) | C2E boundaries, Persona/Axis/Rollindex, Bayesian/Fuzzy/D-S proposal, v0.2 validation sequence |
| [18 — Cross-repository mapping](18_CROSS_REPOSITORY_LINEAGE_TERMINOLOGY_AND_MAPPING.md) | Research families, Gamma/Delta naming collisions, Hash distinctions, responsibility mapping |
| [19 — Issue and test register](19_RECOVERED_RESEARCH_ISSUE_AND_TEST_REGISTER.md) | Concrete source findings and proposed validation work across repositories |

## Source and verification precision

The second-pass technical notes record the exact main commit observed for each inspected repository where available. Code-level issues are labelled as static source-review findings, not runtime reproductions. Historical test logs are reported as records found in repositories; they were not rerun during this archive update.

Several repositories contain design docs, partial implementations, stubs, and experimental scripts side by side. Do not infer that a documented responsibility has a working runtime merely because a class, schema, README section, or test fixture exists.

The new documents deliberately retain concrete paths, fields, functions, formulas, branches, and known defects. They are research records, not normative LUMA architecture.
