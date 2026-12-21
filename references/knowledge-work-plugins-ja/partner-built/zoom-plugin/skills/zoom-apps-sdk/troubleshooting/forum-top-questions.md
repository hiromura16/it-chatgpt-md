# フォーラム・デリバリーのトップ質問(Zoomアプリ)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/forum-top-questions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/forum-top-questions.md`

## 定義情報

タイトル:「フォーラム・デリバリー・トップ・質問(Zoomアプリ)」


# フォーラム・デリバリーのトップ質問(Zoomアプリ)

これは、最も一般的なフォーラムの質問のチェックリストです **ZoomアプリSDK** .

## 迅速なルーティング質問(Ask First)

- 実行コンテキスト: `inMeeting` 対 `inMainClient` 対 `inWebinar` 対 `inImmersive` 等.
- SDK の読み込みスタイル: **NPM 輸入** 対 **CDN** ( `window.zoomSdk` )
- マーケットプレースの設定:ドメインのallowlist、スコープ、および必要な機能

## 「アプリがロード/空白パネルをロードしません」

最も一般的な原因:
- マーケットプレイスのallowlistにないドメイン
- 通常のブラウザでアプリを実行しようとします(プレビュー/デモモードが必要です)
- 混合コンテンツのブロックや、デベロンのHTTPSが欠落

## 「zoomSdk 再宣言」 (CDN)

共通の失敗:
- CDNが既に定義した `let zoomSdk = ...`を再宣言する `window.zoomSdk`

回答パターン:
- 使用 `const sdk = window.zoomSdk` または NPM の輸入

## Auth の混乱

一般的な質問:
- 「OAuth リダイレクトを使用するの?」
- 「OAuthが機能する際の動作は?」

回答パターン:
- クライアントの OAuth (PKCE) と必要なスコープの説明
- REST API OAuth フローと異なる

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Forum-Derived Top Questions (Zoom Apps)"
---

# Forum-Derived Top Questions (Zoom Apps)

This is a checklist of the most common forum questions for **Zoom Apps SDK**.

## Fast Routing Questions (Ask First)

- Running context: `inMeeting` vs `inMainClient` vs `inWebinar` vs `inImmersive` etc.
- SDK loading style: **NPM import** vs **CDN** (`window.zoomSdk`)
- Marketplace config: domain allowlist, scopes, and required capabilities

## “App won’t load / blank panel”

Most common causes:
- domain not in Marketplace allowlist
- trying to run the app in a normal browser (needs preview/demo mode)
- blocked mixed-content or missing HTTPS in dev tunnel

## “zoomSdk redeclaration” (CDN)

Common failure:
- redeclaring `let zoomSdk = ...` when CDN already defines `window.zoomSdk`

Answer pattern:
- use `const sdk = window.zoomSdk` or NPM import

## Auth Confusion

Common asks:
- “Do I use OAuth redirects?”
- “How does In-Client OAuth work?”

Answer pattern:
- explain In-Client OAuth (PKCE) and required scopes
- differentiate from REST API OAuth flows

````

</details>
