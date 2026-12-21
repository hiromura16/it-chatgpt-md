# Zoom電話5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/RUNBOOK.md`

# Zoom電話5分プレライトランブック

ディープデバッグの前にこれを使用してください。

## 1) 製品の前提条件を確認します

- Zoom電話ライセンスが割り当てられます。
- 電話設定でアクセス可能
- SMS が要求されると、10DLC/SMS のセットアップは完了します。

## 2) アプリとOAuthの確認

- アプリタイプ:ユーザー/adminフローの一般 OAuth アプリ
- リストをリダイレクトするURIと、リストが正確で現在の状態にあるようにします。
- 必須の電話スコープが追加されます。
- スコープ変更後のアプリのインストール/再承認

## 3) 統合の表面を確認して下さい

- スマートエンベッド:iframe/script のロードおよび承認されたドメインが構成されています。
- API/Webhook: 有効なアクセストークンおよび webhook エンドポイントの到達可能。
- URIの起動:エンドポイントはサポートされたスキームとクライアントがサインインされます。

## 4) イベント/データ相関の確認

- リアルタイムイベントのPersist `call_id`
- パーシスト `call_history_uuid`と `call_element_id` ポストコールのルックアップのために.
- 重複イベントの配送のために、出没ロジックをキープします。

## 5) 移行の姿勢を確認します

- 従来のv1コールログに新しい機能が構築しないでください。
- Webhook 消費者は、イベント名/フィールドを `call_element` に用意しています。
- 古い/新しいペイロード形状のフィールドマッピングアダプターが使用できます。

## 6) 保安制御を確認して下さい

- スマートエンベッド1 `postMessage`は信頼できる起源を強化します。
- 秘密トークンで検証されたWebhookの署名。
- OAuth の秘密はサーバー側のみです。

## 7) 速い決定の木

- スマートエンベッドiframeが見えるが、イベントなし→欠落しない配列または悪い起源フィルタリング。
- OAuth は機能しますが、API は 401/403 → スコープの不一致か stale の承認で失敗します。
- エンドポイント/イベントのアップグレード -> 行方不明 v2/v3 フィールドマッピング後のデータパイプラインが破綻します。
- URI クリックはサポートされていないプラットフォーム/クライアント状態、または間違ったスキームを行わない。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone 5-Minute Preflight Runbook

Use this before deep debugging.

## 1) Confirm Product Prerequisites

- Zoom Phone licenses assigned.
- Admin access available for Phone settings.
- If SMS is required, 10DLC/SMS setup is complete.

## 2) Confirm App and OAuth

- App type: General OAuth app for user/admin flows.
- Redirect URI and allow list are exact and current.
- Required Phone scopes are added.
- App is installed/re-authorized after scope changes.

## 3) Confirm Integration Surface

- Smart Embed: iframe/script loaded and approved domain configured.
- API/Webhook: access token valid and webhook endpoint reachable.
- URI launch: endpoint uses supported scheme and client is signed in.

## 4) Confirm Event/Data Correlation

- Persist `call_id` for real-time events.
- Persist `call_history_uuid` and `call_element_id` for post-call lookup.
- Keep idempotency logic for duplicate event deliveries.

## 5) Confirm Migration Posture

- Do not build new features on legacy v1 call logs.
- Webhook consumers are ready for `call_element` event names/fields.
- Field-mapping adapter exists for old/new payload shapes.

## 6) Confirm Security Controls

- Smart Embed `postMessage` enforces trusted origin.
- Webhook signatures validated with secret token.
- OAuth secrets are server-side only.

## 7) Fast Decision Tree

- Smart Embed iframe visible but no events -> missing init sequence or bad origin filtering.
- OAuth works but API fails with 401/403 -> scope mismatch or stale authorization.
- Data pipeline breaks after endpoint/event upgrade -> missing v2/v3 field mapping.
- URI click does nothing -> unsupported platform/client state, or wrong scheme.
````

</details>
