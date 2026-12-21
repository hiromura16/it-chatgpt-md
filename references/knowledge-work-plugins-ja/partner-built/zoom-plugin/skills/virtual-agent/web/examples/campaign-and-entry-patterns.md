# キャンペーンとエントリーパターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/web/examples/campaign-and-entry-patterns.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/web/examples/campaign-and-entry-patterns.md`

# キャンペーンとエントリーパターン

## キャンペーンファーストパターン(推奨)

``````text
<script data-apikey="YOUR_API_KEY" src="https://us01ccistatic.zoom.us/us01cci/web-sdk/zcc-sdk.js"></script>
<script>
window.addEventListener('zoomCampaignSdk:ready', () => {
  window.zoomCampaignSdk.show();
  window.zoomCampaignSdk.on('engagement_started', () => {
    console.log('engagement started');
  });
});
</script>
``````

## Runtime ユーザーコンテキストがリフレッシュ

``````text
window.zoomCampaignSdkConfig = {
  env: 'us01',
  apikey: 'YOUR_API_KEY',
  firstName: 'Ada',
  email: 'ada@example.com'
};

window.addEventListener('zoomCampaignSdk:ready', async () => {
  if (window.zoomCampaignSdk.waitForReady) {
    await window.zoomCampaignSdk.waitForReady();
  }
  window.zoomCampaignSdk.updateUserContext();
});
``````

## エントリーIDフォールバックパターン

キャンペーン構成で処理できないチャットデータ収集をフローに必要としている時にのみエントリーIDを使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Campaign and Entry Patterns

## Campaign-First Pattern (Recommended)

```html
<script data-apikey="YOUR_API_KEY" src="https://us01ccistatic.zoom.us/us01cci/web-sdk/zcc-sdk.js"></script>
<script>
window.addEventListener('zoomCampaignSdk:ready', () => {
  window.zoomCampaignSdk.show();
  window.zoomCampaignSdk.on('engagement_started', () => {
    console.log('engagement started');
  });
});
</script>
```

## Runtime User Context Refresh

```javascript
window.zoomCampaignSdkConfig = {
  env: 'us01',
  apikey: 'YOUR_API_KEY',
  firstName: 'Ada',
  email: 'ada@example.com'
};

window.addEventListener('zoomCampaignSdk:ready', async () => {
  if (window.zoomCampaignSdk.waitForReady) {
    await window.zoomCampaignSdk.waitForReady();
  }
  window.zoomCampaignSdk.updateUserContext();
});
```

## Entry ID Fallback Pattern

Use entry ID only when your flow requires pre-chat data collection that cannot be handled in campaign configuration.
````

</details>
