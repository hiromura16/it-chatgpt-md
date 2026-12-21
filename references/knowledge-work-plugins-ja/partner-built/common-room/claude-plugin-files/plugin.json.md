# プラグインの定義

[総合目次](../../../README.md) ｜ [Common Roomによる顧客調査](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/.claude-plugin/plugin.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/.claude-plugin/plugin.json`

設定の項目名・ID・接続先は原文で確認できます。

- `description`　購入者の知能を直接Claude内へ埋め込むと、その上で行動します。 研究アカウントと連絡先、表面購入シグナル、および活動履歴を閲覧 - 自然言語を通してすべて。 業界、規模、技術スタック、または場所によってネットニュー企業の見込み客リストを作成。 セグメント、ロール、リードスコア、またはウェブサイト訪問による連絡先をフィルタリングおよびソートします。 順序やキャンペーンで連絡先をエンロールし、リストを呼び出すか、CRMにエクスポートするか、連絡先の連絡先をすべて確認します。 チームの活動に関するレポートを投稿し、パイプラインに結びます。 その結果は、実際のコンテキスト、実際の優先順位付け、およびCRMフィールド、スコア、エンリッチメント、シグナルから直接実質的な収益機会に組み込まれています。そのため、実際にアカウントで何が起こっているのかを常に把握できます。 アウトリーチとCRMのアクションは、ワークスペース管理者がそれらを可能にした後にのみ実行されます, そして、Claudeは、各々の前に尋ねます.
- `author.name`　共用室

---

## 原文

````text
{
  "name": "common-room",
  "version": "1.1.4",
  "description": "Embed complete buyer intelligence directly within Claude, and act on it. Research accounts and contacts, surface buying signals, and browse activity history - all through natural language. Build prospect lists of net-new companies by industry, size, tech stack, or location. Filter and sort contacts by segment, role, lead score, or website visits. Enroll contacts in sequences or campaigns, add them to call lists, or export them to your CRM, then check the result for every contact. Report on your team's activity and tie it to pipeline. Every result is grounded in real context, real prioritization, and real revenue opportunity directly from your CRM fields, scores, enrichment, and signals - so you always know what's actually happening in your accounts. Outreach and CRM actions run only after a workspace admin allows them, and Claude asks before each one.",
  "privacyPolicyUrl": "https://www.commonroom.io/privacy-policy/",
  "icon": "./.claude-plugin/icon.png",
  "author": {
    "name": "Common Room"
  },
  "keywords": ["common-room", "sales", "gtm", "account-research", "prospecting", "outreach", "sequences", "champions", "analytics", "attribution"]
}
````
