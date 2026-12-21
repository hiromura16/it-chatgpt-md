# 生命科学研究の案内

[総合目次](../README.md) ｜ [生命科学研究](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/README.md`

# バイオリサーチプラグイン

初期のライフサイエンスの研究開発を加速するために、非正規の研究ツールとデータベース(文学検索、ゲノム分析、ターゲット優先順位付け)に接続します。 [Cowork](https://claude.com/product/cowork)を使用して、またはClaudeコードに直接インストールします。

このプラグインは、11 MCP サーバーの統合と5つの分析スキルを1つのパッケージに統合し、ライフサイエンス研究者向けのパッケージを1つにまとめています。

## 含まれているもの

### MCP サーバー(データソースとツール)

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](CONNECTORS.md)を参照してください。

| プロバイダー | 主な機能 | Category/Placeholder |
|----------|-------------|---------------------|
| 米国国立医学図書館 | 生物医学文献と研究論文を検索 | `~~literature` |
| deepsense.ai | BIORxivとmedRxivからアクセスのプリプリント | `~~literature` |
| アナリシス | 人工知能による研究と、同人レビュー研究の合成 | `~~literature` |
| ジョン・ワイリー&ソンズ | 学術研究・出版物へのアクセス | `~~journal access` |
| セージバイオネットワークス | 共同研究データ管理 | `~~data repository` |
| deepsense.ai | バイオアクティブドラッグのような化合物データベース | `~~chemical database` |
| OpenTargets | 医薬品ターゲットの発見と優先順位付け | `~~drug targets` |
| deepsense.ai | NIH/NLM 臨床試験レジストリ | `~~clinical trials` |
| BioRender | 科学イラスト制作 | `~~scientific illustration` |
| オイキン | 生物学のためのAI — 神秘と創薬の発見 | `~~AI research` |
| Benchling\* | ラボデータ管理プラットフォーム | `~~lab platform` |

### バイナリ MCP サーバー

これらは、別のバイナリのダウンロードが必要です。

- **10Xゲノム txg-mcp** ( `~~genomics platform` ) — クラウド解析データとワークフロー ( [GitHub](https://github.com/10XGenomics/txg-mcp/releases) )
- **ToolUniverse** ( `~~tool database` ) — ハーバード・ミームス( [GitHub](https://github.com/mims-harvard/ToolUniverse/releases) )の科学的発見のためのAIツール

### スキル(分析ワークフロー)

#### 単セルRNAQC
最適な慣行を追って、scRNA-seqデータを自動制御。MADベースのフィルタリングと包括的な可視化で `.h5ad` および `.h5` ファイルをサポートします。

#### scvi-tools
単一セルオミクス用のディープラーニングツールキット。scVI、scanci、TotalVI、 PeakVI、MultiVI、DestVI、veloVI、およびsysVIモデルを統合、バッチ補正、ラベル転送、マルチモーダル解析にカバーします。

#### Nextflow パイプライン
ローカルまたはパブリックGEO/SRAシーケンシングデータでnfコアバイオインフォマティクスパイプラインを実行します。
- **ナガサック** — 遺伝子発現と差分表現
- **サールク** — ガームラインとソマティック・バリアント(WGS/WES)
- **スタッフ** — クロマチンアクセシビリティ解析

#### 楽器データからアオトロペ
ラボ機器の出力ファイル(PDF、CSV、Excel、TXT)をAtotrope Simple Model(ASM)形式に変換します。 セルカウンター、分光度計、プレートリーダー、qPCR、およびクロマトグラフィーシステムを含む40以上の機器タイプをサポートします。

#### 科学的問題選択
フィッシュバッハとウォルシュのフレームワークに基づく研究問題選択のための系統的フレームワーク。9つのスキルが含ま アイデア、リスク評価、最適化、意思決定の木、広告計画、および合成。

## はじめに

``````text
# プラグインをインストール
/install anthropics/knowledge-work-plugins bio-research

# 利用可能なツールを見るために、スタートコマンドを実行します
/start
``````

## 共通のワークフロー

**文学レビュー**
おすすめ商品 ~~literature 紙のデータベース、全文を通るアクセス ~~journal アクセスして、図を一緒に作成 ~~scientific イラスト

**単一セル解析**
QCをscRNA-seqデータで実行し、スキャビツールを使用して統合、バッチ補正、およびセルタイプのアノテーションを行います。

**パイプラインシーケンス**
GEO/SRA からパブリックデータをダウンロードし、nf-core パイプライン(RNA-seq、var variant 呼び出し、ATAC-seq)を実行し、出力を検証します。

**医薬品の発見**
おすすめ商品 ~~chemical 生物活性化合物のデータベース、使用 ~~drug ターゲット優先順位付け、臨床試験データの見直しを目的とするデータベース

**リサーチ戦略**
新たなアイデアを投げ、スタックしたプロジェクトをトラブルシューティングしたり、科学的な問題選択フレームワークを使用して戦略的決定を評価する。

## ライセンス

スキルは Apache 2.0 でライセンスされています。MCP サーバーはそれぞれの著者によって提供されます。個々のサーバーのドキュメントは、条件ごとに参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Bio-Research Plugin

Connect to preclinical research tools and databases (literature search, genomics analysis, target prioritization) to accelerate early-stage life sciences R&D. Use with [Cowork](https://claude.com/product/cowork) or install directly in Claude Code.

This plugin consolidates 11 MCP server integrations and 5 analysis skills into a single package for life science researchers.

## What's Included

### MCP Servers (Data Sources & Tools)

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

| Provider | What It Does | Category/Placeholder |
|----------|-------------|---------------------|
| U.S. National Library of Medicine | Search biomedical literature and research articles | `~~literature` |
| deepsense.ai | Access preprints from bioRxiv and medRxiv | `~~literature` |
| Consensus | AI-powered search and synthesis of peer-reviewed research | `~~literature` |
| John Wiley & Sons | Access academic research and publications | `~~journal access` |
| Sage Bionetworks | Collaborative research data management | `~~data repository` |
| deepsense.ai | Bioactive drug-like compound database | `~~chemical database` |
| OpenTargets | Drug target discovery and prioritization | `~~drug targets` |
| deepsense.ai | NIH/NLM clinical trial registry | `~~clinical trials` |
| BioRender | Scientific illustration creation | `~~scientific illustration` |
| Owkin | AI for biology — histopathology and drug discovery | `~~AI research` |
| Benchling\* | Lab data management platform | `~~lab platform` |

### Optional Binary MCP Servers

These require a separate binary download:

- **10X Genomics txg-mcp** (`~~genomics platform`) — Cloud analysis data and workflows ([GitHub](https://github.com/10XGenomics/txg-mcp/releases))
- **ToolUniverse** (`~~tool database`) — AI tools for scientific discovery from Harvard MIMS ([GitHub](https://github.com/mims-harvard/ToolUniverse/releases))

### Skills (Analysis Workflows)

#### Single-Cell RNA QC
Automated quality control for scRNA-seq data following scverse best practices. Supports `.h5ad` and `.h5` files with MAD-based filtering and comprehensive visualizations.

#### scvi-tools
Deep learning toolkit for single-cell omics. Covers scVI, scANVI, totalVI, PeakVI, MultiVI, DestVI, veloVI, and sysVI models for integration, batch correction, label transfer, and multi-modal analysis.

#### Nextflow Pipelines
Run nf-core bioinformatics pipelines on local or public GEO/SRA sequencing data:
- **rnaseq** — Gene expression and differential expression
- **sarek** — Germline and somatic variant calling (WGS/WES)
- **atacseq** — Chromatin accessibility analysis

#### Instrument Data to Allotrope
Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) format. Supports 40+ instrument types including cell counters, spectrophotometers, plate readers, qPCR, and chromatography systems.

#### Scientific Problem Selection
Systematic framework for research problem selection based on Fischbach & Walsh's framework. Includes 9 skills covering ideation, risk assessment, optimization, decision trees, adversity planning, and synthesis.

## Getting Started

```bash
# Install the plugin
/install anthropics/knowledge-work-plugins bio-research

# Run the start command to see available tools
/start
```

## Common Workflows

**Literature Review**
Search ~~literature database for papers, access full-text through ~~journal access, and create figures with ~~scientific illustration.

**Single-Cell Analysis**
Run QC on scRNA-seq data, then use scvi-tools for integration, batch correction, and cell type annotation.

**Sequencing Pipeline**
Download public data from GEO/SRA, run nf-core pipelines (RNA-seq, variant calling, ATAC-seq), and verify outputs.

**Drug Discovery**
Search ~~chemical database for bioactive compounds, use ~~drug target database for target prioritization, and review clinical trial data.

**Research Strategy**
Pitch a new idea, troubleshoot a stuck project, or evaluate strategic decisions using the scientific problem selection framework.

## License

Skills are licensed under Apache 2.0. MCP servers are provided by their respective authors — see individual server documentation for terms.
````

</details>
