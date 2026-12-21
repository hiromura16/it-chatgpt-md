# フォームを記入

[総合目次](../../README.md) ｜ [PDFの閲覧](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/pdf-viewer/commands/fill-form.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`pdf-viewer/commands/fill-form.md`

## 定義情報

- 用途　ライブビジュアルフィードバックでPDFフォームフィールドをインタラクティブに入力
- 引数の例　"[path-or-url]" は、


> どのツールが接続されているか確認する必要がある場合は、[CONNECTORS.md](../CONNECTORS.md)を参照してください。

# フォームを記入

ライブビューアで埋め尽くしのPDFフォームを完成させる手助けをする。
プログラマティックフォームツールは、これはユーザーを与えます **直接視覚フィードバック**
フィールドに埋め込まれたすべてのフィールドで、ビューア内で簡単に解凍/編集できます。

## なぜプログラマティックフォームフィリングではなく、これを使用する

- **ビジュアル確認** — ユーザは、右側に各値の土地を表示されます。
  成功メッセージだけでなく、箱
- **未名称/非標識フィールド** — 実際のPDFは、多くのフィールドを持つ
  機械名 のような `Text1` , `Field_7` 、または名前無し。ラベル
  (「生年月日」、SSN」) は印刷されます。 **次回の予定** フィールドの
  フィールドメタデータではなく、レンダリングされたページ。`get_screenshot` を使用して、
  それぞれのフィールドが実際にあるか、名前で記入します。
- **簡単な補正** — ユーザーは、直接フィールドを編集またはクリアすることができます。
  視聴者に、または`fill_form`に新しい値でもう一度尋ねる

## 2つのアプローチ

### ユーザードリブン(シンプルで、よくラベル付けされたフォーム)

`display_pdf` を `elicit_form_inputs: true` で呼び出します。 サーバーは検出します
フィールドをフォームし、ユーザーが値を入力するように促します**前のページへ**ビューア
開封。PDFを埋めると表示されます。

### AI 支援 (複雑なフォーム、名前の無いフィールド、またはコンテキストがある場合)

1. `display_pdf` (エリューションなし) — 返済の検査 `formFields`
   (名前、タイプ、ページ、バウンディングボックス)
2. フィールド名が暗号化されている場合( `Text1` , `Field_7` )、使用 `interact` →
   `get_screenshot` フィールドで各ページを1つずつ見てください。
   各境界ボックスの横にあるラベルで、各フィールドが何であるかを理解します。
3. 各フィールドの場合、次の項目のいずれかで:
   - 会話コンテキスト(名前、日付、電子メール)から値を引き出す
   - ユーザーがフィールドを記述する、その **ビジュアル** ラベル
     (「生年月日」のボックスを1ページ目で表示する」)
4. `interact` → `fill_form` と `fields: [{name, value}, ...]`
5. `interact` → `get_screenshot` それぞれのページが埋め込まれた
6. ユーザを表示し、確認または編集するように依頼

## 例

> **ユーザ:** このW-9を記入するのに役立ちます
>
> *あなた:* `display_pdf` → フォームフィールド: `f1_1` , `f1_2` , `f1_3` , `c1_1` , ...
> (暗号化名)
>
> *お客様:* `interact` → `get_screenshot` このページ 1 → 参照 `f1_1` は、次の
> お名前(名) `f1_2` は「ビジネス名」です。 `c1_1` は「個人」チェックボックスです
>
> *お住まいの:*「お名前、ご住所、TIN、税金等はお見なせます。」
> 分類チェックボックス。私は名前と日付を入力します
> 知っている — TIN とビジネスアドレスは何ですか?
>
> ※回答後:* `interact` → `fill_form` + `get_screenshot`
>
> *You:*「Here は、フォーム [screenshot] を埋め立てます。 署名行は
> それでも空白 — 署名を `/pdf-viewer:sign` に追加したいですか?

## 補足

- 署名フィールドは通常、テキストを最初に埋める - テキストをコピーします。
  オフ1:画像の`/pdf-viewer:sign`
- Checkbox/radio の値が `true` / `false` またはオプションの文字列です。
- ユーザーは、常にビューアでフィールドをドラッグ&編集することができます

---

<details>
<summary>原文を開く</summary>

````text
---
description: Fill PDF form fields interactively with live visual feedback
argument-hint: "[path-or-url]"
---

> If you need to check which tools are connected, see [CONNECTORS.md](../CONNECTORS.md).

# Fill Form

Help the user complete a fillable PDF form in the live viewer. Unlike
programmatic form tools, this gives the user **direct visual feedback**
on every field as it's filled, with easy undo/edit in the viewer.

## Why use this instead of programmatic form filling

- **Visual confirmation** — the user sees each value land in the right
  box, not just a success message
- **Unnamed/unlabeled fields** — many real-world PDFs have fields with
  machine names like `Text1`, `Field_7`, or no name at all. The label
  ("Date of Birth", "SSN") is printed **next to** the field on the
  rendered page, not in the field metadata. Use `get_screenshot` to
  see what each field actually is, then fill by name.
- **Easy correction** — the user can edit or clear any field directly
  in the viewer, or ask you to `fill_form` again with new values

## Two approaches

### User-driven (simple, well-labeled forms)

Call `display_pdf` with `elicit_form_inputs: true`. The server detects
form fields and prompts the user to enter values **before** the viewer
opens. The filled PDF is then displayed.

### AI-assisted (complex forms, unnamed fields, or when you have context)

1. `display_pdf` (without elicit) — inspect returned `formFields`
   (name, type, page, bounding box)
2. If field names are cryptic (`Text1`, `Field_7`), use `interact` →
   `get_screenshot` of each page with fields. Look at the visual
   labels next to each bounding box to understand what each field is.
3. For each field, either:
   - Infer the value from conversation context (name, date, email)
   - Ask the user, describing the field by its **visual** label
     ("the 'Date of Birth' box on page 1")
4. `interact` → `fill_form` with `fields: [{name, value}, ...]`
5. `interact` → `get_screenshot` of each filled page
6. Show the user, ask them to confirm or edit

## Example

> **User:** Help me fill out this W-9
>
> *You:* `display_pdf` → formFields: `f1_1`, `f1_2`, `f1_3`, `c1_1`, ...
> (cryptic names)
>
> *You:* `interact` → `get_screenshot` page 1 → see `f1_1` is next to
> "Name", `f1_2` is "Business name", `c1_1` is the "Individual" checkbox
>
> *You:* "I can see Name, Business name, Address, TIN, and tax
> classification checkboxes. I'll fill Name and Date from what I
> know — what's your TIN and business address?"
>
> *After answers:* `interact` → `fill_form` + `get_screenshot`
>
> *You:* "Here's the filled form [screenshot]. The signature line is
> still blank — want to add your signature with `/pdf-viewer:sign`?"

## Notes

- Signature fields are usually separate — fill text first, then hand
  off to `/pdf-viewer:sign` for the image
- Checkbox/radio values are `true`/`false` or the option string
- The user can always drag & edit fields directly in the viewer
````

</details>
