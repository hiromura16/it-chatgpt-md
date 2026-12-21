# フォーラム・デリバリートップの質問(REST API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/troubleshooting/forum-top-questions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/troubleshooting/forum-top-questions.md`

## 定義情報

タイトル:「フォーラム・デリバッド・トップ・質問(REST API)」


# フォーラム・デリバリートップの質問(REST API)

これは、最も一般的なフォーラムの質問のチェックリストです。 **ZoomREST API** 統合.

## 迅速なルーティング質問(Ask First)

- アプリの種類: **サーバー・ツー・サーバー OAuth** 対 **ユーザー OAuth (authorization_code/PKCE)**
- ターゲットエンドポイント:会議、ウェビナー、録画、ユーザー、レポート、チームチャット
- 誰が行動しているか:アカウントレベルの自動化とユーザーごとのアクション?
- エラー: HTTP ステータス + Zoomエラー `code` + `message`
- スコープ:トークンに現在のスコープをリスト (エンドポイントと一致するかどうか)

## 「無効なアクセストークン」/「スコープが含まないこと」

カバーする一般的な原因:
- 使用事例のOAuthアプリタイプが間違っている
- 間違ったアカウント/アプリからトークン
- 許可されていないスコープまたは活性化されていないスコープ
- 利用方法 `me` 誤って (ユーザ OAuth 対 S2S OAuth ルール)

## サーバー・ツー・サーバー OAuth 移行

一般的な質問:
- 「JWTアプリタイプからS2S OAuthに切り替える方法は?」
- 「`grant_type=account_credentials`と`account_id`」とは?

回答パターン:
- Marketplace JWTアプリタイプが非推奨であることを説明(REST API)
- トークン+ をストア/リフレッシュトークンサーバー側で表示する場所

## ウェビオック

一般的な質問:
- 認証(CRC、イベント検証)
- 「実際に参加したユーザが、どのイベントを証明するのか」
- ユーザーのサブセットへのイベントの制限

回答パターン:
- ポーリングを上回るイベント主導のアーキテクチャをお勧め
- 署名/検証手順と典型的な落とし穴を表示

## 記録+成績表

一般的な質問:
- 録音のダウンロード ( `download_url` auth + リダイレクト)
- 口座/ユーザー間で一括ダウンロード
- トランスクリプトの取得とトランスクリプションの可用性

回答パターン:
- webhooks を使用してダウンロードをトリガーします。
- リダイレクトをフォローし、authヘッダーを保持します。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Forum-Derived Top Questions (REST API)"
---

# Forum-Derived Top Questions (REST API)

This is a checklist of the most common forum questions for **Zoom REST API** integrations.

## Fast Routing Questions (Ask First)

- App type: **Server-to-Server OAuth** vs **User OAuth (authorization_code / PKCE)**
- Target endpoints: meetings, webinars, recordings, users, reports, team chat
- Who are you acting as: account-level automation vs per-user actions?
- Exact error: HTTP status + Zoom error `code` + `message`
- Scopes: list current scopes on the token (and whether they match the endpoint)

## “Invalid access token” / “does not contain scopes”

Common causes to cover:
- wrong OAuth app type for the use case
- token from the wrong account/app
- scopes not granted or not activated
- using `me` incorrectly (User OAuth vs S2S OAuth rules)

## Server-to-Server OAuth Migration

Common asks:
- “How do I switch from JWT app type to S2S OAuth?”
- “What is `grant_type=account_credentials` and `account_id`?”

Answer pattern:
- explain that Marketplace JWT app type is deprecated (REST API)
- show token request + where to store/refresh tokens server-side

## Webhooks

Common asks:
- verification (CRC or event verification)
- “which event proves the user actually joined?”
- limiting events to subsets of users

Answer pattern:
- recommend event-driven architecture over polling
- show signature/verification steps and typical pitfalls

## Recordings + Transcripts

Common asks:
- downloading recordings (`download_url` auth + redirects)
- bulk download across account/users
- getting transcripts and transcription availability

Answer pattern:
- use webhooks to trigger downloads
- follow redirects and keep auth headers

````

</details>
