# 取引先を確認する

[総合目次](../../../README.md) ｜ [法務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/legal/skills/vendor-check/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`legal/skills/vendor-check/SKILL.md`

## 定義情報

- 登録名　`vendor-check`
- 用途　既存の契約のステータスを、CLM、CRM、メール、ドキュメントストレージ、ギャップ分析と今後の期限に渡ってベンダーにチェックします。署名されたものや欠落(MSA、DPA、SOW)の統合ビューが必要な場合、またはexpirationsやsurviving義務のアプローチをチェックするときに、ベンダーをオンボーディングまたは更新するときに使用します。
- 引数の例　「[ベンダー名]」


# /vendor-check -- Vendor Agreement Status

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

既存の契約のステータスを、接続されているすべてのシステムにベンダーにチェックします。 法的関係の統合ビューを提供します。

**重要** : 法的ワークフローを補助するが、法的アドバイスを提供していません。 契約状況レポートは、資格のある法律の専門家によって元の文書に対して検証する必要があります。

## 招聘人数

``````text
/vendor-check [ベンダー名]
``````

ベンダー名が提供されていない場合は、どのベンダーがチェックするのかを指定するためにユーザーをプロンプトで指定します。

## 作業の流れ

### ステップ1:ベンダーを特定する

ユーザからベンダー名を受け付けます。一般的なバリエーションを扱います:
- 正式名称と商号(例:「アルファベット」)、及び「Google」
- 略称(AWS、Amazon Web Servicesなど)
- 親・子会社関係

ベンダー名があいまいかどうかを明確にするためにユーザーに尋ねます。

### ステップ2:接続されたシステムを検索する

利用可能なすべての接続システム全体でベンダーを検索し、優先順位を挙げます。

#### CLM(ライフサイクル管理を受託) -- 接続済みの場合
ベンダーを含むすべての契約を検索:
- 活動的な合意
- 契約期限が3年以内に
- 交渉または署名の締結に関する協定
- 修正とaddenda

#### CRM - 接続されている場合
ベンダー/アカウントレコードを検索:
- 口座のステータスと関係タイプ
- 関連する機会や取引
- ベンダーの法的/契約チームのための連絡先情報

#### 電子メール -- 接続されたら
最近の対応について:
- 契約関連メール(6か月前)
- NDA または合意の添付ファイル
- 交渉の糸

#### ドキュメント(例:Box、Egnyte、SharePoint) -- 接続済みの場合
探す:
- 契約締結
- 改行と草案
- デューデリジェンス材料

#### チャット(例:Slack、チーム) -- 接続している場合
最近のコメントを検索:
- ベンダーの契約要求
- ベンダーに関する法的質問
- 関連するチームディスカッション(過去3ヶ月)

### ステップ3:合意の遵守状況

それぞれの合意について、報告する:

| 項目 | 詳細 |
|-------|---------|
| **契約タイプ** | NDA、MSA、SOW、DPA、SLA、ライセンス契約など |
| **状態** | アクティブ、期限切れ、交渉、保留署名 |
| **有効期間** | 契約開始時 |
| **有効期限** | 期限切れや更新が切れるとき |
| **自動更新** | 更新期間と通知期間のYes/No、 |
| **主要条件** | 責任キャップ、法令の遵守、終了規定 |
| **改正** | ファイルの修正またはaddenda |

### ステップ4:ギャップ分析

契約が存在し、何が欠落しているかを識別します。

``````text
## 合意の適用範囲

[CHECK] NDA -- [ステータス]
[CHECK/MISSING] MSA -- [ステータスまたは未発見]
[CHECK/MISSING] DPA -- [ステータスまたは未発見]
[CHECK/MISSING] ソーイング(s) -- [status or "not found"]
[CHECK/MISSING] SLA -- [ステータスまたは未発見]
[CHECK/MISSING] 保険証 -- [ステータスまたは未発見]
``````

関係タイプに基づいて必要なギャップをフラグします(例えば、MSAがなければDPAとベンダーが個人データを処理する場合)。

### ステップ5:レポートを生成する

連結報告書の出力:

``````text
## ベンダー契約状況: [ベンダー名]

**日 時 分** : [today's date]
**ソースチェック** : [検索したシステムのリスト]
**出典未使用** : [接続されていないシステムのリスト]

## 関係の概観

**ベンダー** : [完全な法的名]
**関係のタイプ**: [vendor/partner/customer/etc.]
**CRMステータス** : [利用可能な場合]

## 契約概要

### [同意タイプ1] -- [ステータス]
- **有効期間** : [日付]
- **エクスプレッション** : [日付] ([自動更新/自動更新しない])
- **主要条件** : [材料用語の用語集]
- **所在地:東京都** : [実行されたコピーが保存される場所]

### [ご挨拶タイプ2] -- [ステータス]
[その他]

## ギャップ分析

【場所と、必要なもの】

## 今後の行動

- 【有効期限や更新期限に近づいても良い】
- [必須 同意しないで所定の場所]
- 【必要とされる内容の修正・更新】

## 補足

[メール/チャット検索から関連コンテキストがすべて利用可能]
``````

### ステップ6: 不足しているソースを処理する

MCP 経由でキーシステムが接続されていない場合:

- **なし CLM** : CLMが接続されていないことに注意しましょう。CLMを手動で確認するのをおすすめします。他のシステムで見つかったことを報告してください。
- **なしCRM** : CRMのコンテキストをスキップします。ギャップに注意して下さい。
- **電子メールなし** : 電子メールが検索されていないことに注意して下さい。 「[ベンダー名] 契約」または「[ベンダー名] NDA」のメールをユーザ検索するを提案します。
- **書類の発行** : ドキュメントの保存が検索されていないことに注意して下さい。

常に、ソースがチェックされた状態を明らかにし、そうでなかったので、ユーザーはレポートの完全性を知っています。

## 補足

- 接続されたシステムに合意が見つからない場合、合意が他の場所で保存されている場合は、明確かつユーザーに尋ねる報告
- ベンダーグループ(複数の子会社を持つベンダーなど)の場合、特定の団体やグループ全体をチェックしたいかどうかを尋ねます。
- 期限が切れる契約をフラグしますが、それでも存続の義務(機密性、免責など)を持っているかもしれません。
- 契約が満了に近づいている場合(90日以内に)、この目立つことを強調表示

---

<details>
<summary>原文を開く</summary>

````text
---
name: vendor-check
description: Check the status of existing agreements with a vendor across all connected systems — CLM, CRM, email, and document storage — with gap analysis and upcoming deadlines. Use when onboarding or renewing a vendor, when you need a consolidated view of what's signed and what's missing (MSA, DPA, SOW), or when checking for approaching expirations and surviving obligations.
argument-hint: "[vendor name]"
---

# /vendor-check -- Vendor Agreement Status

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Check the status of existing agreements with a vendor across all connected systems. Provides a consolidated view of the legal relationship.

**Important**: This command assists with legal workflows but does not provide legal advice. Agreement status reports should be verified against original documents by qualified legal professionals.

## Invocation

```
/vendor-check [vendor name]
```

If no vendor name is provided, prompt the user to specify which vendor to check.

## Workflow

### Step 1: Identify the Vendor

Accept the vendor name from the user. Handle common variations:
- Full legal name vs. trade name (e.g., "Alphabet Inc." vs. "Google")
- Abbreviations (e.g., "AWS" vs. "Amazon Web Services")
- Parent/subsidiary relationships

Ask the user to clarify if the vendor name is ambiguous.

### Step 2: Search Connected Systems

Search for the vendor across all available connected systems, in priority order:

#### CLM (Contract Lifecycle Management) -- If Connected
Search for all contracts involving the vendor:
- Active agreements
- Expired agreements (last 3 years)
- Agreements in negotiation or pending signature
- Amendments and addenda

#### CRM -- If Connected
Search for the vendor/account record:
- Account status and relationship type
- Associated opportunities or deals
- Contact information for vendor's legal/contracts team

#### Email -- If Connected
Search for recent relevant correspondence:
- Contract-related emails (last 6 months)
- NDA or agreement attachments
- Negotiation threads

#### Documents (e.g., Box, Egnyte, SharePoint) -- If Connected
Search for:
- Executed agreements
- Redlines and drafts
- Due diligence materials

#### Chat (e.g., Slack, Teams) -- If Connected
Search for recent mentions:
- Contract requests involving this vendor
- Legal questions about the vendor
- Relevant team discussions (last 3 months)

### Step 3: Compile Agreement Status

For each agreement found, report:

| Field | Details |
|-------|---------|
| **Agreement Type** | NDA, MSA, SOW, DPA, SLA, License Agreement, etc. |
| **Status** | Active, Expired, In Negotiation, Pending Signature |
| **Effective Date** | When the agreement started |
| **Expiration Date** | When it expires or renews |
| **Auto-Renewal** | Yes/No, with renewal term and notice period |
| **Key Terms** | Liability cap, governing law, termination provisions |
| **Amendments** | Any amendments or addenda on file |

### Step 4: Gap Analysis

Identify what agreements exist and what might be missing:

```
## Agreement Coverage

[CHECK] NDA -- [status]
[CHECK/MISSING] MSA -- [status or "Not found"]
[CHECK/MISSING] DPA -- [status or "Not found"]
[CHECK/MISSING] SOW(s) -- [status or "Not found"]
[CHECK/MISSING] SLA -- [status or "Not found"]
[CHECK/MISSING] Insurance Certificate -- [status or "Not found"]
```

Flag any gaps that may be needed based on the relationship type (e.g., if there is an MSA but no DPA and the vendor handles personal data).

### Step 5: Generate Report

Output a consolidated report:

```
## Vendor Agreement Status: [Vendor Name]

**Search Date**: [today's date]
**Sources Checked**: [list of systems searched]
**Sources Unavailable**: [list of systems not connected, if any]

## Relationship Overview

**Vendor**: [full legal name]
**Relationship Type**: [vendor/partner/customer/etc.]
**CRM Status**: [if available]

## Agreement Summary

### [Agreement Type 1] -- [Status]
- **Effective**: [date]
- **Expires**: [date] ([auto-renews / does not auto-renew])
- **Key Terms**: [summary of material terms]
- **Location**: [where the executed copy is stored]

### [Agreement Type 2] -- [Status]
[etc.]

## Gap Analysis

[What's in place vs. what may be needed]

## Upcoming Actions

- [Any approaching expirations or renewal deadlines]
- [Required agreements not yet in place]
- [Amendments or updates that may be needed]

## Notes

[Any relevant context from email/chat searches]
```

### Step 6: Handle Missing Sources

If key systems are not connected via MCP:

- **No CLM**: Note that no CLM is connected. Suggest the user check their CLM manually. Report what was found in other systems.
- **No CRM**: Skip CRM context. Note the gap.
- **No Email**: Note that email was not searched. Suggest the user search their email for "[vendor name] agreement" or "[vendor name] NDA".
- **No Documents**: Note that document storage was not searched.

Always clearly state which sources were checked and which were not, so the user knows the completeness of the report.

## Notes

- If no agreements are found in any connected system, report that clearly and ask the user if they have agreements stored elsewhere
- For vendor groups (e.g., a vendor with multiple subsidiaries), ask whether the user wants to check a specific entity or the entire group
- Flag any agreements that are expired but may still have surviving obligations (confidentiality, indemnification, etc.)
- If an agreement is approaching expiration (within 90 days), highlight this prominently
````

</details>
