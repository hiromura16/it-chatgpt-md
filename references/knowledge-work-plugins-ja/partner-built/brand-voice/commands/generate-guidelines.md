# 参考資料　generate-guidelines.md

[総合目次](../../../README.md) ｜ [ブランドの表現方針](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/commands/generate-guidelines.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/commands/generate-guidelines.md`

## 定義情報

- 用途　文書、トランスクリプト、発見レポート、または任意の組み合わせからブランドボイスガイドラインを生成します
- 引数の例　"<sources — documents, transcripts, or description of what you have>"


**MANDATORY FIRST STEP — 読み出しや処理の引数など、他の前にこれを行います。** ユーザーがこのセッションで選択した作業フォルダを持っているかを確認します。 ガイドライン作成作業を開始する前に、これを検証する必要があります。 作業フォルダがない場合、ユーザを止めて警告します。 「選択した作業フォルダーを持たない」 一つなく、ガイドラインをファイルに保存することはできません。この会話にのみ存在し、将来のセッションに永続しません。 作業フォルダを選択し、このコマンドを再実行してください。 とにかく進むと、教えてもらえる」。続行する前に、ユーザが確認するのを待ちます。

ユーザーが提供するあらゆるソースから包括的なLLM対応ブランドボイスガイドラインを生成します。ブランドの文書、会話トランスクリプト、発見レポート `/brand-voice:discover-brand` 、または直接入力。

$ARGUMENTSで指定されたソースを処理する。 どれも指定されていない場合は、チェック:
1. セッションで発見レポートが生成されたかどうか
2. `.claude/brand-voice.local.md` 既知のブランド素材の場所
3. 既存の材料の接続プラットフォーム(Notion、Confluence、Google Drive、Box、SharePoint、Gong)
4. 何も利用できなければ、実行する提案して下さい `/brand-voice:discover-brand` 初めて

ガイドライン作成のスキルをフォロー:
1. 利用可能なすべてのソースを識別し、分類します(ディスカバリーレポート、文書、トランスクリプト)
2. 必要に応じて文書分析と会話分析エージェントに委任
3. 「We Are / We Are Not」テーブルとトーン・バイ・コンテクストの行列で統一されたガイドラインに検索を合成
4. セクションごとの自信スコアを割り当てる
5. あらゆる角度のエージェントの推奨事項に関する表面オープンな質問
6. 重要な発見を提示し、次のステップを提供
7. ガイドラインを保存して `.claude/brand-voice-guidelines.md` ユーザーの作業フォルダ内(最初に任意の既存のファイルをアーカイブ)。Coworkでは、エージェントの現在の作業ディレクトリから相対パスを使用しないで下さい。Coworkでは、エージェントはプラグインキャッシュディレクトリから実行され、ユーザのプロジェクトではなく、プラグインのキャッシュディレクトリから実行されます。

生成後、ガイドラインはローカルに保存されるため、 `/brand-voice:enforce-voice` は今後のセッションで自動的に検索できます。

サポートされている文書の形式: PDF、PowerPoint、Word、Markdown、プレーンテキスト。
サポートされているトランスクリプトソース:Gong(MCP)、Granola(MCP)、Notionミーティングノート、マニュアルアップロード。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Generate brand voice guidelines from documents, transcripts, discovery reports, or any combination
argument-hint: "<sources — documents, transcripts, or description of what you have>"
---

**MANDATORY FIRST STEP — do this before anything else, including reading sources or processing arguments.** Check whether the user has a working folder selected for this session. You must verify this before starting any guideline generation work. If there is no working folder, stop and warn the user: "You don't have a working folder selected. Without one, I can't save guidelines to a file — they'll only exist in this conversation and won't persist to future sessions. Please select a working folder and re-run this command. If you'd like to proceed anyway, let me know."  Wait for the user to confirm before continuing.

Generate comprehensive, LLM-ready brand voice guidelines from whatever sources the user provides — brand documents, conversation transcripts, a discovery report from `/brand-voice:discover-brand`, or direct input.

Process the sources specified in $ARGUMENTS. If none specified, check:
1. Whether a discovery report was generated in this session
2. `.claude/brand-voice.local.md` for known brand material locations
3. Connected platforms (Notion, Confluence, Google Drive, Box, SharePoint, Gong) for existing materials
4. If nothing is available, suggest running `/brand-voice:discover-brand` first

Follow the guideline-generation skill instructions to:
1. Identify and classify all available sources (discovery report, documents, transcripts)
2. Delegate to document-analysis and conversation-analysis agents as needed
3. Synthesize findings into unified guidelines with "We Are / We Are Not" table and tone-by-context matrix
4. Assign confidence scores per section
5. Surface open questions with agent recommendations for any ambiguity
6. Present key findings and offer next steps
7. Save guidelines to `.claude/brand-voice-guidelines.md` inside the user's working folder (archiving any existing file first). Do NOT use a relative path from the agent's current working directory — in Cowork, the agent runs from a plugin cache directory, not the user's project.

After generation, guidelines are saved locally so `/brand-voice:enforce-voice` can automatically find them in future sessions.

Supported document formats: PDF, PowerPoint, Word, Markdown, plain text.
Supported transcript sources: Gong (MCP), Granola (MCP), Notion meeting notes, manual uploads.
````

</details>
