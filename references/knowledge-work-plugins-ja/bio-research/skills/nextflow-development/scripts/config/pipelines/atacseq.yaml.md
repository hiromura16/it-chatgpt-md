# 設定データ　atacseq.yaml

[総合目次](../../../../../../README.md) ｜ [生命科学研究](../../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/config/pipelines/atacseq.yaml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/config/pipelines/atacseq.yaml`

構成情報と設定値。項目名と値は原文を参照してください。

- `3行`　説明:「クロマチンアクセシビリティ解析とピーク呼び出し」
- `5行`　ドキュメントとソース - Note: パイプラインをアップグレードするときにURLでバージョンを更新する
- `15行`　- クロマチンのアクセシビリティ
- `16行`　- クロムラテンを開けて下さい
- `40行`　説明: 「条件/グループ識別子(共有の同じ名前を複製する)」
- `46行`　説明:「R1 FASTQへの絶対パス」
- `52行`　説明:「R2 FASTQ(ペアリングエンドが必要)」への絶対パス
- `59行`　説明:「数値の複製(整数)」
- `63行`　プロンプト:「参照のゲノムがあなたの生物にマッチするのをなぜか」
- `66行`　ラベル:「ヒトGRCh38/hg38(推奨)」
- `67行`　説明:「最新の人間の参照」
- `69行`　ラベル:「ヒトGRCh37/hg19(レガシー)」
- `70行`　説明:「旧人参参照」
- `72行`　ラベル: "マウス mm10"
- `73行`　説明: "マウス参照ゲノム"
- `75行`　推奨事項:「ヒトサンプルのGRCh38にデフォルト」
- `78行`　プロンプト:「シーケンスデータの読み込み長さとは?」
- `82行`　説明: "短い読み込み"
- `85行`　説明: "標準長さ"
- `88行`　説明: 「現代のシーケンサのためのコモンズ」
- `91行`　説明: "長い読み込み"
- `93行`　推奨事項:「FASTQファイルや、正確な長さのレポートをシーケンスする」
- `96行`　プロンプト:「ピークのどのタイプが期待しているのか」
- `99行`　label: "Narrow peaks (ATAC-seq のデフォルト)"
- `100行`　説明:「標準 ATAC-seq オープンクロマチン領域」
- `102行`　ラベル:「ブロードピーク」
- `103行`　説明:「ヒストンマークやより広いアクセシビリティ領域」
- `105行`　推奨事項:「標準ATAC-seqの狭いピークを使用する」
- `108行`　コマンド: "nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq"
- `112行`　log_pattern : 「パイプラインが正常に完了」
- `116行`　nextflow は nf-core/atacseq を実行します\
- `118行`　-profileドッカー\
- `128行`　説明:「修正、重複したアライメント」
- `130行`　説明:「ゲノムブラウザのカバレッジトラック」
- `132行`　説明:「ピークコール(BED形式)」
- `134行`　説明: "Consensusは、レプリカを横断ピーク"
- `139行`　説明:「QCレポートは存在しなければなりません」
- `142行`　説明: "ピーク呼び出しディレクトリ"
- `174行`　- エラー: "低いFRiPスコア"
- `175行`　修正: "protFingerprintのライブラリの複雑性をチェックします。 オーバートランスポジションまたは低品質を示すことができます"
- `176行`　- エラー: "と呼ばれるピークを数える"
- `177行`　修正: "--macs_qvalue 0.1で低いし、使用して--narrow_peakより広いピークのために偽"
- `178行`　- エラー: "高い重複"
- `179行`　修正: "低入力サンプルのノーマル。 パイプラインはデフォルトで削除します。 より深いシーケンシングを検討してください"
- `180行`　- error: "ハイミトコンドリアリード"
- `181行`　修正: "サンプル品質の問題。 デフォルトでMitoのパイプラインフィルタ(--keep_mito false)"

---

## 原文

````text
name: atacseq
version: "2.1.2"
description: "Chromatin accessibility analysis and peak calling"

# Documentation and source - NOTE: Update version in URLs when upgrading pipeline
urls:
  documentation: "https://nf-co.re/atacseq/{version}/"
  parameters: "https://nf-co.re/atacseq/{version}/parameters/"
  output_docs: "https://nf-co.re/atacseq/{version}/docs/output/"
  github: "https://github.com/nf-core/atacseq"
  releases: "https://github.com/nf-core/atacseq/releases"

data_types:
  - ATAC-seq
  - chromatin accessibility
  - open chromatin

detection_hints:
  filename:
    - atac
    - atacseq
    - chromatin
    - accessibility
  directory:
    - atac
    - atacseq
    - chromatin
    - epigenome
    - epigenetics

samplesheet:
  input_types:
    - fastq

  columns:
    - name: sample
      required: true
      type: string
      inference: filename
      description: "Condition/group identifier (replicates share same name)"

    - name: fastq_1
      required: true
      type: path
      inference: auto
      description: "Absolute path to R1 FASTQ"

    - name: fastq_2
      required: true
      type: path
      inference: auto
      description: "Absolute path to R2 FASTQ (paired-end required)"

    - name: replicate
      required: true
      type: integer
      default: 1
      inference: filename
      description: "Replicate number (integer)"

decision_points:
  - parameter: genome
    prompt: "Which reference genome matches your organism?"
    options:
      - value: GRCh38
        label: "Human GRCh38/hg38 (recommended)"
        description: "Latest human reference"
      - value: GRCh37
        label: "Human GRCh37/hg19 (legacy)"
        description: "Older human reference"
      - value: mm10
        label: "Mouse mm10"
        description: "Mouse reference genome"
    default: GRCh38
    recommendation: "Default to GRCh38 for human samples"

  - parameter: read_length
    prompt: "What is the read length of your sequencing data?"
    options:
      - value: 50
        label: "50 bp"
        description: "Short reads"
      - value: 75
        label: "75 bp"
        description: "Standard length"
      - value: 100
        label: "100 bp"
        description: "Common for modern sequencers"
      - value: 150
        label: "150 bp"
        description: "Long reads"
    default: 50
    recommendation: "Check FASTQ files or sequencing report for exact length"

  - parameter: narrow_peak
    prompt: "What type of peaks are you expecting?"
    options:
      - value: "true"
        label: "Narrow peaks (default for ATAC-seq)"
        description: "Standard ATAC-seq open chromatin regions"
      - value: "false"
        label: "Broad peaks"
        description: "For histone marks or broader accessibility regions"
    default: "true"
    recommendation: "Use narrow peaks for standard ATAC-seq"

test_profile:
  command: "nextflow run nf-core/atacseq -r 2.1.2 -profile test,docker --outdir test_atacseq"
  duration: "15 minutes"
  success_indicators:
    - "test_atacseq/multiqc/multiqc_report.html"
  log_pattern: "Pipeline completed successfully"

run_command:
  template: |
    nextflow run nf-core/atacseq \
        -r 2.1.2 \
        -profile docker \
        --input {samplesheet} \
        --outdir {outdir} \
        --genome {genome} \
        --read_length {read_length} \
        -resume

outputs:
  primary:
    - path: "bwa/mergedLibrary/*.mLb.mkD.sorted.bam"
      description: "Filtered, deduplicated alignments"
    - path: "bwa/mergedLibrary/bigwig/*.bigWig"
      description: "Coverage tracks for genome browsers"
    - path: "macs2/narrowPeak/*.narrowPeak"
      description: "Peak calls (BED format)"
    - path: "macs2/narrowPeak/consensus/consensus_peaks.bed"
      description: "Consensus peaks across replicates"

  validation:
    - file: "multiqc/multiqc_report.html"
      check: exists
      description: "QC report must exist"
    - file: "macs2/narrowPeak"
      check: exists
      description: "Peak calls directory"

quality_metrics:
  - name: mapped_reads
    good: ">80%"
    acceptable: "60-80%"
    poor: "<60%"
  - name: mitochondrial
    good: "<20%"
    acceptable: "20-40%"
    poor: ">40%"
  - name: duplicates
    good: "<30%"
    acceptable: "30-50%"
    poor: ">50%"
  - name: frip
    good: ">30%"
    acceptable: "15-30%"
    poor: "<15%"
  - name: tss_enrichment
    good: ">6"
    acceptable: "4-6"
    poor: "<4"

resources:
  min_memory: "8.GB"
  recommended_memory: "32.GB"
  min_cpus: 4
  recommended_cpus: 8
  disk_space: "100.GB"

troubleshooting:
  - error: "Low FRiP score"
    fix: "Check library complexity in plotFingerprint. May indicate over-transposition or low quality"
  - error: "Few peaks called"
    fix: "Lower threshold with --macs_qvalue 0.1 or use --narrow_peak false for broader peaks"
  - error: "High duplicates"
    fix: "Normal for low-input samples. Pipeline removes by default. Consider deeper sequencing"
  - error: "High mitochondrial reads"
    fix: "Sample quality issue. Pipeline filters mito by default (--keep_mito false)"

replicate_patterns:
  - "_rep(\\d+)"
  - "_R(\\d+)_"
  - "_(\\d+)$"
  - "_replicate(\\d+)"
````
