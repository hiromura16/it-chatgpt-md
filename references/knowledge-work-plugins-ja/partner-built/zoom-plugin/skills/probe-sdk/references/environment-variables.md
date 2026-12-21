# プローブSDK環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/references/environment-variables.md`

# プローブSDK環境変数

プローブSDKは、コア診断のZoomマーケットプレイス認証を必要としません。

## 必須 `.env` キー

- SDK自体で必要なくありません。

## 任意 `.env` キー(アプリレベルの慣習)

| 主キー | 必須 | 説明 | 値を見つける場所 |
|-----|----------|-------------|---------------------|
| `PROBE_JS_URL` | 任意 | プローブランタイムJS用のオーバーライドURL | アプリケーション/インフラ(またはデフォルトを使用する空の) によってホストされる |
| `PROBE_WASM_URL` | 任意 | プローブランタイムWASMローダー用のオーバーライドURL | アプリケーション/インフラ(またはデフォルトを使用する空の) によってホストされる |
| `PROBE_DOMAIN` | 任意 | 診断調査のためのドメイン ターゲット | 通常 `zoom.us` または承認された診断ドメイン |
| `PROBE_DURATION_MS` | 任意 | ミリ秒単位でのプローブ時間 | 製品ポリシーで選択(SDK ガイドとデフォルト整列) |
| `PROBE_CONNECT_TIMEOUT_MS` | 任意 | プローブはミリ秒単位でタイムアウトを接続します | 御社の商品方針で選ぶ |

## 補足

- OAuth 認証が不要のため、プローブ SDK は、auth 感度フローの前に軽量なプリフライトページとして適しています。
- コアプローブ診断用の `ZOOM_CLIENT_ID`、 `ZOOM_CLIENT_SECRET`、またはアカウントレベルのOAuthトークンを必要としません。
- JS/WASMの不一致を避けるために、パッケージバージョンと整列するオプションのURL/バージョンを保ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Environment Variables

Probe SDK does not require Zoom Marketplace credentials for core diagnostics.

## Required `.env` keys

- None required by the SDK itself.

## Optional `.env` keys (app-level conventions)

| Key | Required | Description | Where to find value |
|-----|----------|-------------|---------------------|
| `PROBE_JS_URL` | Optional | Override URL for probe runtime JS | Hosted by your app/infrastructure (or empty to use defaults) |
| `PROBE_WASM_URL` | Optional | Override URL for probe runtime WASM loader | Hosted by your app/infrastructure (or empty to use defaults) |
| `PROBE_DOMAIN` | Optional | Domain target for diagnostic probes | Usually `zoom.us` or your approved diagnostic domain |
| `PROBE_DURATION_MS` | Optional | Probe duration in milliseconds | Chosen by your product policy (defaults align with SDK guidance) |
| `PROBE_CONNECT_TIMEOUT_MS` | Optional | Probe connect timeout in milliseconds | Chosen by your product policy |

## Notes

- Because no OAuth credentials are required, Probe SDK is suitable as a lightweight preflight page before auth-sensitive flows.
- Do not require `ZOOM_CLIENT_ID`, `ZOOM_CLIENT_SECRET`, or account-level OAuth tokens for core Probe diagnostics.
- Keep optional URLs/versioning aligned with package version to avoid JS/WASM mismatch.
````

</details>
