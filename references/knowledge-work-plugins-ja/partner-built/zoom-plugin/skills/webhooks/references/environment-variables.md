# ZoomWebhooks環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/webhooks/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/webhooks/references/environment-variables.md`

# ZoomWebhooks環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_WEBHOOK_SECRET` | はい | HMAC は webhook ペイロードのシグネチャ検証 | Zoomマーケットプレイス → イベントサブスクリプション -> シークレットトークン |
| `WEBHOOK_SECRET_TOKEN` | アリアス | 代替命名下にある同じ秘密トークン | 上記と同じ |
| `ZOOM_VERIFICATION_TOKEN` | レガシーのみ | 法規のエンドポイント検証 | マーケットプレースレガシーフィールド(旧アプリコンフィグ) |

## 補足

- プレパー `ZOOM_WEBHOOK_SECRET` / 現在の実装のシークレットトークン。
- サーバ側の秘密の保管のみで webhook シークレットを保持します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Webhooks Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_WEBHOOK_SECRET` | Yes | HMAC signature verification for webhook payloads | Zoom Marketplace -> Event Subscriptions -> Secret Token |
| `WEBHOOK_SECRET_TOKEN` | Alias | Same secret token under alternate naming | Same as above |
| `ZOOM_VERIFICATION_TOKEN` | Legacy only | Legacy endpoint verification | Marketplace legacy field (older app configs) |

## Notes

- Prefer `ZOOM_WEBHOOK_SECRET` / Secret Token for current implementations.
- Keep webhook secret in server-side secret storage only.
````

</details>
