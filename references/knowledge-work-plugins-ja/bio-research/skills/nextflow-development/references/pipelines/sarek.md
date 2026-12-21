# nf-core/sarek

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/pipelines/sarek.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/pipelines/sarek.md`

# nf-core/sarek

**バージョン:** 3.7.1

**公式ドキュメント:** https://nf-co.re/sarek/3.7.1/
**GitHub: ディレクトリ** https://github.com/nf-core/sarek

> **注意:** 更新時に、変更を解除し、以下のコマンドでバージョンを更新するために、[リリースページ](https://github.com/nf-core/sarek/releases) をチェックしてください。

## コンテンツ
- コマンドをテストする
- サンプルシート形式
- 多彩な呼出しモード
- パラメーター
- 出力ファイル

## コマンドをテストする

``````text
nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek
``````

期待:〜20分、整列されたBAMと多様なコールを作成します。

## サンプルシート形式

### ファーストQから
``````text
患者,標本,車線, fastq_1 , fastq_2
患者1、腫瘍、L001、/ path/to/tumor_L001_R1.fq.gz、/ path/to/tumor_L001_R2.fq.gz
患者1、腫瘍、L002、/ path/to/tumor_L002_R1.fq.gz 、/ path/to/tumor_L002_R2.fq.gz
患者1、正常、L001、/ path/to/normal_R1.fq.gz、/ path/to/normal_R2.fq.gz
``````

### BAM/CRAMから
``````text
患者,サンプル,赤ん坊,湾
患者1、腫瘍、/ path/to/tumor.bam ,/ path/to/tumor.bam.bai
患者1,normal,/ path/to/normal.bam ,/ path/to/normal.bam.bai
``````

### 腫瘍/異常状態
``````text
患者、サンプル、車線、 fastq_1 、 fastq_2 、 スタタス
患者1、腫瘍、L001、 tumor_R1.fq.gz、 tumor_R2.fq.gz、1
患者1、正常、L001、 normal_R1.fq.gz、 normal_R2.fq.gz、0
``````

`status` : 0 = 正常、1 = 腫瘍

## 多彩な呼出しモード

### ガームリン(単一サンプル)
``````text
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --tools haplotypecaller,snpeff
``````

### ソマチック(腫瘍常態ペア)
``````text
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --tools mutect2,strelka,snpeff
``````

### WES(事例)
``````text
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --wes --intervals /path/to/targets.bed \
    --tools haplotypecaller,snpeff
``````

### ジョイントガームリン(コホート)
``````text
--tools haplotypecaller --joint_germline
``````

## パラメーター

### 利用可能なツール

**ガームリンの発信者:**
- `haplotypecaller` : ガットク・ハプロタイプ・コール
- `freebayes` : 無料のベイ
- `deepvariant` : DeepVariant (GPUオプション)
- `strelka` : シュテルカ2 germline

**社会的な発信者:**
- `mutect2` : ガットクミュート2
- `strelka` : シュテルカ2ソマチック
- `manta` : 構造体

**CNV の呼び出し者:**
- `ascat` : コピー番号
- `controlfreec` : CNV検出
- `tiddit` : SV 呼び出し

**注釈:**
- `snpeff` : 機能的アノテーション
- `vep` : 多様効果予測者

### 主パラメーター

| パラメータ | 既定値 | 説明 |
|-----------|---------|-------------|
| `--tools` | - | ツールのコンマ区切りリスト |
| `--genome` | - | `GRCh38`, `GRCh37` |
| `--wes` | ふりがな | 試験モード(要します `--intervals` ) |
| `--intervals` | - | 対象地域向けBEDファイル |
| `--joint_germline` | ふりがな | 共同コールコホーツ |
| `--skip_bqsr` | ふりがな | ベース品質再キャリブレーションをスキップ |

## 出力ファイル

``````text
results/
├──前処理/
│ └──再校正/ #分析準備BAM
│ └──。recal.bam
├── variant_calling/
│ ├── ハプロン・ガームリン・VCF
│ ├── 変異2/ # ソマティックVCF(フィルタリング)
│ └── strelka/
├── アノテーション/
│ └── snpeff/ # 注釈付き VCF
└──マルチク/
``````

## 問題への対処

**BQSR が失敗する** : ゲノムで利用可能な既知のサイトをチェックします。標準外参照の場合は、`--skip_bqsr` でスキップします。

**Mutect2 は変種しません** : 腫瘍/通常サンプルシートのペアリング(`status`列)を確認します。

**メモリの外** : `--max_memory '128.GB'` WGS 用

**ディープファリアントGPU** : NVIDIA Docker ランタイムの設定を確認します。

## 詳細情報

- **完全な変数のリスト:** https://nf-co.re/sarek/3.7.1/parameters/
- **出力文書:** https://nf-co.re/sarek/3.7.1/docs/output/
- **使用法の文書:** https://nf-co.re/sarek/3.7.1/docs/usage/

---

<details>
<summary>原文を開く</summary>

````text
# nf-core/sarek

**Version:** 3.7.1

**Official Documentation:** https://nf-co.re/sarek/3.7.1/
**GitHub:** https://github.com/nf-core/sarek

> **Note:** When updating to a new version, check the [releases page](https://github.com/nf-core/sarek/releases) for breaking changes and update the version in commands below.

## Contents
- [Test command](#test-command)
- [Samplesheet format](#samplesheet-format)
- [Variant calling modes](#variant-calling-modes)
- [Parameters](#parameters)
- [Output files](#output-files)

## Test command

```bash
nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek
```

Expected: ~20 min, creates aligned BAMs and variant calls.

## Samplesheet format

### From FASTQ
```csv
patient,sample,lane,fastq_1,fastq_2
patient1,tumor,L001,/path/to/tumor_L001_R1.fq.gz,/path/to/tumor_L001_R2.fq.gz
patient1,tumor,L002,/path/to/tumor_L002_R1.fq.gz,/path/to/tumor_L002_R2.fq.gz
patient1,normal,L001,/path/to/normal_R1.fq.gz,/path/to/normal_R2.fq.gz
```

### From BAM/CRAM
```csv
patient,sample,bam,bai
patient1,tumor,/path/to/tumor.bam,/path/to/tumor.bam.bai
patient1,normal,/path/to/normal.bam,/path/to/normal.bam.bai
```

### With tumor/normal status
```csv
patient,sample,lane,fastq_1,fastq_2,status
patient1,tumor,L001,tumor_R1.fq.gz,tumor_R2.fq.gz,1
patient1,normal,L001,normal_R1.fq.gz,normal_R2.fq.gz,0
```

`status`: 0 = normal, 1 = tumor

## Variant calling modes

### Germline (single sample)
```bash
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --tools haplotypecaller,snpeff
```

### Somatic (tumor-normal pair)
```bash
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --tools mutect2,strelka,snpeff
```

### WES (exome)
```bash
nextflow run nf-core/sarek -r 3.7.1 -profile docker \
    --input samplesheet.csv --outdir results --genome GRCh38 \
    --wes --intervals /path/to/targets.bed \
    --tools haplotypecaller,snpeff
```

### Joint germline (cohort)
```bash
--tools haplotypecaller --joint_germline
```

## Parameters

### Available tools

**Germline callers:**
- `haplotypecaller`: GATK HaplotypeCaller
- `freebayes`: FreeBayes
- `deepvariant`: DeepVariant (GPU optional)
- `strelka`: Strelka2 germline

**Somatic callers:**
- `mutect2`: GATK Mutect2
- `strelka`: Strelka2 somatic
- `manta`: Structural variants

**CNV callers:**
- `ascat`: Copy number
- `controlfreec`: CNV detection
- `tiddit`: SV calling

**Annotation:**
- `snpeff`: Functional annotation
- `vep`: Variant Effect Predictor

### Key parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--tools` | - | Comma-separated list of tools |
| `--genome` | - | `GRCh38`, `GRCh37` |
| `--wes` | false | Exome mode (requires `--intervals`) |
| `--intervals` | - | BED file for targeted regions |
| `--joint_germline` | false | Joint calling for cohorts |
| `--skip_bqsr` | false | Skip base quality recalibration |

## Output files

```
results/
├── preprocessing/
│   └── recalibrated/           # Analysis-ready BAMs
│       └── *.recal.bam
├── variant_calling/
│   ├── haplotypecaller/        # Germline VCFs
│   ├── mutect2/                # Somatic VCFs (filtered)
│   └── strelka/
├── annotation/
│   └── snpeff/                 # Annotated VCFs
└── multiqc/
```

## Troubleshooting

**BQSR fails**: Check known sites available for genome. Skip with `--skip_bqsr` for non-standard references.

**Mutect2 no variants**: Verify tumor/normal pairing in samplesheet (check `status` column).

**Out of memory**: `--max_memory '128.GB'` for WGS.

**DeepVariant GPU**: Ensure NVIDIA Docker runtime configured.

## More Information

- **Full parameter list:** https://nf-co.re/sarek/3.7.1/parameters/
- **Output documentation:** https://nf-co.re/sarek/3.7.1/docs/output/
- **Usage documentation:** https://nf-co.re/sarek/3.7.1/docs/usage/
````

</details>
