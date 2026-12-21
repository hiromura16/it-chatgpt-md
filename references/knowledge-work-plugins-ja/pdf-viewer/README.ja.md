# PDFの閲覧の案内

[総合目次](../README.md) ｜ [PDFの閲覧](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/README.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/README.md`

# PDFビューアープラグイン

画面上で結果を確かめながら、PDFの閲覧、注釈の追加、署名ができます。契約書に書き込み、入力内容を確認しながらフォームを埋め、承認印や署名を配置した後、注釈を付けたPDFのコピーをダウンロードできます。

## できること

- **PDFを開く**　ローカルファイルや学術資料の公開サイト（arXiv、bioRxivなど）から読み込みます。
- **一緒に注釈を付ける**　Claudeが節ごとにハイライト、メモ、スタンプを提案します。利用者は提案のまとまりごとにビューアーで確認します。
- **フォームを埋める**　案内に従って項目ごとに入力し、結果をその場で確認します。
- **文書に署名する**　ページに署名やイニシャルの画像を配置します。
- **承認印などを付ける**　APPROVED（承認済み）、DRAFT（草案）、CONFIDENTIAL（機密）、または任意のラベルを使用できます。
- **ダウンロードする**　ビューアーのツールバーから注釈付きPDFを書き出します。

## コマンド

| コマンド | 機能 |
|---------|-------------|
| `/pdf-viewer:open` | 操作可能なビューアーでPDFを開きます。 |
| `/pdf-viewer:annotate` | 文書を順に読み、注釈を提案・適用して、一緒に確認します。 |
| `/pdf-viewer:fill-form` | 対話しながらPDFのフォームに入力します。 |
| `/pdf-viewer:sign` | 署名またはイニシャルの画像をページに配置します。 |

## PDFを読むだけの場合との使い分け

このプラグインは、文書を目で確認して書き込み、注釈付きのコピーをダウンロードするなど、**画面を見ながら対話的に操作する作業**に使います。

ClaudeにPDFの**要約やテキスト抽出**だけを依頼するときは、このプラグインを使わないでください。ClaudeにはPDFファイルを直接読み込む機能があり、読み込みだけならそちらのほうが高速です。

## 仕組み

このプラグインは、利用者の端末上で`npx`を使って動作する**ローカルMCPサーバー**（`@modelcontextprotocol/server-pdf`）を使用します。APIキーやリモートサービスは不要です。プラグインの読み込み時にPDFサーバーが自動起動します。

## 必要な環境

- Node.js 18以上
- 外部サイト（arXivなど）のPDFを開く場合はインターネット接続

## 対応するPDFの取得元

- ローカルファイル（作業ディレクトリ内のファイルパス）
- [arXiv](https://arxiv.org) の場合、`/abs/`を含むURLを自動的にPDFのURLに変換
- PDFに直接アクセスできる任意のHTTPS URL（bioRxiv、Zenodo、OSFなど。紹介ページを経由せずPDFを直接開くリンクを指定してください）

## 署名に関する注意

`/pdf-viewer:sign`はページに**目で見える署名画像**を配置します。認証済みの電子署名や暗号技術によるデジタル署名には該当しません。法的拘束力を持つ電子署名には、専用の署名サービスを使用してください。

---

<details>
<summary>原文を開く</summary>

````text
# PDF Viewer Plugin

View, annotate, and sign PDFs in a live interactive viewer. Mark up
contracts, fill forms with visual feedback, stamp approvals, and place
signatures — then download the annotated copy.

## What It Does

- **Open PDFs** from local files or academic sources (arXiv, bioRxiv, etc.)
- **Annotate collaboratively** — Claude proposes highlights, notes, and
  stamps section by section; you review each batch in the viewer
- **Fill forms** — guided field-by-field completion with live preview
- **Sign documents** — place signature/initials images on the page
- **Stamp approvals** — APPROVED, DRAFT, CONFIDENTIAL, or any custom label
- **Download** — export the annotated PDF from the viewer toolbar

## Commands

| Command | What it does |
|---------|-------------|
| `/pdf-viewer:open` | Open a PDF in the interactive viewer |
| `/pdf-viewer:annotate` | Walk through the document, propose + apply markup, review together |
| `/pdf-viewer:fill-form` | Fill PDF form fields interactively |
| `/pdf-viewer:sign` | Place a signature or initials image on the page |

## When to use this vs. just reading a PDF

This plugin is for **interactive, visual workflows** — when you want to
see the document, mark it up, and download an annotated copy.

If you just want Claude to **summarize or extract text** from a PDF,
don't use this plugin. Claude can read PDF files natively and that's
faster for pure ingestion.

## How It Works

This plugin uses a **local MCP server** (`@modelcontextprotocol/server-pdf`)
that runs on your machine via `npx`. No API keys or remote services —
the PDF server starts automatically when the plugin loads.

## Requirements

- Node.js >= 18
- Internet for remote PDFs (arXiv, etc.)

## Supported PDF Sources

- Local files (file paths in your working directory)
- [arXiv](https://arxiv.org) — `/abs/` URLs auto-convert to PDF
- Any direct HTTPS PDF URL (bioRxiv, Zenodo, OSF, etc. — use the PDF
  link, not the landing page)

## Signature Disclaimer

`/pdf-viewer:sign` places a **visual** signature image on the page. It is not
a certified or cryptographic digital signature. For legally binding
e-signatures, use a dedicated signing service.
````

</details>
