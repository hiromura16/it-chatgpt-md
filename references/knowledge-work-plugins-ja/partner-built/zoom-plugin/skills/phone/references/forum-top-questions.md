# フォーラム・デリバリーのトップ質問(電話)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/forum-top-questions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/forum-top-questions.md`

## 定義情報

タイトル:「フォーラム・デリバリー・トップ・質問(電話)」


# フォーラム・デリバリーのトップ質問(電話)

最も一般的な最近の Developer Forum のチェックリストとしてこれを使用して、Zoom電話統合を要求します。

## 迅速なルーティング質問(Ask First)

- 統合面:スマートエンベッド、電話REST API、webhooks、またはURI起動(`zoomphonecall://`、`zoomphonesms://`)。
- App/auth 型: サーバー・ツー・サーバー OAuth とユーザ OAuth の対、トークンが動作するユーザー。
- 口座の郵送: 割り当てられたZoom電話免許証、ユーザー アクセシビリティ、管理権限、サイト/キュースコープ。
- 正確な失敗: HTTP の状態 + Zoom `code` / `message` + エンドポイント/イベント名 + サンプルペイロード。
- 相関ID: `call_id` , `call_history_uuid` , `call_element_id` , 記録ID.

## スマートエンベッドサインインまたはフェイルの呼び出し

一般的な質問:
- スマートエンベッドはログインを提示するが、完了しない。
- ウィジェットの読み込みが、アウトバウンド/インバウンドコールは動作しません。
- `zp-make-call` /search-and-match の動作は矛盾しています。

回答パターン:
- 承認されたスマートエンベッドドメインが、実際のランタイムの起源に正確にマッチすることを確認します。
- 確認 `origin`パラメータは、必要に応じてドメインレベルのもので、パスマッチされていないドメインレベルです。
- Zoomクライアントのサインイン状態とアカウントライセンス前提条件を確認します。
- 厳密な `postMessage` のオリジン処理を追加し、イベント init のシーケンスを検証します。

## `call_logs` へ `call_history` 移行ギャップ

一般的な質問:
- 移行後のフィールドを見逃す `call_history` .
- 既存のコール分析パイプラインは、非推奨の移行後に壊れます。

回答パターン:
- スキーマの移行としてマイグレーションを扱います。ドロップインエンドポイントスワップではなく、移行を処理します。
- 従来のフィールドからマッピングレイヤーをビルドして、現在のコール履歴/コール要素フィールドに表示します。
- 再調整のための移行中にレガシーと新しいIDの両方を主張します。
- 削除されたフィールドを想定したダウンストリームレポートを更新します。

## URL Auth エラーの記録とダウンロード

一般的な質問:
- `download_url` 返し 401/403.
- `Invalid access token, does not contain scopes` 録音/トランスクリプト

回答パターン:
- 必要なスコープを所有するアプリから新しいトークンを生成します。
- スコープ変更後の再承認; トークンスコープセットを検証し、アプリの設定だけではありません。
- 必要に応じて、authヘッダーを保存しながらリダイレクトを処理します。
- フォールバックリトライパスを一時的にスコープ/パーミッション回帰させる。

## 「Zoom電話は有効にしない」 ( `2013` / `2031` )

一般的な質問:
- トークンは、API/users が動作するが、電話エンドポイントは有効でない。

回答パターン:
- Verify `account_id` は S2S トークンリクエストに存在し、トークンは期待されるアカウントから存在します。
- ターゲットユーザーが実際にZoomの電話の資格を持たせることを確認して下さい。
- コールア/adminコンテキストを検証すると、アカウントレベルの電話リソースの許可が付与されます。
- 既知の管理者と1つの既知のライセンス ユーザーと再テスト.

## Webhooks:イベントや重複を見逃す

一般的な質問:
- 期待されるコールイベントが届かない。
- 見逃しのコールイベントが複数回配信されました。

回答パターン:
- アクノレッジのwebhooksは、 `200` / `204`と素早く、非同期に処理します。
- イベント ID/call 識別子によってキー化された idempotency を実行します。
- 期待のレトリーと時折注文する分散.
- イベントのサブスクリプションスコープを検証し、配信を非難する前にWebhookログを確認します。

## APIとイベント間でのコールを相関する

一般的な質問:
- 録音を結び付け、パス/ヒストリング、Webhookイベントを1つのインタラクションに呼び出します。

回答パターン:
- パージストは、各ライフサイクルフェーズで放出されるすべての呼び出し識別子を呼び出します。
- 社内インタラクションIDでキーを付けられた相関テーブルを作成します。
- エンドポイント全体で単一の識別子に依存しません。

## 集合と不完全な結果セット

一般的な質問:
- `/phone/users` リストエンドポイントを呼び出して、レコードを見逃すように表示します。

回答パターン:
- 常に、疲れを癒すまで `next_page_token`。
- クエリフィルタはページリクエスト間で安定的に保持します。
- ループや繰り返しページを検出するために、dedupe + ページ オーディオ ロギングを追加します。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Forum-Derived Top Questions (Phone)"
---

# Forum-Derived Top Questions (Phone)

Use this as a checklist of the most common recent Developer Forum asks for Zoom Phone integrations.

## Fast Routing Questions (Ask First)

- Integration surface: Smart Embed, Phone REST API, webhooks, or URI launch (`zoomphonecall://`, `zoomphonesms://`).
- App/auth type: Server-to-Server OAuth vs user OAuth, and who the token is acting as.
- Account posture: Zoom Phone license assigned, user enabled, admin permissions, site/queue scope.
- Exact failure: HTTP status + Zoom `code`/`message` + endpoint/event name + sample payload.
- Correlation IDs available: `call_id`, `call_history_uuid`, `call_element_id`, recording ID.

## Smart Embed Sign-In or Calling Fails

Common asks:
- Smart Embed shows login but never completes.
- Widget loads, but outbound/inbound calling does not work.
- `zp-make-call`/search-and-match behaviors are inconsistent.

Answer pattern:
- Confirm approved Smart Embed domain matches the real runtime origin exactly.
- Confirm `origin` parameter is domain-level where required and not path-mismatched.
- Verify Zoom client sign-in state and account licensing prerequisites.
- Add strict `postMessage` origin handling and validate event init sequence.

## `call_logs` to `call_history` Migration Gaps

Common asks:
- Missing fields after migrating to `call_history`.
- Existing call analytics pipelines break after deprecation migration.

Answer pattern:
- Treat migration as a schema migration, not a drop-in endpoint swap.
- Build a mapping layer from legacy fields to current call history/call element fields.
- Persist both legacy and new IDs during transition for reconciliation.
- Update downstream reports that assumed removed fields.

## Recording and Download URL Auth Errors

Common asks:
- `download_url` returns 401/403.
- `Invalid access token, does not contain scopes` on recordings/transcripts.

Answer pattern:
- Generate a fresh token from the app that owns the needed scopes.
- Re-authorize after scope changes; verify token scope set, not just app config.
- Handle redirects while preserving auth headers where needed.
- Keep a fallback retry path for temporary scope/permission regressions.

## "Zoom Phone Has Not Been Enabled" (`2013`/`2031`)

Common asks:
- Token works for some APIs/users but Phone endpoints return not enabled.

Answer pattern:
- Verify `account_id` is present in S2S token request and token is from expected account.
- Verify target users actually have Zoom Phone entitlement.
- Verify caller/admin context has permission for account-level Phone resources.
- Re-test with one known-good licensed admin and one known-good licensed user.

## Webhooks: Missing Events or Duplicates

Common asks:
- Expected call events not received.
- Missed-call events delivered more than once.

Answer pattern:
- Acknowledge webhooks quickly with `200`/`204` and process asynchronously.
- Implement idempotency keyed by event ID/call identifiers.
- Expect retries and occasional ordering variance.
- Validate event subscription scope and verify webhook logs before blaming delivery.

## Correlating Calls Across APIs and Events

Common asks:
- Hard to tie recordings, call path/history, and webhook events to one interaction.

Answer pattern:
- Persist all call identifiers emitted at each lifecycle phase.
- Build a correlation table keyed by your internal interaction ID.
- Do not rely on a single identifier across all endpoints.

## Pagination and Incomplete Result Sets

Common asks:
- `/phone/users` or call list endpoints appear to miss records.

Answer pattern:
- Always iterate `next_page_token` until exhausted.
- Keep query filters stable between page requests.
- Add dedupe + page-audit logging to detect loops or repeated pages.
````

</details>
