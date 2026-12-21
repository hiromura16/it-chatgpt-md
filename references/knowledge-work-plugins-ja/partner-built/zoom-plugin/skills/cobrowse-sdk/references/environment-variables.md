# Zoomレンズの共同ブラウズSDK環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/references/environment-variables.md`

# Zoomレンズの共同ブラウズSDK環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | はい | SDK の ID | Zoomマーケットプレイス → コールブラウス/コンタクトセンターSDKアプリ → アプリ認証 |
| `ZOOM_SDK_SECRET` | はい | SDK のauth 署名 | Zoomマーケットプレイス → コールブラウス/コンタクトセンターSDKアプリ → アプリ認証 |
| `COBROWSE_BASE_URL` | 任意 | 地域/テナントSDKエンドポイントオーバーライド | 共同利用SDKの文書またはテナントの規定の詳細 |

## Runtime のみの値

- `ZOOM_COBROWSE_SESSION_TOKEN`

実装が短いトークンをミントトする場合、メモリ/キャッシュのみに保存します。

## 補足

- 保存する `ZOOM_SDK_SECRET` サーバ側
- 一部のサンプルでは、エイリアス( `SDK_KEY` , `SDK_SECRET` );内部で正規化します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Cobrowse SDK Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | Yes | SDK identity | Zoom Marketplace -> Cobrowse/Contact Center SDK app -> App Credentials |
| `ZOOM_SDK_SECRET` | Yes | SDK auth signing | Zoom Marketplace -> Cobrowse/Contact Center SDK app -> App Credentials |
| `COBROWSE_BASE_URL` | Optional | Regional/tenant SDK endpoint override | Cobrowse SDK documentation or tenant provisioning details |

## Runtime-only values

- `ZOOM_COBROWSE_SESSION_TOKEN`

If your implementation mints short-lived tokens, store them in memory/cache only.

## Notes

- Keep `ZOOM_SDK_SECRET` server-side.
- Some samples use aliases (`SDK_KEY`, `SDK_SECRET`); normalize internally.
````

</details>
