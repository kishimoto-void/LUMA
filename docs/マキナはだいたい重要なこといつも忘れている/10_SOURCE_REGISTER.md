# Source Register — Recovered Research Archive

**Inspection date:** 2027-01-01  
**Purpose:** Link claims in this archive back to source repositories and source files.

This is a navigation register, not a complete SHA-pinned forensic inventory. Repository default branches may change. For strict reproduction, record the exact commit SHA and file hash at the time of reinspection.

## 1. Capsule family

### Capsule-Roleplay / MIN3
- Repository: https://github.com/kishimoto-void/Capsule-Roleplay
- README: https://github.com/kishimoto-void/Capsule-Roleplay/blob/main/README.md
- Core implementation: https://github.com/kishimoto-void/Capsule-Roleplay/blob/main/axiom_min3.py

### Axis-Capsule
- Repository: https://github.com/kishimoto-void/Axis-Capsule
- README: https://github.com/kishimoto-void/Axis-Capsule/blob/main/README.md
- Core implementation: https://github.com/kishimoto-void/Axis-Capsule/blob/main/axiom_axis.py

### Instant-Axis
- Repository: https://github.com/kishimoto-void/Instant-Axis
- README: https://github.com/kishimoto-void/Instant-Axis/blob/main/README.md

### CapsulehumanMAS
- Repository: https://github.com/kishimoto-void/CapsulehumanMAS
- MIN7.1 implementation: https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/capsule_min7_1.py
- Conductor implementation: https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/conductor.py
- Conductor guide: https://github.com/kishimoto-void/CapsulehumanMAS/blob/main/conductorGuide0.1.md

## 2. CHIMERA / TPC / T2 / T3

- Repository: https://github.com/kishimoto-void/chimera
- TPC overview: https://github.com/kishimoto-void/chimera/blob/main/Tpc/README.md
- TPC convergence template: https://github.com/kishimoto-void/chimera/blob/main/Tpc/Convergence%20Inference%20Template
- TPC Plus15 template: https://github.com/kishimoto-void/chimera/blob/main/Tpc/Plus15Template
- TPC MAS prompt: https://github.com/kishimoto-void/chimera/blob/main/Tpc/Tpc1MASprompt
- T2 overview: https://github.com/kishimoto-void/chimera/blob/main/t2/README.md
- T2 State Schema: https://github.com/kishimoto-void/chimera/blob/main/t2/T2%20State%20Schema.md
- T2 Execution: https://github.com/kishimoto-void/chimera/blob/main/t2/T2_EXECUTION.md
- T2 experiment protocol: https://github.com/kishimoto-void/chimera/blob/main/t2/T2_EXPERIMENT_PROTOCOL.md
- T2 results ledger: https://github.com/kishimoto-void/chimera/blob/main/t2/T2_RESULTS.md
- T3 construction process: https://github.com/kishimoto-void/chimera/blob/main/TPC1%E3%81%A8t2%E3%82%92%E4%BD%BF%E3%81%84t3%E3%82%92%E4%BD%9C%E6%88%90%E3%81%99%E3%82%8B%E9%81%8E%E7%A8%8B.md
- T3 experimental README: https://github.com/kishimoto-void/chimera/blob/main/t3%E5%AE%9F%E9%A8%93%E7%94%A8/README.md
- T3 Python core: https://github.com/kishimoto-void/chimera/blob/main/t3%E5%AE%9F%E9%A8%93%E7%94%A8/%E3%82%B3%E3%82%A2.py
- T3 beta design: https://github.com/kishimoto-void/chimera/blob/main/t3/t3%CE%B2

## 3. LUMA current boundary documents

- LUMA repository: https://github.com/kishimoto-void/LUMA
- Current README: https://github.com/kishimoto-void/LUMA/blob/main/README.md
- Roadmap / source inventory plan: https://github.com/kishimoto-void/LUMA/blob/main/docs/LUMA_ROADMAP_AND_SOURCE_INVENTORY_PLAN_v0.1-draft.md
- Phase 0 Round 2 inventory: https://github.com/kishimoto-void/LUMA/blob/main/docs/SOURCE_INVENTORY_ROUND2_PHASE0.md

## 4. Evidence limitations

- Some repository content was reviewed from the default branch, not a commit-pinned snapshot.
- The 0% / 5% / 15% Drift competition is recorded here as project-owner recollection; the inspected T2 results ledger does not contain a completed ranking.
- The T3 Python core was inspected as source, but this archive does not claim that its tests were executed in a clean runtime.
- The Capsule technical issues recorded here are static source-review findings. They should be rechecked against pinned commits before any implementation changes.

## 5. Second-pass source repositories and pinned revisions

The following commits are the default-branch HEADs observed on 2027-01-01. They pin the repository state inspected for documents 11–18. A pinned commit identifies the source tree inspected; it does not mean every file was fully tested.

| Repository | Observed main commit | Research note |
|---|---|---|
| `Axiom-Framework` | `78378eab5ef7ee56b3a2f266402b22e9db3ba5ed` | [11](11_AXIOM_FRAMEWORK_DCK_LRP_RCP_TECHNICAL_REVIEW.md) |
| `CLAY` | `a38a5c322b6b582dea026a4b00f97d85f3a326a9` | [12](12_CLAY_PERSONALIZATION_V043_GAMMA_DELTA_RUNTIME.md), [17](17_C2E_PERSONALIZATION_ENGINE_THREE_THEORY_AND_BOUNDARY.md) |
| `Capsule-Prototype` | `360792bec43a0a4b1035e4ba996c60df182a3147` | [13](13_CAPSULE_ROLEPLAYENGINE_TECHNICAL_DEEP_DIVE.md) |
| `Capsule-Roleplay` | `efd876b000926b61a7a6ac06a1047c0972ed5e60` | [13](13_CAPSULE_ROLEPLAYENGINE_TECHNICAL_DEEP_DIVE.md) |
| `RoleplayEngine` | `723219611537b30a646ff422aa78769e5cdbbc14` | [13](13_CAPSULE_ROLEPLAYENGINE_TECHNICAL_DEEP_DIVE.md) |
| `IRIS` | `b9e3da82b970bfc937d9379fff2faddb06d311e5` | [14](14_IRIS_EMOTIONALVOID_HOLLOWMIND_EARK_RESEARCH.md) |
| `EmotionalVoidCore` | `88b13c3fe80e6a78248443da7984116013d49b9d` | [14](14_IRIS_EMOTIONALVOID_HOLLOWMIND_EARK_RESEARCH.md) |
| `hollowmind-grokko` | `0c7fa606caa1b86ae48cc1c6379ff651727af55d` | [14](14_IRIS_EMOTIONALVOID_HOLLOWMIND_EARK_RESEARCH.md) |
| `EArk-Emotional-Integrated` | `17c7863ca844379b3c6c2be75f51543b928e2e8f` | [14](14_IRIS_EMOTIONALVOID_HOLLOWMIND_EARK_RESEARCH.md) |
| `vge-vector-genesis-engine` | `abf3cfac5a133671045119574de81f336e8dcab8` | [15](15_VECTOR_TRIAD_LDC_GNAI_RESEARCH.md) |
| `voidCORE` | `f41a86a60aecf09e01f47e74a5b14bd1f8af055a` | [15](15_VECTOR_TRIAD_LDC_GNAI_RESEARCH.md) |
| `ldc-triad-core` | `aa84a0cef039330ce65e56da7eb7a5b6b0cc095e` | [15](15_VECTOR_TRIAD_LDC_GNAI_RESEARCH.md) |
| `GNAI-Core` | `a38a5bbe57752d24b804bf7df66a8faf03968f9d` | [15](15_VECTOR_TRIAD_LDC_GNAI_RESEARCH.md) |
| `hubCUBE` | `5889b7dedec90643933a21969c2b7327641ef906` | [16](16_HUBCUBE_HUBKERNEL_HUBCORE_SYSTEM_REVIEW.md) |
| `hubKernel` | `06bb04db49b644ba09c3dbc20bc0b5b263c3225f` | [16](16_HUBCUBE_HUBKERNEL_HUBCORE_SYSTEM_REVIEW.md) |
| `hubCORE` | `9df2051de3a830416cabc708d03a3bf2aa1960fe` | [16](16_HUBCUBE_HUBKERNEL_HUBCORE_SYSTEM_REVIEW.md) |

### 5.1 AXIOM Framework paths

- [POLICY.md](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/POLICY.md)
- [LRP implementation](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.5/lrp/src/lib.rs)
- [DCK Dual Hash](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/dck/src/dual_hash.rs)
- [DCK Kernel](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/dck/src/kernel.rs)
- [RCP design](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/Round%20Consensus%20Protocol%20(RCP)%20%E2%80%94%20Design.md)

### 5.2 CLAY Personalization paths

- [README](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/README.md)
- [Runtime engine](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/clay_runtime/engine.py)
- [Adapter renderer](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/clay_runtime/render.py)
- [Gamma model](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/gamma_index/model.py)
- [Gamma index](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/gamma_index/index.py)
- [Delta observer](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/delta_index/observer.py)
- [Safety topology](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/safety_plane/topology.py)
- [Outcome Learning](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/OUTCOME_LEARNING.md)
- [Multi-Model Orchestration](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/MULTI_MODEL_ORCHESTRATION.md)

### 5.3 C2E proposal paths

- [C2E Active Map](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/C2E_ACTIVE_MAP_2026-12-14.md)
- [C2E Design Philosophy](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md)
- [C2E Boundary Specification](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md)
- [Cross-Axis Personality Model](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md)
- [Rollindex](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md)
- [Personalization Engine proposal](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/C2E_PERSONALIZATION_ENGINE_DESIGN_v0.1-draft.md)
- [Three-theory skeleton v0.2](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/C2E_PERSONALIZATION_ENGINE_THREE_THEORY_SKELETON_v0.2-draft_MUSE_2026-12-26.md)

## 6. LUMA archive branch and source status

These notes are being added to the open research-archive PR branch, not directly to LUMA main. The archive remains non-normative. Source revisions above describe the inspected repositories; this LUMA archive commit is a separate documentation update.
