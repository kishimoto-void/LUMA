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
