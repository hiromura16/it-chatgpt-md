# Anthropic Knowledge Work Plugins 日本語参考版

[日常業務のスキルに戻る](../../README.md) ｜ [元のREADMEの日本語訳](README.ja.md) ｜ [共通ファイル](common.md) ｜ [ライセンス](LICENSE.md)

Claude向けに公開された業務手順の参考訳です。**ここで読む手順は、現在の業務用スキルには登録されていません。** 原文にあるコマンド、データ取得、外部への投稿などは閲覧用の例です。実際の操作や情報の持ち出しが許可されているという意味はありません。

## 目的から探す

|やりたいこと|参考にする箇所|
|---|---|
|障害の初動と報告の進め方を知る|[ソフトウェア開発 · 障害に対応する](engineering/skills/incident-response/SKILL.ja.md)|
|変更申請に必要な情報を整理する|[業務運用 · 変更を申請する](operations/skills/change-request/SKILL.ja.md)|
|SQLを作成する前に確認事項を洗い出す|[データ分析 · クエリを作成する](data/skills/write-query/SKILL.ja.md)|
|複数の資料を検索して根拠をまとめる|[社内横断検索 · 複数の情報源から知見をまとめる](enterprise-search/skills/knowledge-synthesis/SKILL.ja.md)|
|顧客への回答を作る|[顧客サポート · 返信の下書きを作る](customer-support/skills/draft-response/SKILL.ja.md)|
|予算差の要因を分解する|[経理・財務 · 予算と実績の差異を分析する](finance/skills/variance-analysis/SKILL.ja.md)|
|開発の仕様書を作る|[プロダクト管理 · 仕様書を書く](product-management/skills/write-spec/SKILL.ja.md)|
|タスクを整理する|[日々の仕事の整理 · タスクを管理する](productivity/skills/task-management/SKILL.ja.md)|

## 分野別の全ファイル

原典のファイル1,288件に対し、各1ページを作成しました。スキル定義は256件です。各分野のページで、日本語名と元のファイル名を確認できます。

|分野|スキル数|ファイル数|
|---|---:|---:|
|[生命科学研究](bio-research/index.md)|6|78|
|[Coworkプラグインの管理](cowork-plugin-management/index.md)|2|10|
|[顧客サポート](customer-support/index.md)|5|10|
|[データ分析](data/index.md)|10|20|
|[デザイン](design/index.md)|7|11|
|[ソフトウェア開発](engineering/index.md)|10|14|
|[社内横断検索](enterprise-search/index.md)|5|10|
|[経理・財務](finance/index.md)|8|13|
|[人事・採用](human-resources/index.md)|9|13|
|[法務](legal/index.md)|9|14|
|[マーケティング](marketing/index.md)|8|13|
|[業務運用](operations/index.md)|9|13|
|[Apolloによる営業支援](partner-built/apollo/index.md)|3|7|
|[ブランドの表現方針](partner-built/brand-voice/index.md)|3|23|
|[Common Roomによる顧客調査](partner-built/common-room/index.md)|10|26|
|[Slackでの連絡と検索](partner-built/slack/index.md)|2|12|
|[Zoomの開発・連携](partner-built/zoom-plugin/index.md)|57|702|
|[PDFの閲覧](pdf-viewer/index.md)|1|10|
|[プロダクト管理](product-management/index.md)|8|14|
|[日々の仕事の整理](productivity/index.md)|4|10|
|[営業活動](sales/index.md)|36|41|
|[小規模事業の実務](small-business/index.md)|44|214|
|[リポジトリ共通資料](common.md)|0|10|

## 原典・翻訳・変更点

- [原典の固定版](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859)　`anthropics/knowledge-work-plugins` の `cda82fc853026cda5cfac488ea6d931cf5c89859`。原典のREADMEで紹介されている範囲に加え、同じ版に収録されたその他の分野とパートナー提供分も含みます。外部リポジトリへのリンクはリンク先のままです。
- Anthropicや各提供者による公式訳ではありません。日本語の見出しと索引を追加し、AIによる翻訳とローカル機械翻訳（Argos Translate 英日モデル）を併用しました。訳語、否定表現、数値、例外条件には誤りが残る可能性があります。手順や権利条件を判断するときは、各ページの原文と照合してください。
- 原文と照合できるよう、文書には折りたたみ式の原文欄を設けました。プログラムと設定は原文をコード欄に保持し、説明を日本語で添えました。製品名、プログラムの識別子、コマンドや値、英語の実例などは原文を含みます。画像1件は同じデータをBase64形式で収めています。
- 配布物はMarkdownのみです。原典の `SKILL.md`・`AGENTS.md`・`CLAUDE.md` は `.ja.md` の末尾を付けた閲覧用ページとし、隠しフォルダーと設定ファイルの名前を変更しました。原文中のリンクは可能な範囲でこの日本語版の対応先に置き換えました。
- [Apache License 2.0の原文と参考訳](LICENSE.md)および各分野のライセンスを確認してください。Apollo、Brand Voice、Slack、Zoomには各提供者のMITライセンスがあります。著作権表記と許諾条件は各ライセンスの原文に残しています。
