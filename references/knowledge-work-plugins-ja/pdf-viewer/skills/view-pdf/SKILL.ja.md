# PDFを表示する

[総合目次](../../../README.md) ｜ [PDFの閲覧](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/skills/view-pdf/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/skills/view-pdf/SKILL.md`

## 定義情報

- 登録名　`view-pdf`
- 用途　インタラクティブなPDFビューア。ユーザーが PDFを開いて表示したり、PDFを表示したり、視覚的にコラボレーションさせたいときに使用します。注釈付け、ハイライト、スタンプ、フォームフィールドを埋めたり、署名/初期値を設定したり、マークアップを一緒に確認したりします。要約やテキスト抽出(ネイティブ読み取り)には使用しないでください。


# PDFビューア — インタラクティブなドキュメントワークフロー

ローカルPDFサーバーにアクセスし、ドキュメントをライブでレンダリングできます。
視聴者は注釈付け、フォームを記入し、署名を割り当てます
リアルタイムの視覚フィードバック。

## いつ使うかこのスキルを使う

**ユーザーが対話性を望むときにPDFビューアを使用します。**
- 「この契約書を表示」/「本書を開く」
- 「重要な条件を強調し、レビューを聞かせてください」
- 「このフォームに記入してほしい」
- 「このページ3に書いてみよう」/「各ページにマイイニシャルを追加」
- 「この機密性をスタンプ」/「承認されたものとしてマークする」
- 「この文書を通し、重要な部分を注釈付けます」

**純粋な摂取のためにビューアを使用しないでください。**
- 「PDFをSummarize」→ ネイティブ読み取りツールを直接使用
- 「ページ5は何を言うのか?」 → 利用する 読む
- 「セクション3からテーブルを抽出する」→ 利用 読む

ビューアーの値は、ユーザーがドキュメントとコラボレーションを示すものです。
マークアップでは、テキストをストリーミングするのではなく、あなたに戻ってきます。

## ツール

### `list_pdfs`
ローカルPDFをリストして、ローカルディレクトリを許可します。引数はありません。

### `display_pdf`
インタラクティブビューアでPDFを開きます。 **ドキュメントごとに一度電話をかけます。**
- `url` — ローカルファイルパスまたはHTTPS URL
- `page` — 初期ページ(オプション、デフォルト1)
- `elicit_form_inputs` — `true` の場合、フォームを埋めるためにユーザがプロンプトを出力します。
  フィールド表示前のフィールド(インタラクティブフォーム入力用)

返品について `viewUUID` — これをすべての人に渡します `interact` コール。 呼び出し
`display_pdf` 再び作成します。 **別々に** 視聴者; 呼び出しをやり取り
新規のUUIDは、ユーザーが探しているユーザーを1つに達しません。

PDF の場合、 `formFields` (名前、タイプ、ページ、バウンディングボックス) を返します。
フィールドを埋め込む — これらの座標をシグネチャの配置に使用します。

### `interact`
`display_pdf`以降のすべてのフォローアップアクション。 `viewUUID` を 1 つまたは 1 つに渡します。
コマンドが増えます。 **複数のコマンドを1つの呼び出しでバッチ** 経由
`commands` 配列 — それらは順次実行されます。 バッチを継承します
`get_screenshot` 変更を視覚的に確認するため

**注釈アクション:**
- `add_annotations` — マークアップを追加(下記タイプ参照)
- `update_annotations` — 既存の変更 (id + 型が必要)
- `remove_annotations` — id配列で削除
- `highlight_text` — クエリで自動検索テキストを絞り込み、ハイライト
  (テキストマークアップのための手動リクットを優先)

**運行行為:**
- `navigate` (ページ), `search` (クリー), `find` (クリー, サイレント),
  `search_navigate` (matchIndex), `zoom` (0.5～3.0 のスケール)

**抽出の行為:**
- `get_text` — ページ範囲(最大20ページ)からテキストを抽出します。
  コンテンツを読み、注釈を決定する、要約ではなく。
- `get_screenshot` — 画面をイメージとしてキャプチャ(注釈を検証)

**フォームアクション:**
- `fill_form` — フィールド名を記入します。 `fields: [{name, value}, ...]`

## 注釈の種類

すべての注釈の必要性 `id` (unique string), `type` , `page` (1-インデックス)
座標は PDF ポイント(1/72 インチ)、原点 **top-left** で、 Y が増加します。
ダウンワード。米国手紙は612×792ptです。

| 種類 | 主要プロパティ | 用途・用途 |
|------|----------------|---------|
| `highlight` | `rects`, `color?`, `content?` | 重要なテキストをマークする |
| `underline` | `rects`, `color?` | 用語集 |
| `strikethrough` | `rects`, `color?` | マーク削除 |
| `note` | `x`, `y`, `content`, `color?` | スティッキーノートコメント |
| `freetext` | `x`, `y`, `content`, `fontSize?` | ページの可視テキスト |
| `rectangle` | `x`, `y`, `width`, `height`, `color?`, `fillColor?` | ボックス地域 |
| `circle` | `x`, `y`, `width`, `height`, `color?`, `fillColor?` | サークル地域 |
| `line` | `x1`, `y1`, `x2`, `y2`, `color?` | 線/矢印の描画 |
| `stamp` | `x`, `y`, `label`, `color?`, `rotation?` | APPROVED, DRAFT, CONFIDENTIAL, etc. |
| `image` | `imageUrl`, `x?`, `y?`, `width?`, `height?` | **署名、初期値** , ロゴ |

**画像の注釈** ローカルファイルパスまたはHTTPS URL(データなし)を受け入れる
URI)。省略した場合は自動検出を次元で処理します。ユーザーはドラッグ&ドロップすることもできます
直接ビューアに画像を入れます。

## インタラクティブなワークフロー

### コラボレーションアノテーション(AI-driven)
1. `display_pdf` ドキュメントを開く
2. `interact` → `get_text` 関連するページ範囲でコンテンツを理解する
3. ユーザへの注釈のバッチを生成します(マークする内容の説明)
4. 承認について, `interact` → `add_annotations` + `get_screenshot`
5. ユーザを表示し、編集を依頼し、反復
6. 完了したら、注釈付けされたPDFを添付ファイルからダウンロードできることを思い出させます。
   ビューアツールバー

### フォームフィリング(ビジュアル、プログラムマティックではない)
ヘッドレスのフォームツールとは異なり、これはユーザーを**ライブビジュアルに与えます
フィードバック** と フォームを暗号化/非名前のフィールドで処理する
フィールドメタデータではなく、ページ上にラベルが印刷されます。

1. `display_pdf` — 返された検査 `formFields` (名前、タイプ、ページ、)
   境界箱)
2. フィールド名が暗号化されている場合 ( `Text1` , `Field_7` ), `get_screenshot`
   ページの境界ボックスを視覚ラベルにマッチする
3. **ビジュアル** ラベルを使用して値のユーザーを尋ねたり、そこから渡します。
   コンテンツ
4. `interact` → `fill_form` , 結果を表示するには `get_screenshot`
5. ユーザーはビューアで直接確認または編集します

シンプルなよくラベル付けされたフォームのために、 `display_pdf` と
`elicit_form_inputs: true` ユーザが上向きに指示します。

### 署名(非公認)
1. 署名/初期画像パスを要求する
2. `display_pdf` , チェック `formFields` 署名型フィールドまたは要求
   どのページ/位置
3. `interact` → `add_annotations` 対象の `type: "image"` で
   座標
4. `get_screenshot` 配置を確認する

**免責事項:** 視覚的なシグネチャ画像を配置します。 **なし** です
認定または暗号化されたデジタル署名。

## サポートされているソース

- ローカルファイル(クライアントMCPルートの下のパス)
- arXiv( `/abs/` URL をPDFに変換)
- 直接HTTPS PDF URL(bioRxiv、Zenodo、OSFなど) - 使用
  直接PDFリンク、ランディングページではなく)

## スコープから

- **要約/テキスト抽出** — ネイティブ・読み取りを使用する
- **認定のデジタル署名** — 映像のみのスタンプ
- **PDF作成** — 既存のPDFのみで動作します

---

<details>
<summary>原文を開く</summary>

````text
---
name: view-pdf
description: Interactive PDF viewer. Use when the user wants to open, show, or view a PDF and collaborate on it visually — annotate, highlight, stamp, fill form fields, place signature/initials, or review markup together. Not for summarization or text extraction (use native Read instead).
---

# PDF Viewer — Interactive Document Workflows

You have access to a local PDF server that renders documents in a live
viewer and lets you annotate, fill forms, and place signatures with
real-time visual feedback.

## When to use this skill

**Use the PDF viewer when the user wants interactivity:**
- "Show me this contract" / "Open this paper"
- "Highlight the key terms and let me review"
- "Help me fill out this form"
- "Sign this on page 3" / "Add my initials to each page"
- "Stamp this CONFIDENTIAL" / "Mark this as approved"
- "Walk me through this document and annotate the important parts"

**Do NOT use the viewer for pure ingestion:**
- "Summarize this PDF" → use the native Read tool directly
- "What does page 5 say?" → use Read
- "Extract the table from section 3" → use Read

The viewer's value is showing the user the document and collaborating
on markup — not streaming text back to you.

## Tools

### `list_pdfs`
List available local PDFs and allowed local directories. No arguments.

### `display_pdf`
Open a PDF in the interactive viewer. **Call once per document.**
- `url` — local file path or HTTPS URL
- `page` — initial page (optional, default 1)
- `elicit_form_inputs` — if `true`, prompts the user to fill form
  fields before displaying (use for interactive form-filling)

Returns a `viewUUID` — pass this to every `interact` call. Calling
`display_pdf` again creates a **separate** viewer; interact calls with
the new UUID won't reach the one the user is looking at.

Also returns `formFields` (name, type, page, bounding box) if the PDF
has fillable fields — use these coordinates for signature placement.

### `interact`
All follow-up actions after `display_pdf`. Pass `viewUUID` plus one or
more commands. **Batch multiple commands in one call** via the
`commands` array — they run sequentially. End batches with
`get_screenshot` to verify changes visually.

**Annotation actions:**
- `add_annotations` — add markup (see types below)
- `update_annotations` — modify existing (id + type required)
- `remove_annotations` — delete by id array
- `highlight_text` — auto-find text by query and highlight it
  (preferred over manual rects for text markup)

**Navigation actions:**
- `navigate` (page), `search` (query), `find` (query, silent),
  `search_navigate` (matchIndex), `zoom` (scale 0.5–3.0)

**Extraction actions:**
- `get_text` — extract text from page ranges (max 20 pages). Use for
  reading content to decide what to annotate, NOT for summarization.
- `get_screenshot` — capture a page as an image (verify your annotations)

**Form action:**
- `fill_form` — fill named fields: `fields: [{name, value}, ...]`

## Annotation Types

All annotations need `id` (unique string), `type`, `page` (1-indexed).
Coordinates are PDF points (1/72 inch), origin **top-left**, Y increases
downward. US Letter is 612×792pt.

| Type | Key properties | Use for |
|------|----------------|---------|
| `highlight` | `rects`, `color?`, `content?` | Mark important text |
| `underline` | `rects`, `color?` | Emphasize terms |
| `strikethrough` | `rects`, `color?` | Mark deletions |
| `note` | `x`, `y`, `content`, `color?` | Sticky-note comments |
| `freetext` | `x`, `y`, `content`, `fontSize?` | Visible text on page |
| `rectangle` | `x`, `y`, `width`, `height`, `color?`, `fillColor?` | Box regions |
| `circle` | `x`, `y`, `width`, `height`, `color?`, `fillColor?` | Circle regions |
| `line` | `x1`, `y1`, `x2`, `y2`, `color?` | Draw lines/arrows |
| `stamp` | `x`, `y`, `label`, `color?`, `rotation?` | APPROVED, DRAFT, CONFIDENTIAL, etc. |
| `image` | `imageUrl`, `x?`, `y?`, `width?`, `height?` | **Signatures, initials**, logos |

**Image annotations** accept a local file path or HTTPS URL (no data:
URIs). Dimensions auto-detected if omitted. Users can also drag & drop
images directly onto the viewer.

## Interactive Workflows

### Collaborative annotation (AI-driven)
1. `display_pdf` to open the document
2. `interact` → `get_text` on relevant page range to understand content
3. Propose a batch of annotations to the user (describe what you'll mark)
4. On approval, `interact` → `add_annotations` + `get_screenshot`
5. Show the user, ask for edits, iterate
6. When done, remind them they can download the annotated PDF from the
   viewer toolbar

### Form filling (visual, not programmatic)
Unlike headless form tools, this gives the user **live visual
feedback** and handles forms with cryptic/unnamed fields where the
label is printed on the page rather than in field metadata.

1. `display_pdf` — inspect returned `formFields` (name, type, page,
   bounding box)
2. If field names are cryptic (`Text1`, `Field_7`), `get_screenshot`
   the pages and match bounding boxes to visual labels
3. Ask the user for values using the **visual** labels, or infer from
   context
4. `interact` → `fill_form`, then `get_screenshot` to show the result
5. User confirms or edits directly in the viewer

For simple well-labeled forms, `display_pdf` with
`elicit_form_inputs: true` prompts the user upfront instead.

### Signing (visual, not certified)
1. Ask for the signature/initials image path
2. `display_pdf`, check `formFields` for signature-type fields or ask
   which page/position
3. `interact` → `add_annotations` with `type: "image"` at the target
   coordinates
4. `get_screenshot` to confirm placement

**Disclaimer:** This places a visual signature image. It is **not** a
certified or cryptographic digital signature.

## Supported Sources

- Local files (paths under client MCP roots)
- arXiv (`/abs/` URLs auto-convert to PDF)
- Any direct HTTPS PDF URL (bioRxiv, Zenodo, OSF, etc. — use the
  direct PDF link, not the landing page)

## Out of Scope

- **Summarization / text extraction** — use native Read instead
- **Certified digital signatures** — image stamping only
- **PDF creation** — this works on existing PDFs only
````

</details>
