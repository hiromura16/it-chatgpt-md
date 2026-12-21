# MCPとディスカバリー接続

[総合目次](../../../../README.md) ｜ [Coworkプラグインの管理](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/cowork-plugin-management/skills/cowork-plugin-customizer/references/mcp-servers.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`cowork-plugin-management/skills/cowork-plugin-customizer/references/mcp-servers.md`

# MCPとディスカバリー接続

プラグインのカスタマイズ中にMCPを見つけて接続する方法。

## 利用可能なツール

### `search_mcp_registry`
利用可能なコネクタのMCPディレクトリを検索します。

**入力** `{ "keywords": ["array", "of", "search", "terms"] }`

**出力** 結果は10件まで、それぞれは以下のものがあります。
- `name` : MCP表示名
- `description` : ワンライナーの説明
- `tools` : MCP が提供するツール名のリスト
- `url` : MCPエンドポイント URL (このURL を使用します) `.mcp.json` )
- `directoryUuid` : UUID で利用する suggest_connectors
- `connected` : Boolean - ユーザーがこのMCP接続しているかどうか

### `suggest_connectors`
ユーザーがMCPをインストール/接続できるように、Connectボタンを表示します。

**入力** `{ "directoryUuids": ["uuid1", "uuid2"] }`

**出力** MCP ごとに接続ボタンで UI をレンダリング

## カテゴリー-to-Keywords マッピング

| 分類 | キーワード検索 |
|----------|-----------------|
| `project-management` | `["asana", "jira", "linear", "monday", "tasks"]` |
| `software-coding` | `["github", "gitlab", "bitbucket", "code"]` |
| `chat` | `["slack", "teams", "discord"]` |
| `documents` | `["google docs", "notion", "confluence"]` |
| `calendar` | `["google calendar", "calendar"]` |
| `email` | `["gmail", "outlook", "email"]` |
| `design-graphics` | `["figma", "sketch", "design"]` |
| `analytics-bi` | `["datadog", "grafana", "analytics"]` |
| `crm` | `["salesforce", "hubspot", "crm"]` |
| `wiki-knowledge-base` | `["notion", "confluence", "outline", "wiki"]` |
| `data-warehouse` | `["bigquery", "snowflake", "redshift"]` |
| `conversation-intelligence` | `["gong", "chorus", "call recording"]` |

## 作業の流れ

1. **カスタマイズポイントを探す** : 参照してください。 `~~` -prefixed値 (例、 `~~Jira`)
2. **初期フェーズの発見をチェック** : 既に使用しているツールは、どのツールを使っているのかを学びましたか?
   - **はい** : 特定のツールを検索して、そのツールを入手 `url` , ステップ5にスキップ
   - **いいえ** : 続行 3
3. **おすすめ商品** : コール `search_mcp_registry` マッピングされたキーワードで
4. **選択を提示し、ユーザーに尋ねて下さい** : 結果をすべて表示し、どの結果を使うか尋ねる
5. **必要に応じて接続** : 接続されていない場合は、`suggest_connectors` を呼び出します。
6. **MCP の設定を更新** : 検索結果から`url`を使用して設定を追加します。

## プラグイン MCP の設定をアップ

### Configファイルを見つける

1. **チェック `plugin.json`** フィールドの`mcpServers`:
``````text
   {
     "name": "my-plugin",
     "mcpServers": "./config/servers.json"
   }
``````
   存在する場合は、そのパスでファイルを編集します。

2. **`mcpServers` フィールドがない場合** , プラグインのルートで`.mcp.json`を使用します (デフォルト).

3. **`mcpServers` が `.mcpb` ファイルだけにポイントを付与する場合** (bundled server) はプラグインルートで新しい `.mcp.json` を作成します。

### Config ファイルフォーマット

ラップされたフォーマットと未処理のフォーマットの両方がサポートされています。

``````text
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
``````

`url` フィールドを `search_mcp_registry` から使用してください。

### ディレクトリ URL なしでエントリ

ディレクトリエントリが存在しない `url` エンドポイントが動的であるため、管理者はサーバーを接続する際に提供します。 これらのサーバーはプラグインのMCP設定で参照できます **お名前(必須)** : config の MCP サーバー名がディレクトリのエントリ名にマッチすると、URL のマッチと同じ扱いになります。

---

<details>
<summary>原文を開く</summary>

````text
# MCP Discovery and Connection

How to find and connect MCPs during plugin customization.

## Available Tools

### `search_mcp_registry`
Search the MCP directory for available connectors.

**Input:** `{ "keywords": ["array", "of", "search", "terms"] }`

**Output:** Up to 10 results, each with:
- `name`: MCP display name
- `description`: One-liner description
- `tools`: List of tool names the MCP provides
- `url`: MCP endpoint URL (use this in `.mcp.json`)
- `directoryUuid`: UUID for use with suggest_connectors
- `connected`: Boolean - whether user has this MCP connected

### `suggest_connectors`
Display Connect buttons to let users install/connect MCPs.

**Input:** `{ "directoryUuids": ["uuid1", "uuid2"] }`

**Output:** Renders UI with Connect buttons for each MCP

## Category-to-Keywords Mapping

| Category | Search Keywords |
|----------|-----------------|
| `project-management` | `["asana", "jira", "linear", "monday", "tasks"]` |
| `software-coding` | `["github", "gitlab", "bitbucket", "code"]` |
| `chat` | `["slack", "teams", "discord"]` |
| `documents` | `["google docs", "notion", "confluence"]` |
| `calendar` | `["google calendar", "calendar"]` |
| `email` | `["gmail", "outlook", "email"]` |
| `design-graphics` | `["figma", "sketch", "design"]` |
| `analytics-bi` | `["datadog", "grafana", "analytics"]` |
| `crm` | `["salesforce", "hubspot", "crm"]` |
| `wiki-knowledge-base` | `["notion", "confluence", "outline", "wiki"]` |
| `data-warehouse` | `["bigquery", "snowflake", "redshift"]` |
| `conversation-intelligence` | `["gong", "chorus", "call recording"]` |

## Workflow

1. **Find customization point**: Look for `~~`-prefixed values (e.g., `~~Jira`)
2. **Check earlier phase findings**: Did you already learn which tool they use?
   - **Yes**: Search for that specific tool to get its `url`, skip to step 5
   - **No**: Continue to step 3
3. **Search**: Call `search_mcp_registry` with mapped keywords
4. **Present choices and ask user**: Show all results, ask which they use
5. **Connect if needed**: If not connected, call `suggest_connectors`
6. **Update MCP config**: Add config using the `url` from search results

## Updating Plugin MCP Configuration

### Finding the Config File

1. **Check `plugin.json`** for an `mcpServers` field:
   ```json
   {
     "name": "my-plugin",
     "mcpServers": "./config/servers.json"
   }
   ```
   If present, edit the file at that path.

2. **If no `mcpServers` field**, use `.mcp.json` at the plugin root (default).

3. **If `mcpServers` points only to `.mcpb` files** (bundled servers), create a new `.mcp.json` at the plugin root.

### Config File Format

Both wrapped and unwrapped formats are supported:

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/"
    }
  }
}
```

Use the `url` field from `search_mcp_registry` results.

### Directory Entries Without a URL

Some directory entries have no `url` because the endpoint is dynamic — the admin provides it when connecting the server. These servers can still be referenced in the plugin's MCP config by **name**: if the MCP server name in the config matches the directory entry name, it is treated the same as a URL match.
````

</details>
