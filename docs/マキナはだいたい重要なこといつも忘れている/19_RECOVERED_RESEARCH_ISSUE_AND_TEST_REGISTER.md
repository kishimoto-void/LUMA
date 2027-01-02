# Recovered Research — Issue / Test Register（2027-01-01）

**状態:** 未実施のテスト提案・ソースレビュー指摘の一覧。  
**ルール:** ここにあるものは検証完了を意味しない。LUMA側で実装・採用する場合は、該当source revisionを再取得してから実施する。

## 1. Severityの意味

- **Critical for adoption:** そのまま採用するとデータ破損・誤commit・再実行・state integrityに関わるため、採用前に必須。
- **High:** 正確性・再現性・責任境界に直接影響する。
- **Medium:** 特定入力条件や保守性に影響する。
- **Research:** 理論や実験の有効性を調べるもので、LUMAの本番要件ではない。

## 2. AXIOM DCK / LRP / RCP

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| AX-DCK-01 | Critical for adoption | Intent completion lifecycleがKernelのtick経路で完結するか不明 | 同一Intentを複数tickし、重複実行を検出 |
| AX-DCK-02 | Critical for adoption | irreversible resourceのcommit失敗が無視され得る | Executor成功後のresource commit failureを注入 |
| AX-DCK-03 | High | decision scoreが実action selectionへ接続されていない可能性 | scoreが分岐にどう影響するかをtrace |
| AX-LRP-01 | High | Evidence content_hashがpayloadのみ対象 | payload以外のmetadata改変を検出するintegrity boundaryを定義 |
| AX-LRP-02 | High | validation_passedがcaller-supplied recordである可能性 | Validator identity/version/outputの連鎖を検証 |
| AX-LRP-03 | High | replayのstate ID chain検査の範囲が未確認 | before/after IDsの欠落・順序逆転・fork不整合 |
| AX-LRP-04 | Medium | deterministic replayとsource availabilityは別 | 外部sourceが消えた場合のreplay statusを確認 |
| AX-RCP-01 | Research | RCPは仕様文書中心 | runtime / round / handoff / disagreement / termination実装を確認 |

## 3. CLAY Personalization v0.4.3

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| CP-RT-01 | High | render.pyがliteral `\\n`をseparatorとしている | real newline renderingをassert |
| CP-RT-02 | Medium | configにはあるがruntime mappingに明示されないtask overlayがある | 全task_mode→domain mappingを検査 |
| CP-GAM-01 | High | Gammaはmetadata only / no authentication | host-side verifierなしにsource trustedとしない |
| CP-GAM-02 | High | revision-guarded pagination | index mutation後のcontinuationがfail closedするか |
| CP-DEL-01 | Critical for adoption | Delta currentはlive active stateではない | reconcile stateとhost activation receiptを別々に検査 |
| CP-DEL-02 | High | competing candidate / stale base | stale event acceptがrejectされるか |
| CP-DEL-03 | High | USER holdは自動解除しない | competitor accepted/rejectedでuser hold保持 |
| CP-SAFE-01 | Critical for adoption | topology validatorはruntime enforcementではない | host permission / safety runtimeと分離して報告 |
| CP-ML-01 | High | shared model/source agreement not independent | source dependency groupsの保持とvote inflationを検出 |
| CP-OL-01 | High | Outcome Learning contract is not autonomous learner | schema passとlive behavior changeを混同しない |

## 4. Capsule / RoleplayEngine

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| CAP-01 | Critical for adoption | restore()はHash-A keyの完全集合を要求しない | 欠落key / extra key / mismatch / reordered characters |
| CAP-02 | High | gamma_progressionをValidation.okが使わない | scene外targetがrejectされるか |
| CAP-03 | High | `event.target in self.chars or True`は常にtrue | target validationとZeta作成を分離 |
| CAP-04 | High | Snapshot schema/versionが不明 | schema compatibility / required fields / unknown fields |
| CAP-05 | High | MemoryBanks / eventsのintegrity chainがない | snapshot tampering / event reorder / truncation |
| CAP-06 | Medium | `or self.world.facts`がempty list restoreを区別しない | empty collection restore semantics |
| CAP-07 | Medium | default_generatorはvoice stock stub | LLM接続テストとstub testを分ける |
| CAP-08 | Medium | SemanticEventの記録とWorld commitは別 | event statusとside effect statusの一致を検査 |

## 5. IRIS / Hollowmind / EArk

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| IRIS-01 | High | Observerがmacro_velocityを返さずInterpreterが参照 | typed output contract test |
| IRIS-02 | High | unknown sentimentがTRUST defaultに入る | neutral / unrecognized input class |
| IRIS-03 | High | CoreComplianceLineがsoft forceである | hard constraintと誤認しない / separate validator |
| HOL-01 | High | Hollowmind public coreがabbreviated | omitted methodの正式実装・commit historyを確認 |
| HOL-02 | High | importance initial 1.0 / max 1.0 | update pathの効果と境界 |
| HOL-03 | High | re-interpretは元tagをin-place変更する可能性 | immutable source + versioned interpretation |
| EARK-01 | Research | simulationの乱数条件比較に共通random stream疑い | matched seeds / separate RNG / paired analysis |
| EARK-02 | High | sourceに省略コメント | full executable sourceの正確なcopy/commit確認 |

## 6. VGE / voidCORE / LDC / GNAI

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| VGE-01 | Research | contradiction / temporary equilibriumは仮説 | operational definitionとfalsifiable testを作成 |
| VOID-01 | High | entropy_rate名称とnormalized determinantの意味差 | metric name / unit / mathematical interpretation |
| VOID-02 | High | NumPy array ownership / alias boundary | mutation / readonly / copy test |
| LDC-01 | Critical for adoption | LatentStateとLatentSiteのattribute mismatch | end-to-end minimal integration test |
| LDC-02 | High | local RNGとglobal random混在 | same seed multi-run reproducibility |
| LDC-03 | High | residue update path不足の可能性 | multi-step residue persistence |
| LDC-04 | Medium | InteractionWire hardcoded tolerance | config value propagation |
| GNAI-01 | High | JAX PRNG base key reuse | distinct subkeys per init/update |
| GNAI-02 | Medium | softplus adjacency makes graph dense | intended graph sparsity vs fully-connected |
| GNAI-03 | Research | one-step execution insufficient evidence | multi-step stability / gradient / convergence |

## 7. hubCUBE / hubKernel / hubCORE

| ID | Severity | Observation | Required test / disposition |
|---|---|---|---|
| CUBE-01 | High | Solver / PhaseState mutability boundary | who can mutate which fields |
| CUBE-02 | Critical for adoption | shallow copy of component objects | mutation after copy isolation |
| CUBE-03 | High | SnapshotManager diff/restore gaps | changed component detection / full restore |
| CUBE-04 | High | external command audit ≠ replay | reconstruct world from command + deltas |
| HK-01 | Critical for adoption | Operator Enum name collision | import/runtime comparison rule test |
| HK-02 | High | purged entity possibly re-added by publish | purge→publish→advance lifecycle |
| HK-03 | High | journal getters may expose mutable state | defensive copy and mutation attempt |
| HK-04 | Medium | wall-clock timestamps vs deterministic replay | same-seed byte-level record comparison |
| HC-01 | High | dt may be applied twice | unit/dimension and dt-scaling test |
| HC-02 | Medium | Numba lag parameter may be ignored | vary argument and inspect delay |
| HC-03 | Medium | random warmup consumes RNG | warmup on/off matched output |
| HC-04 | Research | entropy/residue semantics | model definition and falsifiable metric |

## 8. LUMA adoption-level questions

| ID | Priority | Question |
|---|---|---|
| LUMA-R-01 | High | 具体的にどのPhase 1/2 requirementがこれらの仕組みを必要とするか |
| LUMA-R-02 | High | LUMA Gamma / Deltaの正準定義と既存C2E文書の対応は何か |
| LUMA-R-03 | High | Evidence / Observation / Interpretation / Candidate / Decision / Commitのデータ所有者は誰か |
| LUMA-R-04 | High | durable state updateに必要な承認者・根拠・撤回・訂正・削除方法は何か |
| LUMA-R-05 | High | runtime/adapterを作る具体的なテスト対象は存在するか |
| LUMA-R-06 | Medium | deterministic replayは実際に必要か、または履歴閲覧だけで十分か |
| LUMA-R-07 | Medium | emotional/physics simulationはLUMAの明確な失敗を解決するか |
| LUMA-R-08 | Medium | Multi-LLM orchestrationは単一Host baselineよりどの条件で有効か |
| LUMA-R-09 | Medium | 追加のstate / metadataをcontext cost・maintenance costに見合う形で保持できるか |
| LUMA-R-10 | Medium | 「何もしない」「保留する」「未知のままにする」を明示的な成功状態として扱えるか |

## 9. 優先順位の提案（未承認）

コード移植を始めずに次の順で検査する案:

1. LUMAが必要とするGamma / Deltaの意味と境界を確定する。
2. Observation / Interpretation / Candidate / Commitの最小データ契約を定義するか、不要と判断する。
3. LRPのprovenance / transitionのどれが実要件に効くかを検査する。
4. Capsuleのrestore / commit boundary問題を確認する。
5. CP Gamma/Deltaのどの仕組みが責務を壊さず使えるか検討する。
6. 感情・力学系は、具体的な失敗事例がない限り研究資料のまま置く。

## 10. 完了条件

このregisterの項目を「解決」とする場合、次のいずれかの根拠が必要:

- pinned source revisionを使った再現可能なテスト結果;
- ownerが決定した設計上のnon-goal / rejection record;
- 追加調査で元の指摘が誤りと判明したsource evidence;
- 別の既存文書と重複するため、明確な相互参照へ統合した履歴。

説明だけでテスト済みとしたり、可能性だけでバグ確定としたりしない。
