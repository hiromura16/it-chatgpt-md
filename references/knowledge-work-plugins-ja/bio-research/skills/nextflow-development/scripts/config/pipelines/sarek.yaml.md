# 設定データ　sarek.yaml

[総合目次](../../../../../../README.md) ｜ [生命科学研究](../../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/config/pipelines/sarek.yaml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/config/pipelines/sarek.yaml`

構成情報と設定値。項目名と値は原文を参照してください。

- `3行`　説明:「WGS/WESデータ(germlineとソマティック)のVariant呼び出し」
- `5行`　ドキュメントとソース - Note: パイプラインをアップグレードするときにURLでバージョンを更新する
- `16行`　- 全ゲノムシーケンシング
- `17行`　- 全体的なエクセオシーケンシング
- `51行`　説明: "サンプルをグループ化するためのパティエン/サブジェクト識別子"
- `57行`　説明:「サンプル識別子(例、腫瘍、正常)」
- `64行`　説明: "レーンをシーケンシング"
- `71行`　説明:「R1 FASTQへの絶対パス」
- `78行`　説明:「R2 FASTQへの絶対パス」
- `84行`　条件: " input_type in ['bam', 'cram']"
- `85行`　説明: 「BAM/CRAMファイルへの絶対パス」
- `91行`　条件: " input_type in ['bam', 'cram']"
- `92行`　説明:「BAM/CRAM指数への絶対パス」
- `102行`　説明: "0=normal, 1=tumor (ソマティックコールの批判)"
- `106行`　プロンプト: "参照のゲノムが使用されるべきか?"
- `109行`　ラベル:「ヒトGRCh38/hg38(推奨)」
- `110行`　説明:「最も注釈付けサポートで最新の人間参照」
- `112行`　ラベル:「ヒトGRCh37/hg19(レガシー)」
- `113行`　説明: 「古いデータセットとの互換性のために」
- `115行`　ラベル: "マウス mm10"
- `116行`　説明: "マウス参照ゲノム"
- `118行`　推奨事項:「ヒトデータ用GRCh38にデフォルト」
- `121行`　プロンプト:「どのような種類のバリエーションが必要とするのか」
- `124行`　ラベル:「Germline variant(単一サンプル)」
- `125行`　説明:「通常サンプルの継承された変種を見つけるために」
- `126行`　条件:「腫瘍検診検査が認められない」
- `128行`　label: 「非性的変異体(腫瘍異常対)」
- `129行`　説明:「がん変異をマッチングした正常発見」
- `130行`　条件:「腫瘍異常ペア検出」
- `132行`　label: "DeepVariant と Germline" の文字を
- `133行`　説明: "高精度のgermline呼び出し(GPUを必要とする)"
- `135行`　ラベル:「構造的変形と相性」
- `136行`　説明:「SVを含む包括的な腫瘍解析」
- `138行`　推奨事項:「腫瘍/異常ペアが検出された場合、ソマティックツールを使用する」
- `141行`　プロンプト: 「この全量シーケンシング(WES)データ?」
- `144行`　ラベル:「いいえ-全ゲノムシーケンシング(WGS)」
- `145行`　説明:「完全なゲノムの適用範囲」
- `147行`　label: "はい - 全所得シーケンシング(WES)"
- `148行`　説明: "BEDファイルを必要とする --intervals"
- `150行`　推奨事項:「WESの場合、BEDファイル間隔をユーザーに提供しなければなりません」
- `153行`　コマンド: "nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek"
- `157行`　log_pattern : 「パイプラインが正常に完了」
- `161行`　nextflow は nf-core/sarek を実行します\
- `163行`　-profileドッカー\
- `171行`　nextflow は nf-core/sarek を実行します\
- `173行`　-profileドッカー\
- `185行`　説明: "分析読み取りBAMファイル"
- `187行`　説明: "ファイルを呼び出す変数"
- `189行`　説明: "Annotated variants"
- `194行`　説明:「QCレポートは存在しなければなりません」
- `197行`　説明: "BAMsディレクトリを再較正"
- `208行`　- エラー: "BQSR が失敗します"
- `209行`　修正: "genomeで利用可能な既知のサイトをチェックします。標準でない参照のために--skip_bqsrをスキップします"
- `210行`　- エラー: "Mutect2 の変種なし"
- `211行`　修正:「サンプルシートで腫瘍/正常ペアリングを検証する(ステータス欄のチェック:0=normal、1=tumor)」
- `212行`　- エラー: "メモリの外"
- `213行`　修正: "[WGSデータ用] --max_memory '128.GB'
- `214行`　- エラー: "DeepVariant GPUの問題"
- `215行`　修正: 「NVIDIA Docker のランタイムの設定、CPU モードの使用」 を有効化

---

## 原文

````text
name: sarek
version: "3.7.1"
description: "Variant calling for WGS/WES data (germline and somatic)"

# Documentation and source - NOTE: Update version in URLs when upgrading pipeline
urls:
  documentation: "https://nf-co.re/sarek/{version}/"
  parameters: "https://nf-co.re/sarek/{version}/parameters/"
  output_docs: "https://nf-co.re/sarek/{version}/docs/output/"
  github: "https://github.com/nf-core/sarek"
  releases: "https://github.com/nf-core/sarek/releases"

data_types:
  - WGS
  - WES
  - whole genome sequencing
  - whole exome sequencing
  - tumor-normal
  - germline
  - somatic

detection_hints:
  filename:
    - tumor
    - normal
    - germline
    - wgs
    - wes
    - exome
    - dna
    - variant
  directory:
    - variant
    - wgs
    - wes
    - exome
    - germline
    - somatic

samplesheet:
  input_types:
    - fastq
    - bam
    - cram

  columns:
    - name: patient
      required: true
      type: string
      inference: filename
      description: "Patient/subject identifier for grouping samples"

    - name: sample
      required: true
      type: string
      inference: filename
      description: "Sample identifier (e.g., tumor, normal)"

    - name: lane
      required: false
      type: string
      default: "L001"
      inference: filename
      description: "Sequencing lane"

    - name: fastq_1
      required: true
      type: path
      inference: auto
      condition: "input_type == 'fastq'"
      description: "Absolute path to R1 FASTQ"

    - name: fastq_2
      required: false
      type: path
      inference: auto
      condition: "input_type == 'fastq'"
      description: "Absolute path to R2 FASTQ"

    - name: bam
      required: true
      type: path
      inference: auto
      condition: "input_type in ['bam', 'cram']"
      description: "Absolute path to BAM/CRAM file"

    - name: bai
      required: true
      type: path
      inference: auto
      condition: "input_type in ['bam', 'cram']"
      description: "Absolute path to BAM/CRAM index"

    - name: status
      required: false
      type: integer
      allowed:
        - 0
        - 1
      default: 0
      inference: filename
      description: "0=normal, 1=tumor (critical for somatic calling)"

decision_points:
  - parameter: genome
    prompt: "Which reference genome should be used?"
    options:
      - value: GRCh38
        label: "Human GRCh38/hg38 (recommended)"
        description: "Latest human reference with most annotation support"
      - value: GRCh37
        label: "Human GRCh37/hg19 (legacy)"
        description: "For compatibility with older datasets"
      - value: mm10
        label: "Mouse mm10"
        description: "Mouse reference genome"
    default: GRCh38
    recommendation: "Default to GRCh38 for human data"

  - parameter: tools
    prompt: "What type of variant calling do you need?"
    options:
      - value: "haplotypecaller,snpeff"
        label: "Germline variants (single samples)"
        description: "For finding inherited variants in normal samples"
        condition: "no tumor samples detected"
      - value: "mutect2,strelka,snpeff"
        label: "Somatic variants (tumor-normal pairs)"
        description: "For finding cancer mutations with matched normal"
        condition: "tumor-normal pairs detected"
      - value: "haplotypecaller,deepvariant,snpeff"
        label: "Germline with DeepVariant"
        description: "Higher accuracy germline calling (requires GPU)"
      - value: "mutect2,manta,snpeff"
        label: "Somatic with structural variants"
        description: "Comprehensive tumor analysis including SVs"
    default: "haplotypecaller,snpeff"
    recommendation: "Use somatic tools if tumor/normal pairs detected, otherwise germline"

  - parameter: wes
    prompt: "Is this whole exome sequencing (WES) data?"
    options:
      - value: "false"
        label: "No - Whole Genome Sequencing (WGS)"
        description: "Full genome coverage"
      - value: "true"
        label: "Yes - Whole Exome Sequencing (WES)"
        description: "Requires --intervals BED file"
    default: "false"
    recommendation: "If WES, user must provide intervals BED file"

test_profile:
  command: "nextflow run nf-core/sarek -r 3.7.1 -profile test,docker --outdir test_sarek"
  duration: "20 minutes"
  success_indicators:
    - "test_sarek/multiqc/multiqc_report.html"
  log_pattern: "Pipeline completed successfully"

run_command:
  template: |
    nextflow run nf-core/sarek \
        -r 3.7.1 \
        -profile docker \
        --input {samplesheet} \
        --outdir {outdir} \
        --genome {genome} \
        --tools {tools} \
        -resume

  wes_template: |
    nextflow run nf-core/sarek \
        -r 3.7.1 \
        -profile docker \
        --input {samplesheet} \
        --outdir {outdir} \
        --genome {genome} \
        --tools {tools} \
        --wes \
        --intervals {intervals} \
        -resume

outputs:
  primary:
    - path: "preprocessing/recalibrated/*.recal.bam"
      description: "Analysis-ready BAM files"
    - path: "variant_calling/*/*.vcf.gz"
      description: "Variant call files"
    - path: "annotation/snpeff/*.ann.vcf.gz"
      description: "Annotated variants"

  validation:
    - file: "multiqc/multiqc_report.html"
      check: exists
      description: "QC report must exist"
    - file: "preprocessing/recalibrated"
      check: exists
      description: "Recalibrated BAMs directory"

resources:
  min_memory: "16.GB"
  recommended_memory: "64.GB"
  wgs_memory: "128.GB"
  min_cpus: 4
  recommended_cpus: 16
  disk_space: "500.GB"

troubleshooting:
  - error: "BQSR fails"
    fix: "Check known sites available for genome. Skip with --skip_bqsr for non-standard references"
  - error: "Mutect2 no variants"
    fix: "Verify tumor/normal pairing in samplesheet (check status column: 0=normal, 1=tumor)"
  - error: "Out of memory"
    fix: "--max_memory '128.GB' for WGS data"
  - error: "DeepVariant GPU issues"
    fix: "Ensure NVIDIA Docker runtime configured, or use CPU mode"

tumor_normal_keywords:
  tumor:
    - tumor
    - tumour
    - met
    - metastasis
    - primary
    - cancer
    - malignant
  normal:
    - normal
    - germline
    - blood
    - pbmc
    - control
    - healthy
    - matched
````
