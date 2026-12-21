# デプロイ前後の確認項目

[総合目次](../../../README.md) ｜ [ソフトウェア開発](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/deploy-checklist/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`engineering/skills/deploy-checklist/SKILL.md`

**識別子**　`deploy-checklist`  
**用途**　デプロイ前の確認表です。リリースの直前、データベース移行や機能フラグを伴う変更のデプロイ、本番反映前のCIと承認状況の確認、切り戻し条件の事前の文書化に使います。  
**引数**　[サービス名またはリリース名]

# /deploy-checklist

> 見慣れないプレースホルダーがあるときや、接続済みのツールを確認したいときは、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

リリースの準備が整っているかを確かめるために、デプロイ前の確認表を作成します。

## 使い方

```
/deploy-checklist $ARGUMENTS
```

## 出力

```markdown
## デプロイ確認表　[サービス／リリース]
**日付**　[日付] | **デプロイ担当者**　[氏名]

### デプロイ前
- [ ] CIですべてのテストが合格している
- [ ] コードのレビューと承認が済んでいる
- [ ] リリース対象に既知の重大なバグがない
- [ ] データベース移行のテストが済んでいる（該当時）
- [ ] 機能フラグの設定が済んでいる（該当時）
- [ ] 切り戻し計画を文書化した
- [ ] オンコール担当チームに連絡した

### デプロイ中
- [ ] ステージング環境にデプロイし、確認する
- [ ] スモークテストを実行する
- [ ] 本番にデプロイする（可能ならカナリアリリース）
- [ ] エラー率と遅延を15分間監視する
- [ ] 利用者の主要な操作が正しく機能するか確認する

### デプロイ後
- [ ] 指標が正常範囲にあることを確認する
- [ ] リリースノートや変更履歴を更新する
- [ ] 関係者へ通知する
- [ ] 関連するチケットを閉じる

### 切り戻しの判断条件
- エラー率が[X]％を超える
- 遅延の中央値（P50）が[X]ミリ秒を超える
- [利用者の重要な操作]が失敗する
```

## カスタマイズ

デプロイの内容を教えてください。回答に合わせて項目を調整します。

- 「機能フラグを使っています」→ フラグの確認手順を追加
- 「データベース移行を含みます」→ 移行に特有の確認項目を追加
- 「APIの互換性を損なう変更です」→ API利用者への通知手順を追加

## コネクターが使える場合

**ソース管理**（`~~source control`）を接続している場合

- リリース差分と変更一覧を取得します。
- すべてのPRが承認・マージ済みか確認します。

**CI/CD**（`~~CI/CD`）を接続している場合

- ビルドとテストの状況を自動で確認します。
- デプロイ前にパイプラインが成功していることを確かめます。

**監視**（`~~monitoring`）を接続している場合

- 現在の基準値から切り戻し判断用のしきい値をあらかじめ記入します。
- デプロイ後の指標監視を設定します。

## 依頼のコツ

1. **毎回デプロイ前に使う。** 定例作業でも確認表を使えば、うっかり忘れるのを防げます。
2. **一度調整したら再利用する。** 技術構成を教えていただければ、デプロイ手順を覚えます。
3. **切り戻し基準を含める。** デプロイを始める前に、どんなときに切り戻すかを決めてください。

---

<details>
<summary>原文を開く</summary>

````text
---
name: deploy-checklist
description: Pre-deployment verification checklist. Use when about to ship a release, deploying a change with database migrations or feature flags, verifying CI status and approvals before going to production, or documenting rollback triggers ahead of time.
argument-hint: "[service or release name]"
---

# /deploy-checklist

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a pre-deployment checklist to verify readiness before shipping.

## Usage

```
/deploy-checklist $ARGUMENTS
```

## Output

```markdown
## Deploy Checklist: [Service/Release]
**Date:** [Date] | **Deployer:** [Name]

### Pre-Deploy
- [ ] All tests passing in CI
- [ ] Code reviewed and approved
- [ ] No known critical bugs in release
- [ ] Database migrations tested (if applicable)
- [ ] Feature flags configured (if applicable)
- [ ] Rollback plan documented
- [ ] On-call team notified

### Deploy
- [ ] Deploy to staging and verify
- [ ] Run smoke tests
- [ ] Deploy to production (canary if available)
- [ ] Monitor error rates and latency for 15 min
- [ ] Verify key user flows

### Post-Deploy
- [ ] Confirm metrics are nominal
- [ ] Update release notes / changelog
- [ ] Notify stakeholders
- [ ] Close related tickets

### Rollback Triggers
- Error rate exceeds [X]%
- P50 latency exceeds [X]ms
- [Critical user flow] fails
```

## Customization

Tell me about your deploy and I'll customize the checklist:
- "We use feature flags" → adds flag verification steps
- "This includes a database migration" → adds migration-specific checks
- "This is a breaking API change" → adds consumer notification steps

## If Connectors Available

If **~~source control** is connected:
- Pull the release diff and list of changes
- Verify all PRs are approved and merged

If **~~CI/CD** is connected:
- Check build and test status automatically
- Verify pipeline is green before deploy

If **~~monitoring** is connected:
- Pre-fill rollback trigger thresholds from current baselines
- Set up post-deploy metric watch

## Tips

1. **Run before every deploy** — Even routine ones. Checklists prevent "I forgot to..."
2. **Customize once, reuse** — Tell me your stack and I'll remember your deploy process.
3. **Include rollback criteria** — Decide when to roll back before you deploy, not during.
````

</details>
