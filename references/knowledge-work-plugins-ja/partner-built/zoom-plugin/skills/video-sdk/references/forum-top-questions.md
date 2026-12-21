# フォーラム・デリバリーのトップ・質問(動画SDK)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/forum-top-questions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/forum-top-questions.md`

## 定義情報

タイトル:「フォーラム・デリバリー・トップ・質問(動画SDK)」


# フォーラム・デリバリーのトップ・質問(動画SDK)

開発者が1について繰り返し尋ねるもののチェックリストとしてこれを使用します。 **Zoom Video SDK** .

## 迅速なルーティング質問(Ask First)

- プラットホーム: **コンテンツ** 対決 **React ネイティブ** 対決 **フラッタ** 対決 **リリース**
- UIスタイル: **UIツールキット**対 **カスタムUI**
- 建物のもの:1:1:1コール、グループセッション、オーディオのみの部屋、画面共有、録画など
- 必要な入力: `sdkKey` , `sdkSecret` (サーバのみ), `topic` , `userName` , `password` , 署名

## 署名(共通点)

- 署名はサーバー側の生成(出荷しない) `sdkSecret` クライアントへ
- 参加が失敗した場合、署名の有効期限とクロックスキューを確認します。

## ライフサイクルオーダー(ベリー共通バグ)

開発者は、注文からAPIを頻繁に呼び出します。

必須注文:
1. `client = ZoomVideo.createClient()`
2. `await client.init(...)`
3. `await client.join(...)`
4. `stream = client.getMediaStream()`(参加後のみ)
5. `await stream.startVideo()` / `await stream.startAudio()`

## レンダリングとイベント

一般的な質問:
- 「なぜリモートビデオが表示されないのか」
- 「自己紹介/ピア動画をレンダリングする方法」

回答パターン:
- イベント主導のレンダリングをエンパサイズ(`user-added`、`peer-video-state-change`など)
- 優先順位 `attachVideo()` / `detachVideo()` サポートされている (Web)

## UI Toolkitの質問

一般的な質問:
- UI Toolkitからエラー/ログを取得する
- Toolkitで画像/スナップショットをキャプチャ
- Toolkit を使用したときに画面共有の検出

回答パターン:
- UI Toolkitバージョン+SDKバージョンの確認
- ツールキットの抽象化と、SDK APIの基本的な要求をどの面で表すかを明確にする

## ネイティブ/フラッタ

一般的な質問:
- 許可(カメラ/マイク)
- ネイティブビルドの問題
- 背景/背景の動作
- オーディオルーティングとデバイスが切断

回答パターン:
- プラットフォームバージョン+SDKラッパーバージョンのリクエスト
- 最小限の再生手順とログを求める

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Forum-Derived Top Questions (Video SDK)"
---

# Forum-Derived Top Questions (Video SDK)

Use this as a checklist of what developers repeatedly ask about the **Zoom Video SDK**.

## Fast Routing Questions (Ask First)

- Platform: **Web** vs **React Native** vs **Flutter** vs **Linux**
- UI style: **UI Toolkit** vs **Custom UI**
- What you are building: 1:1 call, group session, audio-only room, screen share, recording, etc.
- Inputs you have: `sdkKey`, `sdkSecret` (server only), `topic`, `userName`, `password`, signature

## Signatures (Common Failure Point)

- Signatures must be generated server-side (do not ship `sdkSecret` to clients).
- Confirm signature expiry and clock skew if joins fail.

## Lifecycle Ordering (Very Common Bug)

Developers frequently call APIs out of order.

Required order:
1. `client = ZoomVideo.createClient()`
2. `await client.init(...)`
3. `await client.join(...)`
4. `stream = client.getMediaStream()` (only after join)
5. `await stream.startVideo()` / `await stream.startAudio()`

## Rendering and Events

Common asks:
- “Why is remote video not showing?”
- “How do I render self-view / peer video?”

Answer pattern:
- Emphasize event-driven rendering (listen for `user-added`, `peer-video-state-change`, etc.)
- Prefer `attachVideo()` / `detachVideo()` where supported (Web)

## UI Toolkit Questions

Common asks:
- retrieving errors/logs from UI Toolkit
- capturing images/snapshots in Toolkit
- detecting screen sharing when using Toolkit

Answer pattern:
- Confirm the UI Toolkit version + SDK version
- Clarify which surfaces the Toolkit abstracts vs what requires underlying SDK APIs

## React Native / Flutter

Common asks:
- permissions (camera/mic)
- native build issues
- background/foreground behavior
- audio routing and device disconnects

Answer pattern:
- Ask for platform version + SDK wrapper version
- Ask for minimal reproduction steps and logs

````

</details>
