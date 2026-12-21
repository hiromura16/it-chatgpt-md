# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/contract-review/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/contract-review/reference/gotchas.md`

# ゴッチャ

契約分析のエッジケース。良い/悪いペア。

---

## Gotcha: 赤い旗として標準的なボイラー版を旗を付ける

**重要な理由** オーバーフラグは、ユーザが要約を無視する列車を訓練します。すべてが赤色フラグの場合、何もありません。

### ✗ Bad

``````text
契約には、標準の相互NDA機密保持条項、2年期間があります。
Claude:「 」 赤い旗: 機密性句は、両当事者の義務を課す。
``````

スタンダードなNDAは市場基準です。赤色フラグとしてフラグを立てると信号対ノイズ比が破壊されます。

### ✓ グッド

``````text
契約には、標準の相互NDA機密保持条項、2年期間があります。
クラウド: [スキプス; フラグなし]
``````

純正非標準条件の赤色フラグを準備します。 条項がボイラープレートで公平な場合は、省略してください。

---

## Gotcha: 不正行為を犯すと、解析から欠落しない

**重要な理由** SMBの場合、標準保護(信頼性キャップ、注文プロセスの変更、結果的損傷免除)が不利な条項よりも危険であることが多いため、デフォルトの法的位置は、カウンターパーティーの好意でギャップを埋めます。

### ✗ Bad

``````text
契約は責任の帽子を持っていません。
クラウド: [no 言及; 提示される句を分析するだけ]
``````

ユーザサインは責任を負うのが限られている。それはそうではありません。

### ✓ グッド

``````text
契約は責任の帽子を持っていません。
Claude: " ♠ ミス: 責任のキャップなし。この契約は、制限の信頼性が含まれていません
句。デフォルト法では、あなたの露出は欠落しません。標準練習はで帽子をかけることです
前の12か月に支払われた料金。 提案追加:「各当事者の総責任は、
請求前の12か月以内に支払われる手数料を上回らない。
``````

赤いフラグとして、非公開の句を扱います。明示的にそれらを「メッセージ」にラベルを付けます。

---

## Gotcha: 大型PDFsは中分析をtuncated

**重要な理由** 20～30ページを超える契約は、出展者、スケジュール、または「オーダーフォーム」の危険条件が最も多くあります。PDFが最大15ページしか読み込まれた場合、重要な条件は黙ってお見逃しです。

### ✗ Bad

``````text
スキルは、40ページMSAの1～10ページを読み込みます。 A-D(スターティングページ28)には、
IP の割り当ておよび責任の帽子。 スキルは「きれい」の要約を作り出します。
``````

### ✓ グッド

``````text
チャンクでPDFを読みます:ページ1〜10、11〜20、21〜40。 前にすべてのチャンクを分析します
要約の作成。 セクションが言及 "スケジュール、"Exhibit" または
「付録」は明示的にフラグをつけ、読み込まれたことを確認します。
``````

常に完全な文書を読んでください。 `pages` パラメーターを使用して大きなPDFをチャンクします。

---

## Gotcha: カウンターパーティーテンプレート対交渉ドラフト

**重要な理由** 推奨事項は、交渉コンテキストと一致する必要があります。 スタートアップの第一線合意にハードをプッシュすることは、Fortune 500調達テンプレートのバックアップとは異なるため、後者はその条件の80%に相談できないことが多いです。

### ✗ Bad

``````text
フォーチュン500ベンダーのスタンダード調達条件と契約
Claude:「 」 ♠ このネット-60 の支払条件は、Net-30 に再交渉されるべきです。
         彼らの法的チームは変更を受け入れる可能性が高い。
``````

ユーザーの政治資本を非現実的に推奨する廃棄物。

### ✓ グッド

``````text
クラウド:「 Net-60 支払条件。これは、典型的(Net-30 は標準的)よりも長い、
         大規模な企業調達テンプレートで共通。 求める価値
         妥協としてNet-45 — 特に再発工事のため、受け入れる場合があります。
         Note: これがフォーチュン500テンプレートの場合、支払い条件はしばしば非交渉可能
         第一次業務に従事する。
``````

パワーダイナミックへの推奨事項を一致させます。赤ではなく、黄色にラベルを付けます。現実を認めてください。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Edge cases in contract analysis. Good / Bad pairs.

---

## Gotcha: Flagging standard boilerplate as a red flag

**Why it matters:** Over-flagging trains the user to ignore the summary. If everything is a red flag, nothing is.

### ✗ Bad

```
Contract has a standard mutual NDA confidentiality clause, 2-year duration.
Claude: "🔴 Red flag: Confidentiality clause imposes obligations on both parties."
```

Standard mutual NDA is market-norm. Flagging it as a red flag destroys signal-to-noise ratio.

### ✓ Good

```
Contract has a standard mutual NDA confidentiality clause, 2-year duration.
Claude: [skips; does not flag]
```

Reserve red flags for genuinely non-standard terms. If a clause is boilerplate and fair, omit it.

---

## Gotcha: Missing clauses aren't missing from the analysis

**Why it matters:** For SMBs, the absence of standard protections (liability cap, change order process, consequential damages waiver) is often more dangerous than an unfavorable clause — the default legal position fills the gap, usually in the counterparty's favor.

### ✗ Bad

```
Contract has no liability cap.
Claude: [no mention; only analyzes clauses that are present]
```

User signs thinking liability is limited. It isn't.

### ✓ Good

```
Contract has no liability cap.
Claude: "🔴 Missing: No liability cap. This contract contains no limitation-of-liability
clause. Under default law, your exposure is uncapped. Standard practice is to cap at
fees paid in the prior 12 months. Suggest adding: 'Each party's total liability shall
not exceed the fees paid or payable in the 12 months preceding the claim.'"
```

Treat absent-but-standard clauses as red flags. Explicitly label them "Missing."

---

## Gotcha: Large PDFs truncated mid-analysis

**Why it matters:** Contracts over 20–30 pages often have the most dangerous terms in exhibits, schedules, or "Order Forms" at the back. If the PDF is read only up to page 15, key terms are silently missed.

### ✗ Bad

```
Skill reads pages 1–10 of a 40-page MSA. Schedules A–D (starting page 28) contain
the IP assignment and liability cap. Skill produces a "clean" summary.
```

### ✓ Good

```
Read the PDF in chunks: pages 1–10, 11–20, 21–40. Analyze all chunks before
producing the summary. If a section heading mentions "Schedule," "Exhibit," or
"Appendix," flag it explicitly and ensure it was read.
```

Always read the full document. Use the `pages` parameter to chunk large PDFs.

---

## Gotcha: Counterparty template vs. negotiated draft

**Why it matters:** Recommendations should match the negotiating context. Pushing back hard on a startup's first-draft agreement is different from pushing back on a Fortune 500 procurement template — the latter is often non-negotiable on 80% of its terms.

### ✗ Bad

```
Fortune 500 vendor agreement with standard procurement terms.
Claude: "🔴 This Net-60 payment term should be renegotiated to Net-30.
         Their legal team will likely accept the change."
```

Unrealistic recommendation wastes the user's political capital.

### ✓ Good

```
Claude: "🟡 Net-60 payment terms. This is longer than typical (Net-30 is standard),
         but common in large enterprise procurement templates. Worth asking for
         Net-45 as a compromise — they may accept it, especially for recurring work.
         Note: if this is a Fortune 500 template, payment terms are often non-negotiable
         in the first engagement."
```

Match the recommendation to the power dynamic. Label it yellow, not red. Acknowledge the reality.
````

</details>
