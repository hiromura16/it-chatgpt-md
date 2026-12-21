# オファーのレターをDocuSignにルーティングする

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/job-post-builder/reference/docusign-routing.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/job-post-builder/reference/docusign-routing.md`

# オファーのレターをDocuSignにルーティングする

フェーズ6のみ、ユーザーがフェーズ1でDocuSignを選択したときにのみ。

Chrome で Claude を使用して DocuSign UI をドライブします。そのため、所有者は触れる必要はありません
DocuSign を手動で操作します。

---

## 硬いルール

**封筒は、ドラフトとして保存され、送信されません。** 第6期は過去に進歩しません
ユーザーが明示的に確認することなく「草案として保存」して、封筒を見直しました
送信したい。所有者がそれを読んでいる前に候補に到達するオファーレターは、
回復不可能。

---

## ブラウザが API ではなく、なぜ

DocuSign API は、既にアカウントに存在するテンプレートからドキュメントのみを受け付けます。
認証情報なしで取得できるURLから。ファイルアップロードは受け付けません。オファー
人の名前をつけ、支払いを述べるので、公に到達可能な状態に立たせます
コネクターを満足させるアドレスは、任意の利便性でオプションではありません。

ブラウザは、この横に流れます。: ファイルは、ユーザーのログインインからアップロードされます
セッション、何も公開されていません。そのため、このフェーズはUIフローとして書かれています。

---

## ブラウザフロー

1. `https://app.docusign.com` に移動します。 ユーザーは既にログインする必要があります。 もし、
   ログイン画面が表示されます。一時停止してログオンに尋ね、続行します。
2. **スタート** をクリックし、**封筒を送付** をクリックします。 UI バージョンによっては、このバージョンが表示される場合があります
   ラベル付き **新着情報** または **テンプレートを使用する**
3. **オファーの手紙をアップロードします。** 「ドキュメントのアップロード」をクリックし、アップロード
   `[Role]-Offer-Letter.docx` フェーズ5で作成したファイル
4. **マーカーを追加します。** 受取人では、候補者を「署名者」と記者として追加します。
   既に提供されていない場合は、候補者の名前と電子メールを尋ねてください。
5. **送信者をCCの受信者として追加** ユーザーがコピーを望んでいる場合。 不明な場合は、尋ねます。
6. **対象となる行を設定します。** `Offer of Employment — [Role Title] at [Company Name]`
7. **メッセージを追加** 候補者に、まず名義で暖かい2ライナーを温めてください。
   オファー、レビュー、サインはいつできるか、質問を歓迎します。
8. **署名フィールドを配置します。** 文書に署名欄と署名された日付を記述する
   手紙の一番下にある候補受入ラインにフィールドを記入します。
9. **草案として保存します。** 送信しないでください。

それからドラフトリンクを渡して、署名配置を見直してユーザーに尋ねて下さい
送信準備ができたら、こちらで確認します。

---

## フォールバック

DocuSignが利用できなくなったりブラウザフローがどのステップでも失敗した場合は、メールを経由して作成します。
接続されたメールコネクタ(GmailまたはMicrosoft 365)と、オファーレターが付いて、DocuSignに手動でアップロードするメモ。

**送信前にユーザーに草案を表示** フォールバックは承認を下げません
棒;それは同じゲートが別の方法に達したです。

パスがうまくいかないと、ディスクの`.docx`は完全な結果です。ルーティングがなかったと言う
ファイルが渡って、ファイルを渡る。

---

<details>
<summary>原文を開く</summary>

````text
# Routing the Offer Letter to DocuSign

Phase 6 only, and only when the user chose DocuSign in Phase 1.

Uses Claude in Chrome to drive the DocuSign UI, so the owner does not have to touch
DocuSign manually.

---

## The hard rule

**The envelope is saved as a draft and never sent.** Phase 6 does not advance past
"Save as draft" without the user explicitly confirming they have reviewed the envelope
and want it sent. An offer letter reaching a candidate before the owner has read it is
not recoverable.

---

## Why the browser and not the API

The DocuSign API will only accept a document from a template already in the account or
from a URL it can fetch without credentials. It does not accept file uploads. An offer
letter names a person and states their pay, so standing it up at a publicly reachable
address to satisfy the connector is not an option at any convenience.

The browser flow sidesteps this: the file is uploaded from the user's own logged-in
session, and nothing is ever published. That is why this phase is written as a UI flow.

---

## Browser flow

1. Navigate to `https://app.docusign.com`. The user should already be logged in. If a
   login screen appears, pause and ask them to log in, then continue.
2. Click **Start**, then **Send an Envelope**. Depending on the UI version this may be
   labelled **New** or **Use a Template**.
3. **Upload the offer letter.** Click "Upload Documents" and upload the
   `[Role]-Offer-Letter.docx` file created in Phase 5.
4. **Add the signer.** In Recipients, add the candidate as a signer with role "Signer".
   Ask for the candidate's name and email if not already provided.
5. **Add the sender as a CC recipient** if the user wants a copy. Ask if unsure.
6. **Set the subject line:** `Offer of Employment — [Role Title] at [Company Name]`
7. **Add a message.** A warm two-liner to the candidate by first name: pleased to extend
   the offer, review and sign when they can, questions welcome.
8. **Place signature fields.** On the document, place a Signature field and a Date Signed
   field on the candidate acceptance line at the bottom of the letter.
9. **Save as draft.** Do not send.

Then hand over the draft link and ask the user to review the signature placement and
confirm here when they are ready to send.

---

## Fallback

If DocuSign is unavailable or the browser flow fails at any step, draft an email via the
the connected mail connector (Gmail or Microsoft 365) with the offer letter attached and a note to upload it to DocuSign manually.

**Show the draft to the user before sending.** The fallback does not lower the approval
bar; it is the same gate reached a different way.

If neither path works, the `.docx` on disk is a complete outcome. Say the routing did not
happen and hand over the file.
````

</details>
