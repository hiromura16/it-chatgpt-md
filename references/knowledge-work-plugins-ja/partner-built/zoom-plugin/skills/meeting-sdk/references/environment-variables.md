# Zoom会議SDK環境変数

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/environment-variables.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/environment-variables.md`

# Zoom会議SDK環境変数

## 標準 `.env` キー

| 変数 | 必須 | 用途 | どこからでも見つけられますか |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | はい | SDK 署名発行者 ID のミーティング | Zoomマーケットプレイス → SDKアプリのミーティング -> アプリの認証 |
| `ZOOM_SDK_SECRET` | はい | 署名生成秘密 | Zoomマーケットプレイス → SDKアプリのミーティング -> アプリの認証 |
| `ZOOM_MEETING_NUMBER` | フローごとの | 参加/スタートのミーティング | Zoom会議の招待、Zoomウェブポータル、またはAPIを会議 |
| `ZOOM_MEETING_PASSWORD` | 条件: | 会議のパスコード | ミーティング招待の詳細/ミーティングAPI |
| `ZOOM_ROLE` | 条件: | 署名の役割( `0` 出席者, `1` ホスト) | アプリのロジックで設定 |
| `ZOOM_ZAK` | ホストフローのみ | スタートフローのホスト認証トークン | Zoom REST API ユーザトークンエンドポイントで生成 |

## Runtime のみの値

- `MEETING_SDK_JWT` (生成された署名)

サーバ側を生成し、短時間で保存します。

## 補足

- 決して前方/モバイルクライアントで `ZOOM_SDK_SECRET`を露出しません。

## プラットフォーム固有の参照

- アンドロイド: [../android/references/environment-variables.md](../android/references/environment-variables.md)
- iOS: [../ios/references/environment-variables.md](../ios/references/environment-variables.md)
- macOS: [../macos/references/environment-variables.md](../macos/references/environment-variables.md)
- 未現実: [../unreal/references/environment-variables.md](../unreal/references/environment-variables.md)

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Meeting SDK Environment Variables

## Standard `.env` keys

| Variable | Required | Used for | Where to find |
| --- | --- | --- | --- |
| `ZOOM_SDK_KEY` | Yes | Meeting SDK signature issuer identity | Zoom Marketplace -> Meeting SDK app -> App Credentials |
| `ZOOM_SDK_SECRET` | Yes | Signature generation secret | Zoom Marketplace -> Meeting SDK app -> App Credentials |
| `ZOOM_MEETING_NUMBER` | Per flow | Meeting to join/start | Zoom meeting invite, Zoom web portal, or Meetings API |
| `ZOOM_MEETING_PASSWORD` | Conditional | Meeting passcode | Meeting invite details / Meetings API |
| `ZOOM_ROLE` | Conditional | Signature role (`0` attendee, `1` host) | Set by your app logic |
| `ZOOM_ZAK` | Host flows only | Host authorization token for start flows | Generate via Zoom REST API user token endpoint |

## Runtime-only values

- `MEETING_SDK_JWT` (generated signature)

Generate server-side and keep short-lived.

## Notes

- Never expose `ZOOM_SDK_SECRET` in frontend/mobile clients.

## Platform-Specific References

- Android: [../android/references/environment-variables.md](../android/references/environment-variables.md)
- iOS: [../ios/references/environment-variables.md](../ios/references/environment-variables.md)
- macOS: [../macos/references/environment-variables.md](../macos/references/environment-variables.md)
- Unreal: [../unreal/references/environment-variables.md](../unreal/references/environment-variables.md)
````

</details>
