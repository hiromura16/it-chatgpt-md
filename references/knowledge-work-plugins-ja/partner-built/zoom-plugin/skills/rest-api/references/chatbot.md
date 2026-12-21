# ZoomチャットボットAPI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/chatbot.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/chatbot.md`

# ZoomチャットボットAPI

Chatbot の正規エンドポイント在庫。このファイルは、この製品領域の公式のZoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/chatbot/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 4 |
| パステンプレート | 3 |
| 投稿ナビゲーション | 1 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| チャットボットメッセージ | 4 |

## タグによるエンドポイント

### チャットボットメッセージ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/im/chat/messages` | チャットボットメッセージを送信する | `sendChatbot` |
| DELETE | `/im/chat/messages/{message_id}` | チャットボットメッセージの削除 | `deleteAChatbotMessage` |
| PUT | `/im/chat/messages/{message_id}` | Chatbot メッセージを編集する | `editChatbotMessage` |
| POST | `/im/chat/users/{userId}/unfurls/{triggerId}` | リンク ウンフルル | `unfurlingLink` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Chatbot API

Authoritative endpoint inventory for Chatbot. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/chatbot/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 4 |
| Path templates | 3 |
| Tags | 1 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Chatbot Messages | 4 |

## Endpoints by Tag

### Chatbot Messages

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/im/chat/messages` | Send Chatbot messages | `sendChatbot` |
| DELETE | `/im/chat/messages/{message_id}` | Delete a Chatbot message | `deleteAChatbotMessage` |
| PUT | `/im/chat/messages/{message_id}` | Edit a Chatbot message | `editChatbotMessage` |
| POST | `/im/chat/users/{userId}/unfurls/{triggerId}` | Link Unfurls | `unfurlingLink` |
````

</details>
