# 会議SDKトライエージインテーク(まずは質問する)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/triage-intake.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/triage-intake.md`

## 定義情報

タイトル:「SDKトライエイジインテーク(まずは依頼する)」


# 会議SDKトライエージインテーク(まずは質問する)

漠然とした「SDKを操作しない」という質問を答えに変える最速の方法です。

## 1)SDK+どのプラットフォームか。

- プラットホーム: `web` | `android` | `ios` | `react-native` | `electron` | `windows` | `macos` | `linux`
- 正確なSDKパッケージ/バージョン(および関連する場合は、クライアントバージョンをZoom)

## 2) Web:クライアントビューとコンポーネントビュー

慣れているものの明示的に尋ねる:

- **クライアントビュー(CDN)** : 利用 `ZoomMtg.*` (コールバック)
- **コンポーネントビュー(npm)** : 用途 `ZoomMtgEmbedded.createClient()` (約束)

これらは異なる API と異なるカスタマイズの制限を持っています。

## 3) 対のスタートとロールに参加

- あなたも **参加申し込み** 参加者として() `role=0` ) または **スタート** ホストとして ( `role=1` )?
- ホストとして起動する場合、プラットフォーム/SDKフローで必要な場合は、**ZAK** (Zoomアクセスキー) が必要ですか?

## 4) 入力(コピー/ペースト)

正確な値とフォーマット(赤字の秘密)を要求する:

- `meetingNumber` (数字のみ)
- `passcode` / `password` (およびWeb Client Viewで、使用していることを確認します `passWord` 鍵名)
- `userName`
- `sdkKey` (共有するOK)
- 署名生成コード(サーバー側)と使用したペイロードフィールド ( `mn` , `role` , `iat` , `exp` , `tokenExp` )

## 5) 症状

バケツを1つ選びて下さい:

- 署名/認証: 「無効なシグネチャ」、「署名期限切れ」、「無効なパラメータ」
- 当ウェブサイトの環境:「会議タイムアウトの共同利用」、「組織障害者アクセス」、「共有アレイバッファ」、「ギャラリービュー」
- UI/customization:「hideミーティング情報」、「hideパスコード/招待URL」、「削除ボタン」
- メディア:「音声・動画なし」「画面共有の問題」「パフォーマンス/cpu」

## 6)最小限のRepro +の丸太

- 再現までの最小限のステップ
- SDK ログ (参照) `general/references/sdk-logs-troubleshooting.md` )
- Web:ブラウザ+ OS、コンソールエラー、および企業プロキシ/アドブロックが存在するかどうか

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Meeting SDK Triage Intake (What to Ask First)"
---

# Meeting SDK Triage Intake (What to Ask First)

This is the fastest way to turn a vague “Meeting SDK isn’t working” question into an answer.

## 1) Which SDK + Which Platform?

- Platform: `web` | `android` | `ios` | `react-native` | `electron` | `windows` | `macos` | `linux`
- Exact SDK package/version (and Zoom client version if relevant)

## 2) Web: Client View vs Component View

Ask explicitly which one they’re using:

- **Client View (CDN)**: uses `ZoomMtg.*` (callbacks)
- **Component View (npm)**: uses `ZoomMtgEmbedded.createClient()` (promises)

These have different APIs and different customization limitations.

## 3) Join vs Start, and Role

- Are you **joining** as an attendee (`role=0`) or **starting** as host (`role=1`)?
- If starting as host, do you have a **ZAK** (Zoom Access Key) when required by the platform/SDK flow?

## 4) Inputs (Copy/Paste)

Request the exact values and formats (redact secrets):

- `meetingNumber` (digits only)
- `passcode` / `password` (and on Web Client View, confirm they used `passWord` key name)
- `userName`
- `sdkKey` (OK to share)
- signature generation code (server-side) and the payload fields used (`mn`, `role`, `iat`, `exp`, `tokenExp`)

## 5) The Symptom

Pick one bucket:

- signature/auth: “Invalid signature”, “signature expired”, “invalid parameter”
- web environment: “Joining meeting timeout”, “organization disabled access”, “SharedArrayBuffer”, “gallery view”
- UI/customization: “hide meeting info”, “hide passcode/invite URL”, “remove buttons”
- media: “no audio/video”, “screen share problems”, “performance/cpu”

## 6) Minimal Repro + Logs

- Minimal steps to reproduce
- SDK logs (see `general/references/sdk-logs-troubleshooting.md`)
- On Web: browser + OS, console errors, and whether corporate proxy/adblock is present

````

</details>
