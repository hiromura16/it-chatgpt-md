# UnityビデオSDKの概要

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/unity.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/unity.md`

# UnityビデオSDKの概要

## このプラットフォームのスキルは、

- ZoomビデオSDKのラッパーをUnityプロジェクトに統合
- カスタムインシーンのビデオインタラクション体験の構築
- セッションのライフサイクルと参加者イベントをUnityゲームループ/UIにマッピング

## 第一次実装パス

1. バックエンドは、ショートライブしたビデオSDKトークンを生成します。
2. Unity は、ラッパーオブジェクトとイベントバインディングを初期化します。
3. Unity はセッション名とユーザー ID でセッションに参加します。
4. SDKコールバックに基づくUnity更新シーン/UI
5. Unity はセッションを離れ、ラッパーリソースをクリーンに処分します。

## 前提条件

- パッケージ付きUnityプロジェクト `ZoomVideoSDK.unitypackage`
- バックエンドトークンエンドポイント
- ターゲットビルドで mic/camera のプラットフォーム固有の権限

## 重要なメモ

- Unity のラッパーバージョンはネイティブ SDK バージョンを 遅延させる可能性があります。
- ネイティブプラットフォームでパシティを調達する前に、機能の可用性を検証します。

## ソースリンク

- ドキュメント: https://developers.zoom.us/docs/video-sdk/unity/
- API リファレンス: https://marketplacefront.zoom.us/sdk/custom/unity/index.html

---

<details>
<summary>原文を開く</summary>

````text
# Unity Video SDK Overview

## What this platform skill is for

- Integrating Zoom Video SDK wrapper into Unity projects
- Building custom in-scene video interaction experiences
- Mapping session lifecycle and participant events into Unity game loop/UI

## Primary implementation path

1. Backend generates short-lived Video SDK token.
2. Unity initializes wrapper objects and event bindings.
3. Unity joins session with session name and user identity.
4. Unity updates scene/UI based on SDK callbacks.
5. Unity leaves session and disposes wrapper resources cleanly.

## Prerequisites

- Unity project with packaged `ZoomVideoSDK.unitypackage`
- Backend token endpoint
- Platform-specific permissions for mic/camera on target builds

## Important notes

- Unity wrapper version may lag native SDK versions.
- Validate feature availability before promising parity with native platforms.

## Source links

- Docs: https://developers.zoom.us/docs/video-sdk/unity/
- API reference: https://marketplacefront.zoom.us/sdk/custom/unity/index.html
````

</details>
