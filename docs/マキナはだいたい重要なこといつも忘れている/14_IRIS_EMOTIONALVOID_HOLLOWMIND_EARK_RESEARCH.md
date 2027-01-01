# IRIS / EmotionalVoidCore / Hollowmind / EArk — 感情・状態モデル調査

**調査日:** 2027-01-01  
**状態:** 非規範的な研究記録。心理学的妥当性やLUMAへの採用を主張しない。  
**検証方式:** 公開ソースとREADMEの静的読解。今回、数値実験や単体テストは実行していない。

## 1. 対象リポジトリと固定点

| Repository | main commit |
|---|---|
| IRIS | `b9e3da82b970bfc937d9379fff2faddb06d311e5` |
| EmotionalVoidCore | `88b13c3fe80e6a78248443da7984116013d49b9d` |
| hollowmind-grokko | `0c7fa606caa1b86ae48cc1c6379ff651727af55d` |
| EArk-Emotional-Integrated | `17c7863ca844379b3c6c2be75f51543b928e2e8f` |

主なファイル:

- [IRIS README](https://github.com/kishimoto-void/IRIS/blob/b9e3da82b970bfc937d9379fff2faddb06d311e5/README.md)
- [IRIS engine](https://github.com/kishimoto-void/IRIS/blob/b9e3da82b970bfc937d9379fff2faddb06d311e5/void_iris_roleplay_engine.py)
- [Hollowmind README](https://github.com/kishimoto-void/hollowmind-grokko/blob/0c7fa606caa1b86ae48cc1c6379ff651727af55d/README.md)
- [EmotionalVoidCore](https://github.com/kishimoto-void/EmotionalVoidCore)
- [VoidForge source](https://github.com/kishimoto-void/EmotionalVoidCore/blob/88b13c3fe80e6a78248443da7984116013d49b9d/series/VoidForge.py)
- [VoidLumina v6.0](https://github.com/kishimoto-void/EmotionalVoidCore/tree/88b13c3fe80e6a78248443da7984116013d49b9d/%F0%9F%8C%8C%20VoidLumina%20v6.0)
- [EArk v0.3](https://github.com/kishimoto-void/EArk-Emotional-Integrated/blob/17c7863ca844379b3c6c2be75f51543b928e2e8f/EArk_Emotional_Integrated_v0.3.py)

## 2. IRIS — Observer / Resonance / Narratorの分離

IRIS READMEは、LLMへ人格状態を丸ごと委ねるのではなく、プログラム側で状態を更新し、観測・解釈・ナレーションへ渡す構造を説明している。

`void_iris_roleplay_engine.py`で確認できる主要クラス:

- `VoidSwarmFluidCore`: particle / position / velocity / force / attractor / ghost等の内部状態更新
- `ObserverFluidLayer`: core状態を読み取り、観測値を辞書として返す
- `IRISResonanceLayer`: Observer出力とcore状態を解釈し、emotional climate / narrative hints等を作る
- `IRISRoleplayNarrator`: 解釈結果を劇的描写・roleplay promptに変換
- `VoidIRISRoleplayEngine`: 入力から各層を順に呼び出す外側の制御

概念的な処理経路:

```text
User input
  -> TextSentimentParser
  -> VoidSwarmFluidCore.step()
  -> ObserverFluidLayer.analyze_fluid()
  -> IRISResonanceLayer.interpret()
  -> IRISRoleplayNarrator
  -> roleplay prompt / dramatic text
```

これは「状態を更新する責務」と「状態を観測する責務」と「観測結果へ意味を与える責務」を分ける設計例として参照価値がある。

## 3. IRISの具体的な観測・解釈構造

### 3.1 Coreの出力

Coreのstep処理はmacro_position、macro_velocity、macro_acceleration、target_v_t、friction_loss、transition、repulsion metrics、stagnation factors、breakthrough readinessなどを返す。

### 3.2 Observerの出力

ObserverFluidLayer.analyze_fluid()は以下を返す。

- internal_conflict（position varianceの合計）
- stagnation_score / stagnation_factors
- breakthrough_active / breakthrough_type / breakthrough_readiness
- energies
- affinity_score
- macro_position
- ghosts_count / ghost_influence
- centroid_aff / centroid_anx / centroid_drv

**macro_velocityはObserverの返却dictに含まれていない。**

### 3.3 確認された接続不整合

IRISResonanceLayer.interpret()は、`analysis.get("macro_velocity", np.zeros(6))`を使用してemotional_inertiaを計算する。だが、ObserverFluidLayerの返却dictにはmacro_velocityが存在しない。

このため、通常のObserver出力を渡した場合、`analysis.get`は既定のゼロベクトルを返し、emotional_inertiaはゼロになる。従って次の分岐は実質的に常に「感情の流れが弱く、停滞気味」へ寄る。

これは概念上の問題ではなく、辞書キーの受け渡し不整合としてソースから確認できる。

### 3.4 入力sentimentのdefault bias

`process_user_input()`は、入力文に「好き / 大好き / 甘え」「嫌い / ムカつく / 冷たい」「退屈 / つまらない / どうでも」が含まれない場合、sentimentをTRUSTに設定する。

つまりneutralや上記カテゴリ外の通常文が、明示的な中立状態ではなくTRUST経路へ流れる。会話の自然言語分類器としては語彙依存が強く、入力分布によって初期解釈が偏る可能性がある。

### 3.5 CoreComplianceLineはhard vetoではない

`_apply_core_compliance_forces()`は、設定値と粒子位置の差に応じて力を加える。forbidden zoneは影響方向を反転・増幅するが、最終状態や出力を拒否するhard invariant validatorではない。

したがって「基軸絶対遵守ライン」という名前だけを理由に、絶対的な制約の強制と解釈してはいけない。これは連続状態へ影響を加えるsoft force modelである。

## 4. IRISで利用できる設計思想と注意

利用できる発想:

1. 状態更新と観測を分離する。
2. Observerは読み取り専用にする。
3. 観測結果の意味づけは別層にする。
4. ナレーション／LLM向け出力は内部状態と別の表現へする。
5. 一つの巨大な心理状態変数へ全部を集約しない。

注意点:

- 観測値は物理的・心理学的な実測値ではなく、コードで定義したsimulation outputである。
- macro_position / internal_conflict / ghost influenceなどの意味はモデルの定義に依存する。
- 相関値・閾値・粒子の力学が、人間の心理を妥当に測定することは別途検証されていない。
- READMEの設計説明と実際の関数間データ契約を照合する必要がある。
- 今回見つかったmacro_velocityの欠落は、型付きschemaやdataclassを使っていれば検出しやすかった種類の不整合である。

## 5. Hollowmind — Episodeとre-interpretation

HollowmindのEpisodeには、`what`、`tag`、`original_tag`、`meaning_history`、`impact`、`links`などのフィールドがある。

`re_interpret()`は既存Episodeのtagを再解釈し、meaning_historyへ文字列履歴を追加する設計である。

### 5.1 候補価値

- 一つの出来事に対して、後から意味づけが変わる可能性を明示している。
- original_tagと現在tagを分けようとしている。
- related episodeへのlinksを持つ。
- 意味づけを一度決めたら永久固定するという発想ではない。

### 5.2 実装上の制約

- `what`などの元観測をimmutableなsource recordとして保証する機構は確認できない。
- meaning_historyは文字列ベースで、actor / timestamp / source / evidence ref / superseded relation等の構造化provenanceは弱い。
- importanceの初期値が1.0で上限も1.0のため、初期値のまま加算しようとする経路では増加の効果がない。
- 公開`core.py`には「remaining core.py code abbreviated for token limits」という実装省略コメントが残り、参照されるmethodが実体として不足している。
- testが呼び出すto_json / from_json / export_mermaid_flowchart等も、公開coreの実装と一致していない。

したがってHollowmindは「意味の再解釈を履歴として持つ」という考え方の資料であり、完成した実行エンジンとしては扱えない。

## 6. EmotionalVoidCore / VoidForge / VoidLumina

### 6.1 VoidForge

VoidForgeは、SelfModel / IdealSelf / FearSelf / SocialUniverse / UnconsciousProcessor / sleepなどを含む、内的状態のsimulationを意図している。

- 内部stateをsnapshotとして扱う。
- sleep processで揺らぎや抽象化を加える。
- social/identity/fear等の複数の概念を分ける。

しかしsource上にはimport時に構文エラーとなる大文字始まりの`From dataclasses import ...`がある。さらに、状態が更新・保存される完全な経路や、success_patternsが有効な観測から蓄積される経路などは不足・不明。

このため、実行可能な完成システムとして評価しない。設計アイデアのアーカイブとする。

### 6.2 VoidLumina v6.0

VoidLuminaは、タグを再解釈し、過去の意味づけを現在の状態・出力へ反映する方向の実験。

ただし、再解釈時に元タグをin-placeで更新する経路があり、immutableな元観測とversioned interpretationの分離が弱い。正規表現・heuristicに依存する処理も多く、本物のsemantic understandingやLLM reasoningと同一視しない。

### 6.3 系列全体の位置

EmotionalVoidCore系列は、LUMAのconcierge責務よりも「内部状態のsimulation / persona-style emotional dynamics」を主対象としている。LUMAへ直接取り込む理由は現時点で弱い。

## 7. EArk Emotional Integrated v0.3

[EArk v0.3 source](https://github.com/kishimoto-void/EArk-Emotional-Integrated/blob/17c7863ca844379b3c6c2be75f51543b928e2e8f/EArk_Emotional_Integrated_v0.3.py)には、EmotionalGeometryMeasurer、DirectionalPersona、residue flow、checkpoint、recovery evaluation等がある。

確認できる概念:

- observe()でgeometry featureを測る。
- abstraction node / residue / memory / checkpointを更新。
- recover()でcheckpoint・BFS recovery等を選ぶ。
- recovery candidateをreach gain / locality / redundancy / prediction trust / reservoir等で評価する。
- recoveryの結果を遅延評価し、pending recovery evaluationへ残す方向がある。

ただし同sourceには「以降はv0.1と同一、紙面の都合で省略。実際のファイルでは忠実にコピーして使用」とするコメントが存在する。公開ファイルを独立してそのまま完全実行できる根拠とはならない。

またsimulationはrandom event pattern / Gaussian input / damageの注入に依存する。条件比較の公平性を主張するには、条件ごとのmatched seed / independent RNG stream / paired trial設計を確認する必要がある。コードにrandom.choiceやglobal random usageがあるだけでは、条件比較の再現性が確保されたとは言えない。

EArkは「予測と結果を時間差で比較」「checkpointへ戻る」「損傷状態から候補回復経路を評価する」という研究資料として残す。

## 8. LUMAへの候補価値

### 検討できるもの

- ObserverとInterpreterの責務分離。
- 事象の原記録と後から付与する意味づけの分離。
- 解釈のrevision history。
- 遅延評価（予測時点では未確定、後から結果を評価）。
- checkpointとcandidate recoveryの区別。
- simulation上の状態指標と、人間の心理的真実を区別する。

### 現時点で採用しないもの

- IRISの感情物理値をLUMAの人格・ユーザー状態の正準測定値とする。
- Ghost / resonance / trustの数値を一般心理尺度として使用する。
- VoidForgeのsleep perturbationを記憶の実際の再構成モデルとして扱う。
- Hollowmindの現在tagをimmutable sourceと同等の事実として扱う。
- EArkの回復simulationを臨床・医療・人間の心理的回復と同等に扱う。

## 9. 推奨する最小テスト

1. Observerの出力schemaとInterpreterの必須入力schemaを照合する。
2. neutral / unknown / unmatched sentimentを明示的に試験する。
3. compliance forceだけでは禁止状態へ到達しないと仮定せず、独立したhard constraint testを追加する。
4. original observationを不変化し、複数のinterpretation revisionがactor/time/sourceとともに保持されることを試験する。
5. EArkの条件比較でmatched seeds、independent RNG、paired evaluationを確認する。
6. checkpoint restoreのexact state equality、history integrity、source version mismatchを試験する。

## 10. 結論

IRIS / Hollowmind / EArkは、状態観測・意味再解釈・時間差評価などの設計アイデアが豊富。一方、意味づけの正当性や心理学的妥当性を証明するものではない。

LUMAが取り込むとすれば「感情モデル」そのものではなく、**原観測・観測値・解釈・解釈履歴・最終判断を別々に管理する技術的な分離**が中心となる。
