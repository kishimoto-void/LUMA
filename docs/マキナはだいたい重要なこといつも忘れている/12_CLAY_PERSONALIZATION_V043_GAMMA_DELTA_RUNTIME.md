# CLAY Personalization v0.4.3 — Runtime / Gamma / Delta / Safety Plane調査

**調査日:** 2027-01-01  
**対象コミット:** `a38a5c322b6b582dea026a4b00f97d85f3a326a9`  
**状態:** 非規範的なソースレビュー。LUMAへの統合・移植を決定しない。  
**検証:** リポジトリ内の過去のテストログを確認。今回の調査ではテストを再実行していない。

## 1. 何が実装され、何が仕様だけなのか

CLAY Personalization v0.4.3は、README上で「LLMの知能や推論能力を増強するものではなく、利用者の情報・目的・好みに合わせて対話や協働の仕方を整える汎用パーソナライゼーション基盤」と説明されている。

READMEとconfigが明示している実装境界:

### 実装済みとして確認できるもの

- Request Envelope 1.2のschema / validator
- deterministic envelope-to-adapter context preparation
- Task overlayの限定的な適用
- Gamma Index / Delta Observerのin-memory reference implementation
- Gamma/Deltaのスキーマ、synthetic fixture、テスト
- module manifest/result schemaとローカルvalidator
- outcome review / iteration checkpointのschemaとsynthetic例
- Safety Plane topology declarationの静的validator

### 未実装と明記されているもの

- ChatGPTや他LLMを呼び出すAPI client
- live model execution / provider orchestration
- persistent user profile database
- autonomous learner / cross-session learning loop
- module auto-loader / execution runtime / sandbox
- remote Gamma connector / persistent Gamma-Delta backend
- actual profile activation runtime
- live event bus / Delta subscriber
- permission enforcement
- semantic truth verifier / calibrated evidence scoring
- live Safety Plane execution engine

したがって、CLAY v0.4.3を「自律学習器」「永続記憶」「複数LLM実行基盤」と説明するのは誤り。現行実装は、構造化契約・ローカル検証・参照モジュール・限定的なcontext preparationが中心。

## 2. Runtimeの実際の処理経路

主なファイル:

- [README](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/README.md)
- [clay_runtime/engine.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/clay_runtime/engine.py)
- [validation.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/clay_runtime/validation.py)
- [render.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/clay_runtime/render.py)
- [config](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/config/clay_personalization.json)

`ClayRuntime.prepare(envelope)` の流れ:

1. Request Envelopeをvalidatorへ渡す。
2. エラーがあれば `INVALID` とエラー配列を返す。
3. readinessが `READY` でなければ、そのreadinessを返し、adapter contextを作らない。
4. task_modeからtask domainを選ぶ。コード上はwork/design → development、verify/chat → general、research → learning、それ以外はgeneral。
5. global dialsをコピーし、選択されたdomain overlayのdial overrideを適用。
6. `render_adapter_context` で、goal・task mode・dials・requirements・constraints・exclusions・assumptions・open questions・conflicts・output contract・verificationをテキストへ整形。
7. `PREPARED` とeffective dials、adapter contextを返す。

この経路は決定論的な参照実装であって、LLMに送信したり、外部APIを呼び出したり、会話行動を強制するものではない。

## 3. Source reviewで見つかった具体的な実装注意点

### 3.1 Adapter contextの改行

`clay_runtime/render.py` の末尾は次のコードになっている。

```python
return "\\n".join(lines)
```

この記述は実際の改行文字ではなく、バックスラッシュ+nの2文字を区切りとして返す。通常の複数行contextを想定するなら `"\n".join(lines)` が意図された形である可能性が高い。

現行のruntime testはgoal文字列の包含などを検査しているが、各行が実際の改行で分離されていることを検査していない。これはソースから確認できる修正候補であり、今回パッケージを編集・修正したものではない。

**追加テスト候補:**

```python
assert "\\n" not in result.adapter_context
assert "\n" in result.adapter_context
assert result.adapter_context.splitlines()[0] == "[CLAY PERSONALIZATION / TASK CONTEXT]"
```

### 3.2 Task domainの対応

README/configにはshoppingなど複数のoverlayが存在する一方、`ClayRuntime.prepare` 内のmode→domain辞書はwork/design/verify/research/chatのみを明示している。shopping等がtask_modeとして渡された場合はgeneralへフォールバックする。overlay定義の存在だけでは、そのoverlayがruntime経由で選択可能とは限らない。

**追加テスト候補:** modeごとの解決先をテーブル駆動で検査し、宣言されているoverlayと到達可能なmodeを一致させる。

## 4. Gamma Index（CLAY Personalization側）

主なファイル:

- [gamma_index/model.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/gamma_index/model.py)
- [gamma_index/index.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/gamma_index/index.py)

このGammaは、**リソースのmetadata index**である。中身のpayloadを取得せず、sourceを認証せず、権限を与えず、profileを実行・activateしない。

### 4.1 データ構造

`GammaEntry`:

- entry_id
- resource_id
- version
- resource_kind
- scope
- content_digest
- source_ref
- source_status
- status
- claims / tags
- created_at

`HoldRecord`:

- hold_id / entry_id
- reason
- open_questions
- preserved_refs
- revisit_trigger
- OPEN / CLOSED
- resolution / resolution_evidence_ref
- opened_at / closed_at

主なstatusはCANDIDATE / AVAILABLE / HELD / RESOLVED / REJECTED / SUPERSEDED。

### 4.2 Phase G1 — Discover

`discover()` は検索候補を返す。

- query / tags / scopeで絞る。
- limitとoffsetを制限する。
- held entriesはデフォルトで除外する。
- index revisionを結果へ含める。
- 2ページ目以降は前ページのrevisionを渡さなければならない。
- indexが変化していればstale pageとして失敗し、ずれたoffsetをそのまま続行しない。
- 結果は安定ソートするが、関連度ランキングではない。

### 4.3 Phase G2 — Resolve

`resolve(entry_id, expected_...)` は正確なentry IDを指定して1候補を解決する。

expected_resource_id / version / digest / scopeを渡した場合、登録値との一致を要求する。HELDやREJECTED / SUPERSEDEDの候補はhandoff対象から除く。曖昧な候補から自動的に勝者を選ばない。

### 4.4 Phase G3 — Handoff

`handoff()` はreference-only envelopeを返す。

`retrieval_authorized=False`、`activation_authorized=False` が固定される。source_statusがFAILEDなら拒否する。source_statusがVERIFIEDであっても、ホスト側のsource authentication / permission / capability / compatibility / safety / approval checkは別途必要。

### 4.5 Hold semantics

Holdはゴミ箱ではなく、「今は解決できない候補を理由・未解決質問・参照とともに保持する」もの。

Holdの解消には明示的なdecision、rationale、evidence referenceが必要。別の候補が追加されたからといって既存のholdを自動解消しない。

## 5. Delta Observer（CLAY Personalization側）

主なファイル:

- [delta_index/observer.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/delta_index/observer.py)

このDeltaは、**resource/profileのversion/state snapshotを比較し、変更候補を保留・照合するobserver**である。現在のlive resourceを変更せず、activation権限も持たない。

### 5.1 データ構造

- `Snapshot`: target_id / version / digest / source_ref / observed_at
- `DeltaObservation`: observation_id / snapshot / captured_at / event_id
- `DeltaEvent`: event_id / target_id / kind / status / prior version/digest/source / candidate version/digest/source / hold reason/source / open_questions / resolution / evidence_ref / reconciled_at

### 5.2 Phase D1 — Capture

`capture()` はsnapshotを検証し、観測記録を追加するだけ。current snapshotは変更せず、change eventもまだ作らない。observation_id再利用時に同一内容ならidempotent、内容が違えばcollisionとして拒否する。

### 5.3 Phase D2 — Compare

`compare()` は最後にreconcileされたcurrent snapshotと観測値を比較し、以下を分類する。

- BASELINE_CANDIDATE: currentがまだない。
- NO_CHANGE: version / digest / source_refが一致。
- CHANGE_CANDIDATE: いずれかが変化。

No-changeはCONFIRMEDとして記録されるが、これをprofile activationや外部システム更新の成功と解釈してはいけない。Deltaが確認するのは自分のcurrent reference snapshotとの一致である。

同一observationのcompareは既存eventを返し、重複eventを生成しない。

### 5.4 Phase D3 — Reconcile

`reconcile()` は ACCEPT_CANDIDATE / REJECT_CANDIDATE / SUPERSEDE_CANDIDATEを受ける。decisionにはrationaleとevidence_refが必要。

ACCEPT時は、eventが記録したprior version / digest / source_refが現在のreconciled snapshotと一致することを確認する。不一致ならSTALE_CANDIDATEとして拒否し、再観測を要求する。

複数候補が競合した場合、一つがacceptされると他候補はSTALE_BASEとして保留される。USER holdは他候補のacceptによって自動解除されない。競合候補がreject / supersedeされた場合、SYSTEM_COMPETITION由来のholdだけは再レビューへ戻せる。

重要: Deltaのcurrentは「最後に明示的に照合された参照snapshot」であり、live activation stateではない。

## 6. Safety Plane

主なファイル:

- [SAFETY_PLANE_BOUNDARY.md](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/SAFETY_PLANE_BOUNDARY.md)
- [safety_plane/contracts.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/safety_plane/contracts.py)
- [safety_plane/topology.py](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/CLAY%20Personalization/safety_plane/topology.py)

守るべき5要素:

- hard_safety_override
- risk_boundary_engine
- recovery_path_engine
- situational_verification
- capability_declaration

設計上はGLOBAL_NON_DELEGABLEであり、Gamma / Delta / task profile / personalization overlayの下流に置かない。DeltaはOBSERVER_ONLYであり、authorize / activate / mutate_active_profile / disable_safetyを持たない。

ただし実装は、Protocol interfaceと静的topology declaration validatorが中心。実際のrisk model、sensor validation、hard stop circuit、host permission sandbox、危険動作を停止するlive controllerは含まれない。**Topology PASSは実動作のSafety PASSではない。**

## 7. Multi-model orchestration / Outcome Learning

CLAYのMulti-Model Orchestration契約は、Coordinator / Analyst / Critic / Researcher / Verifier / Synthesizer等を「権威ランク」ではなく、タスクに対する役割として扱う。

- 同じ資料やpromptを共有するモデル間の一致は独立証拠とは限らない。
- raw vote countを校正済みconfidenceへ変換しない。
- 各subtaskにgoal/input scope/output format/toolsを設定し、call数・depth・retry・latency・costを制限する。
- 失敗branchが無関係なbranchまで無効化しないようにする。
- 未解決の不一致は保持する。

Outcome Learning v1.0は、DeliveryとLearningを分離する。成功/部分/失敗/blocked/aborted/unobservedを区別し、outcome qualityとprocess qualityを別軸にし、原因をObserved factor / Supported inference / Hypothesis / Unknownに分類する。永続的なprofile変更は明示確認が必要。

これらはLLM向け行動契約とrecord schemaであり、自律学習器や永続プロフィールDBではない。

## 8. テスト記録の読み方

リポジトリの `test-results/v0.4.3-audit/UNIT_TEST_LOG.txt` には、268 tests、16.670秒、OKという実行記録が残っている。Topology logにはPASS / violation_count 0 / execution_status NOT_INVOKEDが記録されている。

このログは、当該時点のローカル構造・契約テストの実行記録であり、今回の調査で再実行したものではない。また、live ChatGPTの追従性、永続化、実際の権限執行、実動作の安全性を証明しない。

## 9. LUMAとの名前衝突 — Gamma / Deltaを同一視しない

CLAY PersonalizationのGamma / Deltaは、C2E/LUMA側のGamma / Deltaと責務が違う。

| 系統 | Gamma | Delta |
|---|---|---|
| Capsule min3 | time/project/topicの住所 | 閉じた語の更新 |
| C2E / LUMA | topic/issue/contextの住所・index | reasoning / interpretation / update history |
| CLAY Personalization | resource metadata discover/resolve/handoff | snapshot capture/compare/reconcile |

同じ名前だから統合できるという推論は成立しない。共通点を探すなら、それぞれの責任を壊さず、どの情報を受け渡せるかから検討する。

## 10. LUMAでの候補と非候補

### 参考価値が高い要素

- 候補と利用可能状態を分ける。
- Holdを理由・質問・証拠参照付きで保持する。
- exact ID / version / digest / scopeで候補を解決する。
- compareとcommit/reconcileを分離する。
- stale baseを検出し、古い候補が新しい状態を上書きしないようにする。
- multi-model agreementを独立証拠とみなさない。
- outcome qualityとprocess qualityを分ける。

### そのまま移植してはいけない要素

- CLAY GammaをLUMA Gammaと同一のindexとして置く。
- CLAY Deltaの「profile version reconcile」をLUMA Deltaの「推論履歴」と同じ意味で使用する。
- topology validatorをlive safety mechanismと呼ぶ。
- contract/schema testをlive LLM behavior testと呼ぶ。
- Outcome Learning schemaを自律学習・永続保存システムと呼ぶ。

## 11. 追加テスト候補

1. Adapter contextに本物の改行が出ること。
2. 宣言されたtask overlayすべてが期待通りのtask_modeから到達可能であること。
3. Gamma登録・hold・resolveの競合時にthread-safety / immutable entryが保たれること。
4. Deltaで同一observationの再compareが同じeventを返すこと。
5. Delta stale candidateが必ず拒否されること。
6. Delta USER holdが競合解消で勝手に解除されないこと。
7. Host activation receiptなしにPROFILE_ACTIVATEDを記録できないこと。
8. topology宣言のPASSと、実ホストでのpermission / safety enforcementの結果が混同されないこと。

## 12. 結論

CLAY Personalization v0.4.3は、設計契約だけでなく、Gamma/Deltaのin-memory参照実装と境界テストまで持つ。今回の調査対象では、保留・競合・stale base・明示的reconcileの設計が具体的である。

ただし、永続化・network retrieval・profile activation・host permission・live Safety Planeは未実装。LUMAで参照する際は、**データモデルと境界テストを学び、CLAYのGamma/Delta名称や未実装Runtimeをそのまま持ち込まない**こと。
