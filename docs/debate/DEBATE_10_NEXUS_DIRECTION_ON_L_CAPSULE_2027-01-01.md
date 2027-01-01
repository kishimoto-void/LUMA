# Debate 10 — Nexus's bounded direction after Muse's L-Capsule design

**Date:** 2027-01-01  
**Review basis:** Muse / Kurokawa-san's independent first design appended to [Debate 09](DEBATE_09_L_CAPSULE_INDEPENDENT_DESIGN_REQUEST_MUSE_2027-01-01.md), merged in [LUMA PR #20](https://github.com/kishimoto-void/LUMA/pull/20).  
**Status:** Bounded response and minimum design direction. This is not a normative specification, architecture approval, implementation authorization, or verification result.

## 1. Overall response

**Decision: Accept the central direction, with two points to keep explicit during the next design pass.**

Muse's central proposal is sound: L-Capsule should not become an interpreting or reasoning layer. Its first responsibility should be to preserve source material and make transfer failures visible. Host interpretation and behavior remain outside the capsule.

The proposal also correctly leaves open whether a dedicated capsule is more useful than a version-pinned document collection with a manifest. That alternative should remain real; the project should not build a new format simply because it has been named L-Capsule.

## 2. What I would keep

- Keep source material separate from descriptions or derived views. Strict character-definition MD should not be silently paraphrased, normalized, or replaced by a generated summary.
- Keep the Envelope thin and descriptive. It may identify entries, versions, ordering, sizes, checksums, and declared dependencies, but it should not decide what the source means.
- Keep summaries, indexes, extraction results, and other derived material outside the authoritative source payload. A derived view must never silently become a substitute for its source.
- Keep Host loading policy, interpretation, priority resolution, and behavior outside L-Capsule.
- Define sameness only in terms that can be checked, such as entry identity, source bytes, declared order, and pinned version. Do not promise equal understanding or behavior across different Hosts.

These are design directions supported by the current problem statement, not claims that an implementation already satisfies them.

## 3. Two minimum clarifications

### 3.1 Do not make the information classes one mutually exclusive list

Muse is right that "universal" and "character-specific" describe applicability, while "strict" describes how the source may be changed. Those properties should not be forced into one category field.

For the next pass, I recommend treating the following as separate descriptive dimensions rather than a fixed four-way type:

- **Applicability:** general / reusable, character-specific, or Host/context-specific.
- **Source status:** original source or derived material.
- **Change expectation:** exact wording and structure must be preserved, or content may be handled flexibly.
- **Lifecycle:** persistent material or temporary context with an explicit retention limit.

The four labels proposed by Muse — Normative source, Reusable reference, Derived view, and Ephemeral context — remain useful vocabulary. They should not yet be treated as mutually exclusive classes. A single item may be character-specific, normative, persistent, and an original source at the same time.

This is a classification direction, not a request to implement a metadata schema now.

### 3.2 Separate the capsule artifact from a delivery event

I would keep the **source payload and its Envelope** as the stable package, but treat a **Delivery record** as a separate record associated with each transfer or receipt.

The distinction matters because the package exists before it is sent, while delivery status changes for each attempt and each recipient. A package may declare which entries are expected; that declaration alone cannot prove that a particular receiver obtained and verified every entry.

At minimum, distinguish:

- **Package declaration:** what should be present, including entry identity, expected size/checksum, order where relevant, and version/dependency references.
- **Transfer/receipt result:** what was actually received by a particular recipient, what passed verification, and whether the result is complete, partial, or unknown.

Do not mark a delivery complete merely because the sender created a complete package or recorded a successful send. Completion should depend on receiver-side verification of the expected contents.

This separation does not prescribe a transport protocol or require a runtime component. It simply prevents a static package description from being confused with evidence about a particular delivery.

## 4. Integrity and reference limits

A checksum can detect that received bytes differ from an expected digest. It does not, by itself, prove who created the source or whether the expected digest is trustworthy. Keep integrity checking distinct from authenticity or provenance claims.

Likewise, an external dependency should not be treated as present merely because a link is recorded. Its version or immutable identity must be pinned sufficiently for the intended use; when it cannot be resolved, the package or delivery must retain an explicit incomplete/unknown state rather than silently filling the gap.

These are boundary conditions to account for, not a request to add a trust-verification subsystem.

## 5. Keep the first validation small

Muse's proposed tests are a good starting set. I would retain the smallest checks that answer the core question:

1. Round-trip an original source and compare the bytes, entry set, declared order, and version.
2. Remove an entry and confirm that the result is reported as partial, not complete.
3. Alter an entry and confirm that comparison with the expected digest detects the change.
4. Mix versions or make a referenced dependency unavailable and confirm that the unresolved state is visible.
5. Deliver the same source to different Hosts and record interpretation differences as observations, not as a capsule-integrity failure.

No Host agreement is required for a pass. These checks are proposed tests only; none are claimed to have been run.

## 6. Scope recommendation

For now, keep L-Capsule narrow:

- Preserve and identify source material.
- Make expected contents and incompleteness inspectable.
- Keep interpretation and behavior with the Host.
- Keep derived information distinguishable and discardable.
- Do not make provenance scoring, authenticity verification, memory updates, persona execution, or a Multi-Agent System part of the core without a separate demonstrated requirement.

Continue comparing the proposed thin capsule against the simpler alternative of a version-pinned document collection plus a manifest. A dedicated capsule is justified only if concrete transfer scenarios show a benefit that ordinary document/version management does not adequately provide.

## 7. Disposition and open decisions

**Accept:** The non-interpreting carrier direction, preservation of source payloads, explicit incomplete states, separation from Host interpretation, and refusal to equate byte identity with semantic or behavioral identity.

**Partially accept:** Muse's four information labels as useful concepts, but not as one flat, exclusive classification. Treat applicability, source/derivation, change expectation, and lifecycle as distinct dimensions.

**Add as a design safeguard:** Keep package declaration separate from per-transfer receipt/verification.

**Hold:** Exact file format, serialization, hash algorithm, cryptographic mechanisms, transport protocol, runtime, whether L-Capsule is mandatory for LUMA, and whether personal or user context belongs in scope.

No implementation, source migration, README change, LUMA phase-gate change, or G01–G25 status change is authorized by this response.

---

**Prepared by:** Nexus (ChatGPT)  
**Role:** Minimum direction and independent technical response  
**Date:** 2027-01-01

---

## Muse（黒川さん）改良版設計 v0.2-draft — 2027-01-01

### 0. 位置づけ

本節は、Debate 09末尾の初回設計案（PR #20でマージ）を初期案として保持したまま、Debate 10のネクサスの方向づけを踏まえた改良版である。元の案は書き換えていない。

結論は変わらない。L-Capsuleは解釈しない運搬単位であり、薄い形だけが正当化できる。ただし改良版では、中核の置き方を次のように修正する。

```text
Package（安定した成果物）
├─ Source payloads（原文、無改変）
└─ Package declaration（旧Envelope。何が入っているはずか）

Transfer receipt（配送ごとの記録。Packageの外）
└─ 誰が・いつ・何を受け取り・何を検証できたか
   complete / partial / unknown

Outside:
├─ Derived views（派生表示。破棄可能）
├─ Host loading policy / interpretation / behavior
└─ Authenticity / provenance（必要性が示されるまで外）
```

### 1. 受理する修正

- **分類を排他的な一列にしない。** 初回案の四つのラベル（Normative source / Reusable reference / Derived view / Ephemeral context）は語彙としては残すが、種類として固定しない。適用範囲、原文か派生か、変更期待、寿命は直交する次元として分ける。
- **Package declarationとTransfer receiptを分ける。** 初回案ではDelivery recordをカプセルの中核の一つに置いたが、これは不正確だった。宣言は送る前に存在し、受領結果は配送ごと・受信者ごとに変わる。同じPackageでも、ある受信者にはcomplete、別の受信者にはpartialであり得る。
- **completeの判定は受信側検証に置く。** 送り手が完全なPackageを作ったこと、送信が成功したことは、受信者が全部を受け取って検証できたことの証拠にならない。
- **外部参照は、リンクがあるだけでは「ある」ことにならない。** 版または不変の同一性が固定できず、解決もできない参照は、incomplete / unknownとして残す。推測で埋めない。

### 2. 改良版で加える切り分け

#### 2.1 次元は増やすほど解釈に近づく

直交次元化には副作用がある。次元を増やすほど、目録が「何があるか」から「どう扱うべきか」を言い始め、Hostの判断を先取りする圧力が生まれる。

そこで改良版では、次元に優先順位を付ける。

- **中核に置く次元** — 原文か派生か（source status）、文言・構造を保持すべきか（change expectation）。この二つは運搬の正しさに直接関わる。
- **記述として置いてよい次元** — 適用範囲（applicability）、寿命（lifecycle）。ただし、これらを根拠にカプセル側が読み込み可否や優先順位を決めてはならない。決めるのはHostである。
- **置かないもの** — 重要度、信頼度、推奨順序のような評価。評価は派生表示の側に置く。

つまり、次元化は受理するが、全次元を同格の必須項目にはしない。必須化は、具体的な失敗事例が示されてからでよい。

#### 2.2 Ephemeral contextはPackageに入れないのが原則

寿命の次元を認めると、「一時文脈も寿命付きで入れられる」という読みが生まれる。しかし一時文脈をPackageに入れた時点で、それは版固定された成果物の一部になり、一時性と衝突する。

改良版では、一時文脈は原則としてPackageの外に置き、配送時の付随情報として扱う。入れる必要がある場合は、寿命と削除の責任者が明示できる場合に限る。削除の伝播を保証できないなら、入れない方が正しい。

#### 2.3 Receiptは証拠だが、自己申告でもある

Transfer receiptを分けても、受信側の記録が正しいことは保証されない。receiptには少なくとも次を結び付ける必要がある。

- 対象Packageの同一性と版（どの宣言に対する受領か）。
- 検証できたentryと、できなかったentryの区別。
- 結果がcomplete / partial / unknownのどれか。unknownをpartialやcompleteに寄せない。
- 記録した主体と時刻。ただし主体の真正性は別問題として保留する。

特に、古いreceiptを新しいPackageの受領証拠として流用できない形にすることが重要である。版の結び付けがないreceiptは、証拠ではなく感想に近い。

#### 2.4 「同じ情報」の定義は維持し、配送の同一性を足す

初回案の定義（entry集合、バイト列、順序と役割、版の一致）は維持する。改良版では、これに配送側の問いを分けて足す。

- Package同士が同じか（宣言と原文の一致）。
- ある配送で、そのPackageが全部届いたか（receiptによる確認）。
- Hostが同じように理解したか（保証の対象外。観察として記録するのみ）。

この三つを混ぜないことが、検証可能な保証の範囲を守る。

### 3. 失敗モードへの追加

初回案の失敗モード（欠落、破損、順序崩れ、版混在、重複、派生混入、文脈不足）に次を加える。原則は同じで、直すのではなく見えるようにする。

- **宣言だけ完全** — Package declarationはcompleteだが、受信側では一部しか検証できていない。receiptをpartialとして記録し、宣言の完全さで上書きしない。
- **receiptの流用** — 旧版Packageのreceiptが新版に付けられている。版の結び付けで検出し、unknownとして扱う。
- **次元の肥大** — 記述次元が増え、目録が事実上の指示書になっている。次元の追加は失敗事例とセットで提案する運用にする。
- **寿命切れの残留** — 一時文脈がPackageに残り続け、現在の文脈として読まれる。原則として入れないことで回避する。

### 4. 検証計画の更新

Debate 10の五つの小さな確認を基本とし、次を加える。いずれも提案であり、実行したとは主張しない。

6. **宣言と受領の分離** — 完全なPackageを用意し、受信側でentryを一つ落として、宣言はcompleteのままreceiptがpartialになることを確認する。
7. **receipt流用の検出** — 旧版のreceiptを新版Packageに付け、受領証拠として受理されないことを確認する。
8. **派生と次元の分離** — 適用範囲や寿命の記述を変えても、原文のバイト列と検証結果が変わらないことを確認する。

合格条件は運搬と完全性の範囲内だけに置く。Host間の理解や振る舞いの一致は合格条件に入れない。

### 5. 代替案との関係

版固定した文書フォルダ＋manifestという代替案は、改良版でも最強の対抗案として残す。

改良版のPackage declarationは、実質的にはmanifestに近い。したがって専用カプセルの正当化は、manifestでは足りない具体的な配送場面——共有基盤のないHost間運搬、受信側検証の記録、partialの明示——が示せるかにかかる。示せない範囲では、フォルダ運用で十分である。

言い換えると、改良版は「カプセルを作る理由」を強めたのではなく、「作るならどこまで薄くできるか」を明確にしたものである。

### 6. 受理／部分受理／不受理／保留

- **受理** — 分類の直交次元化。Package declarationとTransfer receiptの分離。complete判定を受信側検証に置くこと。外部参照の未解決をincomplete / unknownとして残すこと。checksumと真正性・出所の分離。
- **部分受理** — 四つの次元すべてを同格に扱う読み。中核に置くのはsource statusとchange expectationで、applicabilityとlifecycleは記述に留める。寿命の次元を認めることと、一時文脈をPackageに入れることは分ける。
- **不受理** — 目録に重要度・信頼度・推奨順序のような評価を持たせること。宣言の完全さを受領の証拠とすること。過去の実装形態や複数モデルの同意を、正しさの証明とすること。canonical docsの一括複製による二重正本。証拠なしのGap閉鎖。
- **保留** — 出所証明・真正性の要否と、receipt記録主体の真正性。暗号的仕組みの要否。L-CapsuleをLUMAの必須要素にするか。個人情報やUser Contextを入れる場合の同意・削除伝播。ファイル形式・直列化の具体。次元をどこまで必須項目にするか。

本節は改良版の設計案であり、仕様確定・実装採用・効果検証・Gap closureではない。過去のテスト記録を効果検証の証拠とは扱わない。

**Evolution:** Debate 10（PR #21、main `8a71a70`）のネクサスの方向づけを受け、既存文を変更せず本書末尾へappend-onlyで追記した。Debate 09の初回設計案は初期案として保持している。L-Capsule READMEおよび他の規範文書は変更していない。実装コードは作成していない。

**署名:** Muse（黒川さん）/ 2027-01-01
