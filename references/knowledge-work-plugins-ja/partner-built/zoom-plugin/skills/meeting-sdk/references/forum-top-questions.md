# フォーラム・デリバリーのトップ・質問(ミーティングSDK)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/forum-top-questions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/forum-top-questions.md`

## 定義情報

タイトル:「フォーラム・デリバリー・トップ・質問(Meeting SDK)」


# フォーラム・デリバリーのトップ・質問(ミーティングSDK)

開発者が1について繰り返し尋ねるものの、これは高署名チェックリストとして使用してください。 **Zoom Meeting SDK** (Web、モバイル、デスクトップ、Linux).

## 迅速なルーティング質問(Ask First)

- プラットホーム: **コンテンツ** 対決 **Android/iOS** 対決 **Windows/macOS** 対決 **Linux ヘッドレス**
- ウェブ統合: **クライアントビュー (CDN + ZoomMtg`)** 対 **コンポーネントビュー (npm + `ZoomMtgEmbedded`)**
- 参加型: **参加申し込み** 参加者対 **スタート** ホストとして
- Auth 入力: `sdkKey` , `sdkSecret` (サーバのみ), `meetingNumber` , `role` , `zak` (ホストとして起動する場合), `passcode`
- エラー:フルエラーコード/メッセージ+SDKバージョン

## 署名(最もよく根本的な原因)

- **署名サーバー側のみを生成**(ブラウザ/モバイルクライアントコードでSDKシークレットを明示しない)
- 適切なペイロードフィールドを使用する:
  - `sdkKey` , `mn` (ミーティング番号), `role` , `iat` , `exp` , `tokenExp`
- 典型的な間違い:
  - 間違った会議番号形式(非数字、ストリップのフォーマット)
  - `exp` 長すぎ/短時間、クライアント/サーバークロックスキュー
  - REST API OAuth/JWT アプリ型トークン(異なるもの)でミーティングSDKをシグネチャにミックス

## Web SDK:クライアントビューとコンポーネントビューの融合

- **クライアントビュー(CDN)** コールバックスタイルは、 `ZoomMtg.*` コールバックスタイルを使用します。
- **コンポーネントビュー(npm)** 約束ベースの API で `ZoomMtgEmbedded.createClient()` を使用します。
- 質問が「hide UI」、「toolbar」、「meeting info」の場合、最初に使用しているビューを確認します。
  - 一部の UI の変更は、ビューの **ワンワンワン** でのみ有効です。また、すべてではサポートされていません。

## 「Hide Meeting パスワード/招待 URL/ミーティング情報」

共通は「パスコード/ミーティング情報/ミーティングSDKでURLを招待する方法」と尋ねます。

回答にカバーするもの:
- SDK(公式フラグ/ API)と、何がサポートされていないか。
- 目標が「パスコードを漏洩させないでください」の場合、最も信頼できるアプローチは通常です。
  - 露出を削減するミーティング設定(自分のUIに表示しないように)
  - クライアント側をログにしないでください
  - それを制御すればUIを招待しないで下さい(構成眺め)

## 失敗とタイムアウト(Web)に参加

一般的な質問:
- 「会議の合否が判明」
- 「会議タイムアウトの共同開催」
- 「Browserはギャラリービューをサポートしていません」

チェックリスト:
- 確認します。 `crossOriginIsolated` / 共有配列バッファの要件 (必要な機能を使用する場合)
- HTTPS の確認 + COOP/COEP ヘッダの正しい確認 (必須の場合)
- 広告ブロッカー/CSP/企業プロキシがZoomアセットをブロックしていないことを確認します。
- 確認します。 `passWord` ケーシング (Web Client View use `passWord` )

## 機能/スクリプトUI

一般的な質問:
- カプセル化
- 捕虜を隠すが、トランスクリプトはまだショー

回答パターン:
- 「SDK UI の制御とは」から「ホスト・アカウントポリシーの制御」を分離
- 制約を呼び出します。トランスクリプト/キャプションの動作はサーバー側のポリシーであり、SDK UIだけで完全に抑制できません。

## 待合室・入園フロー

一般的な質問:
- 待合室・障がい者待合室
- 通知とUIの動作

回答パターン:
- 会議の設定(ホスト/アカウント)とSDKクライアントの動作を区別
- 目標が「自動管理者」または「入場管理」の場合、SDK UIの変更ではなく、ホスト制御(および時々REST API)が必要な場合

## 未加工データ/未加工録音

一般的な質問:
- 生の録音が失敗する(許可)
- プラットフォームにより生データ可用性が異なります

回答パターン:
- プラットフォーム + SDK のバリアントを常に尋ね、サポートされている未加工データ API を使用しているかどうかをプラットフォームに問い合わせます。
- 許可関係がある場合:
  - 必須の資格/年齢を確認
  - アプリの許可/OS権限の確認

## パフォーマンス:「CPUを保存」、ギャラリービュー、ローエンドデバイス

一般的な質問:
- 画廊の空き状況
- 高CPU使用量

チェックリスト:
- 購読したビデオストリーム/サポートされる品質を下げる
- 不要な DOM/video 要素(コンポーネントビュー)をレンダリングしていないことを確認してください。
- デバイス/ブラウザの制約を確認します(一部動作が期待されます)

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Forum-Derived Top Questions (Meeting SDK)"
---

# Forum-Derived Top Questions (Meeting SDK)

Use this as a high-signal checklist of what developers repeatedly ask about the **Zoom Meeting SDK** (Web, Mobile, Desktop, Linux).

## Fast Routing Questions (Ask First)

- Platform: **Web** vs **Android/iOS** vs **Windows/macOS** vs **Linux headless**
- Web integration: **Client View (CDN + `ZoomMtg`)** vs **Component View (npm + `ZoomMtgEmbedded`)**
- Join type: **join** as participant vs **start** as host
- Auth inputs you have: `sdkKey`, `sdkSecret` (server only), `meetingNumber`, `role`, `zak` (if starting as host), `passcode`
- Exact error: full error code/message + SDK version

## Signatures (Most Common Root Cause)

- **Generate signature server-side only** (never expose SDK Secret in browser/mobile client code).
- Use the right payload fields:
  - `sdkKey`, `mn` (meeting number), `role`, `iat`, `exp`, `tokenExp`
- Typical mistakes:
  - Wrong meeting number format (non-digits; strip formatting)
  - `exp` too long/short, or client/server clock skew
  - Mixing Meeting SDK signature with REST API OAuth/JWT app-type tokens (different things)

## Web SDK: Client View vs Component View Confusion

- **Client View (CDN)** uses `ZoomMtg.*` callback style.
- **Component View (npm)** uses `ZoomMtgEmbedded.createClient()` with promise-based APIs.
- When a question is about “hide UI”, “toolbar”, “meeting info”, first confirm which view they are using:
  - Some UI changes are only possible in **one** of the views, or not supported at all.

## “Hide Meeting Password / Invite URL / Meeting Info”

Common ask: “How do I hide passcode / meeting info / invite URL in Meeting SDK?”

What to cover in answers:
- What’s supported by the SDK (official flags/APIs) vs what is not.
- If the goal is “don’t leak passcode”, the most reliable approach is usually:
  - Use meeting settings that reduce exposure (and avoid displaying it in your own UI)
  - Don’t log it client-side
  - Don’t render invite UI if you control that surface (Component View)

## Join Failures and Timeouts (Web)

Common asks:
- “Join meeting failed”
- “Joining meeting timeout”
- “Browser doesn’t support gallery view”

Checklist:
- Confirm `crossOriginIsolated` / SharedArrayBuffer requirements (if using features that need it)
- Confirm HTTPS + correct COOP/COEP headers (when required)
- Confirm ad blockers / CSP / corporate proxies aren’t blocking Zoom assets
- Confirm correct `passWord` casing (Web Client View uses `passWord`)

## Captions / Transcript UI

Common asks:
- Enabling captions
- Hiding captions but transcript still shows

Answer pattern:
- Separate “what the host/account policy controls” from “what SDK UI controls”
- Call out constraints: some transcript/caption behaviors are server-side policy and not fully suppressible from SDK UI alone

## Waiting Room and Admission Flow

Common asks:
- Enabling/disabling waiting room
- Notifications and UI behavior

Answer pattern:
- Distinguish Meeting settings (host/account) vs SDK client behavior
- If the goal is “auto-admit” or “control admission”, you likely need the host controls (and sometimes REST API) rather than just SDK UI changes

## Raw Data / Raw Recording

Common asks:
- Start raw recording fails (permissions)
- Raw data availability varies by platform

Answer pattern:
- Always ask platform + SDK variant and whether they’re using supported raw-data APIs for that platform
- If it’s permission-related:
  - confirm required entitlements/features
  - confirm app permissions / OS permissions

## Performance: “Save CPU”, Gallery View, Low-End Devices

Common asks:
- Gallery view availability
- High CPU usage

Checklist:
- Reduce subscribed video streams / lower quality where supported
- Ensure you’re not rendering unnecessary DOM/video elements (Component View)
- Confirm the device/browser constraints (some behavior is expected)

````

</details>
