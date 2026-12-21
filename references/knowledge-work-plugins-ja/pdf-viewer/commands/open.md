# PDFファイル

[総合目次](../../README.md) ｜ [PDFの閲覧](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/commands/open.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/commands/open.md`

## 定義情報

- 用途　インタラクティブビューアでPDFを開く
- 引数の例　"[path-or-url]" は、


> どのツールが接続されているか確認する必要がある場合は、[CONNECTORS.md](../CONNECTORS.md)を参照してください。

# PDFファイル

ライブビューアにPDFドキュメントを表示します。ユーザーが望むときにこれを使用してください
ドキュメントを **詳しくはこちら** に — テキストを抽出するだけではありません。

## 手順

1. ユーザが URL やファイルパスを提供する場合は、`display_pdf` を呼び出します。
2. パスが与えられていない場合は、まず`list_pdfs`を呼び出して利用可能な文書を表示
3. ドキュメントタイプに基づいて次のステップを提示した後:
   - **契約・報告書** → 「重要なセクションを強調したり、追加したりする」
     メモをレビューする?
   - **フォーム** → 「これは、埋め立て可能なフィールドを持っているので、その場を記入するのに役立ちますか?
   - **学術論文** → 「歩き回るのか、鍵を解明する」
     調査結果

## サポートされているソース

- ローカルファイル(パスまたはドラッグアンドドロップを作業ディレクトリに)
- arXiv( `arxiv.org/abs/...` オートコンバートをPDF URLに)
- 直接HTTPS PDF URL(PDFリンク、ランディングページではなく)

## 利用しないとき

ユーザーが要約またはテキスト抽出を望むだけなら、 **しない** 開いている
ビューア — Claude のネイティブ読み取りツールを PDF パスではなく使用してください。
ビューアは、インタラクティブで視覚的なワークフローです。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Open a PDF in the interactive viewer
argument-hint: "[path-or-url]"
---

> If you need to check which tools are connected, see [CONNECTORS.md](../CONNECTORS.md).

# Open PDF

Display a PDF document in the live viewer. Use this when the user wants
to **see** a document — not just extract its text.

## Instructions

1. If the user provides a URL or file path, call `display_pdf` with it
2. If no path given, call `list_pdfs` first to show available documents
3. After displaying, offer next steps based on the document type:
   - **Contract / report** → "Want me to highlight key sections or add
     review notes?"
   - **Form** → "This has fillable fields — shall I help you fill it?"
   - **Academic paper** → "Shall I walk through and annotate the key
     findings?"

## Supported Sources

- Local files (paths or drag-and-drop into your working directory)
- arXiv (`arxiv.org/abs/...` auto-converts to PDF URL)
- Any direct HTTPS PDF URL (use the PDF link, not a landing page)

## When NOT to use this

If the user just wants a summary or text extraction, **do not** open
the viewer — use Claude's native Read tool on the PDF path instead.
The viewer is for interactive, visual workflows.
````

</details>
