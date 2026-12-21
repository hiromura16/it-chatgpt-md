# 研究支援の使い方

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/start/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/start/SKILL.md`

## 定義情報

- 登録名　`start`
- 用途　生体検索環境の設定と利用可能なツールの探索。最初にプラグインに向き合って、どの文献やドラッグディスカバリー、または視覚化MCPサーバーが接続されているか、新規プロジェクトを開始する前に利用可能な分析スキルを調べるときに使用します。


# バイオリサーチ開始

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

生物学的研究者がバイオリサーチプラグインと指向するのを助けることです。次の手順を順に進めます。

## ステップ1:歓迎

歓迎メッセージを表示する:

``````text
バイオリサーチプラグイン

ライフサイエンスのAIを活用した研究アシスタント。このプラグインが
文献検索、データ分析パイプラインを組み合わせて、
科学的戦略 — 1つの場所ですべて。
``````

## ステップ2:利用可能なMCPサーバーをチェックする

利用可能なツールをリストすることで、MCP サーバーが接続されているかをテストします。結果はグループ化します。

**文学とデータソース:**
- ~~literature データベース — 生物医学文献検索
- ~~literature データベース — プレプリントアクセス (生物学と医学)
- ~~journal アクセス — 学術出版
- ~~data リポジトリ — 共同研究データ(Sage Bionetworks)

**薬物発見及び臨床:**
- ~~chemical データベース — 生物活性化合物データベース
- ~~drug ターゲットデータベース — ドラッグターゲット検出プラットフォーム
- 臨床トライアル.gov — 臨床試験レジストリ
- ~~clinical データプラットフォーム — 臨床試験サイトランキングとプラットフォームヘルプ

**可視化とAI:**
- ~~scientific イラスト — 科学的な数字と図を作成
- ~~AI 研究プラットフォーム — 生物学のAI(ヒストパソロジー、創薬)

サーバが接続されているか、まだ設定されていないかをレポートします。

## ステップ3:利用可能なスキルを調査する

このプラグインで利用可能な分析スキルをリスト:

| スキル | 主な機能 |
|-------|-------------|
| **単セルRNAQC** | MAD ベースのフィルタリングによる scRNA-seq データの品質管理 |
| **scvi-tools** | 単一セルオミクス(scVI、scavi、TotalVI、SpeakVIなど)のディープラーニング |
| **Nextflow パイプライン** | nfコアパイプライン(RNA-seq、WGS/WES、ATAC-seq)を実行します。 |
| **機器データコンバータ** | ラボの器械出力をAllotrope ASMフォーマットに変換する |
| **科学的問題選択** | 研究課題の選定のための体系的枠組み |

## ステップ4:オプション設定 — バイナリMCPサーバー

別のインストールとして2つの追加のMCPサーバーが利用可能であることに言及:

- **～ゲノムプラットフォーム** — クラウド分析データとワークフローへのアクセス
  インストール: ダウンロード `txg-node.mcpb` から https://github.com/10XGenomics/txg-mcp/releases
- **～ツールデータベース** (Harvard MIMS) — 科学的発見のためのAIツール
  インストール: ダウンロード `tooluniverse.mcpb` から https://github.com/mims-harvard/ToolUniverse/releases

これらはバイナリファイルをダウンロードし、オプションが必要です。

## ステップ5:助ける方法を尋ねて下さい

研究者に今日の作業を依頼してください。一般的なワークフローに基づいて開始点を提案します。

1. **文学レビュー** おすすめ ~~literature 最近の論文のデータベース [トピック]
2. **配列データの解析** — 「単一セルデータでQCを実行」または「RNA-seqパイプラインの設定」
3. **創薬の発見** おすすめ ~~chemical [タンパク質] または「ダイゼス」の標的化合物データベース
4. **データ標準化** — 「楽器データをアエロトラップ形式に変換」
5. **リサーチ戦略** 「新しいプロジェクトアイデアを評価する」

ユーザーの応答を待って、適切なツールやスキルにそれらを導きます。

---

<details>
<summary>原文を開く</summary>

````text
---
name: start
description: Set up your bio-research environment and explore available tools. Use when first getting oriented with the plugin, checking which literature, drug-discovery, or visualization MCP servers are connected, or surveying available analysis skills before starting a new project.
---

# Bio-Research Start

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

You are helping a biological researcher get oriented with the bio-research plugin. Walk through the following steps in order.

## Step 1: Welcome

Display this welcome message:

```
Bio-Research Plugin

Your AI-powered research assistant for the life sciences. This plugin brings
together literature search, data analysis pipelines,
and scientific strategy — all in one place.
```

## Step 2: Check Available MCP Servers

Test which MCP servers are connected by listing available tools. Group the results:

**Literature & Data Sources:**
- ~~literature database — biomedical literature search
- ~~literature database — preprint access (biology and medicine)
- ~~journal access — academic publications
- ~~data repository — collaborative research data (Sage Bionetworks)

**Drug Discovery & Clinical:**
- ~~chemical database — bioactive compound database
- ~~drug target database — drug target discovery platform
- ClinicalTrials.gov — clinical trial registry
- ~~clinical data platform — clinical trial site ranking and platform help

**Visualization & AI:**
- ~~scientific illustration — create scientific figures and diagrams
- ~~AI research platform — AI for biology (histopathology, drug discovery)

Report which servers are connected and which are not yet set up.

## Step 3: Survey Available Skills

List the analysis skills available in this plugin:

| Skill | What It Does |
|-------|-------------|
| **Single-Cell RNA QC** | Quality control for scRNA-seq data with MAD-based filtering |
| **scvi-tools** | Deep learning for single-cell omics (scVI, scANVI, totalVI, PeakVI, etc.) |
| **Nextflow Pipelines** | Run nf-core pipelines (RNA-seq, WGS/WES, ATAC-seq) |
| **Instrument Data Converter** | Convert lab instrument output to Allotrope ASM format |
| **Scientific Problem Selection** | Systematic framework for choosing research problems |

## Step 4: Optional Setup — Binary MCP Servers

Mention that two additional MCP servers are available as separate installations:

- **~~genomics platform** — Access cloud analysis data and workflows
  Install: Download `txg-node.mcpb` from https://github.com/10XGenomics/txg-mcp/releases
- **~~tool database** (Harvard MIMS) — AI tools for scientific discovery
  Install: Download `tooluniverse.mcpb` from https://github.com/mims-harvard/ToolUniverse/releases

These require downloading binary files and are optional.

## Step 5: Ask How to Help

Ask the researcher what they're working on today. Suggest starting points based on common workflows:

1. **Literature review** — "Search ~~literature database for recent papers on [topic]"
2. **Analyze sequencing data** — "Run QC on my single-cell data" or "Set up an RNA-seq pipeline"
3. **Drug discovery** — "Search ~~chemical database for compounds targeting [protein]" or "Find drug targets for [disease]"
4. **Data standardization** — "Convert my instrument data to Allotrope format"
5. **Research strategy** — "Help me evaluate a new project idea"

Wait for the user's response and guide them to the appropriate tools and skills.
````

</details>
