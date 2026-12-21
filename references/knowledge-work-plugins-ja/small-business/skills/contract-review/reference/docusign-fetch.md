# DocuSign:レビューのための契約の取得

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/contract-review/reference/docusign-fetch.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/contract-review/reference/docusign-fetch.md`

# DocuSign:レビューのための契約の取得

DocuSign MCP コネクタを使用して、エンベロープを待ち受けるシグネチャを引き出します。

## 羽毛の留め具の封筒

利用する `getEnvelopes` で封筒をリストするために、 `sent` または `delivered` ステータス (受取人のアクションを待っています):

``````text
ツール: getEnvelopes
パラメータ:{ステータス: "sent"} // または "delivered"
``````

と封筒のリストを返します: `envelopeId` , `emailSubject` , `createdDateTime` , `status` , `recipients` .

## envelopeからドキュメントをダウンロード

利用条件 `getEnvelope` とりあえず `envelopeId` 完全な封筒の詳細を取得するには、読み物のための文書をダウンロードします。

## 何をすべきか

- 決して電話をかけません `triggerWorkflow` または署名プロセスで封筒を転送する任意のアクション。
- ドキュメントを修正するために`updateEnvelope`を呼び出すことはありません。
- 決して電話をかけません `createEnvelope` — このスキルはレビューのみです。

## フォールバック

DocuSign が接続されていない場合や、封筒が見つからない場合:

``````text
「DocuSign は接続されていません。コントラクトテキストを貼り付けたり、ファイルを直接添付したりします」
``````

---

<details>
<summary>原文を開く</summary>

````text
# DocuSign: fetching contracts for review

Use the DocuSign MCP connector to pull envelopes awaiting signature.

## Fetch pending envelopes

Use `getEnvelopes` to list envelopes in `sent` or `delivered` status (awaiting recipient action):

```
Tool: getEnvelopes
Params: { status: "sent" }  // or "delivered"
```

Returns a list of envelopes with: `envelopeId`, `emailSubject`, `createdDateTime`, `status`, `recipients`.

## Download document from envelope

Use `getEnvelope` with the `envelopeId` to get the full envelope details, then download the document for reading.

## What NOT to do

- Never call `triggerWorkflow` or any action that moves the envelope forward in the signing process.
- Never call `updateEnvelope` to modify the document.
- Never call `createEnvelope` — this skill is review-only.

## Fallback

If DocuSign is not connected or the envelope is not found:

```
"DocuSign isn't connected — paste the contract text or attach the file directly."
```
````

</details>
