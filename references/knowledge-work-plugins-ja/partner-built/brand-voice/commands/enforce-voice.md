# 参考資料　enforce-voice.md

[総合目次](../../../README.md) ｜ [ブランドの表現方針](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/commands/enforce-voice.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/commands/enforce-voice.md`

## 定義情報

- 用途　コンテンツ制作にブランドガイドラインを適用
- 引数の例　"<content request>"


**MANDATORY FIRST STEP — コンテンツリクエストの読み込みや処理など、他の前にこれを行います。** ユーザーがこのセッションで選択した作業フォルダを持っているかを確認します。 執行作業を開始する前に、これを検証する必要があります。 作業フォルダがない場合、ユーザを止めて警告します。 「選択した作業フォルダーを持たない」 一つなく、前のセッションから保存されたガイドラインを読み込むことはできません。この会話で生成されるガイドラインは将来のセッションのために保存されません。 作業フォルダを選択し、このコマンドを再実行してください。 とにかく進むのが好きなら(このセッションではガイドラインのみが使用可能です)、続行する前に確認するユーザを待ってください。

ユーザーのブランドガイドラインをロードし、$ARGUMENTSで提供されるコンテンツリクエストにそれらを適用します。

このシーケンスを使用してブランドガイドラインを検索(見つかったらすぐに停止)
1. セッションコンテキスト — この会話で以前のガイドラインが生成されたかどうかをチェック
2. ローカルガイドラインファイル — ユーザーの作業フォルダ内の`.claude/brand-voice-guidelines.md`をチェックします。エージェントの現在の作業ディレクトリ(Coworkでは、エージェントはプラグインキャッシュディレクトリから実行されます)から相対パスを使用しないでください。 作業フォルダーが設定されていない場合は、この手順をスキップします。
3. 見つからない場合は、ユーザが`/brand-voice:discover-brand`、`/brand-voice:generate-guidelines`を実行するか、またはガイドラインを直接貼り付けるようにしてください。

ガイドラインが読み込まれると、ブランド・ボイス・執行のスキル指示に従って次の手順を実行します。
1. コンテンツリクエストを分析(タイプ、オーディエンス、キーメッセージ、要件)
2. 音声定数(「We Are / We Are Not」)と、コンテキスト(形式、エネルギー、技術的深さ)のフレックス調子を適用します。
3. 音声、トーン、メッセージング、用語ガイドラインを適用したコンテンツを生成
4. ブランドに対する出力を検証して、
5. 制作したブランド選択の簡単な説明でコンテンツを発表
6. コンテンツに影響を及ぼすガイドラインから、質問を開く
7. フィードバックに基づく精製を提供

---

<details>
<summary>原文を開く</summary>

````text
---
description: Apply brand guidelines to content creation
argument-hint: "<content request>"
---

**MANDATORY FIRST STEP — do this before anything else, including loading guidelines or processing the content request.** Check whether the user has a working folder selected for this session. You must verify this before starting any enforcement work. If there is no working folder, stop and warn the user: "You don't have a working folder selected. Without one, I can't load saved guidelines from a previous session, and any guidelines generated in this conversation won't be saved for future sessions either. Please select a working folder and re-run this command. If you'd like to proceed anyway (guidelines will only be usable in this session), let me know."  Wait for the user to confirm before continuing.

Load the user's brand guidelines and apply them to the content request provided in $ARGUMENTS.

Find brand guidelines using this sequence (stop as soon as found):
1. Session context — check if guidelines were generated earlier in this conversation
2. Local guidelines file — check for `.claude/brand-voice-guidelines.md` inside the user's working folder. Do NOT use a relative path from the agent's current working directory (in Cowork, the agent runs from a plugin cache directory). If no working folder is set, skip this step.
3. If not found, ask the user to run `/brand-voice:discover-brand`, `/brand-voice:generate-guidelines`, or paste guidelines directly

Once guidelines are loaded, follow the brand-voice-enforcement skill instructions to:
1. Analyze the content request (type, audience, key messages, requirements)
2. Apply voice constants ("We Are / We Are Not") and flex tone for context (formality, energy, technical depth)
3. Generate content applying voice, tone, messaging, and terminology guidelines
4. Validate output against brand do's and don'ts
5. Present the content with a brief explanation of brand choices made
6. Note any open questions from guidelines that affect this content
7. Offer to refine based on feedback
````

</details>
