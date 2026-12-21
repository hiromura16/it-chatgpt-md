# 参考資料　weekly-brief.md

[総合目次](../../../README.md) ｜ [Common Roomによる顧客調査](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/commands/weekly-brief.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/commands/weekly-brief.md`

## 定義情報

- 用途　カレンダーとコモンルームから週単位のプレッブを生成します。
- 引数の例　[日付範囲, デフォルトは、次の7日間]


一般的な部屋とカレンダーを使用して週単位のプレップブリーフを作成します。

週単位のプレップ・ブリーフ・スキルをフォロー:
1. ~~calendar コネクターを使用して、次の 7 日間(または「$ARGUMENTS」で指定された日付範囲)予定されているすべての外部の顧客に直面した会議を外します。内部ミーティングをフィルタアウトし、顧客、見込み客、またはパートナーとの呼び出しに重点を置いています。
2. なし ~~calendar コネクタは、外部呼び出し(会社名、日付、出席者)をリストするためにユーザーに尋ねます。
3. 外部会議ごとに、アカウントの調査と参加者の連絡先調査を並行して実行します。
4. 週1回の短い時間にコンパイル:週の概要+日付別にソートされたミーティングセクション。

毎回ミーティングセクションをしっかりと保存し、スキャン可能にします。合計のブリーフィングは10分以内に読みやすくなります。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Generate a weekly prep briefing from your calendar and Common Room
argument-hint: [date range, defaults to next 7 days]
---

Generate a weekly prep briefing using Common Room and your calendar.

Follow the weekly-prep-brief skill:
1. Use the ~~calendar connector to retrieve all external customer-facing meetings scheduled for the next 7 days (or the date range specified in "$ARGUMENTS"). Filter out internal meetings — focus on calls with customers, prospects, or partners.
2. If no ~~calendar connector is available, ask the user to list their external calls (company name, date, attendees).
3. For each external meeting, run account research and contact research on attendees in parallel.
4. Compile into a single weekly briefing: week overview + per-meeting sections sorted by date.

Keep each per-meeting section tight and scannable. Total briefing should be readable in under 10 minutes.
````

</details>
