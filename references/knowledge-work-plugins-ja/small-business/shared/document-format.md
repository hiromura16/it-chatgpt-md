# ドキュメントフォーマットの優先 — プラグイン全体でデフォルトとオーバーライド

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/document-format.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/document-format.md`

# ドキュメントフォーマットの優先 — プラグイン全体でデフォルトとオーバーライド

**スコープ:** 所有者に残すための文書を渡すスキル
会話 — 提案、ジョブ投稿、採用パケット。これは、
ダッシュボード、コールシート、または一度読み込まれたもの、および内部チャットで動作するもの
`shared/artifact-style.md` 's 独自の配送ルールは既にカバーしています。
このファイルは変更しません。

---

## 好み

`smb-onboard` に一度設定し、Cowork セッションのメモリディレクトリに保存
`Output preference` 行目として `## Business context` ブロック (ブロック)
フォーマットは `skills/smb-onboard/reference/onboard-checklist.md` です。6
保存された値は `visual artifacts` , `docx` , `md` , `notion` , `canva` , 「best」
スキルのため、その順番にマップの下の6つの選択肢:

複数の選択肢として要求される6つのオプション:

- **スタイルページはこちら(HTMLアーティファクト)** — デフォルト、およびほとんどの所有者
  ほとんどの時間を望む。簡単に表示、リンクを簡単に共有できます。
  ダウンロード
- **ワード文書(.docx)** — 印刷、添付ファイルとしてメールを送る所有者、または
  送信する前にWordで手書きをする必要があります。
- **マークダウンやテキストファイル** — コンテンツを自分のものに貼り付ける所有者
  独自のツール(ジョブボード、ATS、CMS)は、ファイル as-is を送信するのではなく、
- **ノクションページ** — ドキュメントは、Notion を使ってページとして作成されます。
  コネクターは、所有者の名前をコピー先で、既存のものを上書きしません
  ページ。もし、この実行が接続されていない場合は、そう言ってHTMLに戻って落ちる
  成果物; 成果物をブロックしません。 書き込みルールは同じものです
  `shared/artifact-style.md` 設定は`notion`です。
- **Canva Docs(カンバ ドキュメント)** — ドキュメントは Canva Doc として作成されます。
  コネクター、日付と示される新しい設計各操業は、置かれる内容あります
  動詞。 Canvaがこの実行に接続されていない場合、そう言って、戻り返しをします
  HTML のアーティファクト。 配信可能をブロックしません。 書き込みルールと書き込みルール
  コンテンツの制限(テーブル、チャート、またはCanva Docでリンクなし)は、
  `shared/artifact-style.md` 設定は`canva`です。
- **どんなところでも、その瞬間に合います** — 所有者は判断にそれを残す罰金
  文書ごとに呼び出します。これと同じものを優先するのと同じです。

## デフォルト

**保存された好み無し、または「瞬間に収まる」→HTMLアーティファクト。**
このファイルがデフォルトで管理され、文書を家としてレンダリングするすべてのスキル
所有者の保存された好みが言うとなければスタイルアーティファクトと他に何もない
それ以外の場合、または特定のダウンストリームメカニズムは、任意の限り実際のファイルを必要とする
好み(下)。

## 優先度に関係なく、実際のファイルが要求されるとき

記載されたHTMLの好みは、*機械*が要求するファイルを取り除かず、
純粋に礼儀の形式として存在していたファイルだけを取り除きます。具体的には:

- **E-signature ルーティング**(DocuSign)は実際のドキュメントを添付する必要があります。
  設定が HTML だけの場合でも、それを生成し、1 行で言う:
  *「DocuSignの実際のファイルが必要だ」と.docxを作った
  と、ページは最初にレビューするところはまだあります。*
- **ファイルが唯一の受け入れ先**(ジョブボードのアップロードフィールド、a)
  ファンドerポータルの投稿形式)は、同じように機能します。
  条件は、明白に、一度述べました勝ちます。

この区別は、このファイルの全体です。**preference は決定します
礼儀のコピー; 本物外的な条件は任意ではないです。**

## スキルは、今日支配します

- `proposal-builder` — ステップ5. DOCXとPDFは、いつしか生成されません
  それらのための好みの呼び出し; HTML のアーティファクトはデフォルトであり、常に
  どんなにも提供されて。
- `job-post-builder` — 求人投稿とインタビューガイドがフォローする
  好み(通常は貼り付けまたは読み込まれていない)。オファー
  デフォルトでは、Phase 6 がそれに渡るので、 実際のファイルを保持する
  DocuSign — 上記上にあるオーバーライドルールは、例外ではありません。

**意図的に触れない:** `contract-review` 's redline DOCX (弁護士)
所有者が明示的に要求するマークアップ形式, デフォルトではありません), `report-builder`
/ `report-pack` XLSX(作業データ付録、非定性文書)
選択)、 `grant-rfp-writer` (funder ポータルは投稿を指示します
フォーマットではなく、所有者ではありません。 個人的な好みをファイルに適用する
第三者は特定のフォーマットで間違った修正を要求します。

## スキルが実行されると、設定がリセットされていない場合

一度に尋ねる, 簡単に, 他の欠落のコンテキストギャップが処理される同じ方法:
*「クイックワン — ここのページ、Word doc、Notion、Canva ページ、
またはそれに依存しますか?*
回答を`Output preference`行として保存します `## Business context`
ブロックをしないように、再び尋ねることはありません。 しないでください
回答時に成果物をブロック — この実行のHTMLアーティファクトにデフォルト
オーナーが中盤で、後で答えるのなら。

---

<details>
<summary>原文を開く</summary>

````text
# Document format preference — plugin-wide default and override

**Scope:** skills that hand the owner a document meant to leave the
conversation — a proposal, a job post, a hiring packet. This is not about
dashboards, call sheets, or anything read once and acted on inside chat —
`shared/artifact-style.md`'s own delivery rule already covers those, and
this file does not change them.

---

## The preference

Set once during `smb-onboard`, stored in the Cowork session memory directory
as the `Output preference` line of the `## Business context` block (the block
format is in `skills/smb-onboard/reference/onboard-checklist.md`). The six
stored values are `visual artifacts`, `docx`, `md`, `notion`, `canva`, `best
for skill`; the six choices below map onto them in that order:

Six options, asked as multiple choice:

- **A styled page here (HTML artifact)** — the default, and what most owners
  want most of the time. Easy to view, easy to share a link to, nothing to
  download.
- **Word documents (.docx)** — for owners who print, email as attachments, or
  need to hand-edit in Word before sending.
- **Plain markdown or text files** — for owners pasting content into their
  own tools (a job board, an ATS, a CMS) rather than sending a file as-is.
- **Notion pages** — the document is created as a page via the Notion
  connector, in a destination the owner names, never overwriting an existing
  page. If Notion is not connected this run, say so and fall back to the HTML
  artifact; do not block the deliverable. The write rules are the same ones
  `shared/artifact-style.md` sets for the `notion` preference.
- **Canva Docs** — the document is created as a Canva Doc via the Canva
  connector, a new design each run, named with the date, content placed
  verbatim. If Canva is not connected this run, say so and fall back to the
  HTML artifact; do not block the deliverable. The write rules and the
  content limits (no tables, charts, or links in a Canva Doc) are the ones
  `shared/artifact-style.md` sets for the `canva` preference.
- **Whichever fits the moment** — the owner is fine leaving it to judgment
  call per document. Treat this the same as no preference at all.

## The default

**No stored preference, or "whichever fits the moment" → HTML artifact.**
Every skill this file governs defaults to rendering the document as a house-
style artifact and nothing else, unless the owner's stored preference says
otherwise, or a specific downstream mechanism requires a real file regardless
of preference (below).

## The override — when a real file is required regardless of preference

A stated preference for HTML never removes a file the *mechanism* requires,
it only removes files that existed purely as a courtesy format. Concretely:

- **E-signature routing** (DocuSign) needs an actual document to attach —
  produce it even if the preference is HTML-only, and say so in one line:
  *"This one still needs a real file for DocuSign — making the .docx for
  that, the page is still there to review first."*
- **A destination that only accepts a file** (a job board's upload field, a
  funder portal's submission format) works the same way — the destination's
  requirement wins, stated plainly, once.

This distinction is the whole point of this file: **preference decides the
courtesy copy; a genuine external requirement is never optional.**

## Skills this governs today

- `proposal-builder` — Step 5. DOCX and PDF are produced only when the
  preference calls for them; the HTML artifact is the default and always
  offered regardless.
- `job-post-builder` — the job post and interview guide follow the
  preference (both are typically pasted or read, not filed); the offer
  letter stays a real file by default because Phase 6 routes it to
  DocuSign — the override rule above, not an exception to it.

**Deliberately not touched:** `contract-review`'s redline DOCX (a lawyer
markup format the owner explicitly asks for, not a default), `report-builder`
/`report-pack`'s XLSX (a working data appendix, not a stylistic document
choice), and `grant-rfp-writer` (funder portals dictate the submission
format, not the owner). Applying a personal-taste preference to a file a
third party requires in a specific format would be the wrong fix.

## If the preference is unset when a skill runs

Ask once, briefly, the same way any other missing-context gap gets handled:
*"Quick one — want this as a page here, a Word doc, a Notion or Canva page,
or does it depend?"*
Store the answer as the `Output preference` line in the `## Business context`
block so it is never asked again. Do not
block the deliverable on the answer — default to HTML artifact for this run
if the owner is mid-task and would rather answer later.
````

</details>
