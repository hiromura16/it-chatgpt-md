# 設定データ　rnaseq.yaml

[総合目次](../../../../../../README.md) ｜ [生命科学研究](../../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/config/pipelines/rnaseq.yaml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/config/pipelines/rnaseq.yaml`

構成情報と設定値。項目名と値は原文を参照してください。

- `3行`　説明:「遺伝子発現量と差動式解析」
- `5行`　ドキュメントとソース - Note: パイプラインをアップグレードするときにURLでバージョンを更新する
- `16行`　- バルクRNA-seq
- `39行`　説明: "Sample識別子"
- `45行`　説明:「R1 FASTQへの絶対パス」
- `51行`　説明:「R2 FASTQへの絶対パス(シングルエンドの空)」
- `63行`　説明:「ライブラリのストランドネス(自動推奨)」
- `67行`　プロンプト:「参照のゲノムがあなたの生物にマッチするのをなぜか」
- `70行`　ラベル:「ヒトGRCh38/hg38(人間のために推奨される)」
- `71行`　説明:「最新の人間の参照アセンブリ」
- `73行`　ラベル:「ヒトGRCh37/hg19(レガシー)」
- `74行`　説明:「互換性のための古い人間の参照」
- `76行`　ラベル: "マウス mm10/GRCm38"
- `77行`　説明: "マウス参照ゲノム"
- `79行`　ラベル: "Drosophila BDGP6"
- `80行`　説明:「Fruitフライリファレンス」
- `82行`　推奨事項:「ヒトサンプルのGRCh38にデフォルト」
- `85行`　プロンプト: 「アライメント戦略が好まれるのは?」
- `89行`　説明:「最も正確で、差動式の標準」
- `92行`　説明: 「 isoform-level の定量化のための文字」
- `95行`　説明:「メモリの低い要件、より高速」
- `97行`　推奨事項:「使用 star_salmon メモリ禁忌や必要がない場合」
- `100行`　コマンド: "nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq"
- `104行`　log_pattern : 「パイプラインが正常に完了」
- `108行`　nextflow は nf-core/rnaseq を実行します。\
- `110行`　-profileドッカー\
- `120行`　説明:「DESeq2/edgeRの未加工遺伝子カウント」
- `122行`　説明:「TPM正規表現値」
- `124行`　説明: "特定の読み込み"
- `129行`　説明:「QCレポートは存在しなければなりません」
- `132行`　説明: "行列がデータを持っている必要がありますカウント"
- `142行`　- エラー: "STAR インデックスが失敗します"
- `143行`　修正: 「メモリを増加させる」 --max_memory '64.GB' または事前ビルドを提供 --star_index "
- `144行`　- エラー:「低い直線率」
- `145行`　修正:「ゲノムの種を検証する。アダプターの汚染のためのFastQCをチェックする」
- `146行`　- エラー:「故障検出失敗」
- `147行`　修正: "----ストランドされた逆(または転送/非ストランド)で明示的に指定します"

---

## 原文

````text
name: rnaseq
version: "3.22.2"
description: "Gene expression quantification and differential expression analysis"

# Documentation and source - NOTE: Update version in URLs when upgrading pipeline
urls:
  documentation: "https://nf-co.re/rnaseq/{version}/"
  parameters: "https://nf-co.re/rnaseq/{version}/parameters/"
  output_docs: "https://nf-co.re/rnaseq/{version}/docs/output/"
  github: "https://github.com/nf-core/rnaseq"
  releases: "https://github.com/nf-core/rnaseq/releases"

data_types:
  - RNA-seq
  - mRNA-seq
  - bulk RNA-seq

detection_hints:
  filename:
    - rna
    - rnaseq
    - mrna
    - expression
  directory:
    - rnaseq
    - rna
    - expression
    - transcriptome

samplesheet:
  input_types:
    - fastq

  columns:
    - name: sample
      required: true
      type: string
      inference: filename
      description: "Sample identifier"

    - name: fastq_1
      required: true
      type: path
      inference: auto
      description: "Absolute path to R1 FASTQ"

    - name: fastq_2
      required: false
      type: path
      inference: auto
      description: "Absolute path to R2 FASTQ (empty for single-end)"

    - name: strandedness
      required: true
      type: enum
      allowed:
        - auto
        - forward
        - reverse
        - unstranded
      default: "auto"
      inference: default
      description: "Library strandedness (auto recommended)"

decision_points:
  - parameter: genome
    prompt: "Which reference genome matches your organism?"
    options:
      - value: GRCh38
        label: "Human GRCh38/hg38 (recommended for human)"
        description: "Latest human reference assembly"
      - value: GRCh37
        label: "Human GRCh37/hg19 (legacy)"
        description: "Older human reference for compatibility"
      - value: mm10
        label: "Mouse mm10/GRCm38"
        description: "Mouse reference genome"
      - value: BDGP6
        label: "Drosophila BDGP6"
        description: "Fruit fly reference"
    default: GRCh38
    recommendation: "Default to GRCh38 for human samples"

  - parameter: aligner
    prompt: "Which alignment strategy would you prefer?"
    options:
      - value: star_salmon
        label: "STAR + Salmon (recommended)"
        description: "Most accurate, standard for differential expression"
      - value: star_rsem
        label: "STAR + RSEM"
        description: "Better for isoform-level quantification"
      - value: hisat2
        label: "HISAT2"
        description: "Lower memory requirements, faster"
    default: star_salmon
    recommendation: "Use star_salmon unless memory-constrained or need isoforms"

test_profile:
  command: "nextflow run nf-core/rnaseq -r 3.22.2 -profile test,docker --outdir test_rnaseq"
  duration: "15 minutes"
  success_indicators:
    - "test_rnaseq/multiqc/multiqc_report.html"
  log_pattern: "Pipeline completed successfully"

run_command:
  template: |
    nextflow run nf-core/rnaseq \
        -r 3.22.2 \
        -profile docker \
        --input {samplesheet} \
        --outdir {outdir} \
        --genome {genome} \
        --aligner {aligner} \
        -resume

outputs:
  primary:
    - path: "star_salmon/salmon.merged.gene_counts.tsv"
      description: "Raw gene counts for DESeq2/edgeR"
    - path: "star_salmon/salmon.merged.gene_tpm.tsv"
      description: "TPM normalized expression values"
    - path: "star_salmon/*.bam"
      description: "Aligned reads"

  validation:
    - file: "multiqc/multiqc_report.html"
      check: exists
      description: "QC report must exist"
    - file: "star_salmon/salmon.merged.gene_counts.tsv"
      check: non_empty
      description: "Count matrix must have data"

resources:
  min_memory: "8.GB"
  recommended_memory: "32.GB"
  min_cpus: 4
  recommended_cpus: 8
  disk_space: "100.GB"

troubleshooting:
  - error: "STAR index fails"
    fix: "Increase memory with --max_memory '64.GB' or provide pre-built --star_index"
  - error: "Low alignment rate"
    fix: "Verify genome matches species; check FastQC for adapter contamination"
  - error: "Strandedness detection fails"
    fix: "Specify explicitly with --strandedness reverse (or forward/unstranded)"
````
