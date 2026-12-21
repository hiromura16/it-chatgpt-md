# 接続先と利用できる機能

[総合目次](../../README.md) ｜ [Common Roomによる顧客調査](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。このプラグインは、主要なデータソースとしてCommon Roomの周りに構築されていますが、一部のワークフローはオプションのカレンダー統合から恩恵を受けています。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| カレンダー | `~~calendar` | Googleカレンダー(MCP経由) | Outlook / Microsoft 365 カレンダー |
| 会話インテリジェンス | `~~conversation intelligence` | Zoom(MCP経由) | ガング |

## 共用室 MCP

Common Room MCP サーバー ( `mcp.commonroom.io/mcp` ) は、このプラグインのすべてのスキルとコマンドのプライマリデータソースです。 これは、`.mcp.json` に記載されており、プラグインが機能する接続および認証が必要です。

## カレンダー(オプション)

`~~calendar` コネクタは2つのスキルで使用されます。
- **call-prep** — 今後の会議から自動的に出席者名をプルする
- **weekly-prep-brief** — 次回7日間に予定されている全ての外部ミーティングをフェッチする

カレンダーが接続されていない場合、両方のスキルは、手動でミーティングの詳細を求めるために十分に落ちます。 カレンダーコネクタは完全にオプションです。

カレンダーを接続するには、互換性のあるカレンダーMCPサーバーをインストールし、認証されることを確認してください。プラグインは、利用可能なときに自動的に検出して使用します。

## 会話インテリジェンス(オプション)

`~~conversation intelligence` コネクターは、そのトランスクリプトと解析から電話の出てきたものをログアウトするために **call-prep** で使用されます。もし接続されていない場合は、代わりに、スキルは売主にノートを尋ねます。

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. This plugin is built around Common Room as the primary data source — but some workflows benefit from an optional calendar integration.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Calendar | `~~calendar` | Google Calendar (via MCP) | Outlook / Microsoft 365 Calendar |
| Conversation intelligence | `~~conversation intelligence` | Zoom (via MCP) | Gong |

## Common Room MCP

The Common Room MCP server (`mcp.commonroom.io/mcp`) is the primary data source for all skills and commands in this plugin. It is listed in `.mcp.json` and must be connected and authenticated for the plugin to function.

## Calendar (Optional)

The `~~calendar` connector is used in two skills:
- **call-prep** — to automatically pull attendee names from upcoming meetings
- **weekly-prep-brief** — to fetch all external meetings scheduled in the next 7 days

If no calendar is connected, both skills gracefully fall back to asking the user for meeting details manually. The calendar connector is entirely optional.

To connect a calendar, install a compatible calendar MCP server and ensure it is authenticated. The plugin will automatically detect and use it when available.

## Conversation Intelligence (Optional)

The `~~conversation intelligence` connector is used in **call-prep** to log what came out of a call from its transcript and analysis. If none is connected, the skill asks the seller for notes instead.
````

</details>
