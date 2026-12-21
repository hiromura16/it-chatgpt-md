# スクバース品質管理ガイドライン

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/single-cell-rna-qc/references/scverse_qc_guidelines.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/single-cell-rna-qc/references/scverse_qc_guidelines.md`

# スクバース品質管理ガイドライン

この文書は、単一セルRNA-seqデータの品質制御のベストプラクティスに関する詳細な情報を提供し、スカバーエコシステム推奨事項に従います。

## 品質管理のメートル

### カウント深さ(総数)
- **対策とは** : UMI/reads/reads/cellの総数
- **重要な理由** : 低数のセルは、空の小数、破片、または、不十分な細胞が捕捉される可能性があります。
- **典型的な範囲** : 1セルあたりの500〜50,000カウント(プロトコルによる)
- **レッドフラグ** : 品種分布は、高品質・低品質の細胞の混合を示す場合があります

### 遺伝子検出(細胞ごとの遺伝子)
- **対策とは** : 遺伝子数 1個以上
- **重要な理由** : 数の深さで強く相関し、低値が悪いキャプチャを示しています
- **典型的な範囲** : 細胞ごとの200-5,000遺伝子
- **レッドフラグ** : 非常に低い値(&lt;200)は技術的な失敗を示唆

### ミツトコンドリアコンテンツ
- **対策とは** : ミトコンドリア遺伝子のカウント率
- **重要な理由** : 高MT%は、細胞のストレス、アポトーシス、または細胞を溶かした。
- **典型的な範囲** : ほとんどの組織の &lt;5%、代謝活性細胞の 10 まで 15%
- **種別パターン**:
  - マウス: 遺伝子は 'mt-' (例、mt-Nd1、mt-Co1) で始まります
  - 人間:遺伝子は「MT-」から始まります(例、MT-ND1、MT-CO1)
- **コンテキストの問題** : 一部の細胞タイプ(心筋細胞、ニューロン)は、自然にMT含有量が高い

### 立法コンテンツ
- **対策とは** : リボソームタンパク質遺伝子の比率
- **重要な理由** : 細胞の状態や汚染を示すことができます。
- **パターン** : 遺伝子は「Rpl'/'RPL」(大小)または「Rps'/'RPS」(小小)で始まります。
- **注意:** : 高解像度のコンテンツは必ずしも悪いわけではありません - 代謝活性細胞はより一層のものを持っています

### Hemoglobin コンテンツ
- **対策とは** :ヘモグロビン遺伝子からのカウントの割合
- **重要な理由** : 血液汚染を非血液組織に誘導する
- **パターン** : 遺伝子マッチング「^Hb[^(p)]」または「^HB[^(P)」)」(Hbp1/HBP1)を除く
- **使用する場面** : 組織試料(脳、肝臓等)の部分的に重要なこと

## MAD-Based フィルタリング ライエーター

### なぜ MAD ではなく固定境界?

固定しきい値(例えば、&lt;500遺伝子の細胞を除去する)が失敗するので:
- 異なるプロトコルは異なる範囲を収めます
- 別の組織に異なった特徴があります
- 異なる種は遺伝子の異なる数を持っています
- 固定しきい値は任意であり、データ駆動されない

MAD(メディア絶対偏差)は、アウトリエに堅牢で、データセットに適応します。
``````text
MAD = 媒体(|X - メディアン(X)|)
アウトリエの境界=中央値 ± n_MADs × MAD
``````

### 推奨MADの閾値

フォロー spaverseベストプラクティス(意図的に許された):

**カウント深さのための5つのMADs(ログトランスフォーメーション)**
- まれな細胞の人口を維持するために非常に許します
- 極端なアウトリエ(空のドロップレット、破片)をキャッチ
- ログ変換は、典型的な右スキュード分布を処理する

**遺伝子数の5つのMAD(ログトランスフォーメード)**
- 並列カウント深さフィルタリング
- カウントフィルタリングと組み合わせた場合のほとんどの有益な
- ログ変換は分布を正規化

**みとりどりの割合のための3つのMADs**
- 高いMT%が強くダイイングセルを示すので、より厳しい
- 生のパーセンテージを使用する(ログトランスフォームされていない)
- 追加の文字列の硬いしきいし値と組み合わせる

**硬いしきいし値:8%のミトコンドリア含有量**
- MAD ベースの検出を超えた追加フィルタ
- ほとんどの組織間で働く保存的カットオフ
- 代謝活性細胞タイプを高(10-15%)に調整

### なぜ許されないのですか?

デフォルトは、意図的にセルを保持する側のしびきをしきい値します。
1. **希少な人口** : 文字列フィルタリングは、まれに生存する細胞タイプを削除することがあります
2. **生物学的変化** : 健康な細胞の中には、極端な値がある
3. **リバーシビリティ** : 失われた細胞を回復するよりも、より遅くフィルタリングするより容易
4. **ダウンストリームの堅牢性** : 現代正規化法は、適度な品質変化を扱います

## QCの可視化を解釈する

### ヒストグラム
- **二次分布**: 細胞の種類や品質の問題の混合を示すことができます。
- **ロングテール** : カウント深さの共通; MAD フィルタリングはこれを処理する
- **鋭い締切り** : フィルタリングや技術的なアーティファクトを事前に表示する場合があります。

### ヴァイオリン・ポロズ
- 分布形状と密度を示す
- 媒体(ライン)と平均(ダイヤモンド)は対称分布に似ているべき
- 幅広い分布は高い異質性を示唆

### スキャッター スロット

**カウント対ジェニー(MT%で彩色)**
- 強い正相関(R2 > 0.8の典型的)を示すべき
- トレンドから逸脱するポイントは、アウターになる可能性があります
- 高いMT%の細胞は頻繁に低カウント/遺伝子でクラスター

**カウント対MT%**
- 負の相関が期待される(細胞を死ぬと数が少ない)
- 縦の stratification はバッチ効果を示すかもしれません
- 高数のセル + 高MT% は疑わしい

**ジャンル対MT%**
- カウント対MT%と同様, しかし、多くの場合、弱い相関
- 遺伝子検出の問題で細胞を識別するのに有用

## Gene フィルター

細胞をろ過した後、遺伝子は20セル以下で検出される。
- **なぜ20?** : 情報保持による騒音低減
- **メリット** : データセットのサイズを削減し、計算速度を上げ、ノイズ遺伝子の削除
- **トレードオフ**: 希少なマーカーを失う可能性があります。まれな人口を調べると10に調整します

## 種目・特異的検討

### マウス(ムスカルス)
- ミツトコンドリア遺伝子:mt-*(下)
- 立法遺伝子:Rpl*、Rps*(初期の文字をカプセル化)
- ヘモグロビン遺伝子: Hb*(ただしHbp1)

### ヒト(Homo sapiens)
- ミツトコンドリア遺伝子:MT-*(uppercase)
- 立法遺伝子:RPL*、RPS*(全アッパーケース)
- ヘモグロビン遺伝子:HB*(ただしHBP1)

### その他の種
遺伝子の名前パターンをスクリプトで調整して、生物の遺伝子の表れ値に合わせます。 正しい接尾辞のための参照アノテーションや、コンサルト・アンサンブルをしましょう。

## 変数を調節する時

フィルタリングしきい値を調整するのを考慮に入れます。

**より厳しい(より低いMAD)**
- 高周囲RNA汚染が疑われる
- 視認性に観察される多くの低品質細胞
- ダウンストリーム分析は品質を主導したクラスタリングを示しています

**より許された(より高いMADs)**
- 希少細胞集団の調査
- データセットは高い技術的な質を備えています
- 細胞タイプは、自然に極端な値(例、高MT%のニューロン)を持っています。

**ティッシュ固有の調整**
- 脳/ニューロン:MT%の閾値が高くなる(5~10%)
- 血:MT%(5-8%)でより厳しい場合もあります
- 腫瘍のサンプル:多くの場合、生物学的変化によるより許されたしきい値を必要とします

## 高度なQCの検討

### このワークフローに含まれない

**包囲されたRNAの訂正**
- ツール: SoupX、CellBender、DecontX
- 場合: ドロップレットベースのデータで高い背景RNA
- 効果: ゆで細胞から汚染を取除きます

**両面検出**
- ツール:scDblFinder、スクラブレット、DoubletFinder
- いつ: 常に、ドロップダウン ベースのデータに推奨
- 効果:複数のセルを識別し、削除します。 ( 1つのドロップレットで2 +セル)

**細胞サイクルスコアリング**
- ツール: scanpy's score_genes_cell_cycle
- いつ: 細胞周期の効果は生物信号を連結しました
- 効果:細胞周期段階のための退会か会計を割り当てて下さい

**バッチ補正**
- ツール:ハーモニー、スキャビ、ComBat
- 場合:複数のバッチ/経験からデータを統合
- 効果:生物学を観察しながら技術的なバッチ効果を取り除きます

## 参考資料

- スクバルベストプラクティス: https://www.sc-best-practices.org/preprocessing_visualization/quality_control.html
- Luecken & Theis (2019):単一セルRNA-seq分析における現在のベストプラクティス
- オソリオ&ケイ(2021):ヒトとマウスのゲノムにおけるミトコンドリアの割合の系統的決定
- Germain ら。 (2020): scDblFinder を使用してデータをシーケンシングする単一セルのダブルト識別

---

<details>
<summary>原文を開く</summary>

````text
# scverse Quality Control Guidelines

This document provides detailed information about quality control best practices for single-cell RNA-seq data, following the scverse ecosystem recommendations.

## Quality Control Metrics

### Count Depth (Total Counts)
- **What it measures**: Total number of UMI/reads per cell
- **Why it matters**: Low count cells may be empty droplets, debris, or poorly captured cells
- **Typical range**: 500-50,000 counts per cell (varies by protocol)
- **Red flags**: Bimodal distributions may indicate mixing of high and low-quality cells

### Gene Detection (Genes per Cell)
- **What it measures**: Number of genes with at least 1 count
- **Why it matters**: Strongly correlates with count depth; low values indicate poor capture
- **Typical range**: 200-5,000 genes per cell
- **Red flags**: Very low values (<200) suggest technical failures

### Mitochondrial Content
- **What it measures**: Percentage of counts from mitochondrial genes
- **Why it matters**: High MT% indicates cell stress, apoptosis, or lysed cells
- **Typical range**: <5% for most tissues, up to 10-15% for metabolically active cells
- **Species-specific patterns**:
  - Mouse: Genes start with 'mt-' (e.g., mt-Nd1, mt-Co1)
  - Human: Genes start with 'MT-' (e.g., MT-ND1, MT-CO1)
- **Context matters**: Some cell types (cardiomyocytes, neurons) naturally have higher MT content

### Ribosomal Content
- **What it measures**: Percentage of counts from ribosomal protein genes
- **Why it matters**: Can indicate cell state or contamination
- **Patterns**: Genes start with 'Rpl'/'RPL' (large subunit) or 'Rps'/'RPS' (small subunit)
- **Note**: High ribosomal content isn't always bad - metabolically active cells have more ribosomes

### Hemoglobin Content
- **What it measures**: Percentage of counts from hemoglobin genes
- **Why it matters**: Indicates blood contamination in non-blood tissues
- **Patterns**: Genes matching '^Hb[^(p)]' or '^HB[^(P)]' (excludes Hbp1/HBP1)
- **When to use**: Particularly important for tissue samples (brain, liver, etc.)

## MAD-Based Filtering Rationale

### Why MAD Instead of Fixed Thresholds?

Fixed thresholds (e.g., "remove cells with <500 genes") fail because:
- Different protocols yield different ranges
- Different tissues have different characteristics
- Different species have different gene counts
- Fixed thresholds are arbitrary and not data-driven

MAD (Median Absolute Deviation) is robust to outliers and adapts to your dataset:
```
MAD = median(|X - median(X)|)
Outlier bounds = median ± n_MADs × MAD
```

### Recommended MAD Thresholds

Following scverse best practices (deliberately permissive):

**5 MADs for count depth (log-transformed)**
- Very permissive to retain rare cell populations
- Catches extreme outliers (empty droplets, debris)
- Log transformation handles the typical right-skewed distribution

**5 MADs for gene counts (log-transformed)**
- Parallels count depth filtering
- Most informative when combined with count filtering
- Log transformation normalizes the distribution

**3 MADs for mitochondrial percentage**
- More stringent because high MT% strongly indicates dying cells
- Uses raw percentages (not log-transformed)
- Combined with hard threshold for extra stringency

**Hard threshold: 8% mitochondrial content**
- Additional filter beyond MAD-based detection
- Conservative cutoff that works across most tissues
- Adjust higher (10-15%) for metabolically active cell types

### Why Be Permissive?

The default thresholds intentionally err on the side of keeping cells because:
1. **Rare populations**: Stringent filtering may remove rare but viable cell types
2. **Biological variation**: Some healthy cells naturally have extreme values
3. **Reversibility**: Easier to filter more later than to recover lost cells
4. **Downstream robustness**: Modern normalization methods handle moderate quality variation

## Interpreting QC Visualizations

### Histograms
- **Bimodal distributions**: May indicate mixing of cell types or quality issues
- **Long tails**: Common for count depth; MAD filtering handles this
- **Sharp cutoffs**: May indicate prior filtering or technical artifacts

### Violin Plots
- Shows distribution shape and density
- Median (line) and mean (diamond) should be similar for symmetric distributions
- Wide distributions suggest high heterogeneity

### Scatter Plots

**Counts vs Genes (colored by MT%)**
- Should show strong positive correlation (R² > 0.8 typical)
- Points deviating from trend may be outliers
- High MT% cells often cluster at low counts/genes

**Counts vs MT%**
- Negative correlation expected (dying cells have fewer counts)
- Vertical stratification may indicate batch effects
- Cells with high counts + high MT% are suspicious

**Genes vs MT%**
- Similar to counts vs MT%, but often weaker correlation
- Useful for identifying cells with gene detection issues

## Gene Filtering

After filtering cells, remove genes detected in fewer than 20 cells:
- **Why 20?**: Balances noise reduction with information retention
- **Benefits**: Reduces dataset size, speeds up computation, removes noisy genes
- **Trade-offs**: May lose very rare markers; adjust to 10 if studying rare populations

## Species-Specific Considerations

### Mouse (Mus musculus)
- Mitochondrial genes: mt-* (lowercase)
- Ribosomal genes: Rpl*, Rps* (capitalized first letter)
- Hemoglobin genes: Hb* (but not Hbp1)

### Human (Homo sapiens)
- Mitochondrial genes: MT-* (uppercase)
- Ribosomal genes: RPL*, RPS* (all uppercase)
- Hemoglobin genes: HB* (but not HBP1)

### Other Species
Adjust gene name patterns in the script to match your organism's gene nomenclature. Consult Ensembl or your reference annotation for correct prefixes.

## When to Adjust Parameters

Consider adjusting filtering thresholds when:

**More stringent (lower MADs)**
- High ambient RNA contamination suspected
- Many low-quality cells observed in visualizations
- Downstream analysis shows quality-driven clustering

**More permissive (higher MADs)**
- Studying rare cell populations
- Dataset has high technical quality
- Cell types naturally have extreme values (e.g., neurons with high MT%)

**Tissue-specific adjustments**
- Brain/neurons: May need higher MT% threshold (10-15%)
- Blood: Can be more stringent with MT% (5-8%)
- Tumor samples: Often need more permissive thresholds due to biological variation

## Advanced QC Considerations

### Not Included in This Workflow

**Ambient RNA correction**
- Tool: SoupX, CellBender, DecontX
- When: High background RNA in droplet-based data
- Effect: Removes contamination from lysed cells

**Doublet detection**
- Tool: scDblFinder, scrublet, DoubletFinder
- When: Always recommended for droplet-based data
- Effect: Identifies and removes multiplets (2+ cells in one droplet)

**Cell cycle scoring**
- Tool: scanpy's score_genes_cell_cycle
- When: Cell cycle effects confound biological signal
- Effect: Allows regressing out or accounting for cell cycle phase

**Batch correction**
- Tool: Harmony, scVI, ComBat
- When: Integrating data from multiple batches/experiments
- Effect: Removes technical batch effects while preserving biology

## References

- scverse Best Practices: https://www.sc-best-practices.org/preprocessing_visualization/quality_control.html
- Luecken & Theis (2019): Current best practices in single-cell RNA-seq analysis
- Osorio & Cai (2021): Systematic determination of the mitochondrial proportion in human and mouse genomes
- Germain et al. (2020): Doublet identification in single-cell sequencing data using scDblFinder
````

</details>
