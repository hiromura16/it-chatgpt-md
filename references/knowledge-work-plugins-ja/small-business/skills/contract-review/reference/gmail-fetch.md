# Gmail: 契約の添付ファイルを見つけること

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/contract-review/reference/gmail-fetch.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/contract-review/reference/gmail-fetch.md`

# Gmail: 契約の添付ファイルを見つけること

Gmail MCP コネクタを使用して、契約の添付ファイルを最新のメールで見つけることができます。

## 契約メールを検索

添付ファイルで最新のメールをターゲットにするクエリで`search_threads`を使用します。

``````text
問い合わせ:「has:attachment(契約または契約書またはNDA OR MSA OR SOW) newer_than :14d」
``````

## 結果とは何を行うか

1. 複数の候補が一致した場合、ショートリスト(サブジェクト、送信者、日付)を提示します。
2. ダウンロード前に、ユーザーが確認するように依頼してください。
3. 完全なスレッドを取得するには、 `get_thread` を使用して、添付ファイルを見つけて読みます。

## フォールバック

Gmailが接続されていないか、マッチングアタッチメントが見つからない場合:

``````text
「Gmailで最近契約の添付ファイルが見つからなかったので、転送したり、ファイルを直接添付したりすることができますか?
``````

## 何をすべきか

- 契約に関連しないメール(一般的な受信トレイトなし)は読みません。
- 回答やメールの草案は、審査ワークフロー中に送信しないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Gmail: finding contract attachments

Use the Gmail MCP connector to find contract attachments in recent email.

## Search for contract emails

Use `search_threads` with a query targeting recent emails with attachments:

```
Query: "has:attachment (contract OR agreement OR NDA OR MSA OR SOW) newer_than:14d"
```

## What to do with results

1. Present a short list (subject, sender, date) if multiple candidates match.
2. Ask the user to confirm which one before downloading.
3. Use `get_thread` to fetch the full thread, then locate and read the attachment.

## Fallback

If Gmail is not connected or no matching attachment is found:

```
"I didn't find a recent contract attachment in Gmail — can you forward it or attach the file directly?"
```

## What NOT to do

- Do not read emails unrelated to the contract (no general inbox trawl).
- Do not send any reply or draft email during the review workflow.
````

</details>
