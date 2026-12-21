# Zoomアプリと会議SDK(共通融合)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/meeting-sdk-vs-zoom-apps.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/concepts/meeting-sdk-vs-zoom-apps.md`

## 定義情報

タイトル:「Zoomアプリ対会議SDK(共通融合)」


# Zoomアプリと会議SDK(共通融合)

フォーラムパターン:開発者は、Zoom Apps内のミーティングSDKの概念や、その逆を操作しようとします。

## Zoomアプリ(アプリSDK)

ご希望の場合は、**Zoomクライアント内で実行されるWebアプリ** :

- 入射パネル
- 主クライアント
- webinar コンテキスト
- レイヤー API (没入型/カメラモード)
- コラボレーションモード(共有状態)

Zoomの埋め込みブラウザでアプリを実行し、会議と`@zoom/appssdk`機能を介して相互作用します。

## 会議SDK

お客様が**Zoom会議体験を自分のアプリに組み込む**(Zoomクライアントの外)したい場合に使用します。

- ウェブサイトやデスクトップアプリはミーティングUIをホストします
- 署名生成サーバー側で処理

## 実践的な決定

- 「Zoom内部のサイドバーアプリをしたい」→「Zoom Apps SDK」
- 「製品内でのZoomミーティングUIを埋めたい」→SDK会議

質問が「ミーティングSDKを介してZoomアプリ内のコンテンツを表示する」場合、最初に、実際に望む経験(Zoomと製品に埋め込まれた)を明確にします。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Zoom Apps vs Meeting SDK (Common Confusion)"
---

# Zoom Apps vs Meeting SDK (Common Confusion)

Forum pattern: developers try to use Meeting SDK concepts inside Zoom Apps, or vice versa.

## Zoom Apps (Apps SDK)

Use when you want a **web app that runs inside the Zoom client**:

- in-meeting panel
- main client
- webinar contexts
- Layers API (immersive / camera mode)
- collaborate mode (shared state)

The app runs in Zoom’s embedded browser and interacts with the meeting via `@zoom/appssdk` capabilities.

## Meeting SDK

Use when you want to **embed the Zoom meeting experience in your own app** (outside the Zoom client):

- your website or desktop app hosts the meeting UI
- you handle signature generation server-side

## The Practical Decision

- “I want a sidebar app inside Zoom” -> Zoom Apps SDK
- “I want to embed Zoom meeting UI inside my product” -> Meeting SDK

If the question is “show contents in Zoom App via Meeting SDK”, first clarify which experience they actually want (inside Zoom vs embedded in their product).

````

</details>
