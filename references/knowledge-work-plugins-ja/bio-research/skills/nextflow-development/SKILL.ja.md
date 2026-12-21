# Nextflowのワークフローを開発する

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/SKILL.md`

## 定義情報

- 登録名　`nextflow-development`
- 用途　RNA-seq、WGS/WES、ATAC-seqデータを分析する際には、ローカルFASTQsやGEO/SRAの公開データセットを解析する(naseq、sarek、atseq)を実行します。 nf-core、Nextflow、FASTQ解析、var variant call、gene式、差動式、GEO/SRAによるTriggers。 nf-core、Nextflow、FASTQ解析、varmalism、gular式、GEO、Reanalysis、reanalysis、Reanalysis、Reanalysis、Reana、 GSE/GSM/SRR アクセシビリティ、またはサンプルシートの作成。


# nfコアパイプラインの展開

ローカルまたはパブリックシーケンシングデータにnfコアバイオインフォマティクスパイプラインを実行します。

**ターゲット ユーザー:** 大規模オミクス分析を実行するために必要な、専門バイオインフォマティクスの訓練なしにベンチ科学者と研究者-差分式、多様体呼び出し、またはクロマチンアクセシビリティ解析。

## ワークフローチェックリスト

``````text
- [ ] ステップ0:データの取得(GEO/SRAからの場合)
- [ ] ステップ1:環境チェック(MUSTパス)
- [ ] ステップ2:パイプライン(ユーザーと確認)を選択します。
- [ ] ステップ3:テストプロファイルを実行(MUSTパス)
- [ ] ステップ4:サンプルシートを作成する
- [ ] ステップ5: 設定 & 実行 (ユーザーと共有ゲノム)
- [ ] ステップ6:出力を検証する
``````

---

## ステップ0:データの取得(GEO/SRAのみ)

**ローカルFASTQファイルがある場合、このステップをスキップします。**

パブリックデータセットの場合、GEO/SRA から最初に取得します。 [references/geo-sra-acquisition.md](references/geo-sra-acquisition.md) を参照して、ワークフロー全体を確認します。

**速い開始:**

``````text
# 1. 学習情報の取得
python scripts/sra_geo_fetch.py info GSE110004

# 2. ダウンロード(インタラクティブモード)
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i

# 3. サンプルシートを生成
python scripts/sra_geo_fetch.py samplesheet GSE110004 --fastq-dir ./fastq -o samplesheet.csv
``````

**決断のポイント:** 学習情報の取得後、ユーザで確認します。
- サブセットがダウンロードできるもの(複数のデータタイプの場合)
- 提案されたゲノムおよびパイプライン

続いてステップ1を続けてください。

---

## ステップ1:環境チェック

**最初に実行します。パイプラインは環境を渡すことなく失敗します。**

``````text
python scripts/check_environment.py
``````

重要なチェックはパスしなければなりません。もし失敗した場合は、修正指示を記述してください:

### Dockerの問題

| 問題 | 修正方法 |
|---------|-----|
| インストールされていない | インストールから https://docs.docker.com/get-docker/ |
| 許可拒否 | `sudo usermod -aG docker $USER` 再ログイン |
| デーモンが走らない | `sudo systemctl start docker` |

### Nextflow の問題

| 問題 | 修正方法 |
|---------|-----|
| インストールされていない | `curl -s https://get.nextflow.io \| bash && mv nextflow ~/bin/` |
| バージョン &lt; 23.04 | `nextflow self-update` |

### Javaの問題

| 問題 | 修正方法 |
|---------|-----|
| インストールされていない / &lt; 11 | `sudo apt install openjdk-11-jdk` |

**必ず全てのチェックパスが通過するまでは、続行しないでください。** HPC/Singularity については、 [references/troubleshooting.md](references/troubleshooting.md) を参照してください。

---

## ステップ2:パイプラインを選択

**決定ポイント: 続行する前にユーザーと確認します。**

| データ型 | パイプライン | バージョン | ゴール |
|-----------|----------|---------|------|
| RNA-seq(RNA-seq) | `rnaseq` | 3.22.2 | 遺伝子発現 |
| WGS/WES | `sarek` | 3.7.1 | バリアントコール |
| ATAC-seq(アタック) | `atacseq` | 2.1.2 | クロマチンのアクセシビリティ |

データから自動検出:
``````text
python scripts/detect_data_type.py /path/to/data
``````

パイプライン固有の詳細:
- [references/pipelines/rnaseq.md](references/pipelines/rnaseq.md)
- [references/pipelines/sarek.md](references/pipelines/sarek.md)
- [references/pipelines/atacseq.md](references/pipelines/atacseq.md)

---

## ステップ3:テスト プロフィールを実行して下さい

**小さなデータで環境を検証します。実際のデータの前には、必ずパスしてください。**

``````text
nextflow run nf-core/<pipeline> -r <version> -profile test,docker --outdir test_output
``````

| パイプライン | コマンド |
|----------|---------|
| ナガサック | `nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq` |
| サールク | `nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek` |
| スタッフ | `nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq` |

確認:
``````text
ls test_output/multiqc/multiqc_report.html
grep "Pipeline completed successfully" .nextflow.log
``````

失敗した場合は、[references/troubleshooting.md](references/troubleshooting.md)を参照してください。

---

## ステップ4:サンプルシートを作成する

### 自動的に生成します

``````text
python scripts/generate_samplesheet.py /path/to/data <pipeline> -o samplesheet.csv
``````

スクリプト:
- FASTQ/BAM/CRAMファイルを発見する
- ペア R1/R2 読み込み
- サンプルメタデータを継承する
- 書面による事前の検証

**サールクのため:** 自動検出されていない場合、腫瘍/正常状態のスクリプトプロンプト。

### 既存のサンプルシートを検証

``````text
python scripts/generate_samplesheet.py --validate samplesheet.csv <pipeline>
``````

### サンプルシート形式

**rnaseq:**
``````text
サンプル, fastq_1 , fastq_2 ,ストランドネス
SAMPLE1,/ abs/path/R1.fq.gz ,/ abs/path/R2.fq.gz ,自動
``````

**サールク:**
``````text
患者、サンプル、車線、 fastq_1 、 fastq_2 、 スタタス
患者1、腫瘍、L001、/ abs/path/tumor_R1.fq.gz、/ abs/path/tumor_R2.fq.gz、1
患者1、正常、L001、/ abs/path/normal_R1.fq.gz、/ abs/path/normal_R2.fq.gz、0
``````

**アドレス:**
``````text
サンプル, fastq_1 , fastq_2 ,複製
制御,/ abs/path/ctrl_R1.fq.gz ,/ abs/path/ctrl_R2.fq.gz ,1
``````

---

## ステップ5: 設定 & 実行

### 5a. ゲノムの空き状況をチェックする

``````text
python scripts/manage_genomes.py check <genome>
# インストールされていない場合:
python scripts/manage_genomes.py download <genome>
``````

一般的なゲノム: GRCh38(人間)、GRCh37(レガシー)、GRCm39(マウス)、R64-1-1(イースト)、BDGP6(フライ)

### 5b. 決定ポイント

**決定ポイント:ユーザーで確認する:**

1. **ゲノム:** 利用する参考文献
2. **パイプライン固有のオプション:**
   - **rnaseq:** アライナー ( star_salmon 推奨, hisat2 メモリー)
   - **サールク:** ツール(ガームライン、ソマチックのためのmutect2のハプロクター)
   - **アドレス:** read_length (50, 75, 100, 150)

### 5c. パイプラインを実行します

``````text
nextflow run nf-core/<pipeline> \
    -r <version> \
    -profile docker \
    --input samplesheet.csv \
    --outdir results \
    --genome <genome> \
    -resume
``````

**主旗:**
- `-r` : ピンバージョン
- `-profile docker` : Docker(または `singularity` HPC用)を使用する
- `--genome` : iGenomes キー
- `-resume` : チェックポイントから続行

**リソース制限(必要に応じて):**
``````text
--max_cpus 8 --max_memory '32.GB' --max_time '24.h'
``````

---

## ステップ6:出力を検証する

### 確認完了

``````text
ls results/multiqc/multiqc_report.html
grep "Pipeline completed successfully" .nextflow.log
``````

### パイプラインによる主出力

**rnaseq:**
- `results/star_salmon/salmon.merged.gene_counts.tsv` - 遺伝子数
- `results/star_salmon/salmon.merged.gene_tpm.tsv` - TPM 値

**サールク:**
- `results/variant_calling/*/` - VCFファイル
- `results/preprocessing/recalibrated/` - BAMファイル

**アドレス:**
- `results/macs2/narrowPeak/` - ピークコール
- `results/bwa/mergedLibrary/bigwig/` - カバートラック

---

## 早見表

一般的な出口コードと固定については、[references/troubleshooting.md](references/troubleshooting.md)を参照してください。

### 履歴が失敗した実行

``````text
nextflow run nf-core/<pipeline> -resume
``````

---

## 参考資料

- [references/geo-sra-acquisition.md](references/geo-sra-acquisition.md) - パブリックGEO/SRAデータのダウンロード
- [references/troubleshooting.md](references/troubleshooting.md) - 一般的な問題と修正
- [references/installation.md](references/installation.md) - 環境設定
- [references/pipelines/rnaseq.md](references/pipelines/rnaseq.md) - RNA-seqパイプラインの詳細
- [references/pipelines/sarek.md](references/pipelines/sarek.md) - 多彩な呼び出し詳細
- [references/pipelines/atacseq.md](references/pipelines/atacseq.md) - ATAC-seq の詳細

---

## 免責事項

この技術は、nfコアのバイオインフォマティクスパイプラインをClaudeコードに統合する方法を実証するプロトタイプ例として提供され、自動化された分析ワークフローのための。 現在の実装では、3つのパイプライン(rnaseq、sarek、およびatacseq)をサポートし、コミュニティがnfコアパイプラインの完全なセットへのサポートを拡大できるようにする基盤として機能します。

教育および研究目的のためであり、特定の使用ケースの適切な検証なしで生産準備を検討すべきではありません。ユーザーは、コンピューティング環境がパイプライン要件を満たし、分析結果を確認する責任を負います。

Anthropicは、生体情報学の出力精度を保証するものではありません。ユーザーは計算分析の検証のための標準の慣行に従うべきです。この統合は、nfコアコミュニティに正式に支持または関連していません。

## 属性

結果を公開するときは、適切なパイプラインを引用します。 各nf-coreリポジトリのCITATIONS.mdファイル(例: https://github.com/nf-core/rnaseq/blob/3.22.2/CITATIONS.md )でシテーションが利用できます。

## ライセンス

- **nfコアパイプライン:** MITライセンス ( https://nf-co.re/about)
- **次の流れ:** Apache ライセンス、バージョン 2.0 ( https://www.nextflow.io/about-us.html)
- **NCBI SRAツールキット:** パブリックドメイン ( https://github.com/ncbi/sra-tools/blob/master/LICENSE)

---

<details>
<summary>原文を開く</summary>

````text
---
name: nextflow-development
description: Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data. Use when analyzing RNA-seq, WGS/WES, or ATAC-seq data—either local FASTQs or public datasets from GEO/SRA. Triggers on nf-core, Nextflow, FASTQ analysis, variant calling, gene expression, differential expression, GEO reanalysis, GSE/GSM/SRR accessions, or samplesheet creation.
---

# nf-core Pipeline Deployment

Run nf-core bioinformatics pipelines on local or public sequencing data.

**Target users:** Bench scientists and researchers without specialized bioinformatics training who need to run large-scale omics analyses—differential expression, variant calling, or chromatin accessibility analysis.

## Workflow Checklist

```
- [ ] Step 0: Acquire data (if from GEO/SRA)
- [ ] Step 1: Environment check (MUST pass)
- [ ] Step 2: Select pipeline (confirm with user)
- [ ] Step 3: Run test profile (MUST pass)
- [ ] Step 4: Create samplesheet
- [ ] Step 5: Configure & run (confirm genome with user)
- [ ] Step 6: Verify outputs
```

---

## Step 0: Acquire Data (GEO/SRA Only)

**Skip this step if user has local FASTQ files.**

For public datasets, fetch from GEO/SRA first. See [references/geo-sra-acquisition.md](references/geo-sra-acquisition.md) for the full workflow.

**Quick start:**

```bash
# 1. Get study info
python scripts/sra_geo_fetch.py info GSE110004

# 2. Download (interactive mode)
python scripts/sra_geo_fetch.py download GSE110004 -o ./fastq -i

# 3. Generate samplesheet
python scripts/sra_geo_fetch.py samplesheet GSE110004 --fastq-dir ./fastq -o samplesheet.csv
```

**DECISION POINT:** After fetching study info, confirm with user:
- Which sample subset to download (if multiple data types)
- Suggested genome and pipeline

Then continue to Step 1.

---

## Step 1: Environment Check

**Run first. Pipeline will fail without passing environment.**

```bash
python scripts/check_environment.py
```

All critical checks must pass. If any fail, provide fix instructions:

### Docker issues

| Problem | Fix |
|---------|-----|
| Not installed | Install from https://docs.docker.com/get-docker/ |
| Permission denied | `sudo usermod -aG docker $USER` then re-login |
| Daemon not running | `sudo systemctl start docker` |

### Nextflow issues

| Problem | Fix |
|---------|-----|
| Not installed | `curl -s https://get.nextflow.io \| bash && mv nextflow ~/bin/` |
| Version < 23.04 | `nextflow self-update` |

### Java issues

| Problem | Fix |
|---------|-----|
| Not installed / < 11 | `sudo apt install openjdk-11-jdk` |

**Do not proceed until all checks pass.** For HPC/Singularity, see [references/troubleshooting.md](references/troubleshooting.md).

---

## Step 2: Select Pipeline

**DECISION POINT: Confirm with user before proceeding.**

| Data Type | Pipeline | Version | Goal |
|-----------|----------|---------|------|
| RNA-seq | `rnaseq` | 3.22.2 | Gene expression |
| WGS/WES | `sarek` | 3.7.1 | Variant calling |
| ATAC-seq | `atacseq` | 2.1.2 | Chromatin accessibility |

Auto-detect from data:
```bash
python scripts/detect_data_type.py /path/to/data
```

For pipeline-specific details:
- [references/pipelines/rnaseq.md](references/pipelines/rnaseq.md)
- [references/pipelines/sarek.md](references/pipelines/sarek.md)
- [references/pipelines/atacseq.md](references/pipelines/atacseq.md)

---

## Step 3: Run Test Profile

**Validates environment with small data. MUST pass before real data.**

```bash
nextflow run nf-core/<pipeline> -r <version> -profile test,docker --outdir test_output
```

| Pipeline | Command |
|----------|---------|
| rnaseq | `nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq` |
| sarek | `nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek` |
| atacseq | `nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq` |

Verify:
```bash
ls test_output/multiqc/multiqc_report.html
grep "Pipeline completed successfully" .nextflow.log
```

If test fails, see [references/troubleshooting.md](references/troubleshooting.md).

---

## Step 4: Create Samplesheet

### Generate automatically

```bash
python scripts/generate_samplesheet.py /path/to/data <pipeline> -o samplesheet.csv
```

The script:
- Discovers FASTQ/BAM/CRAM files
- Pairs R1/R2 reads
- Infers sample metadata
- Validates before writing

**For sarek:** Script prompts for tumor/normal status if not auto-detected.

### Validate existing samplesheet

```bash
python scripts/generate_samplesheet.py --validate samplesheet.csv <pipeline>
```

### Samplesheet formats

**rnaseq:**
```csv
sample,fastq_1,fastq_2,strandedness
SAMPLE1,/abs/path/R1.fq.gz,/abs/path/R2.fq.gz,auto
```

**sarek:**
```csv
patient,sample,lane,fastq_1,fastq_2,status
patient1,tumor,L001,/abs/path/tumor_R1.fq.gz,/abs/path/tumor_R2.fq.gz,1
patient1,normal,L001,/abs/path/normal_R1.fq.gz,/abs/path/normal_R2.fq.gz,0
```

**atacseq:**
```csv
sample,fastq_1,fastq_2,replicate
CONTROL,/abs/path/ctrl_R1.fq.gz,/abs/path/ctrl_R2.fq.gz,1
```

---

## Step 5: Configure & Run

### 5a. Check genome availability

```bash
python scripts/manage_genomes.py check <genome>
# If not installed:
python scripts/manage_genomes.py download <genome>
```

Common genomes: GRCh38 (human), GRCh37 (legacy), GRCm39 (mouse), R64-1-1 (yeast), BDGP6 (fly)

### 5b. Decision points

**DECISION POINT: Confirm with user:**

1. **Genome:** Which reference to use
2. **Pipeline-specific options:**
   - **rnaseq:** aligner (star_salmon recommended, hisat2 for low memory)
   - **sarek:** tools (haplotypecaller for germline, mutect2 for somatic)
   - **atacseq:** read_length (50, 75, 100, or 150)

### 5c. Run pipeline

```bash
nextflow run nf-core/<pipeline> \
    -r <version> \
    -profile docker \
    --input samplesheet.csv \
    --outdir results \
    --genome <genome> \
    -resume
```

**Key flags:**
- `-r`: Pin version
- `-profile docker`: Use Docker (or `singularity` for HPC)
- `--genome`: iGenomes key
- `-resume`: Continue from checkpoint

**Resource limits (if needed):**
```bash
--max_cpus 8 --max_memory '32.GB' --max_time '24.h'
```

---

## Step 6: Verify Outputs

### Check completion

```bash
ls results/multiqc/multiqc_report.html
grep "Pipeline completed successfully" .nextflow.log
```

### Key outputs by pipeline

**rnaseq:**
- `results/star_salmon/salmon.merged.gene_counts.tsv` - Gene counts
- `results/star_salmon/salmon.merged.gene_tpm.tsv` - TPM values

**sarek:**
- `results/variant_calling/*/` - VCF files
- `results/preprocessing/recalibrated/` - BAM files

**atacseq:**
- `results/macs2/narrowPeak/` - Peak calls
- `results/bwa/mergedLibrary/bigwig/` - Coverage tracks

---

## Quick Reference

For common exit codes and fixes, see [references/troubleshooting.md](references/troubleshooting.md).

### Resume failed run

```bash
nextflow run nf-core/<pipeline> -resume
```

---

## References

- [references/geo-sra-acquisition.md](references/geo-sra-acquisition.md) - Downloading public GEO/SRA data
- [references/troubleshooting.md](references/troubleshooting.md) - Common issues and fixes
- [references/installation.md](references/installation.md) - Environment setup
- [references/pipelines/rnaseq.md](references/pipelines/rnaseq.md) - RNA-seq pipeline details
- [references/pipelines/sarek.md](references/pipelines/sarek.md) - Variant calling details
- [references/pipelines/atacseq.md](references/pipelines/atacseq.md) - ATAC-seq details

---

## Disclaimer

This skill is provided as a prototype example demonstrating how to integrate nf-core bioinformatics pipelines into Claude Code for automated analysis workflows. The current implementation supports three pipelines (rnaseq, sarek, and atacseq), serving as a foundation that enables the community to expand support to the full set of nf-core pipelines.

It is intended for educational and research purposes and should not be considered production-ready without appropriate validation for your specific use case. Users are responsible for ensuring their computing environment meets pipeline requirements and for verifying analysis results.

Anthropic does not guarantee the accuracy of bioinformatics outputs, and users should follow standard practices for validating computational analyses. This integration is not officially endorsed by or affiliated with the nf-core community.

## Attribution

When publishing results, cite the appropriate pipeline. Citations are available in each nf-core repository's CITATIONS.md file (e.g., https://github.com/nf-core/rnaseq/blob/3.22.2/CITATIONS.md).

## Licenses

- **nf-core pipelines:** MIT License (https://nf-co.re/about)
- **Nextflow:** Apache License, Version 2.0 (https://www.nextflow.io/about-us.html)
- **NCBI SRA Toolkit:** Public Domain (https://github.com/ncbi/sra-tools/blob/master/LICENSE)
````

</details>
