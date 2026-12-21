# メッセージカード部品参照

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/message-cards.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/message-cards.md`

# メッセージカード部品参照

Zoom Teamチャットボットで豊富なインタラクティブメッセージをビルドするための完全なリファレンス。

## カード構造

チャットボットメッセージには、この構造があります。

``````text
{
  "content": {
    "head": {          // オプションのヘッダー
      "text": "Title",
      "sub_head": { "text": "Subtitle" }
    },
    "body": [          // コンポーネントの配列
      { "type": "message", "text": "Content" },
      { "type": "actions", "items": [...] }
      // ... より多くのコンポーネント
    ]
  }
}
``````

## コンポーネントカタログ

### テキストコンポーネント

#### インフォメーション
テキストコンテンツのプレーン

``````text
{
  "type": "message",
  "text": "Hello, this is plain text"
}
``````

#### ヘッダー 
タイトルテキストを省略可能なスタイリングで。

``````text
{
  "type": "header",
  "text": "Main Heading",
  "style": {
    "bold": true,
    "italic": false
  }
}
``````

#### styled_text
マークダウンのようなスタイリングでテキスト。

``````text
{
  "type": "styled_text",
  "text": "**Bold** *italic* `code`"
}
``````

### 相互部品

#### アクション(ボタン)
webhook をトリガーするクリック可能なボタン。

``````text
{
  "type": "actions",
  "items": [
    {
      "text": "Approve",
      "value": "approve",
      "style": "Primary"      // Primary, Danger, Default
    },
    {
      "text": "Reject",
      "value": "reject",
      "style": "Danger"
    }
  ]
}
``````

**スタイル**:
- `Primary` - 青いボタン
- `Danger` - 赤いボタン
- `Default` - グレーボタン

#### ドロップダウン
オプションでメニューを選択します。

``````text
{
  "type": "dropdown",
  "select_items": [
    { "text": "Option 1", "value": "opt1" },
    { "text": "Option 2", "value": "opt2" }
  ]
}
``````

#### form_field
テキスト入力フィールド。

``````text
{
  "type": "form_field",
  "editable": true,
  "text": "Enter your name"
}
``````

### レイアウトの部品

#### セクション
任意着色されたサイドバーが付いているグループ構成部品。

``````text
{
  "type": "section",
  "sidebar_color": "#3b82f6",      // 六角色
  "sections": [
    { "type": "message", "text": "Grouped content" }
  ]
}
``````

**一般的な色**:
- 成功: `#10b981` (緑)
- エラー: `#ef4444` (赤)
- 警告: `#f59e0b` (オレンジ)
- 情報: `#3b82f6` (青)

#### フィールド
列に表示されたキー値のペア。

``````text
{
  "type": "fields",
  "items": [
    { "key": "Status", "value": "Active" },
    { "key": "Priority", "value": "High" },
    { "key": "Assignee", "value": "John Doe" }
  ]
}
``````

#### 分岐器
横のライン分離器。

``````text
{
  "type": "divider"
}
``````

### メディア部品

#### 添付ファイル
任意リンクが付いているイメージ。

``````text
{
  "type": "attachments",
  "img_url": "https://example.com/image.jpg",
  "resource_url": "https://example.com/full-page",
  "information": {
    "title": { "text": "Image Title" },
    "description": { "text": "Click to view" }
  }
}
``````

## 完全な例

### 通知のビルド

``````text
{
  "content": {
    "head": {
      "text": "Build #123 Complete",
      "sub_head": { "text": "main branch" }
    },
    "body": [
      {
        "type": "section",
        "sidebar_color": "#10b981",
        "sections": [
          { "type": "message", "text": "✅ Build completed successfully" }
        ]
      },
      {
        "type": "fields",
        "items": [
          { "key": "Branch", "value": "main" },
          { "key": "Commit", "value": "abc123" },
          { "key": "Duration", "value": "2m 34s" }
        ]
      },
      {
        "type": "actions",
        "items": [
          { "text": "View Logs", "value": "view_logs", "style": "Primary" },
          { "text": "Deploy", "value": "deploy", "style": "Default" }
        ]
      }
    ]
  }
}
``````

### 承認の要求

``````text
{
  "content": {
    "head": {
      "text": "Expense Approval Required"
    },
    "body": [
      { "type": "message", "text": "John Doe submitted an expense report" },
      {
        "type": "fields",
        "items": [
          { "key": "Amount", "value": "$500.00" },
          { "key": "Category", "value": "Travel" },
          { "key": "Date", "value": "Feb 9, 2026" }
        ]
      },
      { "type": "divider" },
      {
        "type": "actions",
        "items": [
          { "text": "Approve", "value": "approve_500", "style": "Primary" },
          { "text": "Reject", "value": "reject_500", "style": "Danger" },
          { "text": "View Details", "value": "details_500", "style": "Default" }
        ]
      }
    ]
  }
}
``````

### エラー通知

``````text
{
  "content": {
    "head": {
      "text": "⚠️ Service Alert"
    },
    "body": [
      {
        "type": "section",
        "sidebar_color": "#ef4444",
        "sections": [
          { "type": "message", "text": "Database connection failed" }
        ]
      },
      {
        "type": "fields",
        "items": [
          { "key": "Service", "value": "api-prod" },
          { "key": "Error", "value": "Connection timeout" },
          { "key": "Time", "value": "2026-02-09 18:30:00 UTC" }
        ]
      },
      {
        "type": "actions",
        "items": [
          { "text": "View Logs", "value": "logs", "style": "Primary" },
          { "text": "Acknowledge", "value": "ack", "style": "Default" }
        ]
      }
    ]
  }
}
``````

## 制限事項

| コンポーネント | 制限なし |
|-----------|-------|
| メッセージ本文 | 4,096 文字 |
| ボタンテキスト | 40文字 |
| フィールドキー/値 | 256文字それぞれ |
| ドロップダウンオプション | 100オプション |
| メッセージごとのボタン | 5つのボタン |

## 推奨事項

### ボタンの設計
✅ **DO** : クリア、アクション指向のラベルを使用する
- 「申請書」
- 「詳細を見る」
- 「キャンセル注文」

❌ **ドン・トン** : vagueラベルを使用する
- ふりがな
- 「ここをクリック」
- 「ボタン」

### 色の使用
✅ **DO** : 皮色を使わせて
- 成功のためのグリーン (1 `#10b981`)
- エラー/破壊的なアクションのための赤 ( `#ef4444` )
- 青 ( `#3b82f6` ) 情報
- 警告のためのオレンジ( `#f59e0b` )

❌ **ドン・トン** : 意味のないランダムな色を使用

### フィールドフォーマット
✅ **DO** : キーを簡潔に保ち、情報化値
``````text
{ "key": "Status", "value": "Active" }
``````

〇 **ドン・トン** : 鍵を長持ちさせる
``````text
{ "key": "The current status of the request", "value": "Active" }
``````

## 検査カード

[チームチャットアプリカードビルダー](https://appssdk.zoom.us/cardbuilder/) を以下に使用します。
- プレビューカードのデザイン
- レイアウトをテストする
- JSON を生成

## 次の手順

- [チャットボットセットアップ](../examples/chatbot-setup.md) - 最初のボットをビルドする
- [ボタンアクション](../examples/button-actions.md) - ハンドルボタンをクリック
- [Webhookイベント](webhook-events.md) - Webhookペイロードの理解

## 参考資料

- [公式カード部品](https://developers.zoom.us/docs/team-chat/customizing-messages/)
- [アプリカードビルダー](https://appssdk.zoom.us/cardbuilder/)
- [チャットボットのサンプル](https://github.com/zoom?q=chatbot)

---

<details>
<summary>原文を開く</summary>

````text
# Message Card Components Reference

Complete reference for building rich interactive messages in Zoom Team Chat chatbots.

## Card Structure

Every chatbot message has this structure:

```javascript
{
  "content": {
    "head": {          // Optional header
      "text": "Title",
      "sub_head": { "text": "Subtitle" }
    },
    "body": [          // Array of components
      { "type": "message", "text": "Content" },
      { "type": "actions", "items": [...] }
      // ... more components
    ]
  }
}
```

## Components Catalog

### Text Components

#### message
Plain text content.

```javascript
{
  "type": "message",
  "text": "Hello, this is plain text"
}
```

#### header  
Title text with optional styling.

```javascript
{
  "type": "header",
  "text": "Main Heading",
  "style": {
    "bold": true,
    "italic": false
  }
}
```

#### styled_text
Text with markdown-like styling.

```javascript
{
  "type": "styled_text",
  "text": "**Bold** *italic* `code`"
}
```

### Interactive Components

#### actions (Buttons)
Clickable buttons that trigger webhooks.

```javascript
{
  "type": "actions",
  "items": [
    {
      "text": "Approve",
      "value": "approve",
      "style": "Primary"      // Primary, Danger, Default
    },
    {
      "text": "Reject",
      "value": "reject",
      "style": "Danger"
    }
  ]
}
```

**Styles**:
- `Primary` - Blue button
- `Danger` - Red button
- `Default` - Gray button

#### dropdown
Select menu with options.

```javascript
{
  "type": "dropdown",
  "select_items": [
    { "text": "Option 1", "value": "opt1" },
    { "text": "Option 2", "value": "opt2" }
  ]
}
```

#### form_field
Text input field.

```javascript
{
  "type": "form_field",
  "editable": true,
  "text": "Enter your name"
}
```

### Layout Components

#### section
Group components with optional colored sidebar.

```javascript
{
  "type": "section",
  "sidebar_color": "#3b82f6",      // Hex color
  "sections": [
    { "type": "message", "text": "Grouped content" }
  ]
}
```

**Common colors**:
- Success: `#10b981` (green)
- Error: `#ef4444` (red)
- Warning: `#f59e0b` (orange)
- Info: `#3b82f6` (blue)

#### fields
Key-value pairs displayed in columns.

```javascript
{
  "type": "fields",
  "items": [
    { "key": "Status", "value": "Active" },
    { "key": "Priority", "value": "High" },
    { "key": "Assignee", "value": "John Doe" }
  ]
}
```

#### divider
Horizontal line separator.

```javascript
{
  "type": "divider"
}
```

### Media Components

#### attachments
Image with optional link.

```javascript
{
  "type": "attachments",
  "img_url": "https://example.com/image.jpg",
  "resource_url": "https://example.com/full-page",
  "information": {
    "title": { "text": "Image Title" },
    "description": { "text": "Click to view" }
  }
}
```

## Complete Examples

### Build Notification

```javascript
{
  "content": {
    "head": {
      "text": "Build #123 Complete",
      "sub_head": { "text": "main branch" }
    },
    "body": [
      {
        "type": "section",
        "sidebar_color": "#10b981",
        "sections": [
          { "type": "message", "text": "✅ Build completed successfully" }
        ]
      },
      {
        "type": "fields",
        "items": [
          { "key": "Branch", "value": "main" },
          { "key": "Commit", "value": "abc123" },
          { "key": "Duration", "value": "2m 34s" }
        ]
      },
      {
        "type": "actions",
        "items": [
          { "text": "View Logs", "value": "view_logs", "style": "Primary" },
          { "text": "Deploy", "value": "deploy", "style": "Default" }
        ]
      }
    ]
  }
}
```

### Approval Request

```javascript
{
  "content": {
    "head": {
      "text": "Expense Approval Required"
    },
    "body": [
      { "type": "message", "text": "John Doe submitted an expense report" },
      {
        "type": "fields",
        "items": [
          { "key": "Amount", "value": "$500.00" },
          { "key": "Category", "value": "Travel" },
          { "key": "Date", "value": "Feb 9, 2026" }
        ]
      },
      { "type": "divider" },
      {
        "type": "actions",
        "items": [
          { "text": "Approve", "value": "approve_500", "style": "Primary" },
          { "text": "Reject", "value": "reject_500", "style": "Danger" },
          { "text": "View Details", "value": "details_500", "style": "Default" }
        ]
      }
    ]
  }
}
```

### Error Notification

```javascript
{
  "content": {
    "head": {
      "text": "⚠️ Service Alert"
    },
    "body": [
      {
        "type": "section",
        "sidebar_color": "#ef4444",
        "sections": [
          { "type": "message", "text": "Database connection failed" }
        ]
      },
      {
        "type": "fields",
        "items": [
          { "key": "Service", "value": "api-prod" },
          { "key": "Error", "value": "Connection timeout" },
          { "key": "Time", "value": "2026-02-09 18:30:00 UTC" }
        ]
      },
      {
        "type": "actions",
        "items": [
          { "text": "View Logs", "value": "logs", "style": "Primary" },
          { "text": "Acknowledge", "value": "ack", "style": "Default" }
        ]
      }
    ]
  }
}
```

## Limitations

| Component | Limit |
|-----------|-------|
| Message text | 4,096 characters |
| Button text | 40 characters |
| Field key/value | 256 characters each |
| Dropdown options | 100 options |
| Buttons per message | 5 buttons |

## Best Practices

### Button Design
✅ **DO**: Use clear, action-oriented labels
- "Approve Request"
- "View Details"
- "Cancel Order"

❌ **DON'T**: Use vague labels
- "OK"
- "Click Here"
- "Button"

### Color Usage
✅ **DO**: Use semantic colors
- Green (`#10b981`) for success
- Red (`#ef4444`) for errors/destructive actions
- Blue (`#3b82f6`) for info
- Orange (`#f59e0b`) for warnings

❌ **DON'T**: Use random colors without meaning

### Field Formatting
✅ **DO**: Keep keys concise, values informative
```javascript
{ "key": "Status", "value": "Active" }
```

❌ **DON'T**: Make keys too long
```javascript
{ "key": "The current status of the request", "value": "Active" }
```

## Testing Cards

Use the [Team Chat App Card Builder](https://appssdk.zoom.us/cardbuilder/) to:
- Preview card designs
- Test layouts
- Generate JSON

## Next Steps

- [Chatbot Setup](../examples/chatbot-setup.md) - Build your first bot
- [Button Actions](../examples/button-actions.md) - Handle button clicks
- [Webhook Events](webhook-events.md) - Understand webhook payloads

## Resources

- [Official Card Components](https://developers.zoom.us/docs/team-chat/customizing-messages/)
- [App Card Builder](https://appssdk.zoom.us/cardbuilder/)
- [Sample Chatbots](https://github.com/zoom?q=chatbot)
````

</details>
