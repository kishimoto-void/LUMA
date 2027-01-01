# C2E v0.9-draft / Personalization Engine案 / 三理論骨格 — 技術・設計境界調査

**調査日:** 2027-01-01  
**対象コミット:** CLAY `a38a5c322b6b582dea026a4b00f97d85f3a326a9`  
**状態:** 既存仕様・提案・レビュー記録の区別を維持する非規範的調査。

## 1. C2E v0.9-draftの基本的な境界

C2EのREADMEとActive Mapは、v0.9-draftをConceptual Design Draftとして扱っている。構造validatorやsynthetic testが存在しても、live Host behavior validationとは区別する。

主要文書:

- [C2E Active Map](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/C2E_ACTIVE_MAP_2026-12-14.md)
- [C2E Improvement Decisions](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/C2E_IMPROVEMENT_DECISIONS_2026-12-15.md)
- [Design Philosophy](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/C2E_DESIGN_PHILOSOPHY_v0.9-draft.md)
- [Boundary Specification](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/C2E_BOUNDARY_SPECIFICATION_v0.1-draft.md)
- [Cross Axis Personality Model](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/CROSS_AXIS_PERSONALITY_MODEL_v0.3-draft.md)
- [Rollindex Layered Spec](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/docs/ROLLINDEX_LAYERED_SPEC_v0.7-draft.md)

C2Eの設計哲学:

- Persona Coreはidentity / values / motivations / judgement tendencies / stable preferences等の基礎を表す。
- Personality Axisは選択された軸や相互作用を記述する。固定された万能の5軸は要求しない。
- Rollindexは表現・言語・出力の作り方を扱う。
- Host LLMは実質的な知識・推論・tool use・回答生成を担う。
- 責務境界は、必ずしも別プロセス・package・moduleを意味しない。
- 非対称性・未完成性・矛盾・未定義領域を、常に正規化すべき欠陥とは扱わない。

## 2. C2E Boundary Specificationの意義

Boundary Specificationは、responsibility / authority / influence / ownership / handoff / state / capability / constraintを区別するための汎用語彙を提供する。

重要な点:

- responsibilityは「担当すること」であり、authorityの保有とは別。
- influenceがあることは、stateを変更する権限があることと同じではない。
- ownershipとhandoffも別。
- conceptual boundaryは必ずしもphysical module boundaryではない。
- optional analysis supportを必須componentへ昇格させない。
- 分析結果は決定に影響する最小十分量をHostへ返し、全情報台帳を毎回出すことを要求しない。
- verification loopの回数・発火条件を一律に要求せず、具体的失敗に応じて加える。

この文書はLUMA設計にも有効な共通言語候補。ただし、C2E v0.9-draftの設計概念であることを明記して参照する。

## 3. Persona / Axis / Rollindex / Gamma / Delta / Afterglow

### 3.1 Cross Axis Personality Model

- AxisはCharacter-specificに設計できる。
- 数・種類・名前・重みは固定しない。
- Axisの相互作用は非対称でもよい。
- 未定義・決めていない・missing input・unsupported・unknownを区別できる。
- Persona Coreの属性をすべてAxisへ変換する必要はない。
- Topic Interestは現在文脈の注意状態で、stable preferenceやPersona Axisと同一ではない。
- Afterglowは以前の相互作用が残す可能性のある影響の仮説で、永続メモリとして保証されない。

### 3.2 Rollindex

RollindexはAndroid Librarian例の表現リソース。台本でも独立人格生成器でもない。Host content formationが事実・推論を作り、Axis interpretationは設定された軸だけを参照し、Rollindexは言語・表現・deliveryを扱う。

Rollindex内では次を分けている。

- Topic Interest Level: 今どの話題へ注意が向きやすいか。
- Conversation Energy Gear: 表に出る会話のpace / emphasis / momentum。
- Interaction Gear: user/taskへの向き合い方。

これらを固定対応させず、例えば高interestでも簡潔な回答を維持し、敏感な話題ではSoftにできる。

### 3.3 C2EのGamma / Delta

C2Eの定義は:

- **Gamma:** topic / issue / contextをlocateするaddress/index。好みの強さやinterest scoreではない。
- **Delta:** reasoning / interpretation / update history。仮説の検討、accept/reject、発見、interest/preferenceの変化理由などを記録する。

Afterglowとは別であり、DeltaをAfterglow storeや追加Axisとして扱わない。

## 4. Personalization Engine Proposal v0.1-draft

`C2E_PERSONALIZATION_ENGINE_DESIGN_v0.1-draft.md`は、C2E v0.9-draftの採用済み仕様ではなく、独立したfuture-capability proposalである。

設計案の中心:

- Host LLMが自然言語を解釈し、実際の応答を生成する。
- Personalization Engineは明示されたevidence candidateに対して計算・provenance・dependency管理をする。
- canonical User Contextの所有者はHostであり、Engineは競合する永続profileを持たない。
- 数値計算は明示的な理論・前提に基づいて行う。
- 一度の例外で長期仮説を塗り替えない。
- 現在の明示指示は、過去の傾向推定より優先される。

この設計案が意図するのは、personalityを作ることではなく、Hostがユーザーに合わせるときの根拠と不確実性を整理すること。

## 5. 三理論の意味は互換ではない

| 理論 | 対象 | 問い | 出力 |
|---|---|---|---|
| Bayesian | 長期仮説 | 条件付きで仮説はどう更新されるか | prior / likelihoodに依存するposterior |
| Fuzzy | 現在文脈 | 現在状況は定義済み概念にどれくらい適合するか | membership degree |
| Dempster-Shafer | 証拠support / ignorance | どの仮説が支持され、何が未決か | belief / plausibility / uncommitted mass |

注意:

- Bayesian posteriorはmodel assumptionsに依存する。
- Fuzzy membershipはprobabilityでもhidden emotion detectionでもない。
- D-S massは普通の単一confidence scoreではない。
- 三者を一つのscoreに変換しない。
- 数学を使うためにtheory nameだけを貼らない。
- prior / likelihood / frame / membership functionが定義できないなら定性的台帳だけを使う。

## 6. Muse改良版 三理論骨格 v0.2（2026-12-26）

[三理論骨格 v0.2](https://github.com/kishimoto-void/CLAY/blob/a38a5c322b6b582dea026a4b00f97d85f3a326a9/c2e/C2E_PERSONALIZATION_ENGINE_THREE_THEORY_SKELETON_v0.2-draft_MUSE_2026-12-26.md)は、理論を最初から混合しないことを明確化している。

提案される順序:

1. 失敗事例を定める。
2. Host単体のbaselineを測る。
3. theoryなしのqualitative evidence ledgerのみ追加する。
4. 残る問題がある場合だけ、理論を一つずつ追加して比較する。
5. theoryごとの評価を並列で返し、最初から合成しない。
6. パーソナライズ不要なら何も返さないことも成功とする。
7. 質問・採用・無視の判断はHostが行う。
8. 第二personaでも同じ台帳が使えるか、person-specific条件の混入を確認する。

### 6.1 Evidence ledgerの最小核

```yaml
evidence:
  observation: 実際に言われた／起きたこと
  interpretation: Hostの解釈
  provenance: 出所・時点・条件・生成Host条件
  dependency: 言い換え／誘発／同一source依存
  consent_and_status: 推測／利用／保存／共有／派生保持の可否とstatus
  derived_from: 訂正・削除が伝播すべき派生仮説・評価への参照
```

これは提案schemaではなく、v0.2文書が例示する最小核である。全項目をどの処理でも必須化しない。失敗事例に応じて項目を増やす。

### 6.2 v0.2が残す未決定事項

- 台帳だけで防げない具体的失敗
- どの理論が個別追加で効果を持つか
- 数式、閾値、prior、likelihood、membership function、D-S frame
- User Contextの所有者・保存先・同意・削除伝播
- Host差と評価パケットの適切な長さ

## 7. C2E Active Mapのテスト境界

Active Mapは、C2E v0.9-draftのvalidatorが構造・schema・fixture・manifestを検査する一方、Live Host behavior testではないと明示する。

2026-12-28のBoundary Specification追記もdocumentation-only refinementであり、package version 0.9-draftのまま、validator / Live Host testは未再実施と記録されている。

また、Personalization Engine案と三理論骨格はproposal / exploratoryに分類され、C2E canonical specificationを改訂しない。

## 8. CLAY Personalization v0.4.3との関係

CP v0.4.3は、C2EのPersonalization Engine案と同じ機能を実装したものではない。

CP v0.4.3は、主に次のものを持つ:

- request envelope / adapter context preparation
- task overlays
- Gamma metadata index
- Delta snapshot observer
- outcome learning contract and schemas
- multi-model orchestration contract
- safety topology validator

しかし、persistent user profile、autonomous learner、live LLM orchestration、semantic evidence scoring等は未実装。

C2E Personalization Engine proposalは、三理論に基づくユーザー傾向推定の計算系を想定するが、CPのGamma/Deltaはリソース索引・変更観測の責務。両者のGamma/Deltaの意味を一つにまとめない。

## 9. LUMAにとって重要な設計判断

1. Host LLMがどのデータの正準所有者かを明確にする。
2. 原観測と解釈を分ける。
3. 仮説と事実を分ける。
4. 今回の要求と長期傾向を分ける。
5. 数学的な推定を、根拠がある場合だけ使う。
6. 証拠の重複・同一起源・AI誘発を保持する。
7. 何もしない／質問しない／保存しない状態を正常な結果として認める。
8. 永続化と削除は、schemaではなくHostの実際の仕組みとして設計する。
9. 一回の成功やテストだけでlive behavior improvementを主張しない。

## 10. 追加テスト候補

- CPER-01: 一度の短い要求を長期傾向として自動保存しない。
- CPER-02: 同一sourceの言い換えが独立証拠として重複計上されない。
- CPER-03: AIが質問で誘発した回答を、誘発経路なしの独立観測と区別する。
- CPER-04: 現在の明示指示が過去の一般傾向に優先する。
- CPER-05: theoryが適用できない場合、数値を捏造せず定性的状態へ戻る。
- CPER-06: パーソナライズ不要のtaskでEngineが何も返さない。
- CPER-07: User Context更新提案はHost/user confirmationなしでpersistしない。
- CPER-08: corrected/deleted observationから派生仮説へのtraceを確認する。

## 11. 結論

C2EのPersonalization Engine案の最大の価値は、Bayesian / Fuzzy / D-Sを足したことそのものではない。**異なる理論が異なる対象を扱うことを明示し、Hostが持つcanonical context・証拠provenance・同意・削除を分離しようとしたこと**にある。

三理論骨格v0.2の「まず定性的台帳、必要なときだけ一理論ずつ追加、効果がなければ採用しない」は、LUMAの肥大化を避ける手順として特に参考になる。
