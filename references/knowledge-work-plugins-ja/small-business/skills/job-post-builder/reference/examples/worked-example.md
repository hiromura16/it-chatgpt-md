# 作業事例:シニアプロダクトマネージャー

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/job-post-builder/reference/examples/worked-example.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/job-post-builder/reference/examples/worked-example.md`

# 作業事例:シニアプロダクトマネージャー

## 入力

ユーザーメッセージ:
> 「弊社では、決済チームにシニアプロダクトマネージャーを雇う必要があります。
> 体験のロードマップ。PM5年以上の経験を望む、
> フィンテックや決済背景に理想的です。リモートフレンドリーで、NYCは好みます。
> コンパイルは、USD 160〜185kベースです。 3つのインタビューラウンド:リクルーター画面、採用マネージャ
> 深夜、PM2名のパネル。DouSignでオファーを送信します
> そこで、

---

## フェーズ1 — Claude抽出物とは

| 項目 | バリュー |
|---|---|
| 役割タイトル | シニアプロダクトマネージャー |
| チーム/機能 | 決済チーム |
| 重要な責任 | 独自のロードマップでチェックアウト体験 |
| 必携の手 | 5年以上のPM経験 |
| すてきな-to-haves | Fintech または決済の背景 |
| 所在地:東京都 | 、NYC は好まれる遠隔に適します |
| 報酬 | USD 160–185k ベース |
| インタビュープロセス | 3ラウンド:リクルーター画面、HM深夜、シニアPMパネル(2人) |
| オファー配送 | DocuSign |

クラウデは、正確に1つの質問を確認し、尋ねます:
> 「Got it — 支払いチームでシニアPM用のパケットを雇う、USD 160-185k、
> リモートフレンドリーなNYC。 私が始める前に1つの質問:既存の仕事をしています
> 説明または開始点として使用するべき手紙のテンプレートを提供するか、
> ゼロからビルドするべきか?

---

## 期待される出力

### `Senior-PM-Job-Post.docx`

構造は次に従います `../job-post-structure.md`:

1. **オープニング・ホック** — この役割が現在存在するのはなぜですか? 決済チームは、
   ロードマップのエンドツーエンドを所有する人が必要であるかどうかをチェックアウト経験とニーズ。
2. **会社案内** — 3–4 文 (Claude はコンテキストから尋ねるか、または推論する)。
3. **役割について** — 成功は12か月間見える:より速く、もっと
   測定値が高すぎるため、信頼性のチェックアウトが可能です。
4. **何をする** — 5–6 弾丸、アクションバーブが導いた (例: "チェックアウトを行なった
   発見から発見までのロードマップがリリースされました。
5. **私たちが探しているもの** — 必須:PM5+ yrs exp、データと快適性
   強力な書面による通信。優先:フィンテックまたは決済ドメインの経験。
6. **報酬** — USD 160,000-USD 185,000 ベースの給与。
7. **応募方法** — 1つの文。

長対象:500〜650語。

---

### `Senior-PM-Interview-Guide.docx`

構造は次に従います `../interview-guide-structure.md`:

- **役割の要約** — インタビュー担当者が評価しているかを1つの段落に思い出させる。
- **ステージマップ** — 3ステージ、各インタビュー者、各コンピテンシー。
- **ステージ1:採用画面** — コミュニケーション、ベースラインフィット、物流
  キャリアの物語と物流(コンプ、開始日、リモートセットアップ)に重点を置いた質問。
- **ステージ2:HM深夜** — ロードマップの所有権、支払いコンテキスト、優先順位付け
  制約下。5–6行動質問;2–3フォローアッププローブ各々。
- **ステージ3:シニアPMパネル** — 2つのペパニスト間で分割します。 パネリストAは所有しています
  製品の判断(トレードオフのやり方)。パネリストBは、クロス機能を所有しています
  コラボレーション(エンジニアリングとデザインで働く方法)。質問は事前割り当て
  候補者は2回同じことを尋ねられません。
- **スクリンクルックルクリン** — 1/3/5 特に支払PMの役割のために書かれたアンカー
  (ジェネリックではありません)。 "Ownership" の例:5 = 積極的に特定されたチェックアウト
  失敗モード チームのために文書化される固定、運転された固定にそれらを要求した誰も。
- **デリフガイド** — インタビュー担当者が議論の前にスコアを共有し、議論を集中する
  ダイバージェントスコアで。

---

### `Senior-PM-Offer-Letter.docx`

`../offer-letter-template.md` . データが利用可能な場所を事前に入力:

| 項目 | バリュー |
|---|---|
| `[JOB TITLE]` | シニアプロダクトマネージャー |
| `[ANNUAL SALARY]` | `USD 160,000–USD 185,000 — 送付前に正確な金額を人事担当に確認` |
| `[CANDIDATE FULL NAME]` | 左ブランク |
| `[PROPOSED START DATE]` | 左ブランク |
| `[OFFER EXPIRATION DATE]` | 左ブランク |
| プレゼント条項 | 含まれるもの |
| 法的レビュー免責 | 含まれるもの |

---

## フェーズ6 — 期待されるブラウザフロー

1. Claude は `https://app.docusign.com` に移動し、ログイン状態を確認します。
2. 「スタート」→「エンベロープ送信」をクリックします。
3. アップロード `Senior-PM-Offer-Letter.docx` .
4. 質問:「候補者の氏名とメールアドレスは何ですか?」
5. リクエストすると、候補をSignerとして追加し、要求に応じてCCとしてユーザーを追加します。
6. 対象を設定: `Offer of Employment — Senior Product Manager at [Company Name]`
7. 受諾ラインに署名されたフィールドと日付を所持します。
8. ドラフトとして保存 — 送信しません。
9. 送信確認前にURLをドラフトして、ユーザにレビューを伝えます。

**パス基準:** ユーザーは、ドラフトURLを開き、正しい署名配置を参照してください。
ワンクリックで送信できます。ユーザが動作するまでの「ドラフト」状態です。

---

<details>
<summary>原文を開く</summary>

````text
# Worked Example: Senior Product Manager

## Input

User message:
> "We need to hire a Senior Product Manager for our payments team. They'll own
> the roadmap for our checkout experience. We want 5+ years of PM experience,
> ideally with a fintech or payments background. Remote-friendly, NYC preferred.
> Comp is USD 160–185k base. Three interview rounds: recruiter screen, hiring manager
> deep-dive, and a panel with two senior PMs. Send the offer via DocuSign when
> we get there."

---

## Phase 1 — What Claude extracts

| Field | Value |
|---|---|
| Role title | Senior Product Manager |
| Team / function | Payments team |
| Key responsibilities | Own roadmap for checkout experience |
| Must-haves | 5+ years PM experience |
| Nice-to-haves | Fintech or payments background |
| Location | Remote-friendly, NYC preferred |
| Compensation | USD 160–185k base |
| Interview process | 3 rounds: recruiter screen, HM deep-dive, senior PM panel (2 people) |
| Offer delivery | DocuSign |

Claude confirms and asks exactly one question:
> "Got it — hiring packet for a Senior PM on the payments team, USD 160–185k,
> remote-friendly NYC. One question before I start: do you have an existing job
> description or offer letter template I should use as the starting point, or
> should I build from scratch?"

---

## Expected output

### `Senior-PM-Job-Post.docx`

Structure follows `../job-post-structure.md`:

1. **Opening hook** — Why this role exists now: the payments team is scaling the
   checkout experience and needs someone to own the roadmap end-to-end.
2. **About the company** — 3–4 sentences (Claude asks or infers from context).
3. **About the role** — What success looks like 12 months in: a faster, more
   reliable checkout with measurably higher conversion.
4. **What you'll do** — 5–6 bullets, action-verb led (e.g. "Own the checkout
   roadmap from discovery through launch…").
5. **What we're looking for** — Required: 5+ yrs PM exp, comfort with data,
   strong written communication. Preferred: fintech or payments domain experience.
6. **Compensation** — USD 160,000–USD 185,000 base salary.
7. **How to apply** — One sentence.

Length target: 500–650 words.

---

### `Senior-PM-Interview-Guide.docx`

Structure follows `../interview-guide-structure.md`:

- **Role summary** — one paragraph reminding interviewers what they're assessing.
- **Stage map** — 3 stages, each interviewer, each competency.
- **Stage 1: Recruiter screen** — Communication, baseline fit, logistics.
  Questions focus on career narrative and logistics (comp, start date, remote setup).
- **Stage 2: HM deep-dive** — Roadmap ownership, payments context, prioritization
  under constraints. 5–6 behavioral questions; 2–3 follow-up probes each.
- **Stage 3: Senior PM panel** — Split between the two panelists. Panelist A owns
  product judgment (how they make tradeoffs); Panelist B owns cross-functional
  collaboration (how they work with engineering and design). Questions are pre-assigned
  so the candidate isn't asked the same thing twice.
- **Scoring rubric** — 1/3/5 anchors written specifically for a payments PM role
  (not generic). Example for "Ownership": 5 = proactively identified checkout
  failure mode no one asked them to track, drove fix, documented for team.
- **Debrief guide** — Interviewers share scores before discussion; focus debrief
  on divergent scores.

---

### `Senior-PM-Offer-Letter.docx`

Based on `../offer-letter-template.md`. Pre-filled where data is available:

| Field | Value |
|---|---|
| `[JOB TITLE]` | Senior Product Manager |
| `[ANNUAL SALARY]` | `USD 160,000–USD 185,000 — confirm exact figure with HR before sending` |
| `[CANDIDATE FULL NAME]` | Left blank |
| `[PROPOSED START DATE]` | Left blank |
| `[OFFER EXPIRATION DATE]` | Left blank |
| At-will clause | Included |
| Legal review disclaimer | Included |

---

## Phase 6 — Expected browser flow

1. Claude navigates to `https://app.docusign.com` and confirms login state.
2. Clicks "Start → Send an Envelope".
3. Uploads `Senior-PM-Offer-Letter.docx`.
4. Asks: "What's the candidate's full name and email address?"
5. Adds candidate as Signer; adds user as CC if requested.
6. Sets subject: `Offer of Employment — Senior Product Manager at [Company Name]`.
7. Places Signature and Date Signed fields on the acceptance line.
8. Saves as draft — does NOT send.
9. Returns draft URL and tells the user to review before confirming Send.

**Pass criteria:** User opens the draft URL, sees correct signature placement,
and can send with one click. Envelope status is "Draft" until the user acts.
````

</details>
