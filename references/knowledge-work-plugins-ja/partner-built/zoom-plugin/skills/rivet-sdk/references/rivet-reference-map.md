# リベットの参照マップ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/references/rivet-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/references/rivet-reference-map.md`

# リベットの参照マップ

## キヤノンドキュメント

- プロダクト ドキュメント: https://developers.zoom.us/docs/rivet/
- JavaScript ドキュメント: https://developers.zoom.us/docs/rivet/javascript/
- TypeDocリファレンス: https://zoom.github.io/rivet-javascript/modules.html

## モジュール(TypeDoc)

`@zoom/rivet` TypeDoc モジュールのインデックスから:
- 口座名
- チャットボット
- 会議
- 電話
- チームチャット
- ユーザー
- 映像SDK

各モジュールは一般に露出します:
- `*Client` クラス
- `*Endpoints` ラップパークラス
- `*EventProcessor`
- `HttpReceiver` と `AwsLambdaReceiver`
- 共有された option/types/error 表面

## キー API の形

- イベントのサブスクリプション:
- `client.webEventConsumer.event(eventName, handler)`
- イベントのショートカットの例:
- `onSlashCommand`, `onButtonClick`, `onChannelMessagePosted`
- エンドポイントラッパー:
- `client.endpoints.&lt;group>.&lt;operation>({ path, query, body })`

## 検証のための重要なリンク

- リベットのサンプルアプリ: https://github.com/zoom/rivet-javascript-sample
- ISVスターターサンプル: https://github.com/zoom/isv-rivet-starter
- リベットサーバーのサンプル: https://github.com/zoom/Rivet-Server-Sample
- リベットのパッケージのソース: https://github.com/zoom/rivet-javascript

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Reference Map

## Canonical Documentation

- Product docs: https://developers.zoom.us/docs/rivet/
- JavaScript docs: https://developers.zoom.us/docs/rivet/javascript/
- TypeDoc reference: https://zoom.github.io/rivet-javascript/modules.html

## Modules (TypeDoc)

From `@zoom/rivet` TypeDoc module index:
- Accounts
- Chatbot
- Meetings
- Phone
- Team Chat
- Users
- Video SDK

Each module generally exposes:
- `*Client` class(es)
- `*Endpoints` wrapper class
- `*EventProcessor`
- `HttpReceiver` and `AwsLambdaReceiver`
- Shared option/types/error surfaces

## Key API Shapes

- Event subscription:
- `client.webEventConsumer.event(eventName, handler)`
- Event shortcut examples:
- `onSlashCommand`, `onButtonClick`, `onChannelMessagePosted`
- Endpoint wrappers:
- `client.endpoints.<group>.<operation>({ path, query, body })`

## Important Links for Validation

- Rivet sample app: https://github.com/zoom/rivet-javascript-sample
- ISV starter sample: https://github.com/zoom/isv-rivet-starter
- Rivet server sample: https://github.com/zoom/Rivet-Server-Sample
- Rivet package source: https://github.com/zoom/rivet-javascript
````

</details>
