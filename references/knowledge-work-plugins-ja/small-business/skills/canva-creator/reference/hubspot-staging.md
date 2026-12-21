# HubSpotキャンペーンのステージングリファレンス

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/canva-creator/reference/hubspot-staging.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/canva-creator/reference/hubspot-staging.md`

# HubSpotキャンペーンのステージングリファレンス

必要事項: **HubSpotマーケティングハブプロフェッショナル** (またはそれ以上の) 
ベース URL: `https://api.hubapi.com` 
Auth: Bearerトークン(OAuth 2.0またはプライベートアプリトークン)。

---

## コンテンツの表

1. 層チェック
2. キャンペーンの作成
3. ソーシャル投稿を作成する
4. スケジュールされたキューを確認します
5. CSVフォールバック(非プロフェッショナルユーザー)
6. フィールド参照

---

## 層チェック

ユーザーがマーケティングハブの専門家を持っているかどうかを不明な場合は:

``````text
GET /crm/v3/objects/companies?limit=1
``````

アカウントの`subscriptionType`をチェックします。 APIが403を返す場合
ソーシャルエンドポイントは、ユーザーに指示します。 「HubSpotキャンペーンステージングはマーケティングが必要です
Hub Professional。 現在のプランには含まれていません。 私はエクスポートすることができます
代わりにCSVをスケジューリングする - は、その作業ですか?

---

## キャンペーンの作成

``````text
POST /marketing/v3/campaigns
{
  「名」:「夏のセール2026」、
  「スタート日時」:2026-06-01
  定休日:「2026-06-30」
  "currencyCode": " `<Currency from the Business context block, e.g. AUD>`"、
  ツイート
    「ソース」:「社会」
    「中」:「所有」、
    「campaign」:「summer-sale-2026」
  }
}
``````

回答: `{ "id": "&lt;campaign_id>", ... }` — ソーシャル投稿協会の保存

---

## ソーシャル投稿を作成する

カレンダー行ごとの1つの呼び出し。 ステージとして `SCHEDULED`、決して `PUBLISHED`。

``````text
POST /marketing/v3/social/posts
{
  "campaignId": " `<campaign_id>`",
  "channelId": " `<hubspot_channel_id>`",
  コンテンツ:
    "body": " `<approved caption text>`"
  },
  "scheduledAt":2026-06-03T10:00:00Z",
  「添付」: [
    {
      . . . `<canva_export_png_url>` "
    }
  ],
  「ステータス」:「スケジュールD」
}
``````

**`channelId`** — HubSpotソーシャルアカウントID(プラットフォーム名ではありません)
接続されたアカウントの取得:
``````text
GET /marketing/v3/social/channels
``````
マッチは`type`( `INSTAGRAM` , `FACEBOOK` , `TWITTER` , `LINKEDIN` ) で、 `id` フィールドを使用します。

**`scheduledAt`** — 将来的には(APIの時刻に相対的)
call). 指定された場合、所有者のタイムゾーンに noon ローカル時間を使用してください。
それ以外の場合。

---

## スケジュールされたキューを確認します

すべての投稿をステージングした後:

``````text
GET /marketing/v3/social/posts?status=SCHEDULED&campaignId=<campaign_id>
``````

表の面結果:日付、チャンネル、最初の60文字のキャプション、ステータス。
直接HubSpotキャンペーンURLを提示します。
`https://app.hubspot.com/content/{portalId}/social/campaigns/{campaign_id}`

ユーザに「投稿はスケジュールされ、自動的に公開されます。」と伝えます。
送信時間の前に HubSpot 内の投稿をキャンセルまたは編集します。

---

## CSVフォールバック(非プロフェッショナルユーザー)

HubSpot のステージングが利用できない場合は、CSV をエクスポートして、ユーザはインポートできます。
バッファ、後で、または選択したスケジューラ。

列ヘッダー:
``````text
日、時間、チャネル、キャプション、イメージURL、Status
``````

行例:
``````text
2026-06-03,10:00 AM CDT,Instagram,「夏セール:30%オフキャンドル☀️...」, https://canva.com/export/...,Scheduled
``````

ユーザに「HubSpotプランがないので、CSVをスケジューリングする準備は完了しました」
ソーシャルステージングを伴います。バッファや後でこのファイルをインポートできます。 [ファイルパス]

---

## フィールド参照

| 項目 | 種類 | 補足 |
|-------|------|-------|
| `campaignId` | 文字列 | キャンペーン制作からUUIDを |
| `channelId` | 文字列 | から `GET /social/channels` |
| `content.body` | 文字列 | キャプションテキスト:最大2,000文字 |
| `scheduledAt` | ISO 8601認証取得 | 将来の時間でなければなりません。タイムゾーンオフセットを含む |
| `attachments[].url` | 文字列 | パブリックURL(CanvaエクスポートURL) |
| `status` | トピックス | 常に `"SCHEDULED"` — 決して `"PUBLISHED"` |

---

<details>
<summary>原文を開く</summary>

````text
# HubSpot Campaign Staging Reference

Requires: **HubSpot Marketing Hub Professional** (or higher).  
Base URL: `https://api.hubapi.com`  
Auth: Bearer token (OAuth 2.0 or private app token).

---

## Table of contents

1. [Tier check](#tier-check)
2. [Create a campaign](#create-a-campaign)
3. [Create a social post](#create-a-social-post)
4. [Verify the scheduled queue](#verify-the-scheduled-queue)
5. [CSV fallback (non-Professional users)](#csv-fallback-non-professional-users)
6. [Field reference](#field-reference)

---

## Tier check

If you're unsure whether the user has Marketing Hub Professional:

```
GET /crm/v3/objects/companies?limit=1
```

Check the `subscriptionType` on the account. If the API returns a 403 on
social endpoints, tell the user: "HubSpot campaign staging requires Marketing
Hub Professional. Your current plan doesn't include it. I can export a
scheduling CSV instead — would that work?"

---

## Create a campaign

```
POST /marketing/v3/campaigns
{
  "name": "Summer Sale 2026 — Social",
  "startDate": "2026-06-01",
  "endDate":   "2026-06-30",
  "currencyCode": "<Currency from the Business context block, e.g. AUD>",
  "utm": {
    "source": "social",
    "medium": "owned",
    "campaign": "summer-sale-2026"
  }
}
```

Response: `{ "id": "<campaign_id>", ... }` — save this for social post association.

---

## Create a social post

One call per calendar row. Stage as `SCHEDULED`, never `PUBLISHED`.

```
POST /marketing/v3/social/posts
{
  "campaignId": "<campaign_id>",
  "channelId":  "<hubspot_channel_id>",
  "content": {
    "body": "<approved caption text>"
  },
  "scheduledAt": "2026-06-03T10:00:00Z",
  "attachments": [
    {
      "url": "<canva_export_png_url>"
    }
  ],
  "status": "SCHEDULED"
}
```

**`channelId`** — the HubSpot Social account ID (not the platform name).
Retrieve connected accounts:
```
GET /marketing/v3/social/channels
```
Match by `type` (`INSTAGRAM`, `FACEBOOK`, `TWITTER`, `LINKEDIN`) and use the `id` field.

**`scheduledAt`** — must be in the future (relative to the time of the API
call). Use noon local time for the owner's timezone unless they specify
otherwise.

---

## Verify the scheduled queue

After staging all posts:

```
GET /marketing/v3/social/posts?status=SCHEDULED&campaignId=<campaign_id>
```

Surface results in a table: date, channel, first 60 chars of caption, status.
Provide the direct HubSpot campaign URL:
`https://app.hubspot.com/content/{portalId}/social/campaigns/{campaign_id}`

Tell the user: "Posts are scheduled and will publish automatically. You can
cancel or edit any post in HubSpot before the send time."

---

## CSV fallback (non-Professional users)

When HubSpot staging is not available, export a CSV the user can import into
Buffer, Later, or their scheduler of choice.

Column headers:
```
Date,Time,Channel,Caption,ImageURL,Status
```

Example row:
```
2026-06-03,10:00 AM CDT,Instagram,"Summer Sale: 30% off candles ☀️ ...",https://canva.com/export/...,Scheduled
```

Tell the user: "I've prepared a scheduling CSV since your HubSpot plan doesn't
include social staging. You can import this into Buffer or Later. [file path]"

---

## Field reference

| Field | Type | Notes |
|-------|------|-------|
| `campaignId` | string | UUID from campaign creation |
| `channelId` | string | From `GET /social/channels` |
| `content.body` | string | Caption text; max 2,000 chars |
| `scheduledAt` | ISO 8601 | Must be future time; include timezone offset |
| `attachments[].url` | string | Public URL (Canva export URL works) |
| `status` | enum | Always `"SCHEDULED"` — never `"PUBLISHED"` |
````

</details>
