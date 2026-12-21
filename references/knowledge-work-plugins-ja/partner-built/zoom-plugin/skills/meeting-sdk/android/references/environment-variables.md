# Android Meeting SDK 環境変数

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/references/environment-variables.md`

# Android Meeting SDK 環境変数

| 変数 | 必須 | 目的 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | はい | SDK の署名 ID | Zoomマーケットプレイス → SDKアプリのミーティング -> アプリの認証 |
| `ZOOM_SDK_SECRET` | はい | サーバサイドの署名シークレット | Zoomマーケットプレイス → SDKアプリのミーティング -> アプリの認証 |
| `ZOOM_MEETING_NUMBER` | Join/start | 会議識別子 | Zoomイン/ウェブポータル/ミーティングAPI |
| `ZOOM_MEETING_PASSWORD` | 条件: | 会議のパスコード | Zoomレンズは、詳細/ミーティングAPIを招待します |
| `ZOOM_ROLE` | はい | 署名の役割( `0` 出席者, `1` ホスト) | Appビジネスロジック |
| `ZOOM_ZAK` | ホスト開始 | ホスト認証トークン | ZoomREST APIトークンフロー |

## 補足

- 署名サーバー側だけを生成します。
- 秘密保持者ではなく、短期間のトークンを消費するモバイルクライアントを保ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Android Meeting SDK Environment Variables

| Variable | Required | Purpose | Where to find |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | Yes | SDK signing identity | Zoom Marketplace -> Meeting SDK app -> App Credentials |
| `ZOOM_SDK_SECRET` | Yes | Server-side signing secret | Zoom Marketplace -> Meeting SDK app -> App Credentials |
| `ZOOM_MEETING_NUMBER` | Join/start | Meeting identifier | Zoom invite / web portal / Meetings API |
| `ZOOM_MEETING_PASSWORD` | Conditional | Meeting passcode | Zoom invite details / Meetings API |
| `ZOOM_ROLE` | Yes | Signature role (`0` attendee, `1` host) | App business logic |
| `ZOOM_ZAK` | Host start | Host authorization token | Zoom REST API token flow |

## Notes

- Generate signatures server-side only.
- Keep mobile client as consumer of short-lived tokens, not secret holder.
````

</details>
