# Capsule / Capsule-Roleplay / RoleplayEngine — 技術詳細調査

**調査日:** 2027-01-01  
**対象コミット:**

| Repository | Commit |
|---|---|
| Capsule-Prototype | `360792bec43a0a4b1035e4ba996c60df182a3147` |
| Capsule-Roleplay | `efd876b000926b61a7a6ac06a1047c0972ed5e60` |
| RoleplayEngine | `723219611537b30a646ff422aa78769e5cdbbc14` |

**状態:** 非規範的な技術調査。静的ソースレビュー。今回コードのテストは実行していない。

## 1. 系譜と目的の違い

対象リポジトリ:

- [Capsule-Prototype](https://github.com/kishimoto-void/Capsule-Prototype)
- [Capsule-Roleplay](https://github.com/kishimoto-void/Capsule-Roleplay)
- [RoleplayEngine](https://github.com/kishimoto-void/RoleplayEngine)

Capsule-Prototype READMEは、Capsuleを「LLMの外に置く参照境界」と説明し、「知能ではない」「製品ではない」としている。空白を埋めるのではなく、そのターンで空白を参照不能にする着脱部品という発想である。

Capsule-Roleplayは、固定核と可変状態を維持しながら、ロールプレイ専用の実行系を載せた実験である。RoleplayEngineはその後の別実験線で、Scene / Event / Ζ / Hash-A監視、stage、index、viewpoint、guard、voice stockなどを分けている。

この系譜は直接の完全な後継関係としてではなく、Capsuleを基礎にした複数の試行として扱う。

## 2. Capsule-Prototypeの基本データ分離

主なファイル:

- [README](https://github.com/kishimoto-void/Capsule-Prototype/blob/360792bec43a0a4b1035e4ba996c60df182a3147/README.md)
- [CAPSULE_CORE.md](https://github.com/kishimoto-void/Capsule-Prototype/blob/360792bec43a0a4b1035e4ba996c60df182a3147/CAPSULE_CORE.md)
- [axiom_min3.py](https://github.com/kishimoto-void/Capsule-Prototype/blob/360792bec43a0a4b1035e4ba996c60df182a3147/axiom_min3.py)
- [BOX.py](https://github.com/kishimoto-void/Capsule-Prototype/blob/360792bec43a0a4b1035e4ba996c60df182a3147/BOX.py)
- [runtime.py](https://github.com/kishimoto-void/Capsule-Prototype/blob/360792bec43a0a4b1035e4ba996c60df182a3147/runtime.py)

### 2.1 各記号の実装上の意味

| 記号 | min3での役割 | 実装上の扱い |
|---|---|---|
| α | 不変の制約 | `Alpha.rules` |
| β | Identityの核 | `Beta`と`BetaFact` |
| Hash-A | 不変基準の完全性 | `Inner.payload()`のα/β/facts |
| γ | 座標・住所 | time_label / project / topic |
| Δ | 住所上の更新 | 閉じた語彙を使う更新レコード |
| IS | Δ側で確定した要約状態 | 住所ごと最大3行。語ごとupsert |
| η | 作業面の偏差 | 一時状態。Hash-Aには含まれない |
| Hash-B | 可変データ側の完全性 | Δ / IS / pending等 |

重要な注意:

- Hash-Aはシステム全体やプログラム全体を保護していない。保護対象は`Inner.payload()`である。
- αは説明上の「法律」ではない。READMEは明示的に生成文がαを破らないことまで強制するとは主張していない。
- Hash-BはHash-Aと別のpayloadを持つ。どのデータを保護するかを、同じHashという名前だけで拡大してはいけない。
- Capsuleは完全な会話記憶庫ではない。必要な状態を搬送する構造として設計されている。

### 2.2 γ / Δ / ISの実装ルール

`axiom_min3.py`のmodule headerは多くの境界を具体的に明示する。

- γはtime/project/topicの3軸。
- γに軸が一つもないaddressは書き込み不可。
- 未知のgrainは自動的にmonthへ変換せず、writeを拒否またはqueryを空にする。
- `Gamma.matches`はtime_label/project/topic以外のキーを受け入れない。
- Δは閉じた語彙`課題 / 改善点 / 結論 / 立場 / 状態`だけを使う。
- ISは住所ごと最大3行で、同じclosed wordは上書きする。
- `状態`はpinされる。
- ISのevictionは監査値として返すが、新たな記憶層を作らない。
- Δのtimestampは監査情報で、latest順序はappend順序。
- LLMは閉じたpacket `{gamma, delta, is}` を提案する。自由文をそのまま書き込まない。
- `human=True`はpendingへ送る。
- Hash-Aが壊れている場合はRuntimeが生成器を呼ばない。
- Runtime.commitにはidentityだけでなく`authorize=True`が必要。

ここには「生成された説明」と「確定された構造化更新」の境界がある。

### 2.3 identity gateの注意

min3のgateはidentity値を使って書き込み可否を判定する。ただし、READMEだけを見て「identityは必ず外部から低い値が入力される」と思い込まないこと。呼び出し側のdefault値と、identity未指定時の挙動を別に確認する必要がある。

min3のfield/packet validation、BOX経由のcommit、Runtimeのauthorizeはそれぞれ別の段階である。ある段階を通過したことを、後段の人間承認・source authenticationと同じ意味に扱わない。

## 3. Capsule-Roleplayの責務追加

主なファイル:

- [capsule_rp.py](https://github.com/kishimoto-void/Capsule-Roleplay/blob/efd876b000926b61a7a6ac06a1047c0972ed5e60/capsule_rp.py)
- [RP.md](https://github.com/kishimoto-void/Capsule-Roleplay/blob/efd876b000926b61a7a6ac06a1047c0972ed5e60/RP.md)
- [experiment_result.json](https://github.com/kishimoto-void/Capsule-Roleplay/blob/efd876b000926b61a7a6ac06a1047c0972ed5e60/experiment_result.json)

追加された要素:

- Character Capsule
- World Capsule
- Scene Capsule
- RelationZeta
- ProposedEvent / SemanticEvent
- MemoryBanks（immutable / persistent / transient）
- Characterごとの候補行動
- 人間authorizeを通すWorld commit

### 3.1 Sceneは履歴全文ではなく作業面

Sceneにはscene_id、participants、location、objective、current_state、unresolved、exits、time_labelがある。

SceneはHash-Aの中に置かず、現在の作業面・住所として使う。Sceneに場所が用意されたことと、キャラクターがその場所へ実際に移動したことは別であり、場面変更の許可条件を別にしている。

### 3.2 発話と事実の分離

`ProposedEvent`にはspeaker / action / target / utterance / emotional_delta / trust_delta / tension_delta / claims_world / packetがある。

発話はまだ世界事実ではない。World側の状態に反映するには、閉じたpacketとauthorizeを通す。

実験では「昨日、紅魔館に行った」という発話だけでは世界事実として保存せず、authorizeされたpacketでWorld側の結論へcommitする例がある。

### 3.3 関係状態Ζ

`RelationZeta`はtrust / tension / distance / dissonanceを持ち、Capsule.Innerに含めない。関係状態は人格の核とは別の一時／可変データとして扱う。

### 3.4 MemoryBanks

- immutable: α / β / factsの参照用写し
- persistent: 重要事件など
- transient: 発話・短期情報。既定では直近6件

ただし、MemoryBanksのpersistent / transient自体は、それぞれHash-Aで保護された独立の正準データベースではない。Snapshotへ保存できることと、改ざん検出可能な履歴台帳であることは別。

### 3.5 実験記録

Capsule-Roleplay READMEは、2026-09-07に8/8実験成功、unit test 12/12と記載している。experiment_result.jsonにも8条件の結果が記録されている。

この記録は当該実験の証拠として保存する。ただし今回の調査では再実行していない。実験はstub生成器と固定ロールプレイ条件の検査であり、実LLM API接続後の一般的な人格維持・事実性・安全性を証明しない。

## 4. RoleplayEngineの追加設計

主なファイル:

- [README](https://github.com/kishimoto-void/RoleplayEngine/blob/723219611537b30a646ff422aa78769e5cdbbc14/README.md)
- [roleplay_engine.py](https://github.com/kishimoto-void/RoleplayEngine/blob/723219611537b30a646ff422aa78769e5cdbbc14/roleplay_engine.py)
- [tests](https://github.com/kishimoto-void/RoleplayEngine/tree/723219611537b30a646ff422aa78769e5cdbbc14)

READMEが示す分業:

- frozen/: min3 / BOX / Runtime。核として触らない
- roleplay_engine: Scene / Event / Ζ / Hash-A monitor
- stage: 場所の手がかり。世界事実ではない
- γ → Δ → Δ2: 場所 / 場と所持 / 関係の次
- vine.py: 一つのseedから連想を一本だけ展開
- eye.py: 同じseedをWorld / Character / Guest viewpointで見る
- x_guard.py: intrusion / scene jump / nonexistent memoryを抑制
- voice_stock.py: idle / craft / wallの3種類の声在庫
- human: authorize

READMEは、実LLMを接続しておらず、`llm=`は差し込み口だけ、台詞はβ由来のvoice stockであると明記している。

## 5. RoleplayEngineのソースレビューで見つけた問題

対象ファイルは約1,153行。次の指摘は公開コードの静的読解に基づく。

### 5.1 gamma_progressionがValidation.okに反映されない

`validate()`は`gamma_progression = event.target in self.scene.participants or event.target == "world"`を計算しているが、`ok`の条件は主にalpha違反・Character integrity・World integrityであり、gamma_progressionを含めていない。

そのため、Scene上の参加者/Worldに含まれないtargetを検出しても、その値だけではeventを拒否しない。さらに`commit_event()`側もgamma_progressionをcommit条件として使っていない。

### 5.2 target checkの条件式が常に真

`validate()`内に次の形の式がある。

```python
z = self.zeta_of(event.speaker, event.target) if event.target in self.chars or True else None
```

`or True`により条件全体は常に真になる。targetが既知characterかどうかの検査として機能せず、未登録targetに対してもRelationZetaを作り得る。意図が不明なため、修正意図は推測で補わない。

### 5.3 restore()のHash-A照合が部分集合比較

`restore()`はsnapshotの`hash_a`辞書を現在のHash-A辞書と比較するが、期待されるcharacter名とWorldの全キーが保存データに存在することを要求していない。

snapshotからキーが欠落している場合、残っているキーだけでは不一致が検出されず、完全な構成を検証したことにならない可能性がある。

追加で確認すべき点:

- snapshot schema/versionがない。
- event IDやsequenceの完全性を確認しない。
- world_b import結果を十分な失敗条件として扱っているか要検証。
- `snap.get("world_facts") or self.world.facts`は空配列を「指定なし」と区別できず、意図的な空配列復元に使えない。
- MemoryBanksやeventsに独立した完全性ハッシュ・署名・append-only連鎖は見当たらない。

### 5.4 event記録と確定状態は一致を別途検査する必要

`commit_event()`はValidationが通った場合だけ関係状態やMemoryを更新するが、SemanticEvent / logを構築する経路自体は別に存在する。eventの記録が残ったことと、世界状態にcommitされたことを同じ成功状態として読んではいけない。

World commitについても、`commit_world`、`authorize`、packet parse、Runtime.commitの結果を別々に追跡する必要がある。

### 5.5 既定生成器はLLMではない

`default_generator`はvoice_stockから台詞を選び、行動ラベルに対応するtrust/tension deltaを返す。これは固定在庫を使うstubであり、意味理解・自然言語生成・独立LLM推論ではない。

## 6. LUMAへ持ち込めるもの

### 候補

- 発話 / 提案 / 確定事実を別の型にする。
- Sceneを全履歴の代わりにせず、現在の住所と作業面として持つ。
- 人格の不変核、可変state、関係state、transient contextを混ぜない。
- 外部の確定処理をCapsule本体の中に吸収しない。
- commit前にcandidateとして保持する。
- 失敗・不明・未確定を削除せずに表現する。

### そのまま持ち込まないもの

- min3のIS_MAX=3、closed words、identity 0.20等をLUMAの共通定数へ転用。
- Capsule Hash-AをLUMA全体の信頼・安全・人格保証と呼ぶ。
- RoleplayEngineのRelationZeta数値を心理学的な測定値として扱う。
- Sceneのparticipant checkが完全に実装されていると扱う。
- snapshot restoreを完全な改ざん耐性・再生機構と扱う。

## 7. LUMA側で検証すべき問い

1. Stable Persona / Temporary State / Topic Context / Interaction Relationは既存のLUMA責務にどう対応するか。
2. 発話・解釈・事実・候補・承認済み事実を別々に保持する必要があるか。
3. Scene相当の現在コンテキストはGammaの定義で十分か。
4. Deltaに履歴を置く場合、更新イベントのsource / actor / time / operation / prior state / next stateをどこまで必須にするか。
5. Persona CoreやRollindexへ変更をcommitする権限を誰が持つか。
6. Snapshotを受け入れる場合、全キー・schema version・content digest・source authenticity・revision sequenceをどう検証するか。

## 8. 結論

Capsule系列の一番強い資産は、LLMを「確定権限を持つ主体」にしない設計と、不変の人格基準・可変状態・一時情報・世界状態を分ける試みである。

RoleplayEngineはその原則をScene/Event/Relationへ広げている。一方で、実装の細かな整合性（gamma check、target check、restore key completeness、履歴の完全性）は未完成部分がある。

したがって、LUMAが再利用するなら完成コードではなく、**責務分離とcommit境界の設計意図を抽出し、既存LUMA契約に合わせて再定義・再テストする**のが妥当。
