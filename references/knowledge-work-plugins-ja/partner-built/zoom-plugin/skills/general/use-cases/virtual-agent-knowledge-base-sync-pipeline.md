# バーチャルエージェントの知識ベース同期パイプライン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/virtual-agent-knowledge-base-sync-pipeline.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/virtual-agent-knowledge-base-sync-pipeline.md`

# バーチャルエージェントの知識ベース同期パイプライン

知識コンテンツがZoom外に住んでいるときにこのフローを使用し、仮想エージェントの応答のために同期し続ける必要があります。

## 使用する場面

- ソースの計算 KB は別の CMS にあります。
- コンテンツ構造ではWebだけでは同期できません。
- 繰り返し可能な摂取量と更新自動化が必要です。

## スキルチェーン

1. [virtual-agent](../../virtual-agent/SKILL.ja.md)
2. [zoom-rest-api](../../rest-api/SKILL.ja.md)
3. [zoom-oauth](../../oauth/SKILL.ja.md)

## 典型的な流れ

1. 同期モードを決定: sitemap/link-discovery/manual URL とカスタム API コネクタ。
2. S2S OAuth アプリと必要なスコープを設定します。
3. 外部ソースからコンテンツをプルし、KBの記事スキーマに変換します。
4. バーチャルエージェントの知識ベースに記事、タグ、カテゴリをアップサートします。
5. 階段エントリの調整と同期エラーを監視します。
6. リリースの10年を同期させる。

## 参考資料

- [バーチャルエージェント環境変数](../../virtual-agent/references/environment-variables.md)
- [バーチャルエージェントのトラブルシューティング](../../virtual-agent/troubleshooting/common-drift-and-breaks.md)
- [REST API スキル](../../rest-api/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
# Virtual Agent Knowledge Base Sync Pipeline

Use this flow when knowledge content lives outside Zoom and must stay synchronized for Virtual Agent responses.

## When to Use

- Your source-of-truth KB is in another CMS.
- Web sync alone is not enough for your content structure.
- You need repeatable ingestion and update automation.

## Skill Chain

1. [virtual-agent](../../virtual-agent/SKILL.md)
2. [zoom-rest-api](../../rest-api/SKILL.md)
3. [zoom-oauth](../../oauth/SKILL.md)

## Typical Flow

1. Decide sync mode: sitemap/link-discovery/manual URLs vs custom API connector.
2. Configure S2S OAuth app and required scopes.
3. Pull content from external source and transform to KB article schema.
4. Upsert articles, tags, and categories into Virtual Agent knowledge base.
5. Reconcile stale entries and monitor sync errors.
6. Re-run sync on release cadence.

## References

- [Virtual Agent Environment Variables](../../virtual-agent/references/environment-variables.md)
- [Virtual Agent Troubleshooting](../../virtual-agent/troubleshooting/common-drift-and-breaks.md)
- [REST API Skill](../../rest-api/SKILL.md)
````

</details>
