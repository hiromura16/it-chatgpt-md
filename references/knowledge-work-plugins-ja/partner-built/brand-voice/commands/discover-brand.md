# 参考資料　discover-brand.md

[総合目次](../../../README.md) ｜ [ブランドの表現方針](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/commands/discover-brand.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/commands/discover-brand.md`

## 定義情報

- 用途　ブランドの素材のコネクティッドプラットフォームを検索し、発見レポートを作成します。
- 引数の例　「検索する会社名やプラットフォーム」


ユーザーの接続されたエンタープライズプラットフォームでブランド素材を発見してください。Notion、Confluence、Google Drive、Box、SharePoint、Figma、Granola、およびSlackを検索して、ブランドのガイドライン、スタイルガイド、メッセージングフレームワーク、テンプレート、会話トランスクリプトを検索します。

$ARGUMENTS に会社名が含まれている場合、対象の検索に使用します。プラットフォームを指定した場合は、それらのプラットフォームへの検索を制限します。

何かを他のものにする前に、簡単に実行するのは、その処理が接続されたプラットフォームを検索し、検出レポートを作成して、(オプション) 作業フォルダでブランドガイドラインを`.claude/brand-voice-guidelines.md`に生成し保存します。 明示的に承認するまで、何も保存されません。 2-3文への向きをキープしてください。 ワークフロー全体を整形しません。

発見ブランドスキルの指示に従ってください:
1. 設定(会社名、有効化プラットフォーム、検索深さ)は`.claude/brand-voice.local.md`をチェックします。
2. プラットフォームのカバレッジを検証(ドキュメントプラットフォームがない場合、ギャップがないか警告)
3. ユーザとスコープを簡略的に確認する(プラットフォームにはトランスクリプトが含まれるか?)
4. 自律4相検索のための発見ブランド代理店に委任
5. ソース、ブランド要素、競合、オープン質問で構造化された発見レポートを提示
6. 次の手順を実行: ガイドラインを生成し、オープンな質問を解決し、レポートを保存したり、検索を拡大したりする

**プラットホームの検証:**
- **プラットフォームなし** が接続されている場合は、プラグインがサポートする MCP サーバー (Notion, Atlassian Confluence, Box, Figma, Gong, Granola, Microsoft 365) と Google Drive および Slack がネイティブ Claude統合として利用可能であることをユーザーに知らせます。
- **ドキュメントプラットフォームなし**(Notion、Confluence、Google Drive、Box、Microsoft 365)が接続されている場合は、Slack、Gong、Granola、Figmaなどの補足プラットフォームのみが接続されています。 「ドキュメントストレージプラットフォームに接続されていない」というユーザーを停止し、ユーザーに指示します。 ブランドガイドラインとスタイルガイドは、ほぼ常にGoogleドライブ、SharePoint、Notion、Confluence、またはBoxに住んでいます。 発見を実行する前に少なくとも1つに接続してください。
- **第一次ファイルストレージなし**(Google Drive, Microsoft 365, Box)が接続されている場合、警告:「主要なファイルストレージプラットフォームの1つが接続されます。頻繁にこれらの上でブランド文書が作成されます。ディスカバリーは進行しますが、結果は重要なギャップを持つ可能性があります。」
- **1つのプラットフォームのみ**が接続されている場合、警告:「Discoveryは2以上のプラットフォームでクロスソース検証を有効活用します。単一のプラットフォームからの結果は自信の低いスコアになります」

---

<details>
<summary>原文を開く</summary>

````text
---
description: Search connected platforms for brand materials and produce a discovery report
argument-hint: "[company name or platforms to search]"
---

Discover brand materials across the user's connected enterprise platforms. Search Notion, Confluence, Google Drive, Box, SharePoint, Figma, Gong, Granola, and Slack for brand guidelines, style guides, messaging frameworks, templates, and conversation transcripts.

If $ARGUMENTS includes a company name, use it for targeted searches. If platforms are specified, limit search to those platforms.

Before doing anything else, briefly orient the user on what's about to happen: the process will search their connected platforms, produce a discovery report, and then (optionally) generate and save brand guidelines to `.claude/brand-voice-guidelines.md` in the working folder. Nothing is saved until they explicitly approve. Keep the orientation to 2-3 sentences — don't recite the full workflow.

Follow the discover-brand skill instructions to:
1. Check `.claude/brand-voice.local.md` for settings (company name, enabled platforms, search depth)
2. Validate platform coverage (stop if no document platforms, warn if gaps)
3. Briefly confirm scope with the user (which platforms, include transcripts?)
4. Delegate to the discover-brand agent for autonomous 4-phase search
5. Present the structured discovery report with sources, brand elements, conflicts, and open questions
6. Offer next steps: generate guidelines, resolve open questions, save report, or expand search

**Platform validation:**
- If **no platforms** are connected, inform the user which MCP servers the plugin supports (Notion, Atlassian Confluence, Box, Figma, Gong, Granola, Microsoft 365) and that Google Drive and Slack are available as native Claude integrations.
- If **no document platforms** (Notion, Confluence, Google Drive, Box, Microsoft 365) are connected — only supplementary platforms like Slack, Gong, Granola, or Figma — stop and tell the user: "You don't have any document storage platforms connected. Brand guidelines and style guides almost always live on Google Drive, SharePoint, Notion, Confluence, or Box. Please connect at least one before running discovery."
- If **no primary file storage** (Google Drive, Microsoft 365, Box) is connected, warn: "None of your primary file storage platforms are connected. Brand documents frequently live on these. Discovery will proceed but results may have significant gaps."
- If **only one platform** is connected, warn: "Discovery works best with 2+ platforms for cross-source validation. Results from a single platform will have lower confidence scores."
````

</details>
