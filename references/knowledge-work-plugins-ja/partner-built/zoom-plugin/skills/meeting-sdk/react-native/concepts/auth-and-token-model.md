# Auth とトークンモデル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/auth-and-token-model.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/auth-and-token-model.md`

# Auth とトークンモデル

## ユーザ名: wrapper

- `jwtToken` in `initSDK` : SDK JWT(SDK認証用)
- `zoomAccessToken` で `startMeeting` : ホスト開始のためのZAKトークン

## セキュリティモデル

- トークンをサーバー側だけ生成します。
- SDK の秘密をアプリ内で発送しないようにします。
- JWTを短時間で動かし、攻撃的に回転させます。

## フローガイド

- 参加参加人数: `initSDK(jwtToken)` + `joinMeeting(meetingNumber, password)`
- ホスト開始: `initSDK(jwtToken)` + `startMeeting(zoomAccessToken=ZAK, meetingNumber)`

---

<details>
<summary>原文を開く</summary>

````text
# Auth and Token Model

## Token types used by wrapper

- `jwtToken` in `initSDK`: Meeting SDK JWT (for SDK authorization)
- `zoomAccessToken` in `startMeeting`: ZAK token for host start

## Security model

- Generate tokens server-side only.
- Never ship SDK secret in the app.
- Keep JWT short-lived and rotate aggressively.

## Flow guidance

- Participant join: `initSDK(jwtToken)` + `joinMeeting(meetingNumber, password)`
- Host start: `initSDK(jwtToken)` + `startMeeting(zoomAccessToken=ZAK, meetingNumber)`
````

</details>
