# iOSのビデオSDKの概要

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/ios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/ios.md`

# iOSのビデオSDKの概要

## このプラットフォームのスキルは、

- UIKit または SwiftUI でカスタム iOS ビデオ体験をビルドする
- トークン化された参加とイベントコールバックでセッション状態を管理する
- 支持カメラ、mic、共有、チャットおよび任意高度媒体の流れ

## 第一次実装パス

1. バックエンドは、ショートライブしたビデオSDKトークンを生成します。
2. アプリケーションの初期化と、ビデオSDKの登録
3. App は、ユーザー ID + トークンでセッションに参加します。
4. 参加者/メディアがイベントをUI状態に委任するアプリマップ。
5. アプリは、明示的なクリーンアップで残/切断を処理します。

## 前提条件

- iOS プロジェクトとビデオSDKバイナリ統合
- トークン生成のためのバックエンドサービス
- カメラ/マイクの処理

## 重要なメモ

- バックエンドのみでSDKキー/シークレットを保持します。
- UIの非同期を避けるために、決定的なセッション状態マシンを優先します。

## ソースリンク

- ドキュメント: https://developers.zoom.us/docs/video-sdk/ios/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/ios/annotated.html

---

<details>
<summary>原文を開く</summary>

````text
# iOS Video SDK Overview

## What this platform skill is for

- Building custom iOS video experiences with UIKit or SwiftUI
- Managing session state with tokenized join and event callbacks
- Supporting camera, mic, share, chat, and optional advanced media flows

## Primary implementation path

1. Backend generates short-lived Video SDK token.
2. App initializes Video SDK and registers delegates.
3. App joins session with user identity + token.
4. App maps participant/media delegate events to UI state.
5. App handles leave/disconnect with explicit cleanup.

## Prerequisites

- iOS project with Video SDK binary integration
- Backend service for token generation
- Permissions handling for camera/mic

## Important notes

- Keep SDK key/secret on backend only.
- Prefer a deterministic session state machine to avoid UI desync.

## Source links

- Docs: https://developers.zoom.us/docs/video-sdk/ios/
- API reference: https://marketplacefront.zoom.us/sdk/custom/ios/annotated.html
````

</details>
