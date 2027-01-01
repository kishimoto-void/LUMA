# Cross-Repository Lineage / Terminology Map — 今回の発掘統合ノート

**調査日:** 2027-01-01  
**状態:** 非規範的な横断整理。既存LUMA仕様を上書きしない。  
**目的:** 同じ名前・似た構造を持つ過去実験を誤って統合しないための比較表。

## 1. 調査で確認した系統

今回の発掘対象は、大きく次の系統に分かれる。

### A. Capsule / AXIOM / Roleplay

- Capsule-Prototype
- Capsule-Roleplay
- RoleplayEngine
- Axiom-Framework
- AXIOM DCK / LRP / RCP

主な問い: 不変基準と可変状態の分離、変更の承認、発話と事実の区別、状態遷移の履歴・検証。

### B. CLAY Personalization

- CLAY Personalization v0.4.3
- Gamma Index / Delta Observer
- Safety Plane topology
- Multi-Model Orchestration
- Outcome Learning
- Human–LLM Co-Evolution

主な問い: LLMの知能を変えずに、context preparation・資源索引・変更観測・利用者との協働の境界を整える。

### C. C2E Persona / Personalization Design

- C2E v0.9-draft
- Persona Core
- Cross-Axis Personality Model
- Rollindex
- C2E Personalization Engine proposal
- 三理論骨格v0.2

主な問い: 人格の設計責務と表現責務、ユーザー傾向の仮説管理、未完成性・矛盾・不確実性の扱い。

### D. IRIS / Emotional Dynamics

- IRIS
- EmotionalVoidCore
- VoidForge
- VoidLumina
- Hollowmind
- EArk

主な問い: 内部状態simulation、観測・意味解釈・ナレーション、re-interpretation、residue、checkpoint/recovery。

### E. Vector / Triad / hub Systems

- VGE
- voidCORE
- ldc-triad-core
- GNAI-Core
- hubCUBE
- hubKernel
- hubCORE

主な問い: vector dynamics、state update、force/constraint/solver boundary、external command、journal、delayed event、deterministic transition。

## 2. 「同じ名前」を同じ意味としない

特にGamma / Deltaは複数のコード・文書で異なる意味を持つ。

| System | Gamma | Delta | 注意 |
|---|---|---|---|
| Capsule min3 | time/project/topic address | closed-word update row | Gammaは住所、Deltaはstate change |
| RoleplayEngine | Scene address / current narrative location | scene/world updateの文脈で使うが細部は実装ごとに異なる | Roleplay専用の概念を一般化しない |
| C2E v0.9 | topic/issue/context address/index | reasoning / interpretation / update history | Persona/Hostの責務と関係する |
| CLAY Personalization v0.4.3 | resource metadata discover/resolve/handoff index | snapshot capture/compare/reconcile observer | リソースライフサイクル専用 |
| LRP | Gamma/DeltaではなくContextGraph / PLPDelta / Transition | typed delta actions/kinds | 差分プロトコルでありC2E Deltaではない |

### 2.1 誤った統合例

- CP GammaをLUMA Gammaの実装としてそのまま置く。
- CP Deltaのresource snapshot reconciliationをLUMA Deltaのreasoning historyと呼ぶ。
- Capsule Gammaのtime/project/topicをC2E Gammaのtopic locatorと完全同義とみなす。
- LRP `PLPDelta`をC2E Deltaの履歴概念へ名前だけ合わせて統合する。

### 2.2 正しい比較手順

1. 名前ではなく、入力データと出力データを見る。
2. 状態のownerは誰かを見る。
3. read/write/authorize/activateのどの権限があるかを見る。
4. 履歴を保持するのか、候補を比較するのか、現在値を索引するのかを区別する。
5. source provenanceとcommit条件を確認する。
6. LUMAの具体的要求に対し必要最小の責務だけを選ぶ。

## 3. Hash A / Hash B / Hash-A0の違い

| 名称 | 主な利用文脈 | 対象・注意 |
|---|---|---|
| Capsule Hash-A | min3 / RoleplayEngine | Capsule.Innerのα/β/facts等、限定payload |
| Capsule Hash-B | min3 / BOX | Δ / IS / pending等の可変側 |
| RoleplayEngine Hash-A0 | 初期時点のbaseline hash | 起動時hashと比較してkernel identity保持を監視 |
| AXIOM DCK Dual Hash | v1.6 classification | snapshot/hashの変化分類。単独でsource authenticityを保証しない |
| LRP Evidence content_hash | Evidence payload | payload hash。Evidence全体のsource/metadata/derived_fromまで含めない |
| hubCORE state hashes / journal concepts | hub prototypes | 個別実装のpayloadと再現性を確認する必要 |

同じA/Bという表記だけで、保護範囲・暗号強度・署名・承認意味を統一しない。

## 4. Observation / Interpretation / Decision / Commit

今回の研究群には、似た構造が繰り返し登場する。

| 責務 | 具体例 | どこまで行うか |
|---|---|---|
| Observation | IRIS Observer / CLAY Delta capture / Capsule speech input | 入力・状態・差分を観測する |
| Interpretation | IRIS Resonance / C2E Host interpretation / Hollowmind re-interpret | 意味・仮説を付与する |
| Candidate | Roleplay ProposedEvent / Gamma Candidate / LRP Candidate | 採用前の提案を保持する |
| Validation | C2E L3 / DCK constraint / schema validator | 形式・制約・根拠を検査する |
| Commit / Reconcile | Capsule authorize / CLAY Delta reconcile / AXIOM Commit | 明示条件下で状態を確定する |
| Projection / Rendering | Rollindex / IRIS Narrator / CLAY adapter context | 外部へ見せる表現を作る |

これらは一つの直列パイプラインに必ず並べるべきものではない。C2E Boundary Specの通り、責務が概念的に分かれていることは、必ずしも別moduleや固定実行順序を要求しない。

## 5. 研究群から繰り返し現れた5つの設計課題

### 5.1 原観測と意味づけ

Hollowmind / IRIS / C2E Engine案は、観測と解釈が混ざる危険を繰り返し扱っている。

設計要件候補:
- source payloadを保持する。
- interpretation revisionを別IDで保持する。
- actor/model/version/timeを残す。
- どの観測・別解釈から派生したかを残す。
- 訂正・削除時の派生伝播を考慮する。

### 5.2 不変基準と可変状態

Capsule / AXIOMは、identity / invariantとstate changeを別のintegrity boundaryに置く。

設計要件候補:
- Hashの対象payloadを明示する。
- Hash nameだけで安全保証を主張しない。
- updateをin-placeで基準へ混ぜない。
- 旧stateと新stateの関係を記録する。

### 5.3 Candidateとcommit

Capsule / Gamma / Delta / DCKは、候補状態と採用済み状態を分ける。

設計要件候補:
- candidate stateを保持する。
- validation結果を別フィールドにする。
- explicit actor / rationale / evidence refを記録する。
- stale baseではcommitを拒否する。
- commit successとexternal side effect successを分離する。

### 5.4 State ownership

hubCUBE / hubKernel / LRPは、誰がstateを更新するかを明確にしようとしている。

設計要件候補:
- state updaterを一つにする。
- observerはread-onlyにする。
- journal getterは内部mutable stateを漏らさない。
- copy / snapshot / restoreのdeep semanticsを定義する。

### 5.5 意味的な矛盾と未確定状態

VGE / T2 / C2E / CLAYは、矛盾やunknownを無理に一つの結論へ収束させない方向がある。

設計要件候補:
- unknown / false / unsupported / missing / undecidedを分ける。
- competing hypothesesを保持する。
- source dependenceを記録する。
- unresolvedを保持することをエラーとみなさない。
- 矛盾解消は理由・証拠・権限を必要とする。

## 6. LUMAとの接続点 — いま決めてはいけないこと

LUMAのPhase 0が進行中のため、このarchiveから次の結論を直接導かない。

- LUMA Runtimeが必要だと断定しない。
- Gamma / Deltaの意味を横断的に統合しない。
- Persona Core / Rollindexをruntime componentと決めつけない。
- emotional dynamics engineを追加しない。
- LRPやDCKをそのままLUMAのprotocolへ置き換えない。
- Hash-A / Hash-BをLUMA universal hash contractへしない。
- 多数LLMの合意をtruth / safety verdictにしない。
- 過去のテストログを現行mainのPASSとして扱わない。

## 7. いま優先して参照する資料

| 課題 | 優先資料 |
|---|---|
| 不変基準と可変state | 13 Capsule / RoleplayEngine, 11 AXIOM |
| Evidence provenance / state transition | 11 AXIOM LRP |
| Gamma / Delta hold/reconcile | 12 CLAY Personalization |
| Persona/Expression boundary | 17 C2E |
| Observer / interpretation separation | 14 IRIS |
| State owner / journal / replay | 16 hub systems |
| Contradiction / residual | 15 VGE & 既存CHIMERA資料 |

## 8. LUMAへ渡す前の判断ルール

候補を採用する前に、最低限以下を答える。

1. 具体的にどのLUMA issueを解決するか。
2. 既存のどのLUMA contractに接続するか。
3. 新しいstate ownerやwrite authorityを増やすか。
4. データのsource / time / version / derivationを追跡できるか。
5. 何を保持せず、何をunknownとして残すか。
6. 失敗ケースを再現可能にテストできるか。
7. 追加の計算・コンテキスト・保守コストに見合うか。
8. User / Host / Project Ownerのどの承認を要するか。

## 9. 統合結論

過去の実験群には、LUMAの今後に役立つ考え方が多数ある。ただし、それらは同じ単一システムの部品ではない。

**統合すべきなのは名前やコードではなく、具体的なLUMA要件に対して、どの責務・データ構造・検証条件を再利用するのが最小で正確かという判断の履歴**である。
