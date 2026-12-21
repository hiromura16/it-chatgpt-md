# AndroidのビデオSDKの概要

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/android.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/android.md`

# AndroidのビデオSDKの概要

## このプラットフォームのスキルは、

- 完全なカスタムAndroidのビデオセッションUIの構築(Zoom Meeting UIではありません)
- 参加/リーブおよび参加者のステータスをビデオSDKイベントで管理
- カメラ、マイク、共有、チャット、コマンド、およびオプションの生データパスの処理

## 第一次実装パス

1. バックエンドは、ビデオSDKキー/シークレットを使用して、ショートライブビデオSDKトークンを生成します。
2. Android は SDK を初期化し、セッションに参加します。 `sessionName` +トークン。
3. SDKイベントをUIステートにバインドするアプリ(ユーザー参加/リーブ、 video/audio/share変更)。
4. アプリケーションの起動/停止は、メディアの明示的に、SDKリソースを消去します。

## 前提条件

- アンドロイドスタジオ+サポートGradle/AGPの積み重ね
- ビデオSDKの人間の特徴をもつパッケージ() `mobilertc.aar` )
- ビデオSDK JWT生成のバックエンドトークンエンドポイント
- カメラ/マイクの許可フローとランタイム処理

## 重要なメモ

- トークンベースとサーバー生成のAPI SDKセッションは、
- ミーティングSDKのペイロードフィールドを使用しないでください( `meetingNumber` , `passWord` ) ビデオSDKの流れ。
- トークン生成とキー/シークレット処理をサーバー側だけに保ちます。

## ソースリンク

- ドキュメント: https://developers.zoom.us/docs/video-sdk/android/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/android/index.html

---

<details>
<summary>原文を開く</summary>

````text
# Android Video SDK Overview

## What this platform skill is for

- Building fully custom Android video session UI (not Zoom Meeting UI)
- Managing join/leave and participant state via Video SDK events
- Handling camera, mic, share, chat, command, and optional raw data paths

## Primary implementation path

1. Backend generates short-lived Video SDK token using Video SDK Key/Secret.
2. Android initializes SDK and joins a session by `sessionName` + token.
3. App binds SDK events to UI state (user join/leave, video/audio/share changes).
4. App starts/stops media explicitly and cleans up SDK resources on leave.

## Prerequisites

- Android Studio + supported Gradle/AGP stack
- Video SDK Android package (`mobilertc.aar`)
- Backend token endpoint for Video SDK JWT generation
- Camera/microphone permissions flow and runtime handling

## Important notes

- Video SDK session auth is token-based and server-generated.
- Do not use Meeting SDK payload fields (`meetingNumber`, `passWord`) in Video SDK flows.
- Keep token generation and key/secret handling server-side only.

## Source links

- Docs: https://developers.zoom.us/docs/video-sdk/android/
- API reference: https://marketplacefront.zoom.us/sdk/custom/android/index.html
````

</details>
