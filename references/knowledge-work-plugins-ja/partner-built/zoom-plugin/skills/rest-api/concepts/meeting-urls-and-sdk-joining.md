# ミーティングURLとミーティングSDKの結合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/concepts/meeting-urls-and-sdk-joining.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/concepts/meeting-urls-and-sdk-joining.md`

## 定義情報

タイトル:「URLとミーティングSDKの結合」


# ミーティングURLとミーティングSDKの結合

フォーラムの混乱パターン:

- 「ZoomミーティングURLサーバサイドを生成する方法」
- 「APIでミーティングに参加するにはどうすればよいですか?
- 「会議SDKで`join_url`を使えますか?」

## REST API: 取得する

REST API でミーティングを作成する場合、通常は次のようになります。

- `join_url` : Zoomクライアント/ウェブ参加リンクで参加する参加者
- `start_url` : ホスト(多くの場合、制限され、ホストコンテキストに縛られた)
- `id`/ 会議番号: ミーティング識別子

## 会議SDK: それは使用します

一般的にSDKの統合を会議:

- `meetingNumber` (ミーティングID)
- 会議SDK**サイン**(生成されたサーバー側)
- `role` (0 参加、1 スタート)
- パスコード(必須)

です。: 通常は **なし** フィード join_url ミーティング番号+SDK署名を使用する

## 「API経由での接続」 クラリファイ

REST API はクライアントとしてミーティングを「join」しません。 目標が埋め込まれたか自動参加者を作成する場合、通常は次のようになります。

- ミーティングSDK( embed/join/start フロー)
- またはボットスタイルのパターン(Linux Meeting SDK、または、エンドゴールに応じてRTMS)

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Meeting URLs vs Meeting SDK Joining"
---

# Meeting URLs vs Meeting SDK Joining

Forum confusion pattern:

- “How do I generate a Zoom meeting URL server-side?”
- “How do I join a meeting via API?”
- “Can I use `join_url` with Meeting SDK?”

## REST API: What You Get

When you create a meeting via REST API, you typically get:

- `join_url`: for participants to join using Zoom clients/web join links
- `start_url`: for the host (often time-limited, and tied to the host context)
- `id` / meeting number: the meeting identifier

## Meeting SDK: What It Uses

Meeting SDK integrations generally use:

- `meetingNumber` (meeting id)
- Meeting SDK **signature** (generated server-side)
- `role` (0 join, 1 start)
- passcode (if required)

So: you usually do **not** “feed join_url into Meeting SDK”. You use the meeting number + SDK signature.

## “Join via API” Clarification

The REST API does not “join” a meeting as a client. If the goal is to build an embedded or automated participant, you’re typically looking at:

- Meeting SDK (embed/join/start flows)
- or bot-style patterns (Linux Meeting SDK, or RTMS for media access), depending on the end goal

````

</details>
