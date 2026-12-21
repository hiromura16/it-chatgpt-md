# エラーコード(共通パターン)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/error-codes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/error-codes.md`

# エラーコード(共通パターン)

## Auth エラー

- `Invalid access token`
  - 間違ったトークンタイプ(ユーザーAPI、またはその逆に使われるボットトークン)
  - 行方不明のスコープ
  - トークンが期限切れ/再発

## Webhookエラー

- 開催予定なし:
  - エンドポイントは、一般に到達できない
  - 検証失敗
  - 間違ったイベントのサブスクリプション/間違ったアプリ/アカウント

## メッセージレンダリングの問題

- カードはレンダリングしません:
  - 無効なJSONペイロード
  - サポートされていないコンポーネントタイプ

---

<details>
<summary>原文を開く</summary>

````text
# Error Codes (Common Patterns)

## Auth Errors

- `Invalid access token`
  - wrong token type (bot token used for user API, or vice versa)
  - missing scopes
  - token expired / revoked

## Webhook Errors

- No events received:
  - endpoint not reachable publicly
  - verification failing
  - wrong event subscription / wrong app/account

## Message Rendering Issues

- Card not rendering:
  - invalid JSON payload
  - unsupported component types

````

</details>
