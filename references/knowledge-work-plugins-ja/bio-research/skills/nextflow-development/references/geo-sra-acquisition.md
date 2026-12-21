# GEO/SRAデータ取得

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/geo-sra-acquisition.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/geo-sra-acquisition.md`

# GEO/SRAデータ取得

NCBI GEO/SRAから生シーケンシングデータをダウンロードし、nfコアパイプラインの準備を行います。

**こんなとき:** 公開したデータセットの分析、検索結果の検証、またはパブリックコホーツに対する比較。

## 目次

- ワークフローの概要
- ステップ1:学習情報の取得
- ステップ2:サンプルグループのレビュー
- ステップ3:FASTQファイルをダウンロード
- ステップ4: サンプルシートを生成します
- ステップ5:nfコアパイプラインを実行
- 対応パイプライン
- サポートされている組織
- 完全な例
- 問題への対処

---

## ワークフローの概要

例:「GSE309891(ドラッグ・トレド対コントロール)」で異なる遺伝子を発現

``````text
┌─────────────────────────────────────────────────────────────────┐
│ GEO/SRAデータ機器 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ 学習情報 │
                 │ • NCBI/SRA の問い合わせ │
                 │ • メタデータの取得 │
                 │ • 生物の検出 │
                 │ • データ型を識別する │
                 └────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ 開催概要 │
                 │ • 組織: 人間 │
                 │ • ゲノム: GRCh38 │
                 │ RNA-Seq │
                 │ • パイプライン: rnaseq │
                 │ ■ 業務内容: 12 │
                 │(6件、治療中)
                 │ 6つの制御】 │
                 │ • サイズ:～24 GB │
                 └────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ ユーザ・コンフィサーズ │ スケジュール
                    │ ゲノム/パイプライン│
                    └─────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ サンプルを選ぶ │
                 │ • 条件別グループ │
                 │ • 治療/カルトを表示 │
                 └────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │ ユーザ・シート │ ▸──── 決定点
                    │ サンプルサブセット │
                    └─────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ FASTQsのダウンロード │
                 │ • 24ファイル(R1+R2) │
                 │ • 並列転送 │
                 │ • 自動再開 │
                 └────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ サンプルシートの生成 │
                 │ • 地図SRRをファイルに表示する │
                 │ ペア R1/R2 │
                 │ • 条件を割り当てる │
                 └────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ NFコアパイプラインの執行 │
│ (メインワークフローのステップ1と合意) │
└─────────────────────────────────────────────────────────────────┘
``````

---

## クラウデの指示

GEO/SRAデータ取得を支援する場合:

1. **常に学習情報を取得 最初に** ユーザーがデータが利用できるかを示すため
2. **ダウンロード前に確認をお願い** - サンプルグループとサイズを提示し、AskUserQuestionを使用してダウンロードするサブセットを尋ねます
3. **適切なゲノムとパイプラインを提案する** 生物・データ型に基づく
4. **SKILL.mdのワークフローをメインに返す** データの準備完了後

確認の質問の例:
``````text
質問:「サンプルグループのダウンロードを希望しますか?」
選択:
  - 「RNA-Seq:ペアリング(42サンプル～87GB)」
  - 「RNA-Seq:SINGLE(7サンプル～4.5GB)」
  - 「全サンプル(49サンプル～92GB)」
``````

---

## ステップ1:学習情報の取得

ダウンロードする前に、GEOに関するメタデータを入手してください。

``````text
python scripts/sra_geo_fetch.py info <GEO_ID>
``````

**事例:**
``````text
python scripts/sra_geo_fetch.py info GSE110004
``````

**出力は下記のものを含んでいます:**
- 勉強タイトルと要約
- 組織(自動消化器付き)
- サンプルの数および操業
- データ型(RNA-Seq、ATAC-seqなど)
- ダウンロードサイズを見積もり
- 提案されたnf中心のパイプライン

**JSON に情報を保存:**
``````text
python scripts/sra_geo_fetch.py info GSE110004 -o study_info.json
``````

---

## ステップ2:サンプルグループのレビュー

データ型とレイアウトで整理したサンプルグループを表示します。これは、混合データ型の研究に役立ちます。

``````text
python scripts/sra_geo_fetch.py groups <GEO_ID>
``````

**出力例:**
``````text
サンプルグループカウントレイアウトGSMの範囲Est。 サイズ
--------------------------------------------------------------------------------
RNA-Seq 42 ペアリング GSM2879618...(42 サンプル) 87.4 GB
RNA-Seq 7の単一GSM2976181-GSM2976187 4.5 GB
--------------------------------------------------------------------------------
全長 49 91.9 GB

--subset オプションのグループ:
  1. 「RNA-Seq:PAIRED」 - 42サンプル(～87.4 GB)
  2. "RNA-Seq:SINGLE" - 7サンプル(~4.5 GB)
``````

**リストの個人が実行します:**
``````text
python scripts/sra_geo_fetch.py list <GEO_ID>

# データ型でフィルタ
python scripts/sra_geo_fetch.py list GSE110004 --filter "RNA-Seq:PAIRED"
``````

**決断のポイント:** サンプルグループを確認します。 複数のデータタイプがあるかどうかをサブセットしてダウンロードします。

---

## ステップ3:FASTQファイルをダウンロード

ENA より FASTQ ファイルをダウンロード (SRA よりも高速).

``````text
python scripts/sra_geo_fetch.py download <GEO_ID> -o <OUTPUT_DIR>
``````

**選択:**
- `-o, --output` : 出力ディレクトリ (必須)
- `-i, --interactive` : インタラクティブにサンプルグループを選択してダウンロード
- `-s, --subset` : データ型によるフィルタ(例:RNA-Seq:PAIRED)
- `-p, --parallel` : 並列ダウンロード(デフォルト:4)
- `-t, --timeout` : 秒単位でタイムアウトをダウンロード (デフォルト:600)

### インタラクティブモード(推奨)

複数のデータ型がある場合に、 `-i` の対話式サンプル選択のためのフラグを使用します。

``````text
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i
``````

**相互出力:**
``````text
============================================================
  ダウンロードするサンプルグループを選択
============================================================

  [1] RNA-Seq(修理済み)
      サンプル: 42
      GSM:GSM2879618... (42 サンプル)
      サイズ: ~87.4 GB

  [2] RNA-Seq(単一)
      サンプル: 7
      GSM:GSM2976181-GSM2976187
      サイズ:~4.5 GB

  [0] 全ダウンロード (49 サンプル)
------------------------------------------------------------

選択を入力してください(0-2):
``````

### ダイレクトサブセットの選択

あるいは、サブセットを直接指定します。

``````text
# RNA-Seqのペアリングエンドデータのみをダウンロード
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq \
    --subset "RNA-Seq:PAIRED" --parallel 6
``````

**注意:** ダウンロードは、既存のファイルを自動的にスキップします。 コマンドを再実行することにより、中断されたダウンロードを再開します。

---

## ステップ4: サンプルシートを生成します

nf コアパイプラインと互換性のあるサンプルシートを作成します。

``````text
python scripts/sra_geo_fetch.py samplesheet <GEO_ID> \
    --fastq-dir <FASTQ_DIR> \
    -o samplesheet.csv
``````

**選択:**
- `-f, --fastq-dir` : ダウンロードしたFASTQファイルを含むディレクトリ(必須)
- `-o, --output` : 出力サンプルシートパス (デフォルト:samplesheet.csv)
- `-p, --pipeline` : ターゲットパイプライン(指定しない場合は自動検出)

**事例:**
``````text
python scripts/sra_geo_fetch.py samplesheet GSE110004 \
    --fastq-dir ./fastq \
    -o samplesheet.csv
``````

**出力** スクリプトは、次のようになります。
1. ターゲットパイプラインで必要な形式でサンプルシートを作成します。
2. 提案されたgenomeの参照を表示して下さい
3. nf-core コマンドを表示

---

## ステップ5:nfコアパイプラインを実行

サンプルシートを生成した後、スクリプトは提案されたコマンドを提供します。

**出力例:**
``````text
提案されたコマンド:
   nextflow は nf-core/rnaseq を実行します。\
       --input サンプルシート.csv \
       --outdir 結果 \
       --genome R64-1-1 の \
       -プロファイルドッカー
``````

**決断のポイント:** 審査・確認:
1. 提案されたパイプラインは正しいですか?
2. 生体が正しいのは?
3. パイプラインオプションの追加が必要ですか?

続いて、メインのSKILL.mdワークフロー(ステップ1:環境チェック)に戻り、パイプラインの実行を進めます。

---

## 対応パイプライン

ライブラリ戦略に基づくスキル自動検出の適切なパイプライン。 ★ でマークされているパイプラインは、configs、サンプルシート生成、およびドキュメントで完全にサポートされています。 その他は提案されていますが、nf-core のドキュメントに従って手動で設定が必要です。

| 図書館戦略 | 提案されたパイプライン | サポート |
|------------------|--------------------|---------|
| RNA-Seq(RNA-Seq) | nf-core/rnaseq     | ★ 満点 |
| ATAC-seq(アタック) | nf-core/atacseq    | ★ 満点 |
| WGS/WXS          | nf-core/sarek      | ★ 満点 |
| チャップスザック | nf-core/chipseq    | マニュアル |
| ビスカルプチスエック | nf-core/methylseq  | マニュアル |
| miRNA-Seq(ミルナ・セック) | nf-core/smrnaseq   | マニュアル |
| アクセシロン | nf-core/ampliseq   | マニュアル |

---

## サポートされている組織

自動消化器ゲノムの一般的な生物:

| 組織図 | ゲノム | 補足 |
|----------|--------|-------|
| ホーモ・サピアン | GRCh38の特長 | ヒューマンリファレンス |
| ムスカルス | GRCm39の特長 | マウスの参照 |
| 糖質学的セリヴィシア | R64-1-1 | イースト S288C |
| ドロフィオフィラ・メロガスター | BDGP6 | フルーツフライ |
| ケノレビンチウム・エルガンズ | ウィブセル235 | エルガンズ |
| ドニオ・リリオ | GRCz11の特長 | ゼブラフィッシュ |
| アラブイドプシス・サルアナ | TAIR10 | アラブイドプサイ |
| ラットタス・ノルヴェジカス | Rnor_6.0 | ラット |

リスト全体で `scripts/config/genomes.yaml` を参照してください。

---

## 完全な例

GSE110004を分析して下さい(RNA-seqをイースト):

``````text
# 1. 学習情報とサンプルグループを入手
python scripts/sra_geo_fetch.py info GSE110004

# 2. インタラクティブな選択でダウンロード
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i
# RNA-Seq ペアリングエンドのサンプルのオプション [1]

# 3. サンプルシートを生成
python scripts/sra_geo_fetch.py samplesheet GSE110004 \
    --fastq-dir ./fastq \
    -o samplesheet.csv

# 4. nf-core/rnaseq を実行します(メインの SKILL.md ワークフローで継続)
nextflow run nf-core/rnaseq \
    --input samplesheet.csv \
    --outdir results \
    --genome R64-1-1 \
    -profile docker
``````

### 代替:非インタラクティブダウンロード

``````text
# サンプルグループを最初に見直して下さい
python scripts/sra_geo_fetch.py groups GSE110004

# 特定のサブセットを直接ダウンロード
python scripts/sra_geo_fetch.py download GSE110004 \
    --subset "RNA-Seq:PAIRED" \
    -o ./fastq \
    --parallel 4
``````

---

## 問題への対処

### ENA ダウンロード失敗
ENAのダウンロードが失敗した場合は、SRAから直接取得する必要があります。

``````text
# SRAツール環境を作成する
conda create -n sra_tools -c bioconda sra-tools

# プレフェッチ+より高速なqダンプでダウンロード
conda run -n sra_tools prefetch SRR6357070
conda run -n sra_tools fasterq-dump SRR6357070 -O ./fastq
``````

### SRAの実行が見つかりません
一部の GEO データセットは、読み込みのシーケンシングではなく、処理されたデータのみを持っています。 チェック:
``````text
python scripts/sra_geo_fetch.py info <GEO_ID>
``````
「Runs: 0」の場合、データセットはSRAに生データがない場合があります。

### スーパーシリーズのサポート
GEO SuperSeries(複数のSubSeriesを含む)は自動的に処理されます。このツールは、次のようになります。
1. GEO IDがスーパーシリーズであることを検知
2. 関連するBioProjectアクセスを見つける
3. すべてのSRAがBioProjectから実行されるのをフェッチ

例:GSE110004は、BioProject PRJNA432544にリンクするスーパーシリーズです。

### ゲノム 認めない
生体がゲノムマッピングにない場合、手動でゲノムを指定します。
``````text
# iGenomesの利用可能なチェック
python scripts/manage_genomes.py list

# またはnf-coreにカスタム参照ファイルを提供する
nextflow run nf-core/rnaseq --fasta /path/to/genome.fa --gtf /path/to/genes.gtf
``````

---

## 条件:

- Python 3.8+ の
- `requests` ライブラリ(オプションが推奨されます)
- `pyyaml` ライブラリ(genome config の場合、オプション)
- NCBIとENAのネットワークアクセス

オプションの依存関係をインストールします。
``````text
pip install requests pyyaml
``````

---

<details>
<summary>原文を開く</summary>

````text
# GEO/SRA Data Acquisition

Download raw sequencing data from NCBI GEO/SRA and prepare it for nf-core pipelines.

**Use this when:** Reanalyzing published datasets, validating findings, or comparing results against public cohorts.

## Table of Contents

- [Workflow Overview](#workflow-overview)
- [Step 1: Fetch Study Information](#step-1-fetch-study-information)
- [Step 2: Review Sample Groups](#step-2-review-sample-groups)
- [Step 3: Download FASTQ Files](#step-3-download-fastq-files)
- [Step 4: Generate Samplesheet](#step-4-generate-samplesheet)
- [Step 5: Run nf-core Pipeline](#step-5-run-nf-core-pipeline)
- [Supported Pipelines](#supported-pipelines)
- [Supported Organisms](#supported-organisms)
- [Complete Example](#complete-example)
- [Troubleshooting](#troubleshooting)

---

## Workflow Overview

Example: "Find differentially expressed genes in GSE309891 (drug-treated vs control)"

```
┌─────────────────────────────────────────────────────────────────┐
│                    GEO/SRA DATA ACQUISITION                     │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │   Fetch study info     │
                 │   • Query NCBI/SRA     │
                 │   • Get metadata       │
                 │   • Detect organism    │
                 │   • Identify data type │
                 └────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │   Present summary      │
                 │   • Organism: Human    │
                 │   • Genome: GRCh38     │
                 │   • Type: RNA-Seq      │
                 │   • Pipeline: rnaseq   │
                 │   • Samples: 12        │
                 │     (6 treated,        │
                 │      6 control)        │
                 │   • Size: ~24 GB       │
                 └────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  USER CONFIRMS  │◄──── Decision point
                    │  genome/pipeline│
                    └─────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │   Select samples       │
                 │   • Group by condition │
                 │   • Show treated/ctrl  │
                 └────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  USER SELECTS   │◄──── Decision point
                    │  sample subset  │
                    └─────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │   Download FASTQs      │
                 │   • 24 files (R1+R2)   │
                 │   • Parallel transfers │
                 │   • Auto-resume        │
                 └────────────────────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │   Generate samplesheet │
                 │   • Map SRR to files   │
                 │   • Pair R1/R2         │
                 │   • Assign conditions  │
                 └────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    NF-CORE PIPELINE EXECUTION                   │
│              (Continue with Step 1 of main workflow)            │
└─────────────────────────────────────────────────────────────────┘
```

---

## Instructions for Claude

When assisting users with GEO/SRA data acquisition:

1. **Always fetch study info first** to show the user what data is available
2. **Ask for confirmation before downloading** - Present the sample groups and sizes, then ask which subset to download using AskUserQuestion
3. **Suggest appropriate genome and pipeline** based on the organism and data type
4. **Return to main SKILL.md workflow** after data preparation is complete

Example confirmation question:
```
Question: "Which sample group would you like to download?"
Options:
  - "RNA-Seq:PAIRED (42 samples, ~87 GB)"
  - "RNA-Seq:SINGLE (7 samples, ~4.5 GB)"
  - "All samples (49 samples, ~92 GB)"
```

---

## Step 1: Fetch Study Information

Get metadata about a GEO study before downloading.

```bash
python scripts/sra_geo_fetch.py info <GEO_ID>
```

**Example:**
```bash
python scripts/sra_geo_fetch.py info GSE110004
```

**Output includes:**
- Study title and summary
- Organism (with auto-suggested genome)
- Number of samples and runs
- Data types (RNA-Seq, ATAC-seq, etc.)
- Estimated download size
- Suggested nf-core pipeline

**Save info to JSON:**
```bash
python scripts/sra_geo_fetch.py info GSE110004 -o study_info.json
```

---

## Step 2: Review Sample Groups

View sample groups organized by data type and layout. This is useful for studies with mixed data types.

```bash
python scripts/sra_geo_fetch.py groups <GEO_ID>
```

**Example output:**
```
Sample Group          Count Layout     GSM Range                    Est. Size
--------------------------------------------------------------------------------
RNA-Seq                  42 PAIRED     GSM2879618...(42 samples)      87.4 GB
RNA-Seq                   7 SINGLE     GSM2976181-GSM2976187           4.5 GB
--------------------------------------------------------------------------------
TOTAL                    49                                           91.9 GB

Available groups for --subset option:
  1. "RNA-Seq:PAIRED" - 42 samples (~87.4 GB)
  2. "RNA-Seq:SINGLE" - 7 samples (~4.5 GB)
```

**List individual runs:**
```bash
python scripts/sra_geo_fetch.py list <GEO_ID>

# Filter by data type
python scripts/sra_geo_fetch.py list GSE110004 --filter "RNA-Seq:PAIRED"
```

**DECISION POINT:** Review the sample groups. Decide which subset to download if the study has multiple data types.

---

## Step 3: Download FASTQ Files

Download FASTQ files from ENA (faster than SRA).

```bash
python scripts/sra_geo_fetch.py download <GEO_ID> -o <OUTPUT_DIR>
```

**Options:**
- `-o, --output`: Output directory (required)
- `-i, --interactive`: Interactively select sample group to download
- `-s, --subset`: Filter by data type (e.g., "RNA-Seq:PAIRED")
- `-p, --parallel`: Parallel downloads (default: 4)
- `-t, --timeout`: Download timeout in seconds (default: 600)

### Interactive Mode (Recommended)

Use `-i` flag for interactive sample selection when the study has multiple data types:

```bash
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i
```

**Interactive output:**
```
============================================================
  SELECT SAMPLE GROUP TO DOWNLOAD
============================================================

  [1] RNA-Seq (paired)
      Samples: 42
      GSM: GSM2879618...(42 samples)
      Size: ~87.4 GB

  [2] RNA-Seq (single)
      Samples: 7
      GSM: GSM2976181-GSM2976187
      Size: ~4.5 GB

  [0] Download ALL (49 samples)
------------------------------------------------------------

Enter selection (0-2):
```

### Direct Subset Selection

Alternatively, specify the subset directly:

```bash
# Download only RNA-Seq paired-end data
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq \
    --subset "RNA-Seq:PAIRED" --parallel 6
```

**Note:** Downloads automatically skip existing files. Resume interrupted downloads by re-running the command.

---

## Step 4: Generate Samplesheet

Create a samplesheet compatible with nf-core pipelines.

```bash
python scripts/sra_geo_fetch.py samplesheet <GEO_ID> \
    --fastq-dir <FASTQ_DIR> \
    -o samplesheet.csv
```

**Options:**
- `-f, --fastq-dir`: Directory containing downloaded FASTQ files (required)
- `-o, --output`: Output samplesheet path (default: samplesheet.csv)
- `-p, --pipeline`: Target pipeline (auto-detected if not specified)

**Example:**
```bash
python scripts/sra_geo_fetch.py samplesheet GSE110004 \
    --fastq-dir ./fastq \
    -o samplesheet.csv
```

**Output:** The script will:
1. Create samplesheet in the format required by the target pipeline
2. Display suggested genome reference
3. Show suggested nf-core command

---

## Step 5: Run nf-core Pipeline

After generating the samplesheet, the script provides a suggested command.

**Example output:**
```
Suggested command:
   nextflow run nf-core/rnaseq \
       --input samplesheet.csv \
       --outdir results \
       --genome R64-1-1 \
       -profile docker
```

**DECISION POINT:** Review and confirm:
1. Is the suggested pipeline correct?
2. Is the genome reference correct for your organism?
3. Do you need additional pipeline options?

Then return to the main SKILL.md workflow (Step 1: Environment Check) to proceed with pipeline execution.

---

## Supported Pipelines

The skill auto-detects appropriate pipelines based on library strategy. Pipelines marked with ★ are fully supported with configs, samplesheet generation, and documentation. Others are suggested but require manual setup following nf-core documentation.

| Library Strategy | Suggested Pipeline | Support |
|------------------|--------------------|---------|
| RNA-Seq          | nf-core/rnaseq     | ★ Full  |
| ATAC-seq         | nf-core/atacseq    | ★ Full  |
| WGS/WXS          | nf-core/sarek      | ★ Full  |
| ChIP-seq         | nf-core/chipseq    | Manual  |
| Bisulfite-Seq    | nf-core/methylseq  | Manual  |
| miRNA-Seq        | nf-core/smrnaseq   | Manual  |
| Amplicon         | nf-core/ampliseq   | Manual  |

---

## Supported Organisms

Common organisms with auto-suggested genomes:

| Organism | Genome | Notes |
|----------|--------|-------|
| Homo sapiens | GRCh38 | Human reference |
| Mus musculus | GRCm39 | Mouse reference |
| Saccharomyces cerevisiae | R64-1-1 | Yeast S288C |
| Drosophila melanogaster | BDGP6 | Fruit fly |
| Caenorhabditis elegans | WBcel235 | C. elegans |
| Danio rerio | GRCz11 | Zebrafish |
| Arabidopsis thaliana | TAIR10 | Arabidopsis |
| Rattus norvegicus | Rnor_6.0 | Rat |

See `scripts/config/genomes.yaml` for the full list.

---

## Complete Example

Reanalyze GSE110004 (yeast RNA-seq):

```bash
# 1. Get study info and sample groups
python scripts/sra_geo_fetch.py info GSE110004

# 2. Download with interactive selection
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i
# Select option [1] for RNA-Seq paired-end samples

# 3. Generate samplesheet
python scripts/sra_geo_fetch.py samplesheet GSE110004 \
    --fastq-dir ./fastq \
    -o samplesheet.csv

# 4. Run nf-core/rnaseq (continue with main SKILL.md workflow)
nextflow run nf-core/rnaseq \
    --input samplesheet.csv \
    --outdir results \
    --genome R64-1-1 \
    -profile docker
```

### Alternative: Non-interactive Download

```bash
# Review sample groups first
python scripts/sra_geo_fetch.py groups GSE110004

# Download specific subset directly
python scripts/sra_geo_fetch.py download GSE110004 \
    --subset "RNA-Seq:PAIRED" \
    -o ./fastq \
    --parallel 4
```

---

## Troubleshooting

### ENA Download Fails
If ENA downloads fail, the data may need to be fetched directly from SRA:

```bash
# Create SRA tools environment
conda create -n sra_tools -c bioconda sra-tools

# Download with prefetch + fasterq-dump
conda run -n sra_tools prefetch SRR6357070
conda run -n sra_tools fasterq-dump SRR6357070 -O ./fastq
```

### No SRA Runs Found
Some GEO datasets only have processed data, not raw sequencing reads. Check:
```bash
python scripts/sra_geo_fetch.py info <GEO_ID>
```
If "Runs: 0", the dataset may not have raw data in SRA.

### SuperSeries Support
GEO SuperSeries (which contain multiple SubSeries) are automatically handled. The tool will:
1. Detect that a GEO ID is a SuperSeries
2. Find the linked BioProject accession
3. Fetch all SRA runs from the BioProject

Example: GSE110004 is a SuperSeries that links to BioProject PRJNA432544.

### Genome Not Recognized
If the organism is not in the genome mapping, manually specify the genome:
```bash
# Check available iGenomes
python scripts/manage_genomes.py list

# Or provide custom reference files to nf-core
nextflow run nf-core/rnaseq --fasta /path/to/genome.fa --gtf /path/to/genes.gtf
```

---

## Requirements

- Python 3.8+
- `requests` library (optional but recommended)
- `pyyaml` library (optional, for genome config)
- Network access to NCBI and ENA

Install optional dependencies:
```bash
pip install requests pyyaml
```
````

</details>
