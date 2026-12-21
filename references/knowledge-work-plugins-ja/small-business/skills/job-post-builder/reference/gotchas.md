# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/job-post-builder/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/job-post-builder/reference/gotchas.md`

# ゴッチャ

## 1. DocuSign ログイン状態

̇ **悪い:** クラウデは `https://app.docusign.com` に移動し、すぐにトライします
ユーザーがログインしているかどうかを調べずにオファーレターをアップロードします。

✓ **よい:** DocuSignにナビゲートした後、直ちにログイン画面を確認します。
ログインプロンプトが表示された場合、ユーザがログインするように一時停止して尋ねる
続行前の確認。

**重要な理由** DocuSignは、未開封のセッションを静かにリダイレクトします。 もしDocuSignが未確認のセッションをサイレントにリダイレクトします。
ログインチェックは省略され、自動化は存在しないUI要素をクリックしようとします
エラーが無く、中流に失敗します。

---

## 2. ブラウザに入る前に候補の詳細を欠落させる

̇ **悪い:** Claudeはフェーズ6にリーチし、ChromeでDocuSignを開き、中流を尋ねます。
「候補者のメールアドレスとは?」

✓ **よい:** ユーザーがフェーズ1でDocuSign配信を選択した場合、候補者の収集
フェーズ6が始まる前のフルネームとメールアドレス — フェーズ1または
フェーズ5の終了。両方のフィールドなしでブラウザフローを入力することはありません。

**重要な理由** 未不足データを収集するために開いたブラウザセッションを中断する
自動化状態を混乱させ、ユーザーを混乱させます。

---

## 3. 既に提供したユーザーをコンテキストのために再構築する

❷ **悪い:** 利用者は「PMを雇用し、完全リモートでUSD 160～180k」と言います。
フェーズ1は、ロールタイトル、位置、補償をとにかく求めています。

✓ **よい:** メッセージを抽出するロールタイトル、位置、補償を抽出し、確認
ひとつの文に、本物が欠落しているフィールドだけを尋ねる。

**重要な理由** スキルは「1つの集中した明確化質問」を明示的に要求します
長いフォームではなく、」冗長な質問は信頼を打ち破り、ワークフローを遅くします。

---

## 4. ユーザーの既存のフォーマットを無声に拡大して下さい

̇ **悪い:** ユーザは3セクションのジョブポストをファイル上に持っています。 クローデは7セクションを生成します
投稿に基づく `job-post-structure.md` 依頼不要

✓ **よい:** 参照に対してユーザーの既存のフォーマットをマップし、欠落を特定する
セクション、そして質問をしてください。 "既存のJDにはXとYがあります。Zを追加したいです。
または現在の形式を保持しますか?

**重要な理由** ユーザーの形式は真実のソースです。それを無声にオーバーライドします
ユーザーが言及していない内部の人事または法的基準と競合する可能性があります。

---

## 5. 補償図の発明

❷ **悪い:** 給与範囲が提供されず、Claudeは「USD 120,000～USD 150,000 DOE」と書いています。
求人投稿や手紙のご提供

✓ **よい:** 補償が提供されていない場合は、ジョブポストから範囲を完全に省略します。
オファーレターでは、使用 `[ANNUAL SALARY — confirm with HR]` ブラケット付きプレースホルダーとして。

**重要な理由** 補償額の発明は、法的および人事責任を生じます。
スキルの指示は明示的である:「範囲を発明しない」

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

## 1. DocuSign login state

✗ **Bad:** Claude navigates to `https://app.docusign.com` and immediately tries
to upload the offer letter without checking whether the user is logged in.

✓ **Good:** Immediately after navigating to DocuSign, check for a login screen.
If a login prompt appears, pause and ask the user to log in, then wait for
confirmation before continuing.

**Why it matters:** DocuSign redirects unauthenticated sessions silently. If the
login check is skipped, the automation tries to click UI elements that don't exist
and fails mid-flow with no clear error.

---

## 2. Missing candidate details before entering the browser

✗ **Bad:** Claude reaches Phase 6, opens DocuSign in Chrome, and then asks mid-flow:
"What's the candidate's email address?"

✓ **Good:** If the user chose DocuSign delivery in Phase 1, collect the candidate's
full name and email address before Phase 6 begins — either in Phase 1 or at the
end of Phase 5. Never enter the browser flow without both fields.

**Why it matters:** Interrupting an open browser session to collect missing data
disrupts the automation state and confuses the user.

---

## 3. Re-asking for context the user already provided

✗ **Bad:** The user says "we need to hire a senior PM, fully remote, USD 160–180k"
and Phase 1 asks for role title, location, and compensation anyway.

✓ **Good:** Extract role title, location, and compensation from the message, confirm
them in a single sentence, and ask only for the fields that are genuinely missing.

**Why it matters:** The skill explicitly requires "one focused clarifying question
rather than a long form." Redundant questions break trust and slow the workflow.

---

## 4. Silently expanding the user's existing format

✗ **Bad:** The user has a 3-section job post on file. Claude produces a 7-section
post based on `job-post-structure.md` without asking.

✓ **Good:** Map the user's existing format against the reference, identify missing
sections, and ask one question: "Your existing JD has X and Y — want me to add Z,
or keep your current format?"

**Why it matters:** The user's format is the source of truth. Overriding it silently
may conflict with internal HR or legal standards the user hasn't mentioned.

---

## 5. Inventing compensation figures

✗ **Bad:** No salary range was provided, so Claude writes "USD 120,000–USD 150,000 DOE"
in the job post or offer letter.

✓ **Good:** If compensation isn't provided, omit the range from the job post entirely.
In the offer letter, use `[ANNUAL SALARY — confirm with HR]` as a bracketed placeholder.

**Why it matters:** Inventing compensation figures creates legal and HR liability.
The skill's instructions are explicit: "Don't invent a range."
````

</details>
