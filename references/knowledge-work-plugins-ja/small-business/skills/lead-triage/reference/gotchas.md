# ゴッチャ — リードトリアージ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-triage/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-triage/reference/gotchas.md`

# ゴッチャ — リードトリアージ

---

## Gotcha: "Pipeline" ベアトリガーは、ユーザーがステータスチェックを望んでいるときにフルスコアリングを実行します

**重要な理由** 「Pipeline」はあいまいです。所有者は、スコアリングされたコールリストではなく、取引ステージの合計を望むかもしれません。

### ✗ Bad
``````text
ユーザ:「パイプラインの仕組み」
クラウド: [フルスコアリングを実行します。, 12 鉛ランクリストを返します]
``````

### ✓ グッド
``````text
ユーザ:「パイプラインの仕組み」
Claude:「クイックパイプラインの概要(ディールステージ+合計値)」または優先
         コールリストは今日ですか?
``````

---

## Gotcha: タスクのエンゲージメントデータを膨らみ、スコアを膨らませる

**重要な理由** `hs_email_open` 累積的である — 年配キャンペーンから開くと、風邪のリードが熱く見える。

### ✗ Bad
``````text
リードは20が開いています(11ヶ月前)。 スコア25 / 25エンゲージメントで。
所有者の呼び出しとして登場します。 リードはブランドのメモリはありません。
``````

### ✓ グッド
``````text
キャップのエンゲージメントシグナルは30日以内です。全てのシグナルが30日以上ある場合、
エンゲージメントスコア = 0 とポイントのメモ:
「エンゲージメントシグナルは、ストール(Last:[date])で、風邪のアウトリーチとしてアプローチします。」
``````

---

## Gotcha: リードリストに顧客が登場

**重要な理由** リードの見通しとして `Customer` または `Evangelist` を呼び出すことは恥ずかしいです。

### ✗ Bad
``````text
ライフサイクルフィルターが適用されていない→既存の顧客はリストの #2 として現れます。
``````

### ✓ グッド
``````text
厳密にフィルタ: ライフサイクル = リードまたは MQL のみ。
コンタクトが空白のライフサイクルステージを持っている場合は、警告フラグを伴います。
「必須 ライフサイクルステージが設定されていない — 呼び出し前のリードであることを確認してください。」
``````

---

## Gotcha: 既存のイベントと競合するカレンダースロットを提案

**重要な理由** 所有者がすでに暴露された信頼をすぐに予約した時間を提案する。

### ✗ Bad
``````text
カレンダーをチェックアウトせずに「火曜日2～2:30PM」を提案
所有者は既にそのスロットにクライアントの呼び出しを持っています。
``````

### ✓ グッド
``````text
スロットを提示する前に、次の2営業日のカレンダーを取得します。
既存のイベント無しで窓だけをご提案します。±15分バッファー
窓が無ければ、そう言って、更に見栄えをあげてください。
``````

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas — lead-triage

---

## Gotcha: "Pipeline" bare trigger runs full scoring when user just wants a status check

**Why it matters:** "Pipeline" alone is ambiguous — the owner may want deal-stage totals, not a scored call list.

### ✗ Bad
```
User: "how's my pipeline?"
Claude: [runs full scoring, returns 12-lead ranked list]
```

### ✓ Good
```
User: "how's my pipeline?"
Claude: "Quick pipeline overview (deal stages + total value) or prioritized
         call list for today?"
```

---

## Gotcha: Stale engagement data inflates scores

**Why it matters:** `hs_email_open` is cumulative — opens from a year-old campaign make a cold lead look hot.

### ✗ Bad
```
Lead has 20 opens (all 11 months ago). Scores 25/25 on engagement.
Appears as #1. Owner calls; lead has no memory of the brand.
```

### ✓ Good
```
Cap engagement signals at 30 days. If all signals are older than 30 days,
engagement score = 0 and talking point notes:
"Engagement signals are stale (last: [date]) — approach as cold outreach."
```

---

## Gotcha: Customers appear in the lead list

**Why it matters:** Calling a `Customer` or `Evangelist` as a lead prospect is embarrassing.

### ✗ Bad
```
Lifecycle filter not applied → existing customer appears as #2 on the list.
```

### ✓ Good
```
Filter strictly: lifecyclestage = Lead or MQL only.
If a contact has a blank lifecycle stage, include with a warning flag:
"⚠ Lifecycle stage not set — confirm this is a lead before calling."
```

---

## Gotcha: Proposing calendar slots that conflict with existing events

**Why it matters:** Proposing a time the owner is already booked erodes trust immediately.

### ✗ Bad
```
Claude proposes "Tuesday 2–2:30 PM" without checking Calendar.
Owner already has a client call in that slot.
```

### ✓ Good
```
Fetch Calendar for next two business days before proposing any slot.
Only propose windows with no existing events ±15 minutes buffer.
If no free window exists, say so and offer to look further out.
```
````

</details>
