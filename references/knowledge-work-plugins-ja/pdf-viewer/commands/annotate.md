# PDF 注釈

[総合目次](../../README.md) ｜ [PDFの閲覧](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/commands/annotate.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/commands/annotate.md`

## 定義情報

- 用途　共同でPDF注釈付け — マークアップ、レビューをまとめて提案し、反復
- 引数の例　"[path-or-url]" は、


> どのツールが接続されているか確認する必要がある場合は、[CONNECTORS.md](../CONNECTORS.md)を参照してください。

# PDF 注釈

ユーザとドキュメントを移動し、提案して適用
セクションによる注釈セクション。ユーザーは各バッチをセクションでレビューします
続行する前に、ライブビューア。

## ワークフロー(AI主導のデフォルト)

1. **営業部** — `display_pdf` (または既存の `viewUUID` を既に開いている場合には使用)
2. **インフォメーション** — `interact` → `get_text` は、最初のページ範囲で
   (≤20ページ) 内容を読み込む
3. **プロモーション** — ユーザに注釈を付けることを意図したことを記述します。
   > 「ページ2で終了句を強調表示します。メモを追加します
   > 横に30日ウィンドウを眺め、画面1をDRAFTとしてスタンプします。
   > 音がいいですか?
4. **おすすめ** — 承認について `interact` バッチコマンドで:
   `add_annotations` + `get_screenshot` 影響を受けるページの
5. **インタビュー** — スクリーンショットを表示し、編集を依頼
6. **ツイート** — 次のセクションに移動し、繰り返します
7. **フィニッシュ** — 注釈付けされたPDFをダウンロードできるユーザを思い出させる
   ビューアツールバーから

## 手動モード

ユーザーが明示的な指示を与える場合(「ハイライト段落3」)
「全てのページには、コンテンツのスタンプを押下」と提案手順をスキップし、
直接実行します。スクリーンショットで確認します。

## 利用できるアノテーションのタイプ

- **テキストのマークアップ:** `highlight_text` (自動検索テキスト — 優先),
  highlight, underline, strikethrough
- **コメント:** 注意(粘着性)、フリーテキスト(ページ上可)
- **形状:** 長方形、円、線
- **スタンプ:** ラベル — 承認、到着、到着、確認済み
- **映像:** 署名、初期、ロゴ(`/pdf-viewer:sign`参照)

## ヒント

- 優先 `highlight_text` マニュアル上 `rects` テキスト — 見つかる
  自動的に調整します
- バッチ関連アノテーションを1つにまとめました `interact` コール
- 各バッチをとり、 `get_screenshot` そのため、ユーザは結果を表示します
- 提案を小さめに保ちましょう(バッチごとの3〜5注釈)。そのため、レビューは簡単です

---

<details>
<summary>原文を開く</summary>

````text
---
description: Collaboratively annotate a PDF — propose markup, review together, iterate
argument-hint: "[path-or-url]"
---

> If you need to check which tools are connected, see [CONNECTORS.md](../CONNECTORS.md).

# Annotate PDF

Walk through a document with the user, proposing and applying
annotations section by section. The user reviews each batch in the
live viewer before you continue.

## Workflow (AI-driven default)

1. **Open** — `display_pdf` (or use existing `viewUUID` if already open)
2. **Understand** — `interact` → `get_text` on the first page range
   (≤20 pages) to read content
3. **Propose** — describe to the user what you plan to annotate:
   > "I'll highlight the termination clause on page 2, add a note
   > 'Review 30-day window' next to it, and stamp page 1 as DRAFT.
   > Sound good?"
4. **Apply** — on approval, `interact` with batched commands:
   `add_annotations` + `get_screenshot` of the affected page
5. **Review** — show the screenshot, ask for edits
6. **Iterate** — move to the next section, repeat
7. **Finish** — remind the user they can download the annotated PDF
   from the viewer toolbar

## Manual mode

If the user gives explicit instructions ("highlight paragraph 3",
"stamp CONFIDENTIAL on every page"), skip the proposal step and
execute directly. Still confirm with a screenshot.

## Annotation types available

- **Text markup:** `highlight_text` (auto-finds text — preferred),
  highlight, underline, strikethrough
- **Comments:** note (sticky), freetext (visible on page)
- **Shapes:** rectangle, circle, line
- **Stamps:** any label — APPROVED, DRAFT, CONFIDENTIAL, REVIEWED
- **Images:** signatures, initials, logos (see `/pdf-viewer:sign`)

## Tips

- Prefer `highlight_text` over manual `rects` for text — it finds
  coordinates automatically
- Batch related annotations in one `interact` call
- End each batch with `get_screenshot` so the user sees the result
- Keep proposals small (3–5 annotations per batch) so review is easy
````

</details>
