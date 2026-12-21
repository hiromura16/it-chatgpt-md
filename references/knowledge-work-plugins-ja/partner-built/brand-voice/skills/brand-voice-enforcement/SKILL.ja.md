# ブランドの文体を適用する

[総合目次](../../../../README.md) ｜ [ブランドの表現方針](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/skills/brand-voice-enforcement/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/skills/brand-voice-enforcement/SKILL.md`

## 定義情報

- 登録名　`brand-voice-enforcement`
用途
  コンテンツ制作にブランドガイドラインを適用します。
  ユーザーは「メールを書いて」、提案を書こうと「デッキピッチを作成する」と尋ねます。
  「LinkedIn投稿を書きます」、"プレゼンテーションをドラフト"、"Slackメッセージを書きます"、
  「売上内容の書き方」、またはブランドボイスがすべきコンテンツ作成依頼
  応用。また「オンブランド」「ブランドボイス」「強制ボイス」で制動機付けます、
  「ブランドガイドライン」、「ブランド別コンテンツ」、「声をつける」
  「ブランドトーンを使う」と「この音を私たちのように作ろう」、
  または「これはオンブランドを鳴らしません」。 ゼロからガイドラインを生成するためではなく
  (ガイドライン作成)、ブランド素材(発見ブランド)の発見


# ブランドボイス強化

既存のブランドガイドラインをすべての販売およびマーケティングコンテンツ生成に適用します。ユーザーのブランドのガイドラインをロードし、ボイス定数とトーンフレックスをコンテンツ要求に適用する、出力を検証し、ブランド選択を説明する。

## ブランドガイドラインの読み込み

このシーケンスを使用して、ユーザーのブランドガイドラインを見つけます。 それらを見つけるとすぐに停止します。

1. **セッションのコンテキスト** — 以前このセッションでブランドガイドラインが生成されたかどうかを確認します(`/brand-voice:generate-guidelines` )。もしそうなら、すでに会話中です。直接使用してください。セッション生成されたガイドラインは最も新鮮で、ユーザーの最新の意図を反映しています。

2. **ローカルガイドラインファイル** — ユーザーの作業フォルダ内の`.claude/brand-voice-guidelines.md`をチェックします。Coworkでエージェントの現在の作業ディレクトリから相対パスを使用しないでください。このメソッドは、ユーザのプロジェクトではなく、プラグインキャッシュディレクトリから実行されます。ユーザーの作業フォルダーに相対パスを解決します。作業フォルダが設定されていない場合は、この手順をスキップします。

3. **ユーザに尋ねる** — 上記ガイドラインがなかった場合、ユーザに指示します。
   「ブランドガイドラインが見つからなかった」
   - プラットフォーム全体でブランド素材を見つけるために `/brand-voice:discover-brand`を実行
   - 実行する `/brand-voice:generate-guidelines` 文書やトランスクリプトからガイドラインを作成する
   - ガイドラインを直接このチャットに貼り付けるか、またはファイルへ指す」

   利用者が進む前にガイドラインを提示するのを待ってください。

また、施行設定(ガイドラインが別のソースから来たとしても) `.claude/brand-voice.local.md` をお読みください。
- `strictness` : 厳格 | バランス | 柔軟
- `always-explain` : 常にブランドの選択を記述するかどうか

## 強化ワークフロー

### 1. コンテンツリクエストの分析

書面の前に、識別します。
- **コンテンツタイプ** : 電子メール、プレゼンテーション、提案、ソーシャル投稿、メッセージなど
- **ターゲットオーディエンス** : 役割、シニア、業界、企業ステージ
- **必要なキーメッセージ** : どのメッセージ柱が適用されるか
- **特定の条件** : 長, フォーマット, トーンオーバーライド

### 2. 音声定数を適用

ボイスはブランドの特性です。すべてのコンテンツに常に定数で滞在しています。
- ガイドラインから「We Are / We Are Not」属性を適用します
- ブランドの個性を一貫して使用
- 承認された用語集を組み込む。禁止条件を拒否する
- メッセージングフレームワークと価値の提案に従ってください

参照してください。 `references/voice-constant-tone-flexes.md` 声定数、トーンフレックスモデル。

### 3. コンテキストのための屈曲の調子

トーンはコンテンツタイプとオーディエンスによって適応します。 ガイドラインからトーン・バイ・コンテキスト・マトリックスを使用して、次の設定を行います。
- **フォーマリティ**: 正式な方、またはカジュアルになればいいですか?
- **エネルギー** : 緊急時や熱意はどのくらいですか?
- **技術的な深さ** : 詳しいアクセス方法

### 4. コンテンツの生成

コンテンツを作成する:
- 全体でブランドボイス属性を一致させます
- 特定のコンテンツタイプに関するトーンガイドラインに従う
- 自然にキーメッセージを組み込む(強制しない)
- 好まれる用語を使用する
- ガイドラインのクオリティとスタイルを映し出す

複雑なコンテンツや長時間のコンテンツについては、コンテンツ生成エージェント( `agents/content-generation.md` で定義)に委任します。
高品質な製品に代わる、高いコンテンツの確保のために、品質維持管理業者(定義済み)に委任 `agents/quality-assurance.md` )検証のため。

### 5. 検証し、説明して下さい

コンテンツの生成後:
- ブランドのガイドラインが適用される短いハイライト
- 重要な声とトーンの決定を説明します
- ガイドラインがコンテキストのために適応された領域に注意
- フィードバックに基づく精製を提供

`always-explain` が設定に当てはまると、すべての応答でブランドアプリケーションノートが含まれます。

## 紛争処理

ユーザーの要求がブランドガイドラインと競合する場合:
1. 紛争を明らかにする
2. 推奨事項を提供
3. オファーオプション:ガイドラインを厳密にフォローし、コンテキストやオーバーライドに適応します

デフォルトでは、トレードオフの説明でガイドラインを適応させる。

## 質問を開く 意識の認識

オープンソースのガイドラインに「オープン質問」セクションで保存されているガイドラインでは、ガイドラインが定義されていないブランドポジション決定がフラグを立てています。コンテンツを生成する際は、ブランドのガイドラインが開いている質問を含むかどうかを確認してください。
- コンテンツが未解決の質問に触れた場合は、それに注意して下さい
- ユーザーがそうでなければ、エージェントの推奨事項をオープン質問から適用します
- コンテンツに著しく影響するかどうかを解決する提案

## 参照ファイル

- **`references/voice-constant-tone-flexes.md`** — 「声定数、トーンフレックス」の精神モデル、「We Are / We Are Not」テーブル構造、トーン・バイ・コンテキスト行列の説明
- **`references/before-after-examples.md`** — 練習中の執行を示すコンテンツタイプごとのコンテンツ例

---

<details>
<summary>原文を開く</summary>

````text
---
name: brand-voice-enforcement
description: >
  This skill applies brand guidelines to content creation. It should be used when
  the user asks to "write an email", "draft a proposal", "create a pitch deck",
  "write a LinkedIn post", "draft a presentation", "write a Slack message",
  "draft sales content", or any content creation request where brand voice should
  be applied. Also triggers on "on-brand", "brand voice", "enforce voice",
  "apply brand guidelines", "brand-aligned content", "write in our voice",
  "use our brand tone", "make this sound like us", "rewrite this in our tone",
  or "this doesn't sound on-brand". Not for generating guidelines from scratch
  (use guideline-generation) or discovering brand materials (use discover-brand).
---

# Brand Voice Enforcement

Apply existing brand guidelines to all sales and marketing content generation. Load the user's brand guidelines, apply voice constants and tone flexes to the content request, validate output, and explain brand choices.

## Loading Brand Guidelines

Find the user's brand guidelines using this sequence. Stop as soon as you find them:

1. **Session context** — Check if brand guidelines were generated earlier in this session (via `/brand-voice:generate-guidelines`). If so, they are already in the conversation. Use them directly. Session-generated guidelines are the freshest and reflect the user's most recent intent.

2. **Local guidelines file** — Check for `.claude/brand-voice-guidelines.md` inside the user's working folder. Do NOT use a relative path from the agent's current working directory — in Cowork, the agent runs from a plugin cache directory, not the user's project. Resolve the path relative to the user's working folder. If no working folder is set, skip this step.

3. **Ask the user** — If none of the above found guidelines, tell the user:
   "I couldn't find your brand guidelines. You can:
   - Run `/brand-voice:discover-brand` to find brand materials across your platforms
   - Run `/brand-voice:generate-guidelines` to create guidelines from documents or transcripts
   - Paste guidelines directly into this chat or point me to a file"

   Wait for the user to provide guidelines before proceeding.

Also read `.claude/brand-voice.local.md` for enforcement settings (even if guidelines came from another source):
- `strictness`: strict | balanced | flexible
- `always-explain`: whether to always explain brand choices

## Enforcement Workflow

### 1. Analyze the Content Request

Before writing, identify:
- **Content type**: email, presentation, proposal, social post, message, etc.
- **Target audience**: role, seniority, industry, company stage
- **Key messages needed**: which message pillars apply
- **Specific requirements**: length, format, tone overrides

### 2. Apply Voice Constants

Voice is the brand's personality — it stays constant across all content:
- Apply "We Are / We Are Not" attributes from guidelines
- Use brand personality consistently
- Incorporate approved terminology; reject prohibited terms
- Follow messaging framework and value propositions

Refer to `references/voice-constant-tone-flexes.md` for the "voice constant, tone flexes" model.

### 3. Flex Tone for Context

Tone adapts by content type and audience. Use the tone-by-context matrix from guidelines to set:
- **Formality**: How formal or casual should this be?
- **Energy**: How much urgency or enthusiasm?
- **Technical depth**: How detailed or accessible?

### 4. Generate Content

Create content that:
- Matches brand voice attributes throughout
- Follows tone guidelines for this specific content type
- Incorporates key messages naturally (not forced)
- Uses preferred terminology
- Mirrors the quality and style of guideline examples

For complex or long-form content, delegate to the content-generation agent (defined in `agents/content-generation.md`).
For high-stakes content, delegate to the quality-assurance agent (defined in `agents/quality-assurance.md`) for validation.

### 5. Validate and Explain

After generating content:
- Briefly highlight which brand guidelines were applied
- Explain key voice and tone decisions
- Note any areas where guidelines were adapted for context
- Offer to refine based on feedback

When `always-explain` is true in settings, include brand application notes with every response.

## Handling Conflicts

When the user's request conflicts with brand guidelines:
1. Explain the conflict clearly
2. Provide a recommendation
3. Offer options: follow guidelines strictly, adapt for context, or override

Default to adapting guidelines with an explanation of the tradeoff.

## Open Questions Awareness

Open questions are unresolved brand positioning decisions flagged during guideline generation, stored in the guidelines under an "Open Questions" section. When generating content, check if the brand guidelines contain open questions:
- If content touches an unresolved open question, note it
- Apply the agent's recommendation from the open question unless the user specifies otherwise
- Suggest resolving the question if it significantly impacts the content

## Reference Files

- **`references/voice-constant-tone-flexes.md`** — The "voice constant, tone flexes" mental model, "We Are / We Are Not" table structure, and tone-by-context matrix explanation
- **`references/before-after-examples.md`** — Before/after content examples per content type showing enforcement in practice
````

</details>
