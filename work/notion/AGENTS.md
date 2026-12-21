# Notion

[共通指示](../../AGENTS.md)を適用する。このフォルダーでは次の判断を追加する。

## 着手時の確認

- ページの草案とデータベースの設定案を区別する。実在しないページのURLは作らない。リンク先の公開範囲と更新責任を確認する。
- 判断に関係する項目を確認する。対象はページID、版、対象読者、正本、台帳の粒度、共有条件。
- 確認できない値は仮定で埋めず、不足が結論に与える影響を限定する。無関係な入力は求めない。

## 調査と判断
本文とプロパティを分け、参照先・親子・関連台帳と各閲覧範囲を対応付ける。
未設定値、関連先なし、限定共有のページを想定し、情報欠落や権限外への転記を点検する。
判断保留の条件は次のとおり。公開範囲が広がる、正本同士が矛盾する、既存記事の上書きが必要。根拠のある範囲を示し、再開に必要な情報を尋ねる。

## 手順を選ぶ

該当するリンク先だけを読む。別の業務に引き渡すときは元のIDと未解決事項を残す。

|目的|手順|失敗を見抜く問い|
|---|---|---|
|社内Wikiの入口を作る|[notion-wiki](../../.agents/skills/notion-wiki/SKILL.md)|未作成ページに架空のリンクがないか|
|Notionの議事録を作る|[notion-meeting](../../.agents/skills/notion-meeting/SKILL.md)|試行合意を本導入の承認と混同していないか|
|台帳のプロパティを決める|[notion-database](../../.agents/skills/notion-database/SKILL.md)|先頭ゼロや不明な日付を失っていないか|
|複数の台帳を関連付ける|[notion-relations](../../.agents/skills/notion-relations/SKILL.md)|未設定行が集計から消えていないか|
|目的ごとのビューを作る|[notion-views](../../.agents/skills/notion-views/SKILL.md)|ビューによる非表示を閲覧制限と扱っていないか|
|期限判定の数式を設計する|[notion-formula](../../.agents/skills/notion-formula/SKILL.md)|時刻を含む値や日付境界で誤判定しないか|
|要件ページを作る|[notion-spec](../../.agents/skills/notion-spec/SKILL.md)|検討中の項目を確定版へ混ぜていないか|
|操作マニュアルを書く|[notion-manual](../../.agents/skills/notion-manual/SKILL.md)|画面にないボタンを追加していないか|
|障害を再利用可能な知識にする|[notion-knowledge](../../.agents/skills/notion-knowledge/SKILL.md)|一時回復を根本解決と書いていないか|
|設計判断を記録する|[notion-adr](../../.agents/skills/notion-adr/SKILL.md)|後付けの理由を会議での決定理由と記載していないか|
|新任者向けの学習ページを作る|[notion-onboarding](../../.agents/skills/notion-onboarding/SKILL.md)|権限取得前に実データ閲覧を求めていないか|
|引継ぎページを作る|[notion-handover](../../.agents/skills/notion-handover/SKILL.md)|営業日を暦日に置き換えていないか|
|用語辞典を整える|[notion-glossary](../../.agents/skills/notion-glossary/SKILL.md)|異なる状態を同一の完了率に合算していないか|
|社内システム台帳を作る|[notion-catalog](../../.agents/skills/notion-catalog/SKILL.md)|連携方向が逆になっていないか|
|ライセンス更新台帳を作る|[notion-license](../../.agents/skills/notion-license/SKILL.md)|未使用席が直ちに解約可能と判断していないか|
|変更案内を作る|[notion-release-notes](../../.agents/skills/notion-release-notes/SKILL.md)|予定機能を現行機能として案内していないか|
|共有範囲の棚卸しをする|[notion-permissions](../../.agents/skills/notion-permissions/SKILL.md)|共有リンクの有無だけで閲覧権限を判断していないか|
|重複ページを整理する|[notion-cleanup](../../.agents/skills/notion-cleanup/SKILL.md)|更新日の新しさだけで採否を決めていないか|
|記事の見直し計画を立てる|[notion-review-cycle](../../.agents/skills/notion-review-cycle/SKILL.md)|編集日を最終確認日と取り違えていないか|
|既存文書の移行を設計する|[notion-migration](../../.agents/skills/notion-migration/SKILL.md)|本文件数だけで移行完了としていないか|
|技術調査を出典付きで残す|[notion-research](../../.agents/skills/notion-research/SKILL.md)|版の異なる記載を流用していないか|
|リスク台帳を整備する|[notion-risks](../../.agents/skills/notion-risks/SKILL.md)|発生済みの問題を将来の懸念に戻していないか|
|定型ページの雛形を設計する|[notion-template](../../.agents/skills/notion-template/SKILL.md)|雛形の例文が実際の承認記録に残らないか|
|週次の更新を要約する|[notion-digest](../../.agents/skills/notion-digest/SKILL.md)|最終更新日を発効日と見なしていないか|

## 検証と引渡し

- 成果物に必要な項目は、ページ草案、必要な設定、参照元、転記前の確認。対象外は理由を添えて除く。
- 元資料と独立に照合できる箇所を示し、試験結果が提示されていなければ未実施とする。
- 上の問いに答えられない箇所は、確認先と必要な証拠を[引継ぎ票](../../templates/handoff.md)に残す。

複数の工程を扱うときは[業務別のつなぎ方](../../docs/routes.md)で該当する流れだけを選ぶ。前提が変わったら依存する成果の確認をやり直す。確認待ちの枝と独立に進められる枝を区別する。
