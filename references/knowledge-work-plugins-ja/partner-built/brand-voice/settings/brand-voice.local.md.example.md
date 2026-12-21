# ブランドボイスプラグインの設定

[総合目次](../../../README.md) ｜ [ブランドの表現方針](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/brand-voice/settings/brand-voice.local.md.example)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/brand-voice/settings/brand-voice.local.md.example`

## 定義情報

# ブランドボイスプラグインの設定
# このファイルを.claude/brand-voice.local.mdにコピーし、値を入力してください。
# 必須フィールド: company_name . 他のすべてのフィールドは、センシブルなデフォルトでオプションです。
company_name : "" 必須
プラットフォーム:
  ノクション: 真
  confluence: 偽り
  google-drive: 偽
  box: 偽
  microsoft-365: 偽
  figma: 偽
  ng: 偽
  グラノーラ:偽
  slack: 偽
発見:
  詳細情報: 標準 # 標準 | 深い
  マックスソース: 15
執行:
  厳格性:バランスの取れた # 厳密 | バランスのとれた | 柔軟
  常に説明: true
オープンソース:
  シェア・アット・チーム:偽

# ブランドコンテキスト

## 社名:
【御社様】

## 既知のブランド材料
- ノクション: [ブランドワークスペースやページへのリンク]
- 空間名やURLのコンフルエンススペース:
- Googleドライブフォルダ: [URL]
- ボックスフォルダ: [URL]
- シェアポイントサイト: [URL]
- フィグマブランドキット:[URL]
- ゴンコールライブラリ: [filter または tag name]
- グラノーラ会議: [検索クエリやタグ名]
- Slackチャンネル: [#brand, #marketing, またはその他の関連チャネル]

## 追加コンテキスト
[プラグインが知っておくべきブランドについて、他のコンテキストも同様に—ターゲットオーディエンス、業界、競争力のある風景、最近のブランド変更など]

---

<details>
<summary>原文を開く</summary>

````text
---
# Brand Voice Plugin Settings
# Copy this file to .claude/brand-voice.local.md and fill in your values.
# Required fields: company_name. All other fields are optional with sensible defaults.
company_name: ""          # required
platforms:
  notion: true
  confluence: false
  google-drive: false
  box: false
  microsoft-365: false
  figma: false
  gong: false
  granola: false
  slack: false
discovery:
  search-depth: standard    # standard | deep
  max-sources: 15
enforcement:
  strictness: balanced      # strict | balanced | flexible
  always-explain: true
open-questions:
  share-with-team: false
---
# Brand Context

## Company Name
[Your company]

## Known Brand Materials
- Notion: [URL to brand workspace or page]
- Confluence space: [space name or URL]
- Google Drive folder: [URL]
- Box folder: [URL]
- SharePoint site: [URL]
- Figma brand kit: [URL]
- Gong call library: [filter or tag name]
- Granola meetings: [search query or tag name]
- Slack channels: [#brand, #marketing, or other relevant channels]

## Additional Context
[Any other context about your brand that the plugin should know — target audience, industry, competitive landscape, recent brand changes, etc.]
````

</details>
