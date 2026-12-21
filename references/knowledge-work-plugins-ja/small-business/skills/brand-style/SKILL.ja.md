# ブランドの表現を整える

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/brand-style/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/brand-style/SKILL.md`

## 定義情報

- 登録名　`brand-style`
用途
  オーナーのブランドの外観と出力設定を設定し、更新します。
  プラグインが生成するページとドキュメントは、自動的に次のようになります。キャプチャ
  過去のWebサイトリンクや文言の説明からのブランドは、決してありません
  hex コード、カラーピッカー、またはアップロード — サンプルページでプレビューし、どのように尋ねる
  それらは彼らの出力が渡された(ビジュアルアーティファクト、Word文書、マークダウン、ノーションページ)ほしい
  Canva Docs、または最高のスキル)、およびビジネスプロファイルの両方に保存します。内部で実行
  smb-onboardは最初のセットアップで、後からだけ立っています。いつ使用すれば
  オーナーは「ブランドを更新」と「ブランド再販」と「色を変えて」と言います。
  レポートは新しい外観にマッチします。"レポートをどう与えるかを変更します"私は言葉をしたい
  代わりにdocs、"またはプラグインの外観やフォーマットについて何か
  それらを手渡す。


# ブランド スタイル

オーナーが、すべてがどのように見えるか、そしてすべてがいかにあるかをコントロールする場所
渡される。 オンボーディングの間に一度置かれる、1つとのの後でいつでも変更して下さい
文。

## ステップ1 — 今設定したものを表示する

`## Business context` ブロックをお読みください。 ブランドカラー、ロゴ、または出力
優先順位は、最初にプレーする単語で戻ります: "今あなたのページ
葉のロゴで濃厚な緑とクリームを使い、視覚的なページを手に入れましょう。
何が変化するのか? オーナーがひとつのことをアップデートして、残りの部分を再び解き放つべきではありません。

何も保存されていない場合(最初の実行、通常は`smb-onboard`)、スキップ
キャプチャするストレート。

## ステップ2 — ブランドをキャプチャし、摩擦をなくします

オーナーがほとんど何も費やす2つのパス:

- **当ウェブサイトへのリンク** サイト(WebFetch)をフェッチし、ロゴURLをプルします。
  プライマリブランドカラー(CSS、テーマ、ソーシャルビューイメージ)、および
  オーナーはリンクを貼り付けるのではなく、何もしません。 ガイダンス
  [`../smb-onboard/reference/website-research.md`](../smb-onboard/reference/website-research.md).
- **説明文です。** 「森林緑とクリーム」「風と温かみ
  灰色、「現代の法律事務所のような」。言葉を実際の色に翻訳する
  自分を。

**決して六角コード、カラーピッカー、またはファイルのアップロードを要求しません。** ブランディングコスト
過去のリンクや1つの話文、何もない。 "Skip"は常に
回答し、清潔な家のデフォルトを意味します。

## ステップ3 - 保存する前にプレビュー

小さなサンプルページを家様式のHTMLアーティファクトとしてレンダリングする
( `../../shared/artifact-style.md` ) 候補ブランドが適用された — a
タイトル、 1 つの stat タイル、短いテーブル、ステータスの丸薬 — 所有者は見ます
実際のコンポーネントを見ると、色の見本ではなく。 質問: "マッチ?"

彼らが調整する場合(「ダーカーグリーン」、 "レスクリーム")、適用し、再プレビュー。 これ
ループは安いです。将来のページごとに間違ったブランドはそうではありません。

## ステップ4 — 出力が到着する方法を尋ねる

複数の選択肢として6ウェイの選択(所有者が唯一のところに来た場合は、スキップ)
色を変更し、好みは既に保存されます:

1. **ビジュアルアーティファクト** — スタイルされたページは、ここで表示 (デフォルト)
2. **ワード・ドキュメント** — DOCX ファイルをダウンロードする
3. **マークダウン** — .md ファイルをダウンロードする
4. **Notion** — ノクションワークスペースで作成されたページ(ノクションコネクターが必要、どこに土地をすべきか尋ねる)
5. **キャンヴァ** — Canvaアカウントで作成したCanva Docs(Canvaコネクタが必要;接続されている場合は、`list-brand-kits`を実行し、どのブランドキットが適用するか、またはどれも尋ねます。 そうでなければ、Canvaに尋ねる最初のスキル)
6. **スキルを鍛える最高の** それぞれのスキルが、その仕事に合ったものを選ぶ

回答の動詞を1つとして保存します。 `visual artifacts` , `docx` , `md` ,
`notion` , `canva` , `best for skill` . 彼らがノクションまたはカンバとそれを選ぶ場合
コネクターは接続されません、とにかく貯えて下さい、配達可能がに落ちると言う
接続されるまで視覚的なアーティファクト、そしてそれを接続するのを助ける提供。

## ステップ5 - 承認で保存、

保存されるものを表示する — ウェブサイト、ブランドカラー、ロゴ、出力設定、
好みがカンバであるときCanvaのブランドのキット(名前およびid)は-待って下さい
です。それからそれらのフィールドだけを更新して下さい
`## Business context` ブロック、正確なフィールド名を入力
[`../smb-onboard/reference/onboard-checklist.md`](../smb-onboard/reference/onboard-checklist.md).
他に触れない、無声に書き過ぎない。

効果を閉じる, メカニック: "ドン — すべてのページとドキュメント
ここからは、新しい外観を使用しています。

## 何をすべきか

- **六角コード、ピッカー、またはアップロードはお尋ねください。** 1リンクまたは1つ
  文, 常に.
- **インタビュー全体を再実行しないでください。** このスキルは、一見を変えて、
  配信、その他何もない — 「私のブランドを更新」と言ったオーナーはそうではありません
  再びオンボーディングのためにサインアップ.
- **プレビューやはいせずに保存しないでください。** あらゆるブランドに適用される
  今後のページは1つの確認に値します。
- **旧配送可能を改造しないでください。** 変更は、現在から適用されます。
  過去の文書の更新を請求しないようにしました。

## 更新後

変化する内容の1行。次のステップは、それが生きているのを見ています:オファー
「月割」 (月割) `/monday-brief` )または「ビジネスのやり方」
( `business-pulse`) なので、最初のブランドページがすぐに到着します。 これ以上
3つのオファーよりも、このセッションを1回繰り返すことはありません。

---

<details>
<summary>原文を開く</summary>

````text
---
name: brand-style
description: >
  Sets and updates the owner's brand look and output preferences, which every
  page and document the plugin produces then follows automatically. Captures
  the brand from a pasted website link or a plain-words description — never a
  hex code, color picker, or upload — previews it on a sample page, asks how
  they want their outputs delivered (visual artifacts, Word docs, markdown, Notion pages,
  Canva Docs, or best-for-the-skill), and saves both to the business profile. Runs inside
  smb-onboard on first setup and stands alone forever after. Use when the
  owner says "update my brand," "we rebranded," "change my colors," "make the
  reports match our new look," "change how you give me reports," "I want Word
  docs instead," or anything about the look or format of what the plugin
  hands them.
---

# Brand Style

One place the owner controls how everything looks and how everything is
delivered. Set once during onboarding, changed any time after with one
sentence.

## Step 1 — Show what is set now

Read the `## Business context` block. If Brand colors, Logo, or Output
preference exist, play them back in plain words first: "Right now your pages
use a deep green and cream with your leaf logo, and you get visual pages.
What's changing?" An owner updating one thing should not re-answer the rest.

If nothing is stored yet (first run, usually inside `smb-onboard`), skip
straight to capture.

## Step 2 — Capture the brand, frictionlessly

Two paths, both costing the owner almost nothing:

- **A website link.** Fetch the site (WebFetch) and pull the logo URL,
  primary brand colors (from the CSS, theme, or social-preview image), and
  tagline. The owner does nothing but paste the link. Guidance in
  [`../smb-onboard/reference/website-research.md`](../smb-onboard/reference/website-research.md).
- **A plain-words description.** "Forest green and cream," "navy and warm
  gray," "like a modern law firm." Translate the words to real colors
  yourself.

**Never ask for hex codes, color pickers, or file uploads.** Branding costs
one pasted link or one spoken sentence, nothing more. "Skip" is always an
answer and means the clean house default.

## Step 3 — Preview before saving

Render a small sample page as an HTML artifact in the house style
(`../../shared/artifact-style.md`) with the candidate brand applied — a
title, one stat tile, a short table, a status pill — so the owner sees the
look on real components, not a color swatch. Ask one question: "Match?"

If they adjust ("darker green," "less cream"), apply and re-preview. This
loop is cheap; a wrong brand on every future page is not.

## Step 4 — Ask how outputs should arrive

The six-way choice, as a multiple choice (skip if the owner only came to
change colors and the preference is already stored):

1. **Visual artifacts** — styled pages viewed right here (the default)
2. **Word docs** — DOCX files to download
3. **Markdown** — plain .md files to download
4. **Notion** — pages created in their Notion workspace (needs the Notion connector; ask where in the workspace they should land)
5. **Canva** — Canva Docs created in their Canva account (needs the Canva connector; if it is connected, run `list-brand-kits` and ask once which brand kit to apply, or none; if not, the first skill that delivers to Canva asks)
6. **Best for the skill** — each skill picks what fits its job

Store the answer verbatim as one of: `visual artifacts`, `docx`, `md`,
`notion`, `canva`, `best for skill`. If they pick Notion or Canva and that
connector is not connected, store it anyway, say deliverables fall back to
visual artifacts until it is connected, and offer to help connect it.

## Step 5 — Save, with approval

Show what will be stored — Website, Brand colors, Logo, Output preference,
and Canva brand kit (name and id) when the preference is Canva — and wait
for the yes. Then update only those fields in the
`## Business context` block, using the exact field names in
[`../smb-onboard/reference/onboard-checklist.md`](../smb-onboard/reference/onboard-checklist.md).
Never touch the other fields, and never overwrite silently.

Close with the effect, not the mechanics: "Done — every page and document
from here on uses the new look."

## What not to do

- **Do not ask for hex codes, pickers, or uploads.** One link or one
  sentence, always.
- **Do not re-run the whole interview.** This skill changes look and
  delivery, nothing else — an owner who says "update my brand" is not
  signing up for onboarding again.
- **Do not save without the preview and the yes.** A brand applied to every
  future page deserves one confirmation.
- **Do not restyle old deliverables.** The change applies from now on;
  never claim past documents were updated.

## After the update

One line on what changed. The natural next step is seeing it live: offer
"Monday brief" (`/monday-brief`) or "how's the business doing?"
(`business-pulse`) so the first branded page arrives immediately. Never more
than three offers; never repeat one declined this session.
````

</details>
