# Web のライフサイクルとイベント モデル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/web/concepts/lifecycle-and-events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/web/concepts/lifecycle-and-events.md`

# Web のライフサイクルとイベント モデル

## コンタクトセンターアプリのランタイム(Zoomクライアント)

1. SDK の機能を構成します。
2. 実行中のコンテキストを読み込みます。
3. エンゲージメントコンテキスト/ステータスを読み込みます。
4. 参加申し込み:
- `onEngagementContextChange`
- `onEngagementStatusChange`
- オプション変数変更イベント
5. エンゲージメントスコープ付き状態を維持します。

## WebキャンペーンSDKランタイム

1. API キーでスクリプトをロードします。
2. 待望の待ち合わせ `zoomCampaignSdk:ready` .
3. コールメソッド:
- `open`
- `close`
- `show`
- `hide`
- `endChat`
4. SDKイベントへの登録・登録解除

## ビデオ クライアントのランタイム

1. クライアントを作成します。
2. エントリー識別子とオプションのメタデータで初期化します。
3. 映像をスタート
4. ハンドル`video-start`と`video-end`イベント。

## スマートエンベッドランタイム

1. スマートな埋め込まれたiframeを荷を積んで下さい。
2. iframe から `message` イベントを聴く.
3. 対応する init/search/control リクエスト
4. エンゲージメントマップとCRM/アプリのエンティティティティにデータへの連絡.

## 国家戦略

- セッションデータはすべて`engagementId`でキーします。
- イベントハンドラは、再応募者と出入りを保ちましょう。
- 治療 `end` 状態をクリーンアップ境界として扱います。

---

<details>
<summary>原文を開く</summary>

````text
# Web Lifecycle and Event Model

## Contact Center App Runtime (Zoom Client)

1. Configure SDK capabilities.
2. Read running context.
3. Read engagement context/status.
4. Subscribe to:
- `onEngagementContextChange`
- `onEngagementStatusChange`
- optional variable change events
5. Maintain engagement-scoped state.

## Web Campaign SDK Runtime

1. Load script with API key.
2. Wait for `zoomCampaignSdk:ready`.
3. Call methods:
- `open`
- `close`
- `show`
- `hide`
- `endChat`
4. Subscribe/unsubscribe to SDK events.

## Video Client Runtime

1. Create client.
2. Initialize with entry identifier and optional metadata.
3. Start video.
4. Handle `video-start` and `video-end` events.

## Smart Embed Runtime

1. Load Smart Embed iframe.
2. Listen for `message` events from iframe.
3. Respond to init/search/control requests.
4. Map engagement and contact data to CRM/app entities.

## State Strategy

- Key all session data by `engagementId`.
- Keep event handlers re-entrant and idempotent.
- Treat `end` status as cleanup boundary.

````

</details>
