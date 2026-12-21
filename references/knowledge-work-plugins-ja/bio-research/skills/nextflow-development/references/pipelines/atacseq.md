# nf-core/atacseq

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/pipelines/atacseq.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/pipelines/atacseq.md`

# nf-core/atacseq

**バージョン:** 2.1.2

**公式ドキュメント:** https://nf-co.re/atacseq/2.1.2/
**GitHub: ディレクトリ** https://github.com/nf-core/atacseq

> **注意:** 更新時に、変更を解除し、以下のコマンドでバージョンを更新するために、[リリースページ](https://github.com/nf-core/atacseq/releases) をチェックしてください。

## コンテンツ
- コマンドをテストする
- サンプルシート形式
- パラメーター
- 出力ファイル
- 品質メトリック

## コマンドをテストする

``````text
nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq
``````

期待:〜15分、ピークとビッグウィッグのトラックを作成します。

## サンプルシート形式

``````text
サンプル, fastq_1 , fastq_2 ,複製
制御,/ path/to/ctrl_rep1_R1.fq.gz ,/ path/to/ctrl_rep1_R2.fq.gz ,1
制御,/ path/to/ctrl_rep2_R1.fq.gz ,/ path/to/ctrl_rep2_R2.fq.gz ,2
治療,/ path/to/treat_rep1_R1.fq.gz ,/ path/to/treat_rep1_R2.fq.gz ,1
治療,/ path/to/treat_rep2_R1.fq.gz ,/ path/to/treat_rep2_R2.fq.gz ,2
``````

| コラム | 必須 | 説明 |
|--------|----------|-------------|
| 仕様 | はい | 条件/グループ識別子 |
| fastq_1 | はい | R1への絶対パス |
| fastq_2 | はい | R2への絶対パス(ペアリングエンドが必要) |
| 再コンパイル | はい | 数値の複製(整数) |

### 差分解析のためのデザインファイル
``````text
サンプル、条件
制御、制御
治療、治療
``````

と使用 `--deseq2_design design.csv` .

## パラメーター

### 最小限の実行
``````text
nextflow run nf-core/atacseq -r 2.1.2 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 --read_length 50
``````

### 共通の変数

| パラメータ | 既定値 | 説明 |
|-----------|---------|-------------|
| `--genome` | - | `GRCh38`, `GRCh37`, `mm10` |
| `--read_length` | 50 | MACS2の最適化のための読み取り長さ |
| `--narrow_peak` | ふりがな | 狭いピーク(広いため偽) |
| `--mito_name` | チャルム | ミトコンドリア染色体名 |
| `--keep_mito` | ふりがな | mitochondrial の読み込みを続けてください |
| `--min_reps_consensus` | 1 | コンセンサスピークのための最小レプリカ |

### 差分アクセス性
``````text
--deseq2_design design.csv
``````

## 出力ファイル

``````text
results/
├── bwa/mergedLibrary/ 武蔵野 拓也
│ ├── *.mLb.mkD.sorted.bam # フィルタリング、重複したアライメント
│ └── bigwig/
│ └── *.bigWig # 取材トラック
├── macs2/narrowPeak/
│ ├── *.narrowPeak # Peak 呼び出し
│ └── コンセンサス/
│ └ consensus_peaks.bed # レプリカを通したピーク
├──ディープツール/
│ ├── 建築・建築の複雑さ
│ └── プロファイド/ # TSS の濃縮
├── deseq2/ # --deseq2_design 提供
└──マルチク/
``````

**主出力:**
- `*.mLb.mkD.sorted.bam` : 解析対応アライメント
- `*.narrowPeak` : MACS2ピークコール(BED形式)
- `consensus_peaks.bed` : レプリカを横断コンセンサスピーク
- `*.bigWig` : ゲノムブラウザのトラック

## 品質メトリック

| メトリック | おすすめ | 対応可 | ポーア |
|--------|------|------------|------|
| 地図された読み込み | >80% | 60-80% | &lt;60% |
| 藤井 美 | &lt;20% | 20-40% | >40% |
| 重複する | &lt;30% | 30-50% | >50% |
| FRiP | >30% | 15-30% | &lt;15% |
| TSSの充実 | >6 | 4-6 | &lt;4 |

**片面サイズ** : 核分周期(～50bp核変性、〜200bpモノヌクレオソーム)を提示する必要があります。

## ダウンストリーム解析

``````text
library(ChIPseeker)
library(GenomicRanges)
peaks <- import("consensus_peaks.bed")
peakAnno <- annotatePeak(peaks, TxDb = TxDb.Hsapiens.UCSC.hg38.knownGene)
``````

**モチーフ解析:**
``````text
findMotifsGenome.pl consensus_peaks.bed hg38 motifs/ -size 200
``````

## 問題への対処

**低いFRiP** : ライブラリの複雑性をチェックする `plotFingerprint/` . 5月は転写を示します。

**ピークを下る** : 低いしきい値と `--macs_qvalue 0.1` または使用 `--narrow_peak false` より広いピークのために。

**高い重複** : デフォルトで削除する低入力のパイプラインはノーマルです。

## 詳細情報

- **完全な変数のリスト:** https://nf-co.re/atacseq/2.1.2/parameters/
- **出力文書:** https://nf-co.re/atacseq/2.1.2/docs/output/
- **使用法の文書:** https://nf-co.re/atacseq/2.1.2/docs/usage/

---

<details>
<summary>原文を開く</summary>

````text
# nf-core/atacseq

**Version:** 2.1.2

**Official Documentation:** https://nf-co.re/atacseq/2.1.2/
**GitHub:** https://github.com/nf-core/atacseq

> **Note:** When updating to a new version, check the [releases page](https://github.com/nf-core/atacseq/releases) for breaking changes and update the version in commands below.

## Contents
- [Test command](#test-command)
- [Samplesheet format](#samplesheet-format)
- [Parameters](#parameters)
- [Output files](#output-files)
- [Quality metrics](#quality-metrics)

## Test command

```bash
nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq
```

Expected: ~15 min, creates peaks and BigWig tracks.

## Samplesheet format

```csv
sample,fastq_1,fastq_2,replicate
CONTROL,/path/to/ctrl_rep1_R1.fq.gz,/path/to/ctrl_rep1_R2.fq.gz,1
CONTROL,/path/to/ctrl_rep2_R1.fq.gz,/path/to/ctrl_rep2_R2.fq.gz,2
TREATMENT,/path/to/treat_rep1_R1.fq.gz,/path/to/treat_rep1_R2.fq.gz,1
TREATMENT,/path/to/treat_rep2_R1.fq.gz,/path/to/treat_rep2_R2.fq.gz,2
```

| Column | Required | Description |
|--------|----------|-------------|
| sample | Yes | Condition/group identifier |
| fastq_1 | Yes | Absolute path to R1 |
| fastq_2 | Yes | Absolute path to R2 (paired-end required) |
| replicate | Yes | Replicate number (integer) |

### Design file for differential analysis
```csv
sample,condition
CONTROL,control
TREATMENT,treatment
```

Use with `--deseq2_design design.csv`.

## Parameters

### Minimal run
```bash
nextflow run nf-core/atacseq -r 2.1.2 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 --read_length 50
```

### Common parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--genome` | - | `GRCh38`, `GRCh37`, `mm10` |
| `--read_length` | 50 | Read length for MACS2 optimization |
| `--narrow_peak` | true | Narrow peaks (false for broad) |
| `--mito_name` | chrM | Mitochondrial chromosome name |
| `--keep_mito` | false | Keep mitochondrial reads |
| `--min_reps_consensus` | 1 | Min replicates for consensus peaks |

### Differential accessibility
```bash
--deseq2_design design.csv
```

## Output files

```
results/
├── bwa/mergedLibrary/
│   ├── *.mLb.mkD.sorted.bam     # Filtered, deduplicated alignments
│   └── bigwig/
│       └── *.bigWig             # Coverage tracks
├── macs2/narrowPeak/
│   ├── *.narrowPeak             # Peak calls
│   └── consensus/
│       └── consensus_peaks.bed  # Merged peaks across replicates
├── deeptools/
│   ├── plotFingerprint/         # Library complexity
│   └── plotProfile/             # TSS enrichment
├── deseq2/                      # If --deseq2_design provided
└── multiqc/
```

**Key outputs:**
- `*.mLb.mkD.sorted.bam`: Analysis-ready alignments
- `*.narrowPeak`: MACS2 peak calls (BED format)
- `consensus_peaks.bed`: Consensus peaks across replicates
- `*.bigWig`: Genome browser tracks

## Quality metrics

| Metric | Good | Acceptable | Poor |
|--------|------|------------|------|
| Mapped reads | >80% | 60-80% | <60% |
| Mitochondrial | <20% | 20-40% | >40% |
| Duplicates | <30% | 30-50% | >50% |
| FRiP | >30% | 15-30% | <15% |
| TSS enrichment | >6 | 4-6 | <4 |

**Fragment size**: Should show nucleosomal periodicity (~50bp nucleosome-free, ~200bp mono-nucleosome).

## Downstream analysis

```r
library(ChIPseeker)
library(GenomicRanges)
peaks <- import("consensus_peaks.bed")
peakAnno <- annotatePeak(peaks, TxDb = TxDb.Hsapiens.UCSC.hg38.knownGene)
```

**Motif analysis:**
```bash
findMotifsGenome.pl consensus_peaks.bed hg38 motifs/ -size 200
```

## Troubleshooting

**Low FRiP**: Check library complexity in `plotFingerprint/`. May indicate over-transposition.

**Few peaks**: Lower threshold with `--macs_qvalue 0.1` or use `--narrow_peak false` for broader peaks.

**High duplicates**: Normal for low-input; pipeline removes by default.

## More Information

- **Full parameter list:** https://nf-co.re/atacseq/2.1.2/parameters/
- **Output documentation:** https://nf-co.re/atacseq/2.1.2/docs/output/
- **Usage documentation:** https://nf-co.re/atacseq/2.1.2/docs/usage/
````

</details>
