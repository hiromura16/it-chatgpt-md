# Webコンポーネントビュー:ブレイクアウトルーム(可能)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/references/component-view-breakout-rooms.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/references/component-view-breakout-rooms.md`

## 定義情報

タイトル:「Webコンポーネントビュー:ブレイクアウトルーム(可能)」


# Webコンポーネントビュー:ブレイクアウトルーム(可能)

「コンポーネントビューのブレイクアウトルームを作成するにはどうすればよいですか?」という疑問があります。

## 最初に: コンテキストの確認

- あなた **ホスト** または **参加人数** ?
- ご利用にあたって **クライアントビュー** ( `ZoomMtg` ) または **コンポーネントビュー** ( `ZoomMtgEmbedded` )?

## 現実 チェック

ブレイクアウトルームはホスト制御機能です。SDK UIがブレイクアウトルームをサポートしている場合でも、プログラムマチック creation/open/closeは以下が必要です。

- 正しい役割(ホスト/ホスト)
- 会議室が崩れるようにする会議
- 使用するビュータイプ用のサポートAPI

## 次回の開催場所

- 特徴 サポート テーブルおよび部品 参照を見て下さい:
  - `meeting-sdk/web/component-view/SKILL.md`
- クライアントビューの例では、ブレイクアウトルームAPIメソッドが表示されることが多い `ZoomMtg` :
  - `meeting-sdk/web/client-view/SKILL.md`
- クロスプラットフォームのブレイクアウトルームノート:
  - `meeting-sdk/references/breakout-rooms.md`

## 推奨回答パターン

1. コンポーネントビューにユーザーがいる場合:
   - ブレイクアウトルームを自動化しようとしているか、組み込みUIを使用するかどうかを確認します。
2. 自動化が必要な場合:
   - 正確なSDKのバージョンを特定し、ビュー
   - 必要な API がそのビューに存在するかどうかを確認します(パリティを想定しない)

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Web Component View: Breakout Rooms (What’s Possible)"
---

# Web Component View: Breakout Rooms (What’s Possible)

This targets questions like: “How do I create breakout rooms in Component View?”

## First: Confirm Context

- Are you **host** or **participant**?
- Are you using **Client View** (`ZoomMtg`) or **Component View** (`ZoomMtgEmbedded`)?

## Reality Check

Breakout rooms are a host-controlled feature. Even when the SDK UI supports breakout rooms, programmatic creation/open/close often requires:

- correct role (host/co-host)
- the meeting to have breakout rooms enabled
- supported APIs for the view type you’re using

## Where to Look Next

- Feature support table and Component View reference:
  - `meeting-sdk/web/component-view/SKILL.md`
- Client View examples often show breakout room API methods on `ZoomMtg`:
  - `meeting-sdk/web/client-view/SKILL.md`
- Cross-platform breakout room notes:
  - `meeting-sdk/references/breakout-rooms.md`

## Recommended Answer Pattern

1. If the user is on Component View:
   - confirm whether they’re trying to automate breakout rooms or just use the built-in UI
2. If they need automation:
   - identify the exact SDK version and view
   - confirm whether the needed API exists for that view (don’t assume parity)
````

</details>
