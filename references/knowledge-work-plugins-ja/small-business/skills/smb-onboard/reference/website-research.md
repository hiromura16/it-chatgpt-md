# ウェブサイトリサーチ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/smb-onboard/reference/website-research.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/smb-onboard/reference/website-research.md`

# ウェブサイトリサーチ

オーナーのサイトを取得する前に、これをお読みください。 目標はインタビューを置き換えることです
既にサイトに答えている質問、研究段階を上に追加しない
インタビュー — オンボーディングは15～20分で終わらない。

---

## 何がフェッチする

当ウェブサイトと、そのホームページのどちらが存在しているか、リンクされているかについて:
サービスまたは製品、価格設定、場所、連絡先。合計3〜4ページ
十分です。これは完全なサイトクロールではありません。

## 抽出物とは

| 項目 | フィードとは |
|---|---|
| 実際に販売するもの | 業務内容:一線のオーナー説明だけよりシャープ |
| 誰が(消費者、ビジネス、両方;特定のニッチ)に販売するのか | 顧客向きコピーを起草する全てのスキル |
| サービスエリア・場所 | ローカルサービスおよび小売技術 |
| チームサイズ信号(スタッフ写真、チーム名、所属) | インタビュー回答のクロスチェック、決して交換しないでください |
| 価格の配置(プレミアム、予算、ミッドマーケット — 推論、数ではない) | 提案・マーケティングスキル |
| 自分の仕事に使う言葉 | フィード `shared/voice-profile.md` 直接 — これは、所有者の手元に実際のコピーです。メールが読み込まれる前にも |
| ブランドカラー(サイト独自のCSSから派手な背景/アクセント) | 歓迎されたアーティファクトとそれの後のすべてのアーティファクト、/ `shared/artifact-style.md` |
| 誰が見つけやすい場合は、宣言されたフォント家族 | 同じ — Googleフォントで解決した場合だけに適用され、そうしないと、CSPと戦うことはありません |

**実際にサイトが言うことを何も推測しないでください。** 「高級なものを見る」から
価格は、価格がUSD 200で始まると推測されます。
事実。 何かが何かがあるとき、それは返されたものの2つの別々に保って下さい
読み込むよりもむしろ不敬の念を抱く。

---

## 見つけられたものを見る

何かを格納する前に常に表示し、それを短く保つ — 壁
抽出された事実は、交換する目的で行われたインタビューよりも悪くなっています。

``````text
あなたのサイトを読んでください。 のような外観: 商業用HVAC修理とメンテナンス、デンバー
メトロ、同じ日サービスはあなたに大きな取引です。すべてのページにあります。
深緑色とスラブのセリフをブランディングします。

レポートのレポートに使用しても良いですか?
``````

**不具合ではなく、想定通り修正を処理します。** サイトは、階段を上る
所有者は10秒で1つの間違った細部をつかむことは示の全ポイントです
静かに保存するのではなく、ドラフト。

---

## ブランドトークン抽出

実際にサイトを横断する2色または3色をプルします。
ヘッダー、ボタン、ロゴの背景で表示可能。フォントファミリー
ページのスタイルシートで宣言されている。 1つのパレットを発明しないでください
写真; サイトのCSSに構造的に存在するものだけを抽出するか、
繰り返しマークアップ。

**あなただけを当ててください。** 業務と同じメッセージで発見する
要約(上記参照)、色とフォントを歓迎にのみ配線
所有者が確認した場合、アーティファクトのトークン( `shared/artifact-style.md`)。 もし、
サイトの宣言されたフォントは、Google Fonts で解決しないので、デフォルトではハウスを保ちましょう。
静かに — 壊れたフォントを機能しても表示しません。

解決した値を保存します。 — 生のスクレイプではなく、 `## Business context`
ブロックのブランドカラーとロゴのフィールド([オンボードチェックリスト.md](onboard-checklist.md)でフォーマット)
スキルのアーティファクトが、同じトークンを使わずに読み込む
それらを再配達。

---

## ウェブサイトがない場合、または所有者がそれをスキップする

何も失ったことを言う - インタビューにまっすぐ移動します。 このステップはショートカットです
存在するとき、要件は決してありません。

``````text
問題ありません。私は、代わりにいくつかの質問を尋ねるだけです。
``````

---

<details>
<summary>原文を開く</summary>

````text
# Website research

Read this before fetching the owner's site. The goal is to replace interview
questions the site already answers, not to add a research phase on top of the
interview — onboarding should still finish in 15–20 minutes.

---

## What to fetch

The homepage plus whichever of these exist and are linked from it: about,
services or products, pricing, locations, contact. Three or four pages total
is enough — this is not a full site crawl.

## What to extract

| Field | What it feeds |
|---|---|
| What they actually sell | Business context; sharper than a one-line owner description alone |
| Who they sell to (consumer, business, both; specific niche) | Every skill that drafts customer-facing copy |
| Service area or locations | Local-service and retail skills |
| Team size signals (staff photos, "our team," locations count) | A cross-check on the interview answer, never a replacement for it |
| Price positioning (premium, budget, mid-market — inferred, not guessed as a number) | Proposal and marketing skills |
| The words they use for their own work | Feeds `shared/voice-profile.md` directly — this is real copy in the owner's own hand, even before any email is read |
| Brand colors (dominant background/accent from the site's own CSS) | The welcome artifact and every artifact after it, per `shared/artifact-style.md` |
| A declared font-family, if one is easy to find | Same — applied only if it resolves on Google Fonts; otherwise skip it, never fight the CSP |

**Do not infer anything the site doesn't actually say.** "Looks premium" from
a photo is a guess; "prices start at USD 200" printed on a pricing page is a
fact. Keep the two separate in what gets shown back — say when something is
inferred rather than read.

---

## Showing what was found

Always show it before storing anything, and keep it short — a wall of
extracted facts is worse than the interview it was meant to replace.

```
Read your site. Looks like: commercial HVAC repair and maintenance, Denver
metro, same-day service is a big deal to you — it's on every page. Found a
deep green and a slab serif in your branding.

Anything off, or should I use that for your reports too?
```

**Treat a correction as expected, not a failure.** Sites go stale, and an
owner catching one wrong detail in ten seconds is the whole point of showing
the draft rather than silently storing it.

---

## Brand token extraction

Pull the two or three colors that actually recur across the site — usually
visible in a header, a button, or a logo background — and any font-family
declared in the page's own stylesheet. Do not invent a palette from a single
photo; only extract what's structurally present in the site's own CSS or
repeated markup.

**Apply only on a yes.** Show the finding in the same message as the business
summary (see above), and only wire the colors and font into the welcome
artifact's tokens (`shared/artifact-style.md`) if the owner confirms. If the
site's declared font doesn't resolve on Google Fonts, keep the house default
silently — never show a broken font as if it worked.

Store the resolved values — not the raw scrape — in the `## Business context`
block's Brand colors and Logo fields (format in [onboard-checklist.md](onboard-checklist.md)), so
every later skill's artifact reads the same finished tokens without
re-deriving them.

---

## When there is no website, or the owner skips it

Say nothing lost — move straight to the interview. This step is a shortcut
when it exists, never a requirement:

```
No problem — I'll just ask a few questions instead.
```
````

</details>
