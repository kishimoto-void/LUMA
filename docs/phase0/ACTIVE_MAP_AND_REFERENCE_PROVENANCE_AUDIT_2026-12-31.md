# Phase 0 — Active Map and reference provenance audit

**Date:** 2026-12-31  
**Source repository:** `kishimoto-void/CLAY`  
**Pinned source commit:** `a38a5c322b6b582dea026a4b00f97d85f3a326a9`  
**Audit scope:** Active Map, its listed canonical sources and active assets, package validator/test surface, and all 36 files under `c2e/references/`.

**Status:** Read-only source audit. No source files were moved, deleted, promoted, or modified. Classifications below are provisional provenance findings, not migration or deletion approvals.

## 1. Executive findings

1. The Active Map's central source-authority structure is substantially consistent with the pinned tree. Its listed canonical documents, current data assets, schemas, decision record, validator, and test plans exist at the pinned commit.
2. The most important authority distinction is reflected consistently: the Boundary Specification owns generic responsibility terminology; the active Rollindex's `responsibility.declaration` is its element-specific canonical statement; nested `component_contract` is optional elaboration, not a competing source of truth.
3. The package remains a conceptual design draft. The only executable Python source in `c2e/` is `tools/validate_package.py`, a package/structure/schema/fixture/manifest validator. It is not a C2E Runtime or Host-behavior test.
4. All 36 `references/` files can be assigned a defensible provenance category from their paths and the package's Reference Notes / Active Map. They should remain preserved.
5. The Active Map does not yet explicitly index several later non-normative proposal and YAE-specific visual files added to the package tree. This is a navigation-maintenance gap, not evidence that those files are canonical.

## 2. Active Map authority reconciliation

The Active Map identifies the following sources and roles. Each listed file was found in the pinned `c2e/` tree.

| Active Map entry | Observed role / reconciliation |
|---|---|
| `docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md` | Overall design intent, user customization, non-goals, and flexibility. Consistent with architecture-neutral boundaries and no mandatory universal personality model. |
| `docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md` | Generic responsibility, authority, influence, ownership, handoff, state, capability, and constraint vocabulary. Correctly states that a boundary does not imply a separate module or execution step. |
| `docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.2-draft.md` | Shared C2E-specific terminology and certainty classes. Explicitly distinguishes core definitions, working definitions, metaphors, hypotheses, and general technical terms. |
| `docs/CHATGPT_LOADING_AND_BOUNDARY_CONTRACT_v0.8-draft.md` | Host-facing interpretation and loading guidance. Explicitly does not execute code or override Host authority, safety, permissions, or actual capabilities. |
| `docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md` | Character-specific configurable axes. No fixed count or universal axis list; candidate concepts are not automatically configured axes. |
| `docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md` | Android Librarian expression configuration and logical responsibilities. Explicitly not an independent runtime or mandatory physical architecture. |
| `docs/PERSONA_CORE_DEVELOPMENT_v0.5-draft.md` | Persona Core design notes. Current judgment anchors are provisional and the formal Android Librarian axis set is not finalized. |
| `docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.2-draft.md` | Optional explanatory model. Its formulas are not validated laws or required runtime calculations; treating it as a mandatory mechanism would contradict the document's stated scope. |
| `docs/C2E_D2_DECISION_RECORD_2026-12-14.md` | Decision provenance for the generic-vs-element-specific responsibility distinction. Consistent with the current active Rollindex. |

### 2.1 D-2 consistency check

The pinned active Rollindex YAML contains a top-level `responsibility.declaration`. Its declaration identifies the element-specific responsibility of the Rollindex. The D-2 record states that:

- the Boundary Specification is canonical for the generic meaning of responsibility and related concepts;
- `responsibility.declaration` is canonical for the active Rollindex's element-specific statement;
- nested `component_contract` is optional and elaborative, not a second semantic owner.

The Rollindex specification, D-2 record, and active YAML are aligned on this point. This is a document/data consistency finding, not evidence that a Host interprets the contract identically.

### 2.2 Active data and schemas

| Asset | Observed scope |
|---|---|
| `data/Android_Librarian_PersonaCore_TestSeed_v0.6.yaml` | Provisional Test Seed. It explicitly says the identity details and formal axis configuration are not finalized; some status labels are reviewer-provisional, not designer-confirmed. |
| `data/C2E_Android_Librarian_Rollindex_v0.8-draft.yaml` | Active Android Librarian expression-resource data; status remains `design_draft_not_validated`. |
| `schemas/personality_axis_schema_v0.1.json` | Flexible recommended field vocabulary; no universal required fields and custom properties are allowed. |
| `schemas/boundary_contract_record_schema_v0.1.json` | Flexible contract vocabulary; fields are optional and custom properties are allowed. |
| `schemas/rollindex_structural_schema_v0.8.json` | Structural schema for the active Android Librarian Rollindex instance, not a universal C2E architecture mandate. |

The schemas' intended scopes are mutually consistent. The Rollindex schema is deliberately more instance-specific than the generic Axis and Boundary schemas.

## 3. Validator and testability audit

### 3.1 Executable surface

The pinned package tree contains one Python source file: `tools/validate_package.py`. It imports PyYAML and jsonschema and performs checks including:

- required active files and package inventory;
- YAML and JSON parsing;
- active Rollindex and Boundary schema application;
- Axis schema handling where structured Axis objects or fixtures exist;
- selected data invariants and synthetic fixture expectations;
- manifest file count, path coverage, byte sizes, and SHA-256 values;
- warning-only checks for selected incomplete structured records.

Its requirements file specifies:
- `PyYAML>=6.0,<7`
- `jsonschema>=4.18,<5`

A future clean-environment run should record exact Python and dependency versions, commands, exit code, stdout, stderr, and warnings. A Validator PASS would establish only the checks implemented by this script.

### 3.2 Test assets

The package contains a written Test Protocol, synthetic YAML suites/fixtures, and `tests/LIVE_HOST_MINIMAL_TESTS_2026-12-14.md`. The Live Host document labels itself a test plan and explicitly says it has not been executed. Synthetic tests and a test plan are not execution results.

### 3.3 Interface boundary

No shipped general-purpose C2E Runtime, Host adapter API, resource-routing interface, persistence implementation, or state-transition engine was identified in the pinned package. The Validator CLI is an executable tool, not such an interface.

Accordingly, there is currently no grounded basis to create mock Runtime tests by inventing an implementation contract. Future tests should remain limited to the actual Validator CLI or to another interface only after that interface has been explicitly designed and approved.

## 4. Reference provenance inventory — all 36 files

The following categorization accounts for all 36 manifest-listed files under `references/`.

### 4.1 Historical C2E drafts, handovers, and prior test material — 14 files

| Path | Provisional provenance classification |
|---|---|
| `references/Android_Librarian_PersonaCore_TestSeed_v0.2_original.yaml` | Preserved earlier Persona Core Test Seed. |
| `references/C2E_ANDROID_LIBRARIAN_HANDOVER_README_2026-12-02.md` | Historical handover / project-state record. |
| `references/C2E_Android_Librarian_Rollindex_Design_Notes_v0.1-draft.md` | Earlier design notes and derivation history. |
| `references/C2E_Android_Librarian_Rollindex_v0.1-draft.yaml` | Earlier Rollindex data snapshot. |
| `references/C2E_Android_Librarian_Rollindex_v0.2-draft_original.zip` | Preserved prior package archive. |
| `references/C2E_Android_Librarian_Rollindex_v0.3-draft_original.zip` | Preserved prior package archive; Reference Notes identifies this as the exact previous active package snapshot. |
| `references/C2E_Android_Librarian_Rollindex_v0.4-draft_original.zip` | Preserved prior package archive. |
| `references/C2E_Android_Librarian_Rollindex_v0.5-draft_original.zip` | Preserved prior package archive. |
| `references/C2E_Android_Librarian_Rollindex_v0.6-draft_original.zip` | Preserved prior package archive. |
| `references/C2E_Android_Librarian_Rollindex_v0.7-draft_original.zip` | Preserved prior package archive. |
| `references/C2E_Android_Librarian_v0.1_初回会話テスト分析.docx` | Historical conversation-test analysis; evidence of earlier observations, not a current live test result. |
| `references/CHANGELOG_v0.3-draft.md` | Historical change record. |
| `references/HANDOVER_README_2026-12-03.md` | Historical handover / project-state record. |
| `references/HANDOVER_README_2026-12-08.md` | Historical handover / project-state record. |

### 4.2 Independent review evidence — 5 files

| Path | Provisional provenance classification |
|---|---|
| `references/GROK_REVIEW_2026-12-14/00_README.md` | Review package index / provenance. |
| `references/GROK_REVIEW_2026-12-14/01_C2E_現状レビューと改善提案_2026-12-14.md` | External review findings; not a canonical specification. |
| `references/GROK_REVIEW_2026-12-14/02_D2_正本案_component_contract_vs_responsibility.md` | Alternative D-2 proposal; decision evidence, not current authority. |
| `references/GROK_REVIEW_2026-12-14/03_C2E_Active_Map_v0.9_Strict_QA.md` | Review of source-map / package authority; review evidence only. |
| `references/GROK_REVIEW_2026-12-14/04_最小Liveテストケース案_C2E.md` | Proposed Live Host test cases; proposal, not execution results. |

### 4.3 Conceptual / structural references — 2 files

| Path | Provisional provenance classification |
|---|---|
| `references/RCE_Architecture_Roadmap_Rollindex_Design_v0.2_reference.md` | Earlier conceptual and architectural reference material. |
| `references/RCE_Rollindex_Futaba_v0.1_reference.md` | Character-specific structural/expression reference. The current Reference Notes says distinctive dialogue/catchphrases are not imported into the Android Librarian data. |

### 4.4 Provenance guide — 1 file

| Path | Provisional provenance classification |
|---|---|
| `references/REFERENCE_NOTES.md` | Provenance and derivation notes for earlier sources, preserved originals, and synthetic test-data distinctions. |

### 4.5 v0.8 baseline snapshot — 14 files

All files below are preserved as a prior package baseline, not active instructions unless explicitly cited for historical comparison.

| Path | Provisional provenance classification |
|---|---|
| `references/v0.8_baseline/C2E_ROADMAP_2026-12-09.md` | Prior roadmap snapshot. |
| `references/v0.8_baseline/HANDOVER_README_2026-12-09.md` | Prior handover snapshot. |
| `references/v0.8_baseline/README_CHATGPT_START_HERE.md` | Prior Host entry-guide snapshot. |
| `references/v0.8_baseline/VALIDATION_REPORT.txt` | Historical validation record for the prior baseline. |
| `references/v0.8_baseline/data/Android_Librarian_PersonaCore_TestSeed_v0.5.yaml` | Prior Test Seed snapshot. |
| `references/v0.8_baseline/data/C2E_Android_Librarian_Rollindex_v0.7-draft.yaml` | Prior Rollindex snapshot. |
| `references/v0.8_baseline/docs/C2E_DESIGN_PHILOSOPHY_2026-12-09.md` | Prior design-philosophy snapshot. |
| `references/v0.8_baseline/docs/C2E_GLOSSARY_AND_TERMINOLOGY_v0.1-draft.md` | Prior glossary snapshot. |
| `references/v0.8_baseline/docs/CHATGPT_LOADING_AND_LAYER_BOUNDARY_v0.7-draft.md` | Prior Host-loading/boundary snapshot. |
| `references/v0.8_baseline/docs/CROSS_AXIS_PERSONALITY_MODEL_v0.2-draft.md` | Prior axis-model snapshot. |
| `references/v0.8_baseline/docs/PERSONALITY_ENGINEERING_OPTICAL_REFLECTION_MODEL_v0.1-draft.md` | Prior optional optical-model snapshot. |
| `references/v0.8_baseline/docs/PERSONA_CORE_DEVELOPMENT_v0.4-draft.md` | Prior Persona Core development snapshot. |
| `references/v0.8_baseline/docs/ROLLINDEX_LAYERED_SPEC_v0.6-draft.md` | Prior Rollindex specification snapshot. |
| `references/v0.8_baseline/schemas/rollindex_structural_schema.json` | Prior Rollindex schema snapshot. |

**Count check:** 14 historical C2E files + 5 independent-review files + 2 conceptual references + 1 provenance guide + 14 v0.8 baseline files = **36 files**.

## 5. Navigation gaps and recommended follow-up

The Active Map remains useful as a source-authority index, but it does not yet explicitly index several files present in the pinned tree:

- `C2E_PERSONALIZATION_ENGINE_ROADMAP_v0.1-draft.md`
- `docs/C2E_PERSONALIZATION_ENGINE_DESIGN_v0.1-draft.md`
- `C2E_PERSONALIZATION_ENGINE_THREE_THEORY_SKELETON_MUSE_2026-12-25.md`
- `C2E_PERSONALIZATION_ENGINE_THREE_THEORY_SKELETON_v0.2-draft_MUSE_2026-12-26.md`
- `personas/yae/YAE_VISUAL_DESIGN_REFERENCE_2026-12-28.md`
- `personas/yae/assets/YAE_Visual_Standard_Hybrid_AxD.webp`
- `personas/yae/assets/YAE_Visual_Alternate_Lightweight_Interface.webp`

The Personalization Engine design explicitly labels itself an independent, non-normative proposal that does not revise or supersede C2E v0.9. Its roadmap and three-theory skeleton likewise remain proposals / references, not adopted specifications. The YAE files are a separate persona-specific visual/design asset group, not part of the Android Librarian active data set.

**Recommended, not yet applied:** add an Active Map section that identifies these files and their status as (a) non-normative future-capability proposals and (b) YAE-specific persona visual assets. Do not promote them to canonical design sources by listing them. This is a navigation clarification only and does not decide the future adoption of the Personalization Engine or the YAE design.

## 6. Evidence and gate boundaries

- This audit is based on read-only inspection of the pinned GitHub tree and the identified files. It is not a full execution test.
- The SHA-256 execution result is recorded separately in `PHASE0_SHA256_VERIFICATION_REPORT_2026-12-31.md`; its 94-row Codex CSV has not yet been attached for independent row-level audit.
- The clean-environment Validator has not run. The historical Active Map note says structural validation was PASS in a 2026-12-15 working copy but was not rerun after the 2026-12-28 documentation refinement.
- The Live Host pilot remains a plan, not results.
- No LUMA migration, implementation, release, or change to G01–G25 is authorized by this audit.
- All reference classifications are provisional provenance descriptions. No deletion, relocation, canonical promotion, or migration is recommended by classification alone.

**Phase 0 status remains HOLD.** The SHA-256 subtask is reported complete; Validator reproducibility and the remaining Phase Gate decision are separate.
