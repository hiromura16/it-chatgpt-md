# 署名を依頼する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/signature-request/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/signature-request/SKILL.md`

## 定義情報

- 登録名　`signature-request`
- 用途　e-signature のドキュメントの準備とルート — 署名前のチェックリストを実行し、署名順を設定し、実行のために送信します。 契約が確定され、署名する準備ができたら、送信前にエンベロープをセットアップするとき、またはシーケンシャルまたは並列署名者を検証するときに使用します。
- 引数の例　"<document or contract to send>"


# /signature-request -- E-Signature Routing

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

電子署名のための文書を用意 — 完全性を検証し、署名順を設定し、実行するためのルートを設定します。

**重要** : 法的ワークフローを補助するが、法律上のアドバイスを提供していない。署名のために送信する前に、文書の最終形式であることを確認する。

## 使い方

``````text
/signature-request $ の費用
``````

署名の準備:@$1

## 作業の流れ

### ステップ1:ドキュメントの受け入れ

任意の形式の文書を受け付けます。
- **ファイルのアップロード** : PDF, DOCX, PDF, DOCX, ドゥーカス, ドゥーカスゴルフクラブ (日本語)
- **URL** : ドキュメントへのリンク ~~cloud ストレージまたは ~~CLM
- **参考資料** 「昨日最終決定したアクメ株式会社MSA」

### ステップ2:事前署名チェックリスト

署名のルーティングの前に、次の確認を行います。

``````text
## 事前署名チェックリスト

- [ ] 書類は最終様式で合意書(開通の赤字なし)
- [ ] 出展・スケジュールは、全て添付
- [ ] 署名ブロックの正しい法的組織名
- [ ] 実行日は正しいか空白のまま
- [ ] 署名ブロックは、認定された署名者と一致します
- [ ] 必要な内部承認が取得されました
- [ ] 適切な相談窓口で文書を見直しました
``````

### ステップ3:署名の設定

情報収集の署名:
- **サインイン** : 誰が署名する必要がありますか? (名前、電子メール、タイトル)
- **署名の順序** : 順次、並列?
- **内部承認**: 相手のサインの前に承認する必要がありますか?
- **CC の受取人** : 実行された文書のコピーを受け取るべきか。

### ステップ4:署名のためのルート

**~~e-signature が接続されている場合:**
- 署名封筒/要求を作成する
- 署名フィールドと注文を設定する
- 必要な初期値や日付フィールドを追加
- 署名を送る

**接続されていない場合:**
- 署名の指示文書を生成します
- 湿式署名または手動の電子署名のためにフォーマットされた文書を提供して下さい
- コンタクト情報ですべての署名者をリストする

## 出力

``````text
## 署名依頼: [書類タイトル]

### ドキュメントの詳細は
- **種類** : [MSA/NDA/SOW/修正/等]
- **パーティ** : [Party A] と [Party B]
- **ページの先頭へ**: [X]

### 事前署名チェック: [パス/ ISSUES FOUND]
[送信前に注意が必要な問題をリスト]

### 署名構成
| 注文注文 | サインイン | 電子メール | 役割 |
|-------|--------|-------|------|
| 1 | [お名前] | 郵便番号 | [Party A 認証署名] |
| 2 | [お名前] | 郵便番号 | [Party B 認証署名] |

### CC の受精者
- [お名前] — [email]

### 状態
[署名/準備のため、最初に解決する/問題を解決するために発行を送る]

### 次の手順
- 【送信後期待するもの】
- [納期の予想]
- [X日以内に署名されていない場合、フォローアップ]
``````

## ヒント

1. **実体名を慎重にチェック** — 最も一般的な署名エラーは、法的組織名が間違っています。
2. **権限を検証** — 各サイダーが組織をバインドする権限があることを確認してください。
3. **コピーを保管する** — 実行されたコピーは、実行直後に~~cloudストレージまたは~~CLMにファイルされるべきです。

---

<details>
<summary>原文を開く</summary>

````text
---
name: signature-request
description: Prepare and route a document for e-signature — run a pre-signature checklist, configure signing order, and send for execution. Use when a contract is finalized and ready to sign, when verifying entity names, exhibits, and signature blocks before sending, or when setting up an envelope with sequential or parallel signers.
argument-hint: "<document or contract to send>"
---

# /signature-request -- E-Signature Routing

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Prepare a document for electronic signature — verify completeness, set signing order, and route for execution.

**Important**: This command assists with legal workflows but does not provide legal advice. Verify documents are in final form before sending for signature.

## Usage

```
/signature-request $ARGUMENTS
```

Prepare for signature: @$1

## Workflow

### Step 1: Accept the Document

Accept the document in any format:
- **File upload**: PDF, DOCX
- **URL**: Link to a document in ~~cloud storage or ~~CLM
- **Reference**: "The Acme Corp MSA we finalized yesterday"

### Step 2: Pre-Signature Checklist

Before routing for signature, verify:

```markdown
## Pre-Signature Checklist

- [ ] Document is in final, agreed form (no open redlines)
- [ ] All exhibits and schedules are attached
- [ ] Correct legal entity names on signature blocks
- [ ] Dates are correct or left blank for execution date
- [ ] Signature blocks match the authorized signers
- [ ] Any required internal approvals have been obtained
- [ ] Document has been reviewed by appropriate counsel
```

### Step 3: Configure Signing

Gather signing details:
- **Signers**: Who needs to sign? (names, emails, titles)
- **Signing order**: Sequential or parallel?
- **Internal approval**: Does anyone need to approve before the counterparty signs?
- **CC recipients**: Who should receive a copy of the executed document?

### Step 4: Route for Signature

**If ~~e-signature is connected:**
- Create the signature envelope/request
- Set signing fields and order
- Add any required initials or date fields
- Send for signature

**If not connected:**
- Generate a signing instruction document
- Provide the document formatted for wet signature or manual e-sign
- List all signers with contact information

## Output

```markdown
## Signature Request: [Document Title]

### Document Details
- **Type**: [MSA / NDA / SOW / Amendment / etc.]
- **Parties**: [Party A] and [Party B]
- **Pages**: [X]

### Pre-Signature Check: [PASS / ISSUES FOUND]
[List any issues that need attention before sending]

### Signing Configuration
| Order | Signer | Email | Role |
|-------|--------|-------|------|
| 1 | [Name] | [email] | [Party A Authorized Signatory] |
| 2 | [Name] | [email] | [Party B Authorized Signatory] |

### CC Recipients
- [Name] — [email]

### Status
[Sent for signature / Ready to send / Issues to resolve first]

### Next Steps
- [What to expect after sending]
- [Expected turnaround time]
- [Follow-up if not signed within X days]
```

## Tips

1. **Check entity names carefully** — The most common signing error is incorrect legal entity names.
2. **Verify authority** — Make sure each signer is authorized to bind their organization.
3. **Keep a copy** — Executed copies should be filed in ~~cloud storage or ~~CLM immediately after execution.
````

</details>
