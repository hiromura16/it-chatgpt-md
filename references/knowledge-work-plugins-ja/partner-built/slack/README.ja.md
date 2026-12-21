# Slackでの連絡と検索の案内

[総合目次](../../README.md) ｜ [Slackでの連絡と検索](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/README.md`

# Slackプラグイン

このリポジトリには、Cursor IDEとClaude CodeでSlackを統合するために必要な設定が含まれています。プラグインは、エージェントがSlackのワークスペースに直接やり取りできるようにします。これにより、メッセージを検索したり、コミュニケーションを送ったり、キャンバスを管理したり、自然言語を通してすべてのメッセージを検索することができます。

## 仕様

Slack MCP サーバーでは、以下の機能を提供します。

- **おすすめ商品** : メッセージ、ファイル、ユーザー、チャネル(パブリックとプライベートの両方)
- **メーリング** : メッセージの送信、チャンネル履歴の取得、スレッド会話へのアクセス
- **キャンバス** : フォーマットされた文書を作成・共有し、マークダウンとしてコンテンツをエクスポート
- **ユーザー管理** : ユーザプロファイルをカスタムフィールドやステータス情報など取得

## 前提条件

Slack MCP サーバーの設定の前に、以下の機能を実行してください。

- Cursor IDE または Claude コード CLI をインストール
- ワークスペース管理者が承認したMCP統合でSlackのワークスペースにアクセス

## インストール

IDE のインストール方法を選択します。

### Claude Code

Claude Code CLI を使用している場合は、このプラグインをローカルにクローニングすることでインストールできます。

``````text
git clone https://github.com/slackapi/slack-mcp-plugin.git
cd slack-mcp-plugin
claude --plugin-dir ./
``````

プラグインがロードしたときに、Slack MCP サーバーが自動的に設定されます。OAuth 経由でSlack のワークスペースに認証するプロンプトが表示されます。

クローデプラグインは、次のMCP設定を使用します( `.mcp.json`):

``````text
{
  "mcpServers": {
    "slack": {
      "type": "http",
      "url": "https://mcp.slack.com/mcp",
      "oauth": {
        "clientId": "1601185624273.8899143856786",
        "callbackPort": 3118
      }
    }
  }
}
``````

### キュラー

次の追加を Cursor ボタンに追加するか、以下の手順に従って、Cursor の Slack MCP サーバーを手動で設定できます。

[[MCP Serverをインストールします。](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en-US/install-mcp?name=slack&config=eyJ1cmwiOiJodHRwczovL21jcC5zbGFjay5jb20vbWNwIiwiYXV0aCI6eyJDTElFTlRfSUQiOiIzNjYwNzUzMTkyNjI2Ljg5MDM0NjkyMjg5ODIifX0%3D)

#### ステップ1: カーソル設定を開く

**カーソル → 設定 → カーソル設定** に移動します。(または、キーボードショートカットを使用します。`Cmd+,` macOS、`Ctrl+,` ウィンドウズ/Linux)。

#### ステップ2:MCPタブに移動

[設定] インターフェイスで、[**MCP** タブをクリックして、MCP サーバーの設定にアクセスします。

#### ステップ3:Slack MCPの設定を追加する

リモート Slack MCP サーバーに接続するには、次の設定を追加します。

``````text
{
  "mcpServers": {
    "slack": {
      "url": "https://mcp.slack.com/mcp",
      "auth": {
        "CLIENT_ID": "3660753192626.8903469228982"
      }
    }
  }
}
``````

設定を保存します。接続ボタンも追加されます。クリックすると、Slackのワークスペースに認証されます。

## 利用事例

設定したら、自然言語を使用してAIアシスタントを通してSlackとやり取りできます。

- **メッセージを検索** : 「先週発売の商品に関するメッセージを探す」
- **メッセージの送信** : 「展開が完了していると #general チャネルにメッセージを送る」
- **ユーザの検索** : 「e-mail john@example.com でユーザが誰ですか?」
- **アクセススレッド** : 「メッセージから会話スレッドを表示する」
- **キャンバスを作成する** : 「会議ノートでキャンバス文書を作成」

## ドキュメントとリソース

- [公式Slack MCP Server ドキュメント](https://docs.slack.dev/ai/mcp-server/)

## ノートと制限

- **リモートサーバのみ** : この設定は、Slack のホストされている MCP サーバーに接続します。ローカルインストールは必要ありません。
- **管理者の承認が必要** : Slack のワークスペース管理者は、この機能を使用する前に MCP 統合を承認する必要があります。

## 質問や問題?

Slack MCP サーバーや統合の問題に関する質問は、[公式Slackドキュメント](https://docs.slack.dev/ai/mcp-server/) を参照するか、ワークスペース管理者にお問い合わせください。

---

<details>
<summary>原文を開く</summary>

````text
# Slack Plugin

This repository contains the configuration needed to integrate Slack with Cursor IDE and Claude Code. The plugin enables your agents to interact directly with your Slack workspace, allowing you to search messages, send communications, manage canvases, and more—all through natural language.

## Features

The Slack MCP server provides the following capabilities:

- **Search**: Find messages, files, users, and channels (both public and private)
- **Messaging**: Send messages, retrieve channel histories, and access threaded conversations
- **Canvas**: Create and share formatted documents, export content as markdown
- **User Management**: Retrieve user profiles including custom fields and status information

## Prerequisites

Before setting up the Slack MCP server, ensure you have:

- Cursor IDE or Claude Code CLI installed
- Access to a Slack workspace with MCP integration approved by your workspace admin

## Installation

Choose the installation method for your IDE:

### Claude Code

If you're using Claude Code CLI, you can install this as a plugin by cloning it locally:

```bash
git clone https://github.com/slackapi/slack-mcp-plugin.git
cd slack-mcp-plugin
claude --plugin-dir ./
```

The Slack MCP server will be automatically configured when the plugin loads. You will be prompted to authenticate into your Slack workspace via OAuth.

The Claude plugin uses the following MCP configuration (`.mcp.json`):

```json
{
  "mcpServers": {
    "slack": {
      "type": "http",
      "url": "https://mcp.slack.com/mcp",
      "oauth": {
        "clientId": "1601185624273.8899143856786",
        "callbackPort": 3118
      }
    }
  }
}
```

### Cursor

You can use the following Add to Cursor button or follow the steps below to manually configure the Slack MCP server in Cursor:

[![Install MCP Server](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en-US/install-mcp?name=slack&config=eyJ1cmwiOiJodHRwczovL21jcC5zbGFjay5jb20vbWNwIiwiYXV0aCI6eyJDTElFTlRfSUQiOiIzNjYwNzUzMTkyNjI2Ljg5MDM0NjkyMjg5ODIifX0%3D)

#### Step 1: Open Cursor Settings

Navigate to **Cursor → Settings → Cursor Settings** (or use the keyboard shortcut `Cmd+,` on macOS, `Ctrl+,` on Windows/Linux).

#### Step 2: Navigate to MCP Tab

In the Settings interface, click on the **MCP** tab to access MCP server configurations.

#### Step 3: Add Slack MCP Configuration

Add the following configuration to connect to the remote Slack MCP server:

```json
{
  "mcpServers": {
    "slack": {
      "url": "https://mcp.slack.com/mcp",
      "auth": {
        "CLIENT_ID": "3660753192626.8903469228982"
      }
    }
  }
}
```

Save the configuration. You will also see a connect button once added. Click that to authenticate into your Slack Workspace.

## Usage Examples

Once configured, you can interact with Slack through your AI assistant using natural language:

- **Search messages**: "Search for messages about the product launch in the last week"
- **Send messages**: "Send a message to #general channel saying the deployment is complete"
- **Find users**: "Who is the user with email john@example.com?"
- **Access threads**: "Show me the conversation thread from that message"
- **Create canvases**: "Create a canvas document with our meeting notes"

## Documentation & Resources

- [Official Slack MCP Server Documentation](https://docs.slack.dev/ai/mcp-server/)

## Notes & Limitations

- **Remote server only**: This configuration connects to Slack's hosted MCP server. No local installation is required or supported.
- **Admin approval required**: Your Slack workspace administrator must approve MCP integration before you can use this feature.

## Questions or Issues?

For questions about the Slack MCP server or integration issues, please refer to the [official Slack documentation](https://docs.slack.dev/ai/mcp-server/) or contact your workspace administrator.
````

</details>
