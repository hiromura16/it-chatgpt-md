# プラグインの登録一覧

[総合目次](../../../README.md) ｜ [ブランドの表現方針](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/.claude-plugin/marketplace.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/.claude-plugin/marketplace.json`

設定の項目名・ID・接続先は原文で確認できます。

- `metadata.description`　エンタープライズプラットフォームでブランド素材を発見し、LM-readyガイドラインを生成し、AIコンテンツにブランドボイスを強制
- `plugins[0].description`　エンタープライズプラットフォームでブランド素材を発見し、LM-readyガイドラインを生成し、AIコンテンツにブランドボイスを強制

---

## 原文

````text
{
  "name": "brand-voice",
  "owner": {
    "name": "TribeAI"
  },
  "metadata": {
    "description": "Discover brand materials across enterprise platforms, generate LLM-ready guidelines, and enforce brand voice on AI content",
    "version": "1.0.0",
    "pluginRoot": "."
  },
  "plugins": [
    {
      "name": "brand-voice",
      "source": ".",
      "description": "Discover brand materials across enterprise platforms, generate LLM-ready guidelines, and enforce brand voice on AI content",
      "version": "1.0.0",
      "keywords": ["brand-voice", "sales", "marketing", "content-creation", "guidelines", "discovery", "enterprise"]
    }
  ]
}
````
