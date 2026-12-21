# Zoomメール API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/mail.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/mail.md`

# Zoomメール API

Mail の正規エンドポイント在庫。このファイルは、この製品領域の公式のZoom API Hub OpenAPI ドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/mail/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 41 |
| パステンプレート | 26 |
| 投稿ナビゲーション | 10 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| ドラフツ | 6 |
| 歴史・歴史 | 1 |
| ラベル | 6 |
| メールボックス | 1 |
| 新着情報 | 10 |
| Messages.Attachments | 1 |
| 設定 | 2 |
| Settings.Delegates | 4 |
| Settings.Filters | 4 |
| スレッド | 6 |

## タグによるエンドポイント

### ドラフツ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/drafts` | ドラフトフォルダからメールをリスト | `list_draft_emails` |
| POST | `/emails/mailboxes/{email}/drafts` | 新規作成メールの作成 | `create_draft_email` |
| POST | `/emails/mailboxes/{email}/drafts/send` | ドラフトメールをお送り | `send_draft_email` |
| DELETE | `/emails/mailboxes/{email}/drafts/{draftId}` | 既存のドラフトメールを削除します。 | `delete_draft_email` |
| GET | `/emails/mailboxes/{email}/drafts/{draftId}` | 指定されたドラフトメールを取得する | `get_draft_email` |
| PUT | `/emails/mailboxes/{email}/drafts/{draftId}` | 指定されたドラフトメールを更新する | `update_draft_email` |

### 歴史・歴史

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/history` | メールボックスのイベント情報一覧 | `list_mailbox_history` |

### ラベル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/labels` | メールボックスにラベルをリスト | `list_labels_in_mailbox` |
| POST | `/emails/mailboxes/{email}/labels` | メールボックスに新しいラベルを作成する | `create_label_in_mailbox` |
| DELETE | `/emails/mailboxes/{email}/labels/{labelId}` | mailbox から既存のラベルを削除します。 | `delete_label_from_mailbox` |
| GET | `/emails/mailboxes/{email}/labels/{labelId}` | メールボックスに指定されたラベルを取得します | `get_label_in_mailbox` |
| PATCH | `/emails/mailboxes/{email}/labels/{labelId}` | メールボックスに指定されたラベルをパッチ | `patch_label_in_mailbox` |
| PUT | `/emails/mailboxes/{email}/labels/{labelId}` | メールボックスに指定されたラベルを更新する | `update_label_in_mailbox` |

### メールボックス

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/profile` | メールボックスプロファイルを取得する | `get_mailbox_profile` |

### 新着情報

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/messages` | メールボックスからメールを一覧表示 | `list_emails` |
| POST | `/emails/mailboxes/{email}/messages` | 新規メールを作成する | `create_email` |
| POST | `/emails/mailboxes/{email}/messages/batchDelete` | バッチは指定されたメールを削除します | `batch_delete_emails` |
| POST | `/emails/mailboxes/{email}/messages/batchModify` | バッチは指定されたメールを修正しました | `batch_modify_emails` |
| POST | `/emails/mailboxes/{email}/messages/send` | メールでのお問い合わせ | `send_email` |
| DELETE | `/emails/mailboxes/{email}/messages/{messageId}` | 既存のメールを削除します。 | `delete_email` |
| GET | `/emails/mailboxes/{email}/messages/{messageId}` | 指定したメールを取得する | `get_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/modify` | 指定したメールを更新 | `update_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/trash` | 指定したメールを TRASH フォルダに移動 | `trash_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/untrash` | TRASHフォルダから指定したメールを移動 | `untrash_email` |

### Messages.Attachments

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/messages/{messageId}/attachments/{attachmentId}` | 指定した添付ファイルをメールに取得 | `get_email_attachment` |

### 設定

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/vacation` | メールボックスの休暇の応答設定を取得する | `get_mail_vacation_response_setting` |
| PUT | `/emails/mailboxes/{email}/settings/vacation` | メールボックスの休暇の応答設定を更新 | `update_mailbox_vacation_response_setting` |

### Settings.Delegates

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/delegates` | メールボックスに委任リスト | `list_mailbox_delegates` |
| POST | `/emails/mailboxes/{email}/settings/delegates` | メールボックスに新しいアクセス権限を付与 | `grant_mailbox_delegate` |
| DELETE | `/emails/mailboxes/{email}/settings/delegates/{delegateEmail}` | メールボックスから既存のデリゲートアクセスを呼び出す | `revoke_mailbox_delegate` |
| GET | `/emails/mailboxes/{email}/settings/delegates/{delegateEmail}` | メールボックスに指定されたデリゲートを取得します | `get_mailbox_delegate` |

### Settings.Filters

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/filters` | 電子メールフィルタをリストする | `list_email_filters` |
| POST | `/emails/mailboxes/{email}/settings/filters` | メールフィルタを作成する | `create_email_filter` |
| DELETE | `/emails/mailboxes/{email}/settings/filters/{filterId}` | 指定されたメールフィルタを削除します。 | `delete_email_filter` |
| GET | `/emails/mailboxes/{email}/settings/filters/{filterId}` | 指定されたメールフィルタを取得する | `get_email_filter` |

### スレッド

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/threads` | メールボックスからメールスレッドを一覧表示 | `list_email_threads` |
| DELETE | `/emails/mailboxes/{email}/threads/{threadId}` | 既存のメールスレッドを削除します。 | `delete_email_thread` |
| GET | `/emails/mailboxes/{email}/threads/{threadId}` | 指定したメールスレッドを取得する | `get_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/modify` | 指定したスレッドを更新 | `update_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/trash` | 指定したスレッドを TRASH フォルダに移動 | `trash_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/untrash` | TRASHフォルダから指定したスレッドを移動 | `untrash_email_thread` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Mail API

Authoritative endpoint inventory for Mail. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/mail/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 41 |
| Path templates | 26 |
| Tags | 10 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Drafts | 6 |
| History | 1 |
| Labels | 6 |
| Mailbox | 1 |
| Messages | 10 |
| Messages.Attachments | 1 |
| Settings | 2 |
| Settings.Delegates | 4 |
| Settings.Filters | 4 |
| Threads | 6 |

## Endpoints by Tag

### Drafts

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/drafts` | List emails from draft folder | `list_draft_emails` |
| POST | `/emails/mailboxes/{email}/drafts` | Create a new draft email | `create_draft_email` |
| POST | `/emails/mailboxes/{email}/drafts/send` | Send out a draft email | `send_draft_email` |
| DELETE | `/emails/mailboxes/{email}/drafts/{draftId}` | Delete an existing draft email | `delete_draft_email` |
| GET | `/emails/mailboxes/{email}/drafts/{draftId}` | Get the specified draft email | `get_draft_email` |
| PUT | `/emails/mailboxes/{email}/drafts/{draftId}` | Update the specified draft email | `update_draft_email` |

### History

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/history` | List history of events for mailbox | `list_mailbox_history` |

### Labels

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/labels` | List labels in the mailbox | `list_labels_in_mailbox` |
| POST | `/emails/mailboxes/{email}/labels` | Create a new label in mailbox | `create_label_in_mailbox` |
| DELETE | `/emails/mailboxes/{email}/labels/{labelId}` | Delete an existing label from mailbox | `delete_label_from_mailbox` |
| GET | `/emails/mailboxes/{email}/labels/{labelId}` | Get the specified label in mailbox | `get_label_in_mailbox` |
| PATCH | `/emails/mailboxes/{email}/labels/{labelId}` | Patch the specified label in mailbox | `patch_label_in_mailbox` |
| PUT | `/emails/mailboxes/{email}/labels/{labelId}` | Update the specified label in mailbox | `update_label_in_mailbox` |

### Mailbox

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/profile` | Get the mailbox profile | `get_mailbox_profile` |

### Messages

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/messages` | List emails from the mailbox | `list_emails` |
| POST | `/emails/mailboxes/{email}/messages` | Create a new email | `create_email` |
| POST | `/emails/mailboxes/{email}/messages/batchDelete` | Batch delete the specified emails | `batch_delete_emails` |
| POST | `/emails/mailboxes/{email}/messages/batchModify` | Batch modify the specified emails | `batch_modify_emails` |
| POST | `/emails/mailboxes/{email}/messages/send` | Send out an email | `send_email` |
| DELETE | `/emails/mailboxes/{email}/messages/{messageId}` | Delete an existing email | `delete_email` |
| GET | `/emails/mailboxes/{email}/messages/{messageId}` | Get the specified email | `get_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/modify` | Update the specified email | `update_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/trash` | Move the specified email to TRASH folder | `trash_email` |
| POST | `/emails/mailboxes/{email}/messages/{messageId}/untrash` | Move the specified email out of TRASH folder | `untrash_email` |

### Messages.Attachments

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/messages/{messageId}/attachments/{attachmentId}` | Get the specified attachment for an email | `get_email_attachment` |

### Settings

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/vacation` | Get mailbox vacation response setting | `get_mail_vacation_response_setting` |
| PUT | `/emails/mailboxes/{email}/settings/vacation` | Update mailbox vacation response setting | `update_mailbox_vacation_response_setting` |

### Settings.Delegates

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/delegates` | List delegates on the mailbox | `list_mailbox_delegates` |
| POST | `/emails/mailboxes/{email}/settings/delegates` | Grant a new delegate access on the mailbox | `grant_mailbox_delegate` |
| DELETE | `/emails/mailboxes/{email}/settings/delegates/{delegateEmail}` | Revoke an existing delegate access from the mailbox | `revoke_mailbox_delegate` |
| GET | `/emails/mailboxes/{email}/settings/delegates/{delegateEmail}` | Get the specified delegate on the mailbox | `get_mailbox_delegate` |

### Settings.Filters

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/settings/filters` | List email filters | `list_email_filters` |
| POST | `/emails/mailboxes/{email}/settings/filters` | Create an email filter | `create_email_filter` |
| DELETE | `/emails/mailboxes/{email}/settings/filters/{filterId}` | Delete the specified email filter | `delete_email_filter` |
| GET | `/emails/mailboxes/{email}/settings/filters/{filterId}` | Get the specified email filter | `get_email_filter` |

### Threads

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/emails/mailboxes/{email}/threads` | List email threads from the mailbox | `list_email_threads` |
| DELETE | `/emails/mailboxes/{email}/threads/{threadId}` | Delete an existing email thread | `delete_email_thread` |
| GET | `/emails/mailboxes/{email}/threads/{threadId}` | Get the specified email thread | `get_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/modify` | Update the specified thread | `update_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/trash` | Move the specified thread to TRASH folder | `trash_email_thread` |
| POST | `/emails/mailboxes/{email}/threads/{threadId}/untrash` | Move the specified thread out of TRASH folder | `untrash_email_thread` |
````

</details>
