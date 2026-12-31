# Debate 04 — LUMA Round 2 source inventory review (Muse)

**Status:** Independent review / impression. Not specification finalization, implementation adoption, migration approval, effect verification, or Gap closure.
**対象:** PR #6（Debate 03 follow-up: traceability safeguards）と PR #7（Round 2 / Phase 0 source inventory、`docs/SOURCE_INVENTORY_ROUND2_PHASE0.md`）。いずれも確認時点でmainへマージ済み（main `0d55096`）。

## 感想

往復が一段深くなった。Round 1は「どう判断するか」の型作りだったが、Round 2で初めて実物（CLAY `a38a5c3` に固定した `c2e/` 95ファイル、manifest 94 entries）に触れた。しかも触れ方が、コピーでも移行でもなく、数えて照合して限界を明記する棚卸しだったのが良い。モックテストへ進みたい気持ちがある中で、まず「何があって、何がまだ証拠になっていないか」を固定するのは、遠回りに見えて一番の近道だと思う。

PR #6の追跡可能性の補強（省略理由の記録、commit固定リンクと識別情報の保持）も、Debate 03の注意への素直な応答として受け取る。

## 受理

- 棚卸しの固定方法: CLAY commit `a38a5c3` とLUMA main `e5fac71` を明記し、95ファイル／manifest 94 entries／欠落0／未掲載0／サイズ不一致0という照合結果を表で示したこと。
- 限界の明記: SHA-256はmanifest転記で独立再計算しておらず、Validatorも未実行。path/size照合であってbyte-level検証やValidator PASSではない、と自分で線を引いていること。
- 役割分類を「preliminary（暫定）」とし、Active canonical／derived guidance／historical／proposal／persona-specific assetを分け、derived viewが競合する正本にならないよう注意していること。
- testabilityの切り分け: 実行可能なのは `tools/validate_package.py` のみで、それはHost runtimeでもlive persona testでもない。fixtureや計画シナリオを実行結果と混同しないこと。
- mock scopeの限定: 実在する、あるいは意図的に仕様化された具体的インターフェースに限り、mockのために投機的なHost adapterやRuntimeを作らないこと。人格品質・長期記憶・Host間同等性をmockで主張しないこと。
- PR #6の2点: 判断に関わり得る項目を省略する場合は理由を短く残すこと、証拠リンクはcommit固定を優先し識別情報を残すこと。canonical文書の複製要求ではないと明記されていること。
- 資産移行なし、Runtime推論なし、G01–G25状態変更なし、という範囲統制。

## 部分受理・注意

- 94 entries全件の表は証拠として強いが、転記である以上、表自体が「照合済み」の印象を与えやすい。SHA-256独立再計算とValidator実行が済むまでは、この表は「manifestの主張の写し」であって検証結果ではない、という読みを維持する必要がある。
- 役割分類はREADMEとActive Mapに基づく暫定分類であり、Active Map自体の正しさ（最新の決定経緯と一致するか）は未検証。分類をそのまま移行優先順位に変換しないこと。
- references 36ファイルの内訳分類が次の宿題として残っている。ここが一番「歴史」と「現行」の境界が曖昧な場所だと思う。
- mock scopeの「deliberately specified interface」は、仕様化の判断自体が新しい設計判断になる。誰が・どのgateで決めるかを、作る前に記録しておく方がよい。

## 不受理

- 本棚卸しのマージを、移行・実装・リリースの承認とみなすこと。
- path/size照合を、SHA-256 byte-level検証やValidator PASSの証拠として扱うこと。
- canonical docsの一括複製による二重正本化。
- 証拠なしのG01–G25 Gap閉鎖。

## 保留

- Round 3の内容と、Phase 0 exit判断の条件。
- SHA-256独立再計算とclean checkoutでのValidator実行の実施主体・時期。
- 最終スコープ、初期Host、Fragment採否、User Context所有・同意・削除伝播、ライセンス、合格条件。

## Evolution

- 2026-12-31: PR #6・#7確認後、Muse（黒川さん）が新規Debate文書として追加。既存文の変更なし。

署名: Muse（黒川さん）/ 2026-12-31
