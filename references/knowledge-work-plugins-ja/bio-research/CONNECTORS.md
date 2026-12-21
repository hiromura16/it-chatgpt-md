# 接続先と利用できる機能

[総合目次](../README.md) ｜ [生命科学研究](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/CONNECTORS.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/CONNECTORS.md`

# 接続先

## ツールの参照が機能する方法

プラグインファイルは、ユーザーがそのカテゴリに接続するツールのプレースホルダーとして `~~category`を使用します。例えば、 `~~literature`は、MCP サーバーで PubMed、bioRxiv、または他の文献ソースを意味します。

プラグインは **tool-agnostic** です。特定の製品ではなく、カテゴリ(文学、臨床試験、化学データベースなど)の面でワークフローを記述します。 `.mcp.json` 特定の MCP サーバーを事前構成しますが、そのカテゴリの MCP サーバーが機能します。

## このプラグインのコネクタ

| 分類 | プレースホルダー | サーバを含む | その他のオプション |
|----------|-------------|-----------------|---------------|
| 文学 | `~~literature` | PubMed, bioRxiv, Consensus | Google の学者、セマンティックスカラー |
| 科学イラスト | `~~scientific illustration` | BioRender | — |
| 臨床試験 | `~~clinical trials` | ClinicalTrials.gov | EUの臨床試験登録 |
| 化学データベース | `~~chemical database` | ChEMBL | パブケム、ドラッグバンク |
| 医薬品ターゲット | `~~drug targets` | 公募対象 | ユニプロット、ストリング |
| データリポジトリ | `~~data repository` | シンプセ | Zenodo, Dryad, Figshare |
| ジャーナルアクセス | `~~journal access` | ウィリー・スカラー・ゲートウェイ | エルシーバー、スプリングナー自然 |
| AI研究 | `~~AI research` | オイキン | — |
| ラボプラットフォーム | `~~lab platform` | Benchling\* | — |

\* プレースホルダー — MCP URL はまだ設定されていません

---

<details>
<summary>原文を開く</summary>

````text
# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~literature` might mean PubMed, bioRxiv, or any other literature source with an MCP server.

Plugins are **tool-agnostic** — they describe workflows in terms of categories (literature, clinical trials, chemical database, etc.) rather than specific products. The `.mcp.json` pre-configures specific MCP servers, but any MCP server in that category works.

## Connectors for this plugin

| Category | Placeholder | Included servers | Other options |
|----------|-------------|-----------------|---------------|
| Literature | `~~literature` | PubMed, bioRxiv, Consensus | Google Scholar, Semantic Scholar |
| Scientific illustration | `~~scientific illustration` | BioRender | — |
| Clinical trials | `~~clinical trials` | ClinicalTrials.gov | EU Clinical Trials Register |
| Chemical database | `~~chemical database` | ChEMBL | PubChem, DrugBank |
| Drug targets | `~~drug targets` | Open Targets | UniProt, STRING |
| Data repository | `~~data repository` | Synapse | Zenodo, Dryad, Figshare |
| Journal access | `~~journal access` | Wiley Scholar Gateway | Elsevier, Springer Nature |
| AI research | `~~AI research` | Owkin | — |
| Lab platform | `~~lab platform` | Benchling\* | — |

\* Placeholder — MCP URL not yet configured
````

</details>
