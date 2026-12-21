# Zoom電話共通の問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/troubleshooting/common-issues.md`

# Zoom電話共通の問題

## スマートエンベッドイベントリスナーが何も取得しません

チェック:
- Iframe は `https://applications.zoom.us` から読み込まれます。
- `onZoomPhoneIframeApiReady` 順序は尊重されます。
- `postMessage` 原点チェックは正しいです。
- Zoom電話スマートエンベッドアプリの設定で設定された承認ドメイン。

## OAuth は動作するが、API 呼び出しは失敗 (401/403)

チェック:
- 必須のスコープが提示され、アプリは再承認されました。
- アクセストークンは現在の(リフレッシュフローの仕組み)です。
- 右アプリタイプとアカウントのコンテキストが使用されます。

## 移行後に欠落したデータフィールド

チェック:
- コードは、古いフィールド( `call_logs` , `call_path` )のみを期待します。
- エンドポイントパスは、従来のコールログ URL にポイントされます。
- Webhook プロセッサーは、 `call_element_id` フィールドをサポートしています。

## URI 起動の矛盾

チェック:
- クライアントはインストールされ、署名されます。
- スキームは有効です(`callto:`、`tel:`、`zoomphonecall://`、`zoomphonesms://`)。
- プラットフォームの洞窟は処理されます。
- アンドロイドの洞窟: docsは明示的にノートなし `zoomphonecall` / `tel` システム制限によるサポート

## コール処理 API パッチが失敗する

チェック:
- `extensionId` 対象タイプは正しいです。
- ペイロードのサブセットはエンドポイントコンテキストと一致します。
- 必須電話番号はE.164です。
- 現行の API バージョンでは、enum/action 値が有効です。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone Common Issues

## Smart Embed event listener gets nothing

Checks:
- Iframe is loaded from `https://applications.zoom.us`.
- `onZoomPhoneIframeApiReady` sequence is respected.
- `postMessage` origin checks are correct.
- Approved domains configured in Zoom Phone Smart Embed app settings.

## OAuth works but API calls fail (401/403)

Checks:
- Required scopes are present and app was re-authorized.
- Access token is current (refresh flow works).
- Right app type and account context are used.

## Data fields missing after migration

Checks:
- Code expects old fields (`call_logs`, `call_path`) only.
- Endpoint path still points to legacy call log URLs.
- Webhook processor supports `call_element_id` fields.

## URI launch inconsistencies

Checks:
- Client is installed and signed in.
- Scheme is valid (`callto:`, `tel:`, `zoomphonecall://`, `zoomphonesms://`).
- Platform caveats are handled.
- Android caveat: docs explicitly note no `zoomphonecall`/`tel` support due to system limitations.

## Call handling API patch fails

Checks:
- `extensionId` target type is correct.
- Payload subsetting matches endpoint context.
- Phone numbers are E.164 where required.
- Enum/action values are valid for current API version.
````

</details>
