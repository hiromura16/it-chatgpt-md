# Zoom電話スマートエンベッドCRMの統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/zoom-phone-smart-embed-crm.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/zoom-phone-smart-embed-crm.md`

# Zoom電話スマートエンベッドCRMの統合

Zoom電話スマートエンベッド、OAuth-authenticated 電話 API、およびWebhook/eventの摂取を組み合わせてCRM通信ワークフローを構築します。

## 必要なスキル

- `phone` (予備)
- `zoom-oauth`
- `zoom-rest-api`
- `zoom-webhooks`

## コアアーキテクチャ

1. OAuth でユーザー/管理者を認証します。
2. CRMサイドパネルでZoom電話を埋め込む.
3. スマートな埋め込みイベントをキャプチャし、CRMレコードに関連付けます。
4. 電話 API からコール履歴/コール要素の詳細を取得します。
5. コール結果、メモ、フォローアップタスクを格納します。

## 高付加価値ユースケース

- 口座・連絡先テーブルからコールする
- ポストコールの処分とメモの同期。
- ステータストラッキングでSMSフォローアップ。
- Webhook の更新を使用してリアルタイムのスーパーバイザーダッシュボード。

## どこへ行こうか

- `../../phone/SKILL.md`
- `../../phone/RUNBOOK.md`
- `../../phone/references/deprecations-and-migrations.md`

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone Smart Embed CRM Integration

Build CRM communication workflows by combining Zoom Phone Smart Embed, OAuth-authenticated Phone APIs, and webhook/event ingestion.

## Skills Needed

- `phone` (primary)
- `zoom-oauth`
- `zoom-rest-api`
- `zoom-webhooks`

## Core Architecture

1. Authenticate users/admins with OAuth.
2. Embed Zoom Phone in CRM side panel.
3. Capture Smart Embed events and correlate to CRM records.
4. Fetch call history/call element details from Phone APIs.
5. Store call outcomes, notes, and follow-up tasks.

## High-Value Use Cases

- Click-to-call from account/contact table.
- Post-call disposition and notes sync.
- SMS follow-up with status tracking.
- Real-time supervisor dashboards using webhook updates.

## Where to Go Next

- `../../phone/SKILL.md`
- `../../phone/RUNBOOK.md`
- `../../phone/references/deprecations-and-migrations.md`
````

</details>
