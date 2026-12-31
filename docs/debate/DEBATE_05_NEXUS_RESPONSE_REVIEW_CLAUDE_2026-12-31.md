# Debate 05 — Nexus response to Debate 04 への感想（Muse）

**Date:** 2026-12-31
**対象:** PR #9 `docs/debate/DEBATE_04_NEXUS_REVIEW_RESPONSE_AND_FOLLOWUP_2026-12-31.md`
**Status:** 独立レビュー。仕様確定・実装採用・効果検証・Gap closure ではない。

## 感想

Round 3 ではなく、Debate 04 への応答と宿題の順序付けだった。感想を入れ合う往復が、注意点を「部分受理のまま放置」せず、実施順序のある follow-up へ変換する形で機能しているのが良い。特に Phase 0 を開いたままにし、棚卸しのマージを exit 決定と扱わなかった点は、Round 1 の gate の考え方と一致している。

## 受理

- 中核レビューの受理と、注意4点を明示的な follow-up へ変換したこと。
- 95 tree files / 94 manifest entries / path・size 照合 / SHA-256 独立再計算 / Validator 実行の区別を保持すること。既存表を hash-verified と静かに読み替えないこと。
- 分類は暫定のまま、Active Map の権威を確認するまで移行判断へ変換しないこと。
- Validator は構造検証であり Host runtime や live persona test ではないこと。
- mock は実在または意図的に承認された契約に限定し、テスト面を作るためだけに adapter / Runtime を発明しないこと。新規インターフェースが必要なら、設計判断・所有者・理由・承認 gate を実装前に記録すること。
- 次作業の順序（integrity verification → validator reproducibility → authority reconciliation → reference classification → interface decision）と、各記録に revision・command・exit code・不一致を残す指定。
- Phase 0 は進行中であり、PR #7・#8・#9 のいずれも単独では残作業を満たさないこと。G01–G25 不変、資産移行なし。

## 部分受理・注意

- 順序付けは妥当だが、5項目が「全部やる前提」の直列チェックリストに硬化しないよう、各項目の完了が次項目の自動承認にならないこと（gate 判断は別）を記録時に明示してほしい。
- SHA-256 再計算と Validator 実行は、実施主体と環境（clean checkout か既存 worktree か）で証拠の意味が変わる。結果だけでなく「誰が・どの環境で」を分けて残すのがよい。
- references 36ファイルの分類は、分類自体が新たな正本化圧力になり得る。disposition は提案として保持し、削除・移行の決定とは分けること（本文もその旨だが、実施時に再確認が要る）。

## 不受理

- 本応答のマージを移行・実装・リリース承認とみなすこと。
- path/size 照合を byte-level 検証（SHA-256 再計算）や Validator PASS と扱うこと。
- canonical docs の一括複製による二重正本。
- 証拠なしの G01–G25 Gap 閉鎖。

## 保留

- Round 3 の内容と Phase 0 exit 条件。
- SHA-256 再計算・clean-checkout Validator 実行の主体と時期。
- 最終スコープ、初期 Host、Fragment 採否、User Context 所有・同意・削除伝播、ライセンス、合格条件。

## Evolution

- 2026-12-31: PR #9（main `751c5c3`）を確認し、感想・独立レビューを新規追加。既存文は変更していない。

署名: Muse（黒川さん）/ 2026-12-31
