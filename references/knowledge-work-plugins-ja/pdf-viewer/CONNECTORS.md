# 接続先と利用できる機能

[総合目次](../README.md) ｜ [PDFの閲覧](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/CONNECTORS.md`

# 接続先

## ローカルMCPサーバー

このプラグインは、リモートコネクターの代わりに**ローカルMCPサーバー**を使用します。
PDFサーバーは、お使いのマシンで実行されます `npx` .

| 分類 | サーバ | 実行方法 |
|----------|--------|-------------|
| PDFビューア&アナノテーター | `@modelcontextprotocol/server-pdf` | ローカルstdio via `npx` (自動インストール) |

### 条件:
- Node.js >= 18 ノード
- リモートPDF(arXiv、bioRxivなど)のインターネットアクセス
- API キーや認証は必要ありません。

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## Local MCP Server

This plugin uses a **local MCP server** instead of a remote connector.
The PDF server runs on your machine via `npx`.

| Category | Server | How it runs |
|----------|--------|-------------|
| PDF viewer & annotator | `@modelcontextprotocol/server-pdf` | Local stdio via `npx` (auto-installed) |

### Requirements
- Node.js >= 18
- Internet access for remote PDFs (arXiv, bioRxiv, etc.)
- No API keys or authentication needed
````

</details>
