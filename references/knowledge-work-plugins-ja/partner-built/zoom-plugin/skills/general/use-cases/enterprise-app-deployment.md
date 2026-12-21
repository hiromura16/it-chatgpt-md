# エンタープライズアプリの展開(アカウントワイドインストール/承認)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/enterprise-app-deployment.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/enterprise-app-deployment.md`

# エンタープライズアプリの展開(アカウントワイドインストール/承認)

フォーラムクラスターの高周波質問:

- 「アプリを社内全体にデプロイする方法」
- 「他のユーザーが自分のアプリを使うようにするにはどうすればよいですか?」
- 「管理者のみが使えばよいの?」

## 必要なスキル

| 注文注文 | スキル | 目的 |
|------:|------|---------|
| 1 | **zoom-general** | マーケットプレイスの展開/承認コンセプトを理解する |
| 2 | **zoom-rest-api** (オプション) | 管理者タスクを自動化(サポートされる場所) |

## アップフロントを宣言するべきこと

- 社内アプリ(単一アカウント)やパブリックマーケットプレースアプリですか?
- 顧客が望むことをします:
  - 管理者事前承認 + ユーザーインストール?
  - 口座レベルのインストール?
  - 特定のユーザー/グループにインストールを制限する?

## 一般的な修正パターン

- 適切なオーディエンスにアプリが構成され、フローをインストールしていることを確認してください。
- スコープが変更された場合、必要なスコープが承認され、ユーザーが再構成されることを確認してください。
- ユーザーがブロックされている場合は、アカウント管理者のマーケットプレースポリシーを確認してください。

## リンク集

- `marketplace-publishing.md`
- `../references/marketplace.md`

---

<details>
<summary>原文を開く</summary>

````text
# Enterprise App Deployment (Account-Wide Install / Approval)

High-frequency questions in the forum clusters:

- "How do I deploy an app to an entire company?"
- "How do I allow other users to use my app?"
- "Why can only the admin use it?"

## Skills Needed

| Order | Skill | Purpose |
|------:|------|---------|
| 1 | **zoom-general** | Understand Marketplace deployment/approval concepts |
| 2 | **zoom-rest-api** (optional) | Automate admin tasks (where supported) |

## What To Clarify Upfront

- Is this an internal app (single account) or public Marketplace app?
- Does the customer want:
  - admin pre-approval + user install?
  - account-level installation?
  - restricting installs to specific users/groups?

## Common Fix Patterns

- Ensure the app is configured for the right audience and install flow.
- Ensure required scopes are approved and users re-consented if scopes changed.
- If users are blocked, check account admin Marketplace policies.

## Links

- `marketplace-publishing.md`
- `../references/marketplace.md`

````

</details>
