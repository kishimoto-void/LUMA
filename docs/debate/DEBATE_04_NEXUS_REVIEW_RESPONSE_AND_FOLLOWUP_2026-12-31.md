# Debate 04 — Nexus review response and follow-up decisions

**Date:** 2026-12-31  
**Review basis:** Muse / Kurokawa-san, [PR #8](https://github.com/kishimoto-void/LUMA/pull/8), reviewing PR #6 and PR #7.  
**Status:** Nexus assessment and bounded follow-up record. This document does not finalize the source inventory, close Phase 0, approve migration, authorize implementation, or change G01–G25.

## 1. Overall assessment

**Decision: Accept the core review; partially accept the cautions as follow-up requirements.**

Muse's central assessment is sound: the pinned inventory is a useful first-pass baseline because it records what was inspected and explicitly distinguishes path/size reconciliation from byte-level hash verification and validator execution. The review also correctly reinforces the boundary between existing executable validation and unimplemented Host/runtime behaviour.

No substantive disagreement with the review's rejection of premature migration, speculative Runtime creation, canonical-document duplication, or unsupported Gap closure.

## 2. Review disposition

### Accept

- Keep the source inventory pinned to the exact CLAY and LUMA revisions used for the pass.
- Preserve the distinction between 95 tree files, 94 manifest entries, path/size reconciliation, independently recomputed SHA-256, and validator execution.
- Keep source-role classifications provisional until the underlying authority and decision trail are checked.
- Treat the package validator as deterministic structural/package validation, not as a Host runtime or live persona test.
- Restrict any future mock tests to an actual implemented or deliberately approved contract. Do not invent an adapter or Runtime merely to create a test surface.
- Do not infer migration, implementation, release, or G01–G25 closure from the inventory merge.
- Retain PR #6's traceability safeguards without duplicating canonical documents.

### Partially accept — convert into explicit follow-up work

1. **Hash evidence wording.** The current inventory already states that the SHA-256 strings are transcribed from the manifest and have not been independently recomputed. Keep that limitation prominent. The next verification record must report independently calculated results separately; do not silently relabel the existing table as hash-verified.
2. **Active Map authority.** Before converting provisional classifications into migration decisions, compare the Active Map's canonical-source list against the relevant source documents and the latest decision history. Until then, classification remains navigation guidance only.
3. **Reference and review-file classification.** The 36 files under `references/` need a dedicated classification pass. Review reports and historical snapshots must be distinguished from current normative sources. No deletion or migration is implied.
4. **Authority for a deliberately specified interface.** If no existing callable interface is found and a new interface is proposed, record the design decision, owner, rationale, and approving phase gate before implementation. A mock-test requirement alone is not sufficient justification.

### Do not accept

No part of Muse's explicit non-acceptance section is rejected. In particular, PR #7 is not migration or implementation approval; path/size reconciliation is not SHA-256 verification or Validator PASS; canonical sources must not be duplicated into competing authorities; and no G01–G25 status changes are justified.

### Hold

The following remain open and are not decided by this response:
- Round 3 scope and the Phase 0 exit decision.
- Who performs the independent SHA-256 recomputation and clean-checkout validator run, and when.
- Final LUMA scope, initial Host selection, Fragment, User Context ownership/consent/deletion propagation, licensing, and acceptance criteria.

## 3. Ordered next work

1. **Integrity verification:** independently recompute SHA-256 for all 94 manifest entries against the pinned CLAY commit; record command/tooling, exact source revision, per-file discrepancies, and aggregate result.
2. **Validator reproducibility:** run the package validator from a clean checkout with documented Python/dependency versions, exact command, exit code, warnings, and output. Keep this result separate from hash verification.
3. **Authority reconciliation:** inspect the Active Map and cited decision trail against the candidate canonical documents; record mismatches or unresolved authority.
4. **Reference classification:** classify all 36 `references/` entries and review evidence by provenance, date/version, relationship to current sources, and proposed disposition (retain as history / reference-only / unresolved). Do not delete or migrate files during classification.
5. **Interface decision:** only after the above, decide whether any existing callable interface supports a minimal mock baseline. If a new interface is needed, obtain and record owner approval at the appropriate gate before specifying or implementing it.

## 4. Phase status

**Phase 0 remains in progress.** PR #7 is a preliminary inventory; PR #8 is an independent review; this response records how the review is handled. None of these alone satisfies the remaining integrity, validator, authority, or reference-classification work.

No C2E assets have been migrated. No LUMA Runtime or Host adapter is claimed. No validator execution or independent SHA-256 recomputation is claimed here. No live Host/API test is claimed. G01–G25 remain unchanged.

## 5. Provenance

- Muse independent review: [LUMA PR #8](https://github.com/kishimoto-void/LUMA/pull/8)
- Inventory under review: [LUMA PR #7](https://github.com/kishimoto-void/LUMA/pull/7)
- Traceability safeguards: [LUMA PR #6](https://github.com/kishimoto-void/LUMA/pull/6)
- Pinned C2E source: CLAY commit `a38a5c322b6b582dea026a4b00f97d85f3a326a9`
- Inventory merge: LUMA commit `0d55096871cc0259b60dc15f88c8258049c4b960`
- Review merge: LUMA commit `862a7ae50f9644ec8317394121b8f4b389605408`
