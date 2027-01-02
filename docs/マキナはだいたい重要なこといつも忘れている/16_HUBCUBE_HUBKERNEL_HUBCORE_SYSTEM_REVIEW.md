# hubCUBE / hubKernel / hubCORE — 責務分離・実行カーネル・purecore調査

**調査日:** 2027-01-01  
**状態:** 非規範的な実装調査。安全性・本番運用を認定しない。  
**検証方式:** README・設計書・公開コードの静的読解。今回runtime testは実行していない。

## 1. 調査対象とmain commit

| Repository | commit |
|---|---|
| hubCUBE | `5889b7dedec90643933a21969c2b7327641ef906` |
| hubKernel | `06bb04db49b644ba09c3dbc20bc0b5b263c3225f` |
| hubCORE | `9df2051de3a830416cabc708d03a3bf2aa1960fe` |

主要資料:

- [hubCUBE](https://github.com/kishimoto-void/hubCUBE)
- [Responsibility Boundaries](https://github.com/kishimoto-void/hubCUBE/blob/5889b7dedec90643933a21969c2b7327641ef906/docs/architecture/Core_Component_Responsibility_Boundaries.md)
- [MinimalDynamicsSolver](https://github.com/kishimoto-void/hubCUBE/blob/5889b7dedec90643933a21969c2b7327641ef906/dynamics/MinimalDynamicsSolver.py)
- [ConstraintCore](https://github.com/kishimoto-void/hubCUBE/blob/5889b7dedec90643933a21969c2b7327641ef906/constraints/ConstraintCore.py)
- [hubKernel](https://github.com/kishimoto-void/hubKernel)
- [hubCORE](https://github.com/kishimoto-void/hubCORE)

## 2. hubCUBE — Force / Constraint / DynamicsSolverの責務分離

hubCUBEの設計文書は、次の責務境界を提案している。

| 要素 | 設計上の責務 | しないこと |
|---|---|---|
| Force | 状態をどう変えたいかをforce vectorとして要求 | 自分でstateを更新しない |
| Constraint | 許可領域、補正、projectionを返す | stateを直接更新しない |
| DynamicsSolver | integrationを行いstateを更新する唯一の主体 | semantic detailを知らない |
| PhaseState | state snapshotのみ | 履歴・イベントを抱えない |

この分離は、状態変更を複数コンポーネントが直接行うことを避ける設計として有用。

### 2.1 実装との差

公開実装では、`MinimalDynamicsSolver`がPhaseStateのposition / velocity / status / derived cacheを直接変更する箇所がある。これは「State updaterはSolverだけ」という境界自体には沿うが、PhaseStateが内部でmutableであるため、変更経路・snapshot・derived cacheの整合性を注意して扱う必要がある。

また、PhaseState + Constraint pipelineの実験報告が実際にはSimpleIntegratorを使っている例があり、最終のMinimalDynamicsSolverまでを通した統合検証と同じではない。

### 2.2 ForceOutput / Constraintの設計

ForceOutputはtargetやmetadataを含む汎用的な構造を持つが、string targetや自由metadataのままでは、型境界をまたぐ誤った対象指定を排除しにくい。Constraintの戻り値、ViolationCollector、solverへの引き渡しの型・エラー条件を明示する必要がある。

## 3. hubCUBE Kernel / 外部Command境界

hubCUBEにはLLM等の外部Commandをkernel内部のState変更へ直接接続しないための構造・実験報告がある。

参考価値のある考え方:

- 外部入力はcommand / proposalとして受ける。
- kernel内部stateの変更はvalidation / commit経路へ通す。
- commit後にdelta/audit recordを残す。
- replay / snapshot / command historyを別責務にする。

ただし実装とレポートの間には不足がある。

### 3.1 v2.1 kernelで確認した懸念

- LLM SetComponent周辺にTODOが残る。
- ModuleReaderの`get_entities()`が公開mutable dataを返す箇所がある。
- resource accessのmutable経路が残る。
- `ComponentStorage.copy()`がcomponent objectをdeep copyせずshallow copyする。
- SnapshotManagerのchanged_componentsが空のままの経路がある。
- component diff / restoreの完全実装が見当たらない。
- reportのcommand auditはcommit後にrecord_deltaする経路であり、コピー済みcommand bufferを保持することと、全state changeの再構築が可能なことは別。

設計報告書には外部コマンド追跡の成功が記載されるが、これを一般的なLLM安全性・完全な監査replayの証明にしない。

### 3.2 Reportのscope

`Grok_Reinforced_hubCUBE_Kernel_Experiment_Report_v2.md`は、外部command security layerを検査する範囲であり、Carry/Repair性能を証明する目的ではないと明記している。レポートの対象範囲を越えて結論を拡大しない。

## 4. hubKernel — DynamicsState / Journal / Operator

hubKernelはEGK v3.2-RC1等の実行ガバナンス要素を切り出した実験モジュール。

確認した構造:

- optional `DynamicsState`
- telemetry / command topic
- DynamicsProfile
- append-oriented ArchiveStorage
- bounded Blackboard history
- operator / node / topic execution
- rule-based state dynamics

### 4.1 Metadata only when meaningful

DynamicsStateは常に全topicに存在させるのではなく、telemetry等、動的状態が意味を持つtopicに付与する設計。command topicはNoneになり得る。

これは、すべてのデータへ同じ付加情報を必須にせず、「意味がある範囲だけ型として追加する」考え方として参考になる。

### 4.2 Operator name collision

ファイル内で、GT / LT等の比較演算子を表すEnum `Operator`を定義した後、Kernel Operatorを同じ名前`Operator`として定義し直す箇所がある。

その後の`step_generation_dynamics`等が`Operator.GT` / `Operator.LT`を参照するなら、名前はKernel Operator classへ上書き済みであるため、AttributeError等になる可能性がある。

これはPythonの同一module namespaceにおける再定義問題で、enum aliasや名前空間分離で解決できる種類の不具合。

### 4.3 purged recordがactiveへ戻る可能性

purge処理はactive registryから外す一方、publishが同じrecordをactive setへ追加する経路がある。purged stateとactive registryが一致しなければ、purge済みrecordを再度advance対象として拾う可能性がある。

状態遷移を正準化するなら、publish / purge / advanceを別々にテストし、terminal stateを再活性化しない不変条件が必要。

### 4.4 Archiveの可変参照

`get_all_records()`がjournal list自体を返す、あるいは`get_latest()`が格納済みframeを直接返す経路では、読み取り側から内部記録が変更される可能性がある。append-onlyという名前を信頼するのではなく、返却値のdeep immutability / defensive copyを検査する必要がある。

### 4.5 Deterministic replayとの表現差

記録に`time.time()`等のwall clock timestampが含まれるなら、同じ入力でも生成された記録全文がbyte-identicalになるとは限らない。状態更新部分が決定論的であることと、journal全体が完全に同じになることを分けて記載すべき。

また、今回確認した範囲では、完全な履歴からstateを構築し直すreplay routineと、journalを並べるだけの処理を混同しない必要がある。

## 5. hubCORE — purecoreの強みと数式上の注意

hubCOREの`axioms/hubAXIOM_purecore.py`は、入力状態・world・constraints・明示的rngから新しいcore stateを返すfunctional-style構造を持つ。

確認した仕組み:

- frozen dataclass / state snapshot
- `step_once(core, world, constraints, rng)`
- delayed event queue
- Normal / Caution / Recovery / Emergency mode
- clock cycleとdelayed event
- residue / essenceのcompress / fade
- invariant projection
- explicit RNG argument
- anomaly detection / mode selection

### 5.1 明示RNGの長所

乱数源をstate遷移関数の引数として渡す方式は、同じ初期状態と同じRNG状態なら再現できる関数設計へ近づく。module global randomを隠れて呼ぶより、テスト・再生・forkの境界を明示しやすい。

### 5.2 delayed event queue

即時にすべての影響を適用せず、イベントを一定期間保留して後から処理する構造は、遅延評価・時間差の観測の参考になる。

ただし、`compress(residue, essence)`等は状態データの比率操作であり、意味理解や人間の記憶統合と同じではない。

### 5.3 dtの二重乗算の疑い

`velocity()`が返すvelocity項にすでに`dt`が乗っている一方、`integrate(s, vel, dt)`でさらに`dt * vel`を加える実装がある。

すると変化量はdt²に比例する可能性がある。これが意図的な離散化か、dtの二重適用かは、関数の次元・定義を照合してテストする必要がある。

### 5.4 invariant projection

`project_tangent`がall-ones normal方向の成分を除き、`velocity`でenergy gradient相当を適用する構造がある。制約面上の変化として検証する価値はあるが、座標和の保存が意味論的な不変量として妥当かは別問題。

### 5.5 Numba coreとの差

`hubAXIOM_numba_core_v0.2.py`には以下の注意点がある。

- `create_engine_ultra`に渡されるlagがkernel内部でhardcoded `LAYER_LAG`を使い、argumentが無視される経路。
- warm-upのrandom drawがseed後の乱数系列を消費する。
- random stateが明示的なstate objectに属するのではなくglobal np.randomに依存する。
- empty vectorやdimension validationが不足する関数がある。

PurecoreとNumba版は、名前が似ていても同じ再現性・契約と見なさない。

## 6. LUMAへ持ち込める設計論点

| 発想 | LUMAへの候補 |
|---|---|
| Forceは要求だけを返す | 変更案とstate mutationを分離 |
| Constraintは許可領域を定義 | schema / contract / scope validation |
| Solverが唯一のstate updater | mutable stateのownerを一つにする |
| Optional DynamicsState | 必要なtopicだけ補助stateを付ける |
| append journal | 重要な遷移の監査可能性 |
| pure function + explicit RNG | 決定論テスト・再生テスト |
| delayed event queue | 後から結果を確かめる処理 |
| immutable snapshot | 共有・複製・復元時の安全性 |

ただし、LUMAに数値力学・感情モデル・物理kernelが必要という意味ではない。

## 7. 追加テスト候補

- HBC-01: Forceがstateを直接mutationしないこと。
- HBC-02: Constraintが許可領域・補正を返し、Solverだけが適用すること。
- HBC-03: Snapshot / ComponentStorage copyのdeep copy境界。
- HBC-04: commit前後のcommand logとstate deltaが同じ対象を指すこと。
- HK-01: Operator enum再定義を解消するcompile/runtime test。
- HK-02: purge済みrecordがpublish後に再activeにならないこと。
- HK-03: journal getterが内部list / frameへのmutable referenceを漏らさないこと。
- HK-04: wall clockを含む記録とstate deterministic replayの区別をテストすること。
- HC-01: purecoreの同seed・同入力replay。
- HC-02: dtを変えた時の変化量が意図したorderであること。
- HC-03: explicit RNGとNumba global RNGを同条件で比較。
- HC-04: delayed eventの順序・期限・cancel semanticsをテストすること。

## 8. 結論

hubCUBE / hubKernel / hubCOREは、責務分離・状態更新・外部Command境界・Journal・pure transition function・遅延イベントなど、設計の具体性が高い。

一方で、設計文書とコードの差、mutable reference、命名衝突、状態遷移漏れ、乱数と時刻の非決定性が残る。

LUMAへ持ち込むなら、**意味的な人格モデルではなく、state mutationの所有者・外部作用の承認・journalの不変性・再生条件のような工学的境界**を参考にする。
