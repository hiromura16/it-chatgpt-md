# サインPDF

[総合目次](../../README.md) ｜ [PDFの閲覧](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/commands/sign.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/commands/sign.md`

## 定義情報

- 用途　署名または初期画像をPDFに表示する
- 引数の例　「[path-or-url] [signature-image-path]」の文字を「[path-or-url]に置き換えます。


> どのツールが接続されているか確認する必要がある場合は、[CONNECTORS.md](../CONNECTORS.md)を参照してください。

# サインPDF

ビジュアル署名や初期をイメージを使ってドキュメントに追加する
注釈。

> **免責事項:** 署名を割り当てる **映像** ページの先頭へ
> **なし** 認証または暗号化されたデジタル署名。
> 法的に結合された電子署名は、専用の署名サービスを使用します。

## 作業の流れ

1. **署名画像を取得する** — ローカルファイルパスをユーザに尋ねる
   (PNG/JPG) を署名または初期値に。もし、もし 1 つを持っていない場合、
   一つを生成し、既知のパスに保存する。

2. **PDF を開く** — `display_pdf` (または既存の `viewUUID` を再使用).
   署名型フィールドの`formFields`を返すことを確認してください。
   ページとバウンディングボックスの座標を含む。

3. **ターゲットを探し込む** — 署名欄がある場合、そのフィールドを使用する
   座標。 それ以外の場合は、"ページを非表示にし、ページ上の場所を尋ねる?
   (例:ページの右下)

4. **配置** — `interact` → `add_annotations`:
``````text
   {"action": "add_annotations", "annotations": [
     {"id": "sig1", "type": "image", "page": 3,
      "imageUrl": "/path/to/signature.png",
      "x": 400, "y": 700, "width": 150}
   ]}
``````
   省略した場合は、画像から自動検出された幅/高さ。

5. **検証** — そのページの `get_screenshot` に従ってください。
   ユーザ。必要に応じて、`update_annotations` で位置を調整します。

6. **このページの全てのページで開始** — バッチ 1 `image` ページごとの注釈
   シングル`add_annotations`呼び出しで。

## ヒント

- `imageUrl` ローカルファイルパスまたはHTTPS URL(データなし: URI)
- ユーザーは、署名画像を直接ドラッグ&ドロップすることもできます。
  プロフィール
- 座標の起源は左上にあります;典型的な右下図の署名
  アメリカの手紙は、周りにあります `x: 400, y: 700`
- フォームワークフローを完全作成するための `/pdf-viewer:fill-form` ペア

---

<details>
<summary>原文を開く</summary>

````text
---
description: Place a signature or initials image on a PDF
argument-hint: "[path-or-url] [signature-image-path]"
---

> If you need to check which tools are connected, see [CONNECTORS.md](../CONNECTORS.md).

# Sign PDF

Add a visual signature or initials to a document using an image
annotation.

> **Disclaimer:** This places your signature **image** on the page. It
> is **not** a certified or cryptographic digital signature. For
> legally binding e-signatures, use a dedicated signing service.

## Workflow

1. **Get the signature image** — ask the user for a local file path
   (PNG/JPG) to their signature or initials. If they don't have one,
   suggest they create one and save it to a known path.

2. **Open the PDF** — `display_pdf` (or reuse existing `viewUUID`).
   Check the returned `formFields` for signature-type fields — they
   include page and bounding-box coordinates.

3. **Locate the target** — if there's a signature field, use its
   coordinates. Otherwise ask: "Which page, and where on the page?
   (e.g., bottom-right of page 3)"

4. **Place it** — `interact` → `add_annotations`:
   ```json
   {"action": "add_annotations", "annotations": [
     {"id": "sig1", "type": "image", "page": 3,
      "imageUrl": "/path/to/signature.png",
      "x": 400, "y": 700, "width": 150}
   ]}
   ```
   Width/height auto-detected from the image if omitted.

5. **Verify** — follow with `get_screenshot` of that page. Show the
   user. Adjust position if needed via `update_annotations`.

6. **Initials on every page** — batch one `image` annotation per page
   in a single `add_annotations` call.

## Tips

- `imageUrl` accepts local file paths or HTTPS URLs (no data: URIs)
- Users can also drag & drop the signature image directly onto the
  viewer
- Coordinate origin is top-left; a typical bottom-right signature on
  US Letter is around `x: 400, y: 700`
- Pair with `/pdf-viewer:fill-form` for complete form workflows
````

</details>
