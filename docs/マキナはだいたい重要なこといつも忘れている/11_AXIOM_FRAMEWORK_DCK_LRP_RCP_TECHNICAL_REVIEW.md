# AXIOM Framework — DCK / LRP / RCP 技術調査

**調査日:** 2027-01-01  
**対象:** AXIOM Framework の現行 main と、公開されている v1.5 / v1.6 参照実装  
**状態:** 非規範的な技術調査。LUMAへの移植・採用を決定する文書ではない。  
**調査方式:** GitHub上のソース・仕様・テスト記録の静的確認。今回の作業ではRust/Goテストを実行していない。

## 1. 調査対象とソース固定点

調査時に取得したmainのコミット:

| リポジトリ | コミット |
|---|---|
| Axiom-Framework | `78378eab5ef7ee56b3a2f266402b22e9db3ba5ed` |

主なファイル:

- [POLICY.md](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/POLICY.md)
- [v1.5 README](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.5/README.md)
- [LRP v1.5 実装](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.5/lrp/src/lib.rs)
- [v1.6 README](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/README.md)
- [DCK Dual Hash](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/dck/src/dual_hash.rs)
- [DCK kernel](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/dck/src/kernel.rs)
- [DCK golden tests](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/axiomFrameworkRUSTv1.6/dck/src/golden_tests.rs)
- [RCP Design](https://github.com/kishimoto-void/Axiom-Framework/blob/78378eab5ef7ee56b3a2f266402b22e9db3ba5ed/Round%20Consensus%20Protocol%20(RCP)%20%E2%80%94%20Design.md)

## 2. AXIOM Framework の設計原則

現行 `POLICY.md` は、コード仕様というより、リポジトリ内の設計・検証に対する規律を定めている。

記載されている主な原則:

1. **History is Truth** — 履歴を真実の根拠として扱い、現在値だけを唯一の履歴としない。
2. **Canonical State is Immutable** — 正準状態の同一性を不用意に上書きしない。
3. **Difference is Observable** — 変化を差分として観測できるようにする。
4. **Projection is Replaceable** — 表示・解釈上の投影は交換可能にする。
5. **Framework before Model** — モデル固有の振る舞いより先に、フレームワークの契約を定義する。
6. **Production and Research separated** — 本番用途と研究実験の境界を維持する。
7. **Domain separation** — 異なる用途・意味のハッシュや状態を混同しない。
8. **Canonical serialization** — 同じデータを同じ形式へ正規化する。
9. **Golden Vector mandatory and immutable** — 期待値の基準となるベクトルを固定し、変更時は理由を追跡する。

これらはLUMAに移植できる「原則候補」だが、原則がREADMEに書かれていることと、各実装がすべて守れていることは別問題である。

## 3. v1.6 DCK Dual Hash

### 3.1 差分分類

`dual_hash.rs` の `DualHashEvaluation` は、Hash A / Hash B の変化と任意の制約評価を受け、差分種別を分類する。

| Hash A | Hash B | 基本分類 |
|---|---|---|
| 変化なし | 変化なし | `None` |
| 変化なし | 変化あり | `Semantic` |
| 変化あり | 変化なし | `State` |
| 変化あり | 変化あり | `Compound` |

別途 `ConstraintVerdict` に `Pass / Fail / NotEvaluated` があり、制約評価は「未評価」と「合格」を区別する。これは、状態差分の分類と制約の判定を同じ値に押し込めない点で有用。

### 3.2 重要な限界

DCKの `dual_hash.rs` は、与えられたハッシュ値・スナップショットを比較して分類するコードである。**Hash A / Hash Bという名前を付けただけでは、暗号学的な生成・真正性・署名・保管元の信頼性は成立しない。**

Hash Aが不変であるという主張は、どのデータがHash Aの対象か、シリアライズが正準化されているか、どこで検証されるかに依存する。DCKの差分分類器は、それらの信頼根を単独では提供しない。ACP / PLP Capsule側の契約と分けて評価する必要がある。

## 4. v1.6 DCK Kernel — 実行制御上の確認事項

ソースを追った範囲では、分類・測定と実行制御の完成度に差がある。以下は静的ソースレビュー上の指摘であり、今回の実行再現ではない。

### 4.1 Intentの完了状態

IntentSchedulerは完了済みかどうかを扱うが、Kernelの公開されたtick経路には、実行後に当該Intentを完了へ遷移させる明確な処理が見当たらない。tickが同じ未完了Intentを候補に残すなら、同じIntentが次のtickでも実行され得る。

**必要な検証:** 同じIntentを複数tickに渡して、実行回数・状態遷移・重複副作用の有無を確認する。状態更新のない単純なログ比較だけでは不十分。

### 4.2 Leaseと不可逆リソース

LeaseManagerの予約時に可逆リソースは先に差し引かれる一方、不可逆リソースの扱いはExecutor実行後の確定処理へ回っている。確定時の差し引きが失敗しても、呼び出し側が戻り値を検査せず、Executorの結果のみで成功扱いする経路がある。

これは「外部作用は成功したが、内部の資源台帳は確定できていない」という不整合を許す可能性がある。

**必要な検証:** 不可逆リソース不足、Lease失効、Executor成功後のcommit失敗を個別に注入し、状態・記録・返却ステータスが一致するか確認する。

### 4.3 意思決定スコアの接続

Kernel内で意思決定スコアを計算する箇所はあるが、確認できた実行経路では、スコアがアクション選択の主たる分岐へ接続されていない。分類のための測定値と、実際に何を実行するかの選択ロジックを混同しない。

### 4.4 DCKの位置づけ

したがって、現段階ではDCKを「完全な安全な実行カーネル」と評価しない。差分分類・メトリクス設計は参照価値があるが、Intent lifecycle、Lease transaction、外部副作用と内部commitの原子性は追加検証が必要。

## 5. LRP v1.5 — Reasoning Transition Protocol

### 5.1 データ構造

`axiomFrameworkRUSTv1.5/lrp/src/lib.rs` は、推論を一つの文章出力として扱うのではなく、状態と遷移の記録として表す。

主要要素:

- `ReasoningPrimitive`: Observe / Hypothesis / Inference / Validation / Commit / Fork / Merge / Rollback
- `EvidenceKind`: Fact / Inference / Assumption / Retrieved / Calculated / Observed / ToolResult / Memory / Graph / Tensor / Image / Other
- `Evidence`: ID、種別、payload、source、confidence、derived_from、metadata、content_hash、timestamp
- `ContextNode`: node ID、kind、payload、metadata、parent IDs
- `Candidate`: candidate ID、description、score、confidence、risk、supporting evidence IDs
- `PLPDelta`: Added / Removed / Modified と、ParticleChange / ContextChange / EvidenceChange / CandidateChangeなどの種別
- `ReasoningTransition`: transition ID、primitive、before/after state ID、operation、deltas、produced evidence/candidate IDs、parent transition ID、validation結果、experiment/condition、timestamp
- `ReasoningState`: context graph、evidence、candidates、step count、last primitive等
- `ReasoningSession`: initial state、current cache、transitions、observer records、capabilities、contracts、seed、condition等

この設計は、推論の「結果」だけでなく、**何が入力され、どの操作を経て、何が追加・変更・削除され、どの候補が生まれたか**を記録できる形を目指している。

### 5.2 決定性・履歴・Observer分離

ファイル冒頭の説明と実装には、次の機構がある。

- 明示的な決定論Clock（wall-clock fallbackを使わない設計）
- seedとcounterを使うID Factory
- BTreeMap等を用いた安定した順序
- `catch_unwind` を用いたObserver例外隔離
- Replay / Fork / State rebuild関連の型・処理
- `History is Truth / Current is Cache` という履歴優先の考え方

これらは、LUMAにおける更新履歴や、将来の状態再構築の議論に使える。ただしLRPは「推論そのものを正しくする」エンジンではない。記録・遷移・再生の構造を与えるものであり、内容の真偽は別の検証責任である。

### 5.3 ソース上の注意点

- Evidenceの `content_hash` は生成時にpayloadのシリアライズ文字列をハッシュするが、source、confidence、derived_from、metadata、timestampは同じハッシュ対象に含めていない。Evidence全体の完全性ハッシュとしては扱えない。
- `ReasoningTransition.validation_passed` と `validation_message` は記録フィールドであり、型が存在するだけでValidatorが正しく評価したことにはならない。Validatorの呼び出し・判定根拠は別途確認が必要。
- Replay時にbefore_state_id / after_state_idの連鎖がどの程度厳密に検証されるか、外部入力が変化した場合にどのように拒否するかは、追加のテストで確認すべき。
- `Current is Cache` を採用するなら、初期状態、遷移列、各遷移の入力依存、seed、clock、実装バージョンが揃わないケースで、再構築失敗を明確に返す必要がある。

### 5.4 LRPをLUMAへ考える際の条件

直接持ち込むのではなく、次の要素を個別に評価する。

1. Evidenceの種別と派生元ID
2. 変更前後State ID
3. 親遷移とoperation ID
4. 変更対象ごとのtyped delta
5. validation結果とValidator identity/version
6. replay / fork / rollbackの前提と失敗 semantics

特に、LUMAのGamma/Delta定義とLRPのDelta差分記録は同義ではない。名前を揃えるために意味を変えてはいけない。

## 6. RCP — Round Consensus Protocol

ルートの `Round Consensus Protocol (RCP) — Design.md` は、複数LLMの協働を単純な多数決にしない設計案である。

確認できる設計意図:

- Reasonerが候補や提案を作る。
- Observerは不変契約への適合を別の立場から見る。
- ラウンドごとに役割を交代させる。
- モデルの同意数をそのまま信頼度に変換しない。
- 判断根拠と異論を保持する。

ただし、今回確認した範囲では、RCPを実際に進行・調停する完全なランタイムや、合意・不一致・タイムアウト・再試行を実行する完成コードは確認できていない。**設計文書が存在することと、実行プロトコルが動くことは別**である。

同じ共有プロンプト・同じ取得資料・同じ元モデルの偏りに依存した複数モデルの同意は、独立した裏付けではない。この制約はCLAYのMulti-Model Orchestration契約とも整合する。

## 7. Rust / PLP Capsule / ACPの版差について

v1.5配下では、READMEが参照ソースのコピーやcrateへの配置手順を案内している箇所がある。たとえばPLP Capsuleのcrate側 `src/lib.rs` が説明用stubで、実装参照コードが別ファイルにある構成が確認された。ACP crateには実装が存在する一方、referenceファイルが人間向け説明を含む場合があり、ファイル名だけを見てコンパイル可能なRustソースと判断してはいけない。

PLP CapsuleのGolden Test ReportにはPython / Rustで固定テストベクトルが一致したという記録があるが、今回その結果を再実行していない。報告書のPASSを、現行main上で再現確認済みの事実へ格上げしない。

## 8. LUMAでの候補価値

| 候補 | LUMAでの価値 | 現時点の扱い |
|---|---|---|
| Hash A/Bの意味分離 | 不変基準と可変解釈の混同防止 | 既存の責務定義との対応調査 |
| DCK差分分類 | State / Semantic / Compound / Constraintを区別 | 用語・型設計の参考 |
| LRP Evidence | 根拠・派生元の追跡 | 強い調査候補 |
| LRP Transition | 変更前後と操作履歴 | 強い調査候補 |
| Deterministic Clock / ID | 再現性と順序安定 | 必要性を限定して評価 |
| Replay / Fork | 状態再構築・比較 | LUMAの具体要件が決まるまで実装保留 |
| RCP | モデル間の役割交代と異論保持 | プロトコル案として保管 |

## 9. 未解決の検証課題

- DCK Intentの完了・取消し・再実行条件のテスト。
- Lease確保・Executor実行・resource commitの失敗注入試験。
- DCKのdecision scoreがどの経路で選択に影響するかのテスト。
- LRP Evidenceのハッシュ範囲を仕様と照合。
- LRP Replayのbefore/after連鎖・外部依存・seed/clock再現性の検証。
- RCPの実装有無、ラウンド停止条件、役割交代、共通情報依存の記録方式の確認。
- Python/Rust Golden Vectorの現行ブランチ再実行。

## 10. 結論

AXIOM Frameworkから得られる最大の資産は、特定のモデルや人格を賢くする機構ではなく、**状態・差分・根拠・遷移を機械的に検証できる形へ寄せる規律**である。

一方、DCKの実行制御やLRPの再生完全性は、設計名やREADMEの主張のみで完成とみなせない。採用するなら、関心のある小さな契約を切り出し、失敗ケースを先に定義して検証する。
