# 悲しみ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/reference/thresholds.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/reference/thresholds.md`

# 悲しみ

Red/yellow/green パルスの各セクションのカットオフ。これらはSMBのデフォルトです。所有者の実際のターゲットと計画に合わせて編集します。

マークされている任意のしきい値 `# TODO: confirm with owner` は、最初のパルス出力の上部にノートを生成するので、所有者はそれをチューニングすることを知っています。

株式のしきい値は、ビジネスの通貨(`../../../shared/currency-and-locale.md`):「200」とは、事業請求書の200を意味します。 彼らは注目の線で、法的ではないものではなく、変換を必要としません。

---

## 現金・金融

**現金滑走路**
- 順序の≥ 6か月 # TODO: 所有者と確認して下さい
- 3–6ヶ月
- ∟ 3ヶ月

**収益トレンド(MoM)**
- 積み込み速度:0% (平らか成長)
- -5% へ 0%
- 🔴 &lt; -5%

**AR エイジング**
- 過去31日間の請求書はありません
- 任意の請求書 31–60 日は、期限切れ
- ∟ 任意の請求書 60+ 日が過去の期限または合計 61+ バケツ > 10% の AR

**過剰なしきい値** : 過去の単一請求書 > 30 日は、単にカウントされていない、パルスで明示的に名前付けられます。

---

## 収益・販売

**7日間の営業傾向(7日前)**
- 🟢 ≥ 0%
- -10%から0%
- 🔴 &lt; -10%

**失敗した取引**
- 失敗したトランザクション > 200
- ∟ 週に失敗したトランザクション > 1,000、または3+の失敗

---

## パイプライン

**パイプラインの適用範囲**(重みのあるパイプライン÷月次収益目標) #TODO:所有者とターゲットを確認
- 標準的な≥ 2xの月間ターゲット
- 🟡 1–2x
- 🔴 &lt; 1x

**スタトル・ディール** : 7日以上で活動なし → フラグ # TODO: 所有者は14日間を好むかもしれません
**スリップされた契約** : 過去のクローズデイトでオープンディール → 常にフラグ

---

## 時計リスト

数値のしきい値はありません。メールやSlackでエスカレーションや苦情が処理されます。重度の状況は、表面と所有者が決定することを可能にします。

---

## 全体的な状態の rollup

パルスレベルの全体的なステータスは最悪のセクションの状態です。優先順位: 個々のリスク名がドル額と7日以内に期限を特定の顧客と呼び出す場合は、セクション色に関係なく最大で ♠ までロールアップします。

---

## チューンをするとき

これらを4週間使用した後に再訪します。デフォルトは保守的な開始点です。健康なビジネスは、常にそれが感じます。所有者が実際に行動したい場所を反映してそれらを締めます。

---

<details>
<summary>原文を開く</summary>

````text
# Thresholds

Red/yellow/green cutoffs for each section of the pulse. These are SMB defaults — edit them to match the owner's actual targets and plan.

Any threshold marked `# TODO: confirm with owner` should produce a note at the top of the first pulse output so the owner knows to tune it.

Amount thresholds are in the business's own currency (`../../../shared/currency-and-locale.md`): "200" means 200 of whatever the business invoices in. They are attention lines, not legal ones, and do not need converting.

---

## Cash & Finance

**Cash runway**
- 🟢 ≥ 6 months  # TODO: confirm with owner
- 🟡 3–6 months
- 🔴 < 3 months

**Revenue trend (MoM)**
- 🟢 ≥ 0% (flat or growing)
- 🟡 -5% to 0%
- 🔴 < -5%

**AR aging**
- 🟢 No invoices past 31 days
- 🟡 Any invoice 31–60 days past due
- 🔴 Any invoice 60+ days past due OR total 61+ bucket > 10% of AR

**Overdue threshold**: any single invoice past due > 30 days gets named explicitly in the pulse — not just counted.

---

## Revenue & Sales

**7-day sales trend (vs. prior 7 days)**
- 🟢 ≥ 0%
- 🟡 -10% to 0%
- 🔴 < -10%

**Failed transactions**
- 🟡 Any failed transaction > 200
- 🔴 Any failed transaction > 1,000, or 3+ failures in the week

---

## Pipeline

**Pipeline coverage** (weighted pipeline ÷ monthly revenue target)  # TODO: confirm target with owner
- 🟢 ≥ 2x monthly target
- 🟡 1–2x
- 🔴 < 1x

**Stale deal**: no activity in 7+ days → flag  # TODO: owner may prefer 14 days
**Slipped deal**: open deal with close date in past → always flag

---

## Watch List

No numeric thresholds — any escalation or complaint in mail or Slack gets surfaced. Severity is contextual; surface and let the owner decide.

---

## Overall status rollup

The pulse-level overall status is the worst section status. Override: if any individual risk names a specific customer with a dollar amount and a deadline within 7 days, roll up to 🔴 regardless of section colors.

---

## When to tune

Revisit these after 4 weeks of use. The defaults are conservative starting points — a healthy business will feel like it's always 🟢. Tighten them to reflect where the owner actually wants to act.
````

</details>
