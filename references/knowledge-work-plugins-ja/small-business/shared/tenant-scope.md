# テナントスコープ — 接続されたドキュメントストアは、デフォルトでは所有者のものではない

[総合目次](../../README.md) ｜ [小規模事業の実務](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/shared/tenant-scope.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/shared/tenant-scope.md`

# テナントスコープ — 接続されたドキュメントストアは、デフォルトでは所有者のものではない

**プラグインを横断共有** 障害が起きるのは、次のことを防ぐ: `grant-rfp-writer`
機会フィードのコネクターが、Googleドライブに戻って落ちません、
セッションに取り付けられたドライブは、それぞれ異なる
会社の。 スキルは、別のテナントの機密プロジェクトノートを読み、
オーナーの過去のパフォーマンスとして扱います。コネクターの何も言う
ドライブする。

## ルール

1. **ドキュメントストア(Google Drive, M365, ノクション, Dropbox)は、
   所有者のファイルのみ。**最初の読み込みの前に、そのファイルを確認してください。
   接続されたアカウントのメールドメインまたは表示名は、
   `## Business context` ブロック(ビジネス名、ウェブサイトドメイン)、または
   所有者は、このセッションでフォルダーまたはファイルの名前をつけています。もし存在しない場合
   それでも、アカウントが一致せず、停止して1つに尋ねる
   行 — 「ここに接続されたドライブは`&lt;account>`のように見えます。あなたのもの、または
   アップロードを使用する必要がありますか? — 回答まで何も読みません。
2. **決して参照しないで名前で検索して下さい。** ドキュメントストアのクエリは、すべてのドキュメントストアが
   商号、プログラム名、プロジェクト名、または正確なファイル名
   所有者は与えました。 「最近ファイル」と非スコープのフォルダーのリストは決してありません
   発見パス。
3. **欠落したデータコネクターは文書店に決して落ちません。** いいえ
   機会のフィード, いいえCRM, レジャーは、公共のWeb研究を意味しません
   ソースが存在し、アップロード、または所有者に質問。 それは決して意味しません
   「何かをよく見る」
4. **不当な店から来たのは、捨てられず、
   要約。** ミスマッチが気付いた前にすでに読み込まれた場合には、
   つまり、作業セットからドロップし、そのいずれかを運ぶのではなく、
   配信可能。

## スキルは、まず第一に支配します

`grant-rfp-writer`(ドライブまたはM365からの投稿を優先)。同じ4
ルールは、最初の読み込み時にリンクされます。 `proposal-builder` , `contract-review` ,
`job-post-builder`, `hiring-screener`, `inbox-manager`, `speed-to-lead`,
`outreach-composer` , `invoice-chase` . メールボックスはドキュメントストアです
この目的: 接続された Gmail または Microsoft 365 は、所有者が一度だけ所有者である
アドレスは、ビジネスのコンテキストや所有者の名前にマッチします。

---

<details>
<summary>原文を開く</summary>

````text
# Tenant scope — a connected document store is not the owner's by default

**Shared across the plugin.** The failure this prevents: `grant-rfp-writer`
has no opportunity-feed connector, falls back to Google Drive,
and the Drive attached to the session belongs to a different
company. The skill reads another tenant's confidential project notes and
treats them as the owner's past performance. Nothing in the connector says
whose Drive it is.

## The rules

1. **A document store (Google Drive, M365, Notion, Dropbox) is an input for
   the owner's own files only.** Before the first read, confirm it is theirs:
   the connected account's email domain or display name matches the
   `## Business context` block (business name, website domain), or the
   owner has named the folder or file in this session. If there is no
   business context yet, or the account does not match, stop and ask in one
   line — "The Drive connected here looks like <account>; is that yours, or
   should I use an upload?" — and read nothing until the answer.
2. **Search by name, never browse.** Every document-store query carries the
   business name, the program or project name, or the exact file name the
   owner gave. "Recent files" and unscoped folder listings are never a
   discovery path.
3. **A missing data connector never falls back to a document store.** No
   opportunity feed, no CRM, no ledger means web research where a public
   source exists, an upload, or a question to the owner. It never means
   "look in Drive for something similar."
4. **Anything that came from a mismatched store is discarded, not
   summarised.** If a read already happened before the mismatch was noticed,
   say so, drop it from the working set, and do not carry any of it into a
   deliverable.

## Skills this governs first

`grant-rfp-writer` (past submissions from Drive or M365). The same four
rules are linked at the first read in `proposal-builder`, `contract-review`,
`job-post-builder`, `hiring-screener`, `inbox-manager`, `speed-to-lead`,
`outreach-composer`, and `invoice-chase`. A mailbox is a document store for
this purpose: a connected Gmail or Microsoft 365 is the owner's only once its
address matches the business context or the owner names it.
````

</details>
