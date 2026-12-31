# Phase 0 — SHA-256 verification report

**Date:** 2026-12-31  
**Source repository:** `kishimoto-void/CLAY`  
**Pinned source commit:** `a38a5c322b6b582dea026a4b00f97d85f3a326a9`  
**Manifest:** `c2e/manifest.json`  
**Manifest SHA-256 (reported):** `881a62e301532b77330070ccad1179b60fe3cc5f144dba7b004e882da14aa28f`  
**Execution method:** GitHub connector retrieval, byte-preserving Base64 decoding, PowerShell `Get-FileHash -Algorithm SHA256`  
**Executor:** Codex (execution report supplied by the project owner)

## 1. Result

Codex reports that all 94 manifest-listed files were retrieved from the pinned commit, saved as original byte sequences, and compared against both the manifest byte sizes and SHA-256 values.

| Result | Count |
|---|---:|
| PASS | **94** |
| MISMATCH | 0 |
| MISSING | 0 |
| UNAVAILABLE | 0 |
| INVALID | 0 |
| Size mismatches | 0 |
| SHA-256 mismatches | 0 |

The previous 10 files were retrieved and recalculated again as part of this full run. All 10 remained PASS. ZIP files, including the 4.75 MB archive, were also retrieved and verified.

## 2. Execution notes

- Source retrieval used the exact pinned commit `a38a5c322b6b582dea026a4b00f97d85f3a326a9`, not the mutable default branch.
- Base64 payloads were decoded to bytes before hashing. No text decoding, character-set conversion, newline normalization, or recompression was applied to the hash inputs.
- Four paths with Japanese characters initially encountered temporary-name mismatches during staging. Codex reports that these files were reacquired using ASCII staging names and recalculated; the final CSV records PASS for all four.
- The command used for content hashing was PowerShell `Get-FileHash -Algorithm SHA256`.
- The run did not modify CLAY source files or create a PR in CLAY.
- The SHA run did not use Python.

## 3. Evidence artifact and review boundary

Codex reports that a CSV containing all 94 paths, manifest sizes, actual sizes, manifest hashes, calculated hashes, and per-file verdicts was created as:

`luma_phase0_sha256_2026-12-31.csv`

The CSV was produced in the Codex user's local output directory and has not been attached to this repository in this change. Therefore:

- This report records the **Codex-reported execution result**.
- Nexus has confirmed the pinned source commit and manifest inventory through GitHub, but has **not independently inspected the 94-row CSV or repeated all 94 PowerShell calculations**.
- The CSV should be attached or committed as an evidence artifact before treating this report as independently row-audited.

This limitation does not change the reported execution result; it defines the current evidence provenance and review boundary.

## 4. What this result establishes

Subject to the execution evidence above, the run establishes byte-level agreement between the 94 files retrieved from the pinned CLAY commit and the sizes/SHA-256 values recorded in that commit's manifest.

It does **not** establish:
- that the manifest itself is an independently trusted external authority;
- that the package Validator has passed;
- that C2E has a working Runtime, API, persistence layer, or Host adapter;
- that a Host LLM exhibits the intended persona behavior;
- that Live Host tests or G01–G25 have passed.

## 5. Remaining verification

- **SHA-256 subtask:** Codex-reported PASS, 94/94.
- **CSV evidence review:** pending attachment or repository evidence publication and row-level review.
- **Clean-environment Validator:** NOT RUN. Python was unavailable in the Codex Windows environment. The required dependencies remain `PyYAML>=6.0,<7` and `jsonschema>=4.18,<5`.
- **Phase 0 overall:** remains **HOLD** until the remaining evidence and gate review are complete.

A successful SHA-256 comparison is an integrity result, not a Phase 0 exit decision.
