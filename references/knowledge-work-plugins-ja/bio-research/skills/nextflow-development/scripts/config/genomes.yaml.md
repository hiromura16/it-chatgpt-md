# 設定データ　genomes.yaml

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/config/genomes.yaml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/config/genomes.yaml`

構成情報と設定値。項目名と値は原文を参照してください。

- `1行`　ゲノムマッピングをnfコアパイプラインに
- `2行`　生物名(GEO/SRAに表示されているように)をiGenomesキーにマップする
- `10行`　メモ:「主人公のゲノム」
- `16行`　メモ:「レガシーの人間の参照、まだいくつかの臨床データに使用されます」
- `19行`　「ムス・ムスカルス」:
- `23行`　ノート:「マウス参照ゲノムを流す」
- `25行`　「ムス・ムスカルス(レガシー)」:
- `29行`　ノート:「レガシーマウス参照」
- `32行`　「サクチャロマイセス・セリヴィシア」:
- `35行`　エイリアス: ["yeast", "sacCer3", "S288C", "budding酵母"]
- `36行`　ノート:「S288C参照緊張」
- `38行`　フルーツフライ
- `39行`　「ドロフィリア・メラノガスター」:
- `42行`　エイリアス: ["fly", "dm6", "fruit fly", "Dmel"]
- `43行`　ノート:「ベルキーリードロファゲノムプロジェクトリリース6」
- `46行`　「カエノハブジチ炎のエルガンド」:
- `50行`　メモ:「WormBaseリファレンス」
- `57行`　ノート:「ゲノム参照コンソーシアムゼブラフィッシュビルド11」
- `60行`　「アラビドプシス・サルアナ」:
- `63行`　エイリアス: [「アラビドープシス」、 「三重クレズ」、「アタ」]
- `64行`　ノート:「アラブイドプシス情報資源v10」
- `67行`　「ラタス・ノーヴェギカス」:
- `74行`　「ガルース・ガラス」:
- `78行`　ノート:「ゲノム参考コンソーシアムチキンビルド6a」
- `85行`　ノート:「スワインゲノムアセンブリ11.1」
- `88行`　「ボス・タウルス」:
- `92行`　ノート:「USDA ARSアセンブリ」
- `95行`　「Canis lupus が知っている」:
- `99行`　ノート:「ブロード・インスティテュート・カンファム3.1」
- `102行`　「エクセノパス熱帯」:
- `106行`　ノート:「JGIアセンブリ版4.2」
- `109行`　「Zea の可能性があります」:
- `113行`　ノート:「B73参照ゲノムv5」
- `116行`　「オリーザ・サティバ」:
- `120行`　ノート:「国際米ゲノムシークエンシングプロジェクト」
- `122行`　E. コイ(一般的な細菌モデル)
- `123行`　「エスチェリチア・コリ」:
- `127行`　ノート:「特定の緊張の参照を使用して下さい;K-12 MG1655共通」
- `129行`　フィッションイースト
- `130行`　「シゾサクチャロマイセスポンブ」:
- `133行`　エイリアス: [「フィシジョンイースト」、「S.ポンブ」、「Spom」]
- `134行`　メモ:「PomBaseリファレンス」
- `136行`　ライブラリ戦略に基づくパイプラインマッピング

---

## 原文

````text
# Organism to Genome Mapping for nf-core Pipelines
# Maps organism names (as they appear in GEO/SRA) to iGenomes keys

organisms:
  # Human
  "Homo sapiens":
    genome: "GRCh38"
    taxid: 9606
    aliases: ["human", "hg38", "GRCh38"]
    notes: "Primary human reference genome"

  "Homo sapiens (legacy)":
    genome: "GRCh37"
    taxid: 9606
    aliases: ["hg19", "GRCh37"]
    notes: "Legacy human reference, still used for some clinical data"

  # Mouse
  "Mus musculus":
    genome: "GRCm39"
    taxid: 10090
    aliases: ["mouse", "mm39", "GRCm39"]
    notes: "Current mouse reference genome"

  "Mus musculus (legacy)":
    genome: "GRCm38"
    taxid: 10090
    aliases: ["mm10", "GRCm38"]
    notes: "Legacy mouse reference"

  # Yeast
  "Saccharomyces cerevisiae":
    genome: "R64-1-1"
    taxid: 4932
    aliases: ["yeast", "sacCer3", "S288C", "budding yeast"]
    notes: "S288C reference strain"

  # Fruit fly
  "Drosophila melanogaster":
    genome: "BDGP6"
    taxid: 7227
    aliases: ["fly", "dm6", "fruit fly", "Dmel"]
    notes: "Berkeley Drosophila Genome Project release 6"

  # Worm
  "Caenorhabditis elegans":
    genome: "WBcel235"
    taxid: 6239
    aliases: ["worm", "ce11", "C. elegans", "Cele"]
    notes: "WormBase reference"

  # Zebrafish
  "Danio rerio":
    genome: "GRCz11"
    taxid: 7955
    aliases: ["zebrafish", "danRer11", "Drer"]
    notes: "Genome Reference Consortium Zebrafish Build 11"

  # Arabidopsis
  "Arabidopsis thaliana":
    genome: "TAIR10"
    taxid: 3702
    aliases: ["arabidopsis", "thale cress", "Atha"]
    notes: "The Arabidopsis Information Resource v10"

  # Rat
  "Rattus norvegicus":
    genome: "Rnor_6.0"
    taxid: 10116
    aliases: ["rat", "rn6", "Rnor"]
    notes: "Rnor 6.0 reference"

  # Chicken
  "Gallus gallus":
    genome: "GRCg6a"
    taxid: 9031
    aliases: ["chicken", "galGal6", "Ggal"]
    notes: "Genome Reference Consortium Chicken Build 6a"

  # Pig
  "Sus scrofa":
    genome: "Sscrofa11.1"
    taxid: 9823
    aliases: ["pig", "susScr11", "Sscr"]
    notes: "Swine genome assembly 11.1"

  # Cow
  "Bos taurus":
    genome: "ARS-UCD1.2"
    taxid: 9913
    aliases: ["cow", "bosTau9", "cattle", "Btau"]
    notes: "USDA ARS assembly"

  # Dog
  "Canis lupus familiaris":
    genome: "CanFam3.1"
    taxid: 9615
    aliases: ["dog", "canFam3", "Clup"]
    notes: "Broad Institute CanFam3.1"

  # Frog
  "Xenopus tropicalis":
    genome: "JGI_4.2"
    taxid: 8364
    aliases: ["frog", "xenTro9", "Xtro"]
    notes: "JGI assembly version 4.2"

  # Maize/Corn
  "Zea mays":
    genome: "Zm-B73-REFERENCE-NAM-5.0"
    taxid: 4577
    aliases: ["maize", "corn", "Zmay"]
    notes: "B73 reference genome v5"

  # Rice
  "Oryza sativa":
    genome: "IRGSP-1.0"
    taxid: 39947
    aliases: ["rice", "Osat"]
    notes: "International Rice Genome Sequencing Project"

  # E. coli (common bacterial model)
  "Escherichia coli":
    genome: null
    taxid: 562
    aliases: ["E. coli", "Ecol"]
    notes: "Use specific strain reference; K-12 MG1655 common"

  # Fission yeast
  "Schizosaccharomyces pombe":
    genome: "ASM294v2"
    taxid: 4896
    aliases: ["fission yeast", "S. pombe", "Spom"]
    notes: "PomBase reference"

# Pipeline mapping based on library strategy
pipeline_suggestions:
  "RNA-SEQ": "rnaseq"
  "ATAC-SEQ": "atacseq"
  "CHIP-SEQ": "chipseq"
  "WGS": "sarek"
  "WXS": "sarek"
  "EXOME": "sarek"
  "AMPLICON": "ampliseq"
  "BISULFITE-SEQ": "methylseq"
  "HI-C": "hic"
  "MIRNA-SEQ": "smrnaseq"
  "RRBS": "methylseq"
````
