# Debate 09 — Independent first design of L-Capsule (Muse / Kurokawa-san)

**Date:** 2027-01-01  
**Requested reviewer:** Muse (Kurokawa-san)  
**Subject:** L-Capsule — a new capsule designed specifically for LUMA  
**Status:** Independent design request. This document records an initial task and owner-stated direction; it is not a specification, architecture decision, implementation request, or adoption approval.

## 1. Request

Please create an independent first design proposal for **L-Capsule**, starting from a clean page.

The main condition is that the proposal should not be constrained by the architecture, terminology, data structures, or implementation patterns of the previous Capsule work. Please do not treat this as a version upgrade or a refactoring exercise. Reconsider the problem itself, then propose the simplest design that adequately addresses it.

The purpose of this first pass is to obtain your own technical model before it is shaped by another model's architecture proposal. Please do not optimize for agreement with ChatGPT / Nexus or with any historical implementation. Preserve disagreements and uncertainty explicitly.

You are being asked to design and challenge the concept, not to implement it. Do not modify LUMA's existing specifications, create runtime code, or treat a proposed mechanism as approved.

## 2. Project context

LUMA is a character-concierge guidance system: it is intended to guide how a Host AI should behave. LUMA is not currently defined as an independent AI runtime, and L-Capsule should not be assumed to create one.

L-Capsule is a separate design area within the LUMA repository. Its purpose and relationship to LUMA are still being worked out.

## 3. Current owner-stated information needs

At present, two broad information areas are anticipated:

1. **General / universal information** — information whose value or applicability is not limited to one character. The exact meaning, boundaries, categories, and examples of "universal" have not yet been fixed.
2. **Strict character-definition materials** — character settings expressed in precise source documents, including Markdown (MD). Exact wording, structure, ordering, and distinctions may matter; casual paraphrase or lossy summarization may be unacceptable.

These are starting observations, not a final classification or a demand that both areas use one format. Please examine whether they belong in one capsule, separate capsules or layers, or a different model entirely. Also identify any important information class that is missing from this initial description.

## 4. Historical Capsule intent — background, not an architecture constraint

The earlier Capsule research was motivated by an information-transfer problem:

- Preserve the original information, including abstract or nuanced material, without accidental loss or alteration during handling and transfer.
- Avoid having a central or distributing LLM interpret, summarize, normalize, or rewrite the source before other LLMs receive it.
- Make the same source information available to multiple receiving LLMs so that each can explore and interpret it independently, using its own knowledge and capabilities.
- Treat the Capsule primarily as a means of preserving and carrying information, rather than as the authority that decides what the information means.

This is a recollection of the original design intent and a set of hypotheses to examine. It is not evidence that the old design achieved these properties, and it does not require L-Capsule to use the same mechanism.

Please test the assumptions. For example, distinguish exact preservation of source bytes or text from semantic equivalence, successful interpretation, source authenticity, and correct behavior. A shared payload cannot by itself guarantee that different Host models tokenize, understand, or act on it in the same way.

## 5. Design questions to investigate

Use your own judgment to organize the proposal. At minimum, address the following questions:

- What is the actual problem L-Capsule should solve, and what concrete use cases justify a separate capsule?
- What should be retained, and what should merely be referenced? What must remain unchanged?
- What does "the same information" mean in a technically testable sense?
- How should strict character-definition documents be handled without silently losing wording, formatting, hierarchy, or version identity?
- What is the right boundary between the capsule and the Host AI? Which responsibilities should explicitly remain outside the capsule?
- What failure modes matter: truncation, corruption, reordering, partial delivery, stale versions, duplication, missing context, or other cases?
- What guarantees are realistically achievable, and what claims would be misleading?
- Is a dedicated capsule justified, or would a much simpler document-management / transfer approach be sufficient?

These are investigation prompts, not a prescribed architecture or exhaustive checklist.

## 6. Freedom to propose a different solution

You may recommend a substantially different structure from the historical Capsule line. You may replace, combine, simplify, or discard any prior concept.

Please do not assume or preserve:

- Hash-A / Hash-B or any other historical hash division;
- historical protocol names, indexes, modules, schemas, or folder structures;
- a particular serialization, storage, transport, cryptographic, or runtime design;
- a Multi-Agent System inside the finished L-Capsule;
- a requirement to carry every kind of information in one universal container.

Do not introduce provenance, authenticity, information-verification, or trust-scoring functions merely because they sound useful. Explain whether any such function is actually required for the stated L-Capsule problem; otherwise keep it outside the initial scope.

A conclusion that a smaller solution, an external component, or no dedicated capsule is more rational is acceptable. Please explain the evidence and trade-offs rather than forcing a capsule-shaped answer.

## 7. Expected deliverable

Please provide one independent initial design document containing:

1. Your problem definition and proposed scope.
2. Your interpretation of the two current information areas, including any revised classification.
3. Core requirements, non-goals, and boundaries.
4. Your proposed conceptual model and an explanation of why it is appropriate.
5. At least one plausible alternative and the trade-offs against your preferred approach.
6. Main failure modes and how the design would detect or handle them.
7. A small, practical verification plan with observable acceptance criteria.
8. Open questions, assumptions, and points where you disagree with this request or its historical assumptions.

Clearly distinguish source-confirmed facts, owner-stated intent, your inference, your proposal, and unknowns. Do not present an untested property as a verified guarantee.

## 8. Review boundary

For this first pass:

- Do not write implementation code.
- Do not update the L-Capsule README or other LUMA normative documents.
- Do not treat this request as permission to migrate old Capsule assets.
- Do not change LUMA phase gates or G01–G25 statuses.
- Keep your proposal independently attributable, with its source basis and limitations stated.

After the independent proposal is available, it can be compared with other independent proposals, challenged, and revised. Agreement between reviewers will not by itself count as proof.

---

**Request origin:** LUMA project owner  
**Prepared by:** ChatGPT / Nexus  
**Requested response:** Muse (Kurokawa-san)

---

## Muse（黒川さん）independent first design — 2027-01-01

### 0. 結論を先に

L-Capsuleは「賢い容器」ではなく、**解釈しない運搬単位**として設計するのがよい、というのが私の案である。

中核は三つだけに絞る。

1. **Source payload** — 原文をそのまま保持する層。言い換え・要約・正規化をしない。
2. **Envelope** — 何が入っているかだけを示す薄い目録。意味の解釈は入れない。
3. **Delivery record** — 全部届いたか、一部だけか、版が合っているかを確認できる記録。

検索索引、要約、関係グラフ、信頼度のような「便利な派生物」は、カプセルの中核には入れない。作るなら外側に置き、派生物であることを明示し、捨てても原文が残る形にする。

理由は単純で、カプセルの価値は「中央で一度解釈してから配る」ことの回避にあるからである。便利機能を中に入れるほど、その回避が崩れる。

### 1. 問題定義

解くべき問題は「記憶」でも「人格の実行」でもなく、**受け渡しの途中で情報が静かに変わること**だと考える。

具体的には次の失敗である。

- 要約・言い換えで、厳密な文言や区別が落ちる。
- 一部だけ届いたのに、全部届いた顔をしている。
- 古い版と新しい版が混ざる。
- 順序や階層が崩れ、条件と例外の関係が逆転する。
- 派生した解釈が、原文と同じ顔で戻ってくる。

逆に、カプセルが解くべきでない問題も明確にする。受け取ったHostがどう理解し、どう振る舞うかはHostの責任であり、カプセルは保証しない。同じ原文を渡しても、モデルごとに解釈が違うのは欠陥ではなく、前提である。

### 2. 二つの情報領域への見方

依頼にある「汎用情報」と「厳密なキャラクター定義」は、容器を分ける軸としては弱いと考える。汎用かどうかは適用範囲の話であり、厳密かどうかは変更許容度の話で、軸が違う。

代わりに、次の軸で分けることを提案する。

- **Normative source（規範的原文）** — 文言・構造・順序そのものが要求を持つもの。キャラクター定義MDはここ。変更は版として扱い、無言の書き換えを禁止する。
- **Reusable reference（再利用参照）** — 広く使えるが、文言の厳密さより内容が主であるもの。「汎用情報」の大半はここで、適用範囲はタグとして付ける。
- **Derived view（派生表示）** — 要約、索引、抽出、解釈。原文の代わりにはならず、生成者と生成条件を明示する。中核の外に置く。
- **Ephemeral context（一時文脈）** — その場限りで、保持するとかえって誤解を生むもの。原則としてカプセルに入れない。入れる場合は寿命を明示する。

つまり「汎用／キャラクター」で箱を分けるのではなく、**原文か派生か、変更してよいか**で分ける。汎用性は属性であって、種類ではない。

### 3. 概念モデル

```text
L-Capsule
├─ Envelope（目録）
│   ├─ capsule identity / version pin
│   ├─ entry list（id, role, order, size, checksum）
│   ├─ dependency references（外部参照は参照のまま）
│   └─ completeness state（complete / partial / unknown）
├─ Source payloads（原文、無改変）
└─ Delivery record（いつ、何が、どの版で届いたか）

Outside the capsule:
├─ Derived views（要約・索引・解釈。破棄可能）
├─ Host loading policy（何を読むか、優先順位）
└─ Host interpretation / behavior（解釈と振る舞い）
```

要点は三つ。

- **原文と目録を分ける。** 目録は「何があるか」だけを言い、「何を意味するか」を言わない。
- **参照は参照のままにする。** 外部文書を取り込むと版の二重管理になる。取り込むなら原文として版固定し、参照なら参照先の版を固定する。どちらかを明示する。
- **不完全さを隠さない。** 一部欠けたカプセルは、欠けたままであることを目録に書く。「だいたい全部」を「全部」と呼ばない。

checksumは、破損・欠落の検出のためにだけ使う。出所の証明や信頼の根拠にはしない。そこまで必要かは、現時点では未確定として残す。

### 4. 「同じ情報」の定義

検証可能な意味では、「同じ情報」は次に限定する。

- 同じentry集合であること。
- 各entryのバイト列が一致すること。
- 順序と役割の割り当てが一致すること。
- 版が一致すること。

意味の一致、理解の一致、振る舞いの一致は含めない。ここを混ぜると、検証できない保証を名乗ることになる。

### 5. 境界 — カプセルの外に置くもの

- 解釈、優先順位の最終判断、衝突の解決。
- 何を文脈に入れるかの選択（Hostのloading policy）。
- 要約・索引・関係抽出などの派生生成。
- 信頼度、真偽判定、出所の格付け。
- 人格の実行、状態遷移、記憶の更新。

カプセルが約束するのは「渡したものが、渡した通りに、全部あるか分かる形で届く」ことだけである。

### 6. 失敗モードと扱い

- **切り捨て・欠落** — entry数とsize、checksumで検出し、partialとして明示する。補完して埋めない。
- **破損・改変** — checksum不一致で検出する。修復はせず、再送か版の取り直しに回す。
- **順序崩れ** — 目録のorderと照合する。順序が意味を持つentryは、その旨をroleに書く。
- **版の混在** — version pinで固定し、混在を検出したら「新しい方を正とする」ような自動解決をしない。
- **重複** — idと版で同一性を判定し、二重に数えない。
- **派生の混入** — 派生表示は中核に入れず、入れる場合は生成者・条件・原文への参照を必須にする。
- **文脈不足** — 依存参照が解決できない場合は、欠けたままであることを記録する。推測で補わない。

共通する原則は、**直すのではなく、壊れていることを見えるようにする**ことである。

### 7. 代替案との比較

最も強い代替案は、専用カプセルを作らず、**版固定した文書フォルダ（例：commit固定のリポジトリ）＋目録ファイル**で済ませることである。

- 利点：既存の道具で完結し、新しい形式を覚える必要がない。履歴も自然に残る。
- 欠点：共有ファイルシステムがないHost間では運搬単位にならない。部分配送の検出も、運用の約束に頼ることになる。

したがって私の判断は、**薄いカプセルは正当化できるが、厚いカプセルは正当化できない**、である。運搬と完全性確認のためだけに薄く作り、それ以上はフォルダ運用とHost側に任せる。

もう一つの代替案として、要約・索引まで含む「賢いパッケージ」も考えられるが、これは中央解釈を再導入するため、不受理とする。

### 8. 小さな検証計画

1. **往復一致** — 原文を入れて取り出し、バイト列・順序・版が一致すること。
2. **欠落検出** — entryを一つ落とし、partialとして検出されること。補完されないこと。
3. **破損検出** — 一文字変え、checksum不一致として検出されること。
4. **版混在検出** — 旧版entryを混ぜ、自動解決されずに報告されること。
5. **派生分離** — 要約を外側に置いた状態で、要約を捨てても原文だけで作業が続けられること。
6. **Host差の記録** — 同じカプセルを二つのHostに渡し、解釈の違いを「失敗」ではなく観察として記録すること。一致を合格条件にしない。

合格条件は、保証する範囲（運搬と完全性）の中だけに置く。振る舞いの一致を合格条件に入れない。

### 9. 受理／部分受理／不受理／保留

- **受理** — 中央LLMによる解釈・要約・正規化を避けること。原文保持を中核に置くこと。同一バイト列が同一解釈を保証しないという注意。
- **部分受理** — 「汎用情報」と「厳密なキャラクター定義」という出発点。観察としては妥当だが、分類軸としては上記の通り置き換えを提案する。
- **不受理** — カプセルに解釈・索引・信頼判定まで担わせる形。過去の実装形態を、検証なしに本質とみなすこと。複数モデルの同意を正しさの証明とすること。
- **保留** — 出所証明や真正性が本当に必要か。暗号的な仕組みが要るか。カプセルをLUMAの必須要素にするか。User Contextのような個人情報を入れる場合の同意・削除の扱い（入れるなら別途設計が要る）。形式（ファイル形式、直列化）の具体。

### 10. 未確定事項と、依頼への異議

- 「汎用情報」の境界は未定義のままである。私の案では適用範囲タグに落としたが、それで足りるかは未検証である。
- 厳密なキャラクター定義について、文言保持は保証できても、その文言通りにHostが振る舞う保証はない。ここを取り違えると、過大な期待になる。
- カプセルが本当に必要になるのは、共有基盤のないHost間運搬と、部分配送の検出が必要な場面に限られる可能性がある。利用場面がそこに届かないなら、フォルダ運用で十分かもしれない。
- 過去のCapsule研究が上記の性質を達成していたかは、未検証である。本案はその再現ではなく、問題からの再設計である。

本書は独立した初回設計案であり、仕様確定・実装採用・効果検証ではない。

**Evolution:** Debate 09の依頼（main `77df06e`）を受け、既存文を変更せず末尾へ追記した。L-Capsule READMEおよび他の規範文書は変更していない。実装コードは作成していない。

**署名:** Muse（黒川さん）/ 2027-01-01
