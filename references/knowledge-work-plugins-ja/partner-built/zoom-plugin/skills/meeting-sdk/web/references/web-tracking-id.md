# 会議SDK Web - 追跡ID

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/references/web-tracking-id.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/references/web-tracking-id.md`

# 会議SDK Web - 追跡ID

追跡IDを使用して、セッション間でユーザーを識別します。

## 概要

ID の追跡により、アプリケーションからミーティングに参加したユーザーを分析およびトラッキング目的で識別することができます。

## トラッキングIDの設定

### コンポーネントビュー

``````text
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User Name',
  trackingId: 'your-tracking-id-here'
});
``````

### クライアントビュー

``````text
ZoomMtg.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User Name',
  trackingId: 'your-tracking-id-here'
});
``````

## 利用例

- 分析とレポート
- 会議全体でユーザー本人確認
- ユーザーデータベースとの統合
- 変換トラッキング

## レポートのIDを追跡する

追跡IDは以下に表示されます。
- 参加者レポートのミーティング
- ダッシュボード分析
- Webhookペイロード

## 推奨事項

1. セッション間で一貫したIDを使用する
2. 機密データを追跡 ID に含めないでください
3. 追跡IDスキーマを文書化

## 参考資料

- **SDK Web ドキュメントのミーティング**: https://developers.zoom.us/docs/meeting-sdk/web/

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK Web - Tracking ID

Use tracking IDs to identify users across sessions.

## Overview

Tracking IDs allow you to identify users joining meetings from your application for analytics and tracking purposes.

## Setting Tracking ID

### Component View

```javascript
await client.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User Name',
  trackingId: 'your-tracking-id-here'
});
```

### Client View

```javascript
ZoomMtg.join({
  sdkKey: SDK_KEY,
  signature: signature,
  meetingNumber: meetingNumber,
  userName: 'User Name',
  trackingId: 'your-tracking-id-here'
});
```

## Use Cases

- Analytics and reporting
- User identification across meetings
- Integration with your user database
- Conversion tracking

## Tracking ID in Reports

Tracking IDs appear in:
- Meeting participant reports
- Dashboard analytics
- Webhook payloads

## Best Practices

1. Use consistent IDs across sessions
2. Don't include sensitive data in tracking IDs
3. Document your tracking ID schema

## Resources

- **Meeting SDK Web docs**: https://developers.zoom.us/docs/meeting-sdk/web/
````

</details>
