# nf-core/rnaseq

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/pipelines/rnaseq.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/pipelines/rnaseq.md`

# nf-core/rnaseq

**バージョン:** 3.22.2

**公式ドキュメント:** https://nf-co.re/rnaseq/3.22.2/
**GitHub: ディレクトリ** https://github.com/nf-core/rnaseq

> **注意:** 更新時に、変更を解除し、以下のコマンドでバージョンを更新するために、[リリースページ](https://github.com/nf-core/rnaseq/releases) をチェックしてください。

## コンテンツ
- コマンドをテストする
- サンプルシート形式
- パラメーター
- 出力ファイル
- ダウンストリーム解析

## コマンドをテストする

``````text
nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq
``````

予想:～15分、作成1`multiqc/multiqc_report.html`。

## サンプルシート形式

``````text
サンプル, fastq_1 , fastq_2 ,ストランドネス
CONTROL_REP1 ,/ path/to/ctrl1_R1.fq.gz ,/ path/to/ctrl1_R2.fq.gz ,自動
CONTROL_REP2 ,/ path/to/ctrl2_R1.fq.gz ,/ path/to/ctrl2_R2.fq.gz ,自動
TREATMENT_REP1 ,/ path/to/treat1_R1.fq.gz ,/ path/to/treat1_R2.fq.gz ,自動
``````

| コラム | 必須 | バリュー |
|--------|----------|--------|
| 仕様 | はい | 英数字、アンダースコア許可 |
| fastq_1 | はい | R1への絶対パス |
| fastq_2 | いいえ | R2への絶対パス(シングルエンドの空) |
| ストランドディネス | はい | `auto`, `forward`, `reverse`, `unstranded` |

**構造ガイド:**
- `auto` : データの不対応(推奨)
- `forward` : TruSeq は、dUTP プロトコルをストランド
- `reverse` : ライセンスベースのプロトコル
- `unstranded` : 非ストランドプロトコル

## パラメーター

### 最小限の実行
``````text
nextflow run nf-core/rnaseq -r 3.22.2 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38
``````

### 共通の変数

| パラメータ | 既定値 | 説明 |
|-----------|---------|-------------|
| `--aligner` | `star_salmon` | オプション: `star_salmon` , `star_rsem` , `hisat2` |
| `--genome` | - | `GRCh38`, `GRCh37`, `mm10`, `BDGP6` |
| `--pseudo_aligner` | - | 擬似アライメントのみ`salmon`に設定 |
| `--skip_trimming` | ふりがな | アダプターのトリミングをスキップする |
| `--skip_alignment` | ふりがな | 疑似アライメントのみ |

### カスタムリファレンス
``````text
--fasta /path/to/genome.fa \
--gtf /path/to/annotation.gtf \
--star_index /path/to/star/  # オプション、 absent が存在しない場合ビルド
``````

## 出力ファイル

``````text
results/
├── star_salmon/
│ ├── salmon.merged.gene_counts.tsv # DESeq2の生数
│ ├── salmon.merged.gene_tpm.tsv # TPM 値
│ └──。
├──マルチqc/
│ └── multiqc_report.html # QC 概要
└── pipeline_info/
``````

**主出力:**
- `salmon.merged.gene_counts.tsv` : DESeq2/edgeR の入力
- `salmon.merged.gene_tpm.tsv` : 正規表現

## ダウンストリーム解析

``````text
library(DESeq2)
counts <- read.delim("salmon.merged.gene_counts.tsv", row.names=1)
coldata <- data.frame(
    condition = factor(c("control", "control", "treatment", "treatment"))
)
dds <- DESeqDataSetFromMatrix(
    countData = round(counts),
    colData = coldata,
    design = ~ condition
)
dds <- DESeq(dds)
res <- results(dds, contrast = c("condition", "treatment", "control"))
``````

## 問題への対処

**STAR インデックスが失敗する** : メモリを増加させる `--max_memory '64.GB'` または事前構築されたものを提供して下さい `--star_index` .

**低い直線率** : ゲノムの種を検証し、アダプターの汚染のためにFastQCを確認してください。

**強度検出が失敗します** : 明示的に `--strandedness reverse` で指定します。

## 詳細情報

- **完全な変数のリスト:** https://nf-co.re/rnaseq/3.22.2/parameters/
- **出力文書:** https://nf-co.re/rnaseq/3.22.2/docs/output/
- **使用法の文書:** https://nf-co.re/rnaseq/3.22.2/docs/usage/

---

<details>
<summary>原文を開く</summary>

````text
# nf-core/rnaseq

**Version:** 3.22.2

**Official Documentation:** https://nf-co.re/rnaseq/3.22.2/
**GitHub:** https://github.com/nf-core/rnaseq

> **Note:** When updating to a new version, check the [releases page](https://github.com/nf-core/rnaseq/releases) for breaking changes and update the version in commands below.

## Contents
- [Test command](#test-command)
- [Samplesheet format](#samplesheet-format)
- [Parameters](#parameters)
- [Output files](#output-files)
- [Downstream analysis](#downstream-analysis)

## Test command

```bash
nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq
```

Expected: ~15 min, creates `multiqc/multiqc_report.html`.

## Samplesheet format

```csv
sample,fastq_1,fastq_2,strandedness
CONTROL_REP1,/path/to/ctrl1_R1.fq.gz,/path/to/ctrl1_R2.fq.gz,auto
CONTROL_REP2,/path/to/ctrl2_R1.fq.gz,/path/to/ctrl2_R2.fq.gz,auto
TREATMENT_REP1,/path/to/treat1_R1.fq.gz,/path/to/treat1_R2.fq.gz,auto
```

| Column | Required | Values |
|--------|----------|--------|
| sample | Yes | Alphanumeric, underscores allowed |
| fastq_1 | Yes | Absolute path to R1 |
| fastq_2 | No | Absolute path to R2 (empty for single-end) |
| strandedness | Yes | `auto`, `forward`, `reverse`, `unstranded` |

**Strandedness guide:**
- `auto`: Inferred from data (recommended)
- `forward`: TruSeq Stranded, dUTP protocols
- `reverse`: Ligation-based protocols
- `unstranded`: Non-stranded protocols

## Parameters

### Minimal run
```bash
nextflow run nf-core/rnaseq -r 3.22.2 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38
```

### Common parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--aligner` | `star_salmon` | Options: `star_salmon`, `star_rsem`, `hisat2` |
| `--genome` | - | `GRCh38`, `GRCh37`, `mm10`, `BDGP6` |
| `--pseudo_aligner` | - | Set to `salmon` for pseudo-alignment only |
| `--skip_trimming` | false | Skip adapter trimming |
| `--skip_alignment` | false | Pseudo-alignment only |

### Custom reference
```bash
--fasta /path/to/genome.fa \
--gtf /path/to/annotation.gtf \
--star_index /path/to/star/  # Optional, builds if absent
```

## Output files

```
results/
├── star_salmon/
│   ├── salmon.merged.gene_counts.tsv    # Raw counts for DESeq2
│   ├── salmon.merged.gene_tpm.tsv       # TPM values
│   └── *.bam                            # Alignments
├── multiqc/
│   └── multiqc_report.html              # QC summary
└── pipeline_info/
```

**Key outputs:**
- `salmon.merged.gene_counts.tsv`: Input for DESeq2/edgeR
- `salmon.merged.gene_tpm.tsv`: Normalized expression

## Downstream analysis

```r
library(DESeq2)
counts <- read.delim("salmon.merged.gene_counts.tsv", row.names=1)
coldata <- data.frame(
    condition = factor(c("control", "control", "treatment", "treatment"))
)
dds <- DESeqDataSetFromMatrix(
    countData = round(counts),
    colData = coldata,
    design = ~ condition
)
dds <- DESeq(dds)
res <- results(dds, contrast = c("condition", "treatment", "control"))
```

## Troubleshooting

**STAR index fails**: Increase memory with `--max_memory '64.GB'` or provide pre-built `--star_index`.

**Low alignment rate**: Verify genome matches species; check FastQC for adapter contamination.

**Strandedness detection fails**: Specify explicitly with `--strandedness reverse`.

## More Information

- **Full parameter list:** https://nf-co.re/rnaseq/3.22.2/parameters/
- **Output documentation:** https://nf-co.re/rnaseq/3.22.2/docs/output/
- **Usage documentation:** https://nf-co.re/rnaseq/3.22.2/docs/usage/
````

</details>
