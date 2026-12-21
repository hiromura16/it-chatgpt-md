# macOSのビデオSDKの概要

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/macos.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/macos.md`

# macOSのビデオSDKの概要

## このプラットフォームのスキルは、

- カスタム macOS デスクトップのビデオ体験の構築
- 豊富なデスクトップデバイス、ウィンドウの開き、およびレンダリングのシナリオの管理
- ネイティブアプリアーキテクチャでセッションコントロールを統合

## 第一次実装パス

1. バックエンドの問題は、ショートライブビデオSDKトークンを生成します。
2. SDKとイベント/デレゲートブリッジを初期化
3. アプリはセッションに参加し、メディアコントロールを活性化します。
4. 参加者/メディアイベントをデスクトップウィンドウ/ビューにマップします。
5. アプリは、安全に残し、シャットダウン、およびリソースのクリーンアップを処理します。

## 前提条件

- SDKフレームワークでXcode macOSアプリのセットアップ
- トークンバックエンドサービス
- Audio/video/screen 権限と資格チェック

## 重要なメモ

- アプリレベルのセッション状態管理を明示的に保つ。
- クリーンマシンのエンタイトルとプライバシーのプロンプトを検証します。

## ソースリンク

- ドキュメント: https://developers.zoom.us/docs/video-sdk/macos/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/macos/annotated.html

---

<details>
<summary>原文を開く</summary>

````text
# macOS Video SDK Overview

## What this platform skill is for

- Building custom macOS desktop video experiences
- Managing richer desktop device, windowing, and render scenarios
- Integrating session controls with native app architectures

## Primary implementation path

1. Backend issues short-lived Video SDK token.
2. macOS app initializes SDK and event/delegate bridge.
3. App joins session and activates media controls.
4. App maps participant/media events to desktop windows/views.
5. App handles leave, shutdown, and resource cleanup safely.

## Prerequisites

- Xcode macOS app setup with SDK frameworks
- Token backend service
- Audio/video/screen permissions and entitlement checks

## Important notes

- Keep app-level session state management explicit.
- Validate entitlement and privacy prompts on clean machines.

## Source links

- Docs: https://developers.zoom.us/docs/video-sdk/macos/
- API reference: https://marketplacefront.zoom.us/sdk/custom/macos/annotated.html
````

</details>
