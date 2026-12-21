# 単一細胞RNAデータの品質を確認する

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/single-cell-rna-qc/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/single-cell-rna-qc/SKILL.md`

## 定義情報

- 登録名　`single-cell-rna-qc`
- 用途　MADベースのフィルタリングと包括的な可視化で、スタブーベストプラクティスを使用して、単一セルRNA-seqデータ(.h5adまたは.h5ファイル)の品質管理を実行します。 QC分析を要求し、低品質の細胞をフィルタリングしたり、データ品質を評価したり、単一セル解析のためのスキャッピー最良の慣行に従う場合に使用します。


# 単一セルRNA-seq品質管理

単一セルRNA-seqデータをスバルベストプラクティスに追随するQCワークフローを自動化。

## このスキルを使う場面

ユーザーが利用する場合:
- 単一セルRNA-seqデータで品質管理またはQCを要求する
- 高品質の細胞をフィルタリングしたり、データ品質を評価する
- QCの視覚化かメートルを必要として下さい
- スクバル/スキャナピーのベストプラクティスに従うように依頼
- MAD ベースのフィルタリングや、アウター検出をリクエスト

**サポートされている入力フォーマット:**
- `.h5ad` ファイル(スキャンピー/PythonワークフローからAnnData形式)
- `.h5` ファイル (10X Genomics セルレンジャー出力)

**デフォルト推奨事項** : 特定のカスタム要件や明示的に非標準のフィルタリングロジックを要求しない限り、アプローチ1(完全なパイプライン)を使用してください。

## アプローチ1:QCパイプラインを完了(標準ワークフローに推奨)

標準的なQCのためには、スバルのベストプラクティスに従い、便利なスクリプトを使用します `scripts/qc_analysis.py` :

``````text
python3 scripts/qc_analysis.py input.h5ad
# または10X Genomics.h5ファイルの場合:
python3 scripts/qc_analysis.py raw_feature_bc_matrix.h5
``````

スクリプトは、ファイルフォーマットを自動的に検出し、適切に読み込む。

**このアプローチを使用するとき:**
- 調節可能なしきい値(すべてのセルは同じようにフィルタリング)の標準的なQCワークフロー
- バッチ処理の複数のデータセット
- クイック探索解析
- ユーザーは「ちょうど仕事」の解決を望んでいます

**条件:** anndata, scanpy, scipy, matplotlib, 海の生, numpy

**パラメーター:**

コマンドラインパラメータを使用して、閾値と遺伝子パターンのフィルタリングをカスタマイズします。
- `--output-dir` - 出力ディレクトリ
- `--mad-counts` , `--mad-genes` , `--mad-mt` - MADのしきい値 counts/genes/MT %
- `--mt-threshold` - 硬いミトコンドリア%カットオフ
- `--min-cells` - 遺伝子フィルタリングのしきい値
- `--mt-pattern` , `--ribo-pattern` , `--hb-pattern` - 種別遺伝子名パターン

`--help` を使用して、現在のデフォルト値を確認します。

**出力:**

すべてのファイルはデフォルトで`&lt;input_basename>_qc_results/`ディレクトリに保存されます(または`--output-dir`で指定されたディレクトリへ保存されます)。
- `qc_metrics_before_filtering.png` - 事前フィルタリング可視化
- `qc_filtering_thresholds.png` - MAD ベースのしきい値オーバーレイ
- `qc_metrics_after_filtering.png` - ポストフィルタリング品質メトリック
- `&lt;input_basename>_filtered.h5ad` - クリーンでフィルタリングされたデータセットは、下流分析のために準備が整いました
- `&lt;input_basename>_with_qc.h5ad` - QCの注釈が保存された元のデータ

ユーザアクセスの出力をコピーする場合、個々のファイルをコピー(ディレクトリ全体ではなく)することで、直接それらをプレビューすることができます。

### ワークフローのステップ

スクリプトは、次のステップを実行します。

1. **QCメトリックの計算** - カウント深さ、遺伝子検出、 mitochondrial/ribosomal/hemoglobin コンテンツ
2. **MAD ベースのフィルタリングを適用** - MADのしきい値を使用して、従順なアウター検出 counts/genes/MT - %
3. **フィルター遺伝子** - 数の細胞で検出された遺伝子を除去する
4. **可視化を生成** - しきい値のオーバーレイでプロット前後の包括的な

## アプローチ2:モジュラービルディングブロック(カスタムワークフロー用)

カスタム解析ワークフローや標準外要件については、モジュール式ユーティリティ機能を使用します。`scripts/qc_core.py` と `scripts/qc_plotting.py` :

``````text
# スクリプト/ディレクトリから実行するか、必要に応じてscripts/ を sys.path に追加します。
import anndata as ad
from qc_core import calculate_qc_metrics, detect_outliers_mad, filter_cells
from qc_plotting import plot_qc_distributions  # 視覚化が必要になった場合のみ

adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)
# ...カスタム分析ロジックはこちら
``````

**このアプローチを使用するとき:**
- 必要なワークフロー(スキルステップ、順番の変更、異なるしきい値のサブセットに適用)
- 条件付き論理(例えば、他の細胞と異なるニューロンをフィルタリング)
- 部分的な実行(メトリック/ビジュアルのみ、フィルタリングなし)
- パイプラインの大きい他の解析手順との統合
- コマンドラインのパラメータのサポートを超えたカスタムフィルタリング基準

**利用可能なユーティリティ機能:**

`qc_core.py` から (コアQC操作):
- `calculate_qc_metrics(adata, mt_pattern, ribo_pattern, hb_pattern, inplace=True)` - QCメトリックを計算し、アノテートデータを
- `detect_outliers_mad(adata, metric, n_mads, verbose=True)` - MAD ベースのアウター検出、ボリアンマスクの返し
- `apply_hard_threshold(adata, metric, threshold, operator='>', verbose=True)` - 硬い切り抜きを適用し、ボオランマスクを返します
- `filter_cells(adata, mask, inplace=False)` - 細胞をフィルタリングするためにボオランマスクを適用
- `filter_genes(adata, min_cells=20, min_counts=None, inplace=True)` - 検出によるフィルタ遺伝子
- `print_qc_summary(adata, label='')` - 概要のプリント

から `qc_plotting.py` (ビジュアル):
- `plot_qc_distributions(adata, output_path, title)` - 包括的なQCプロットを生成
- `plot_filtering_thresholds(adata, outlier_masks, thresholds, output_path)` - フィルタリングのしきい値を視覚化
- `plot_qc_after_filtering(adata, output_path)` - ポストフィルタリングプロットを生成します

**カスタムワークフローの例:**

**例1:メトリックを計算し、視覚化するだけで、フィルタリングしません。**
``````text
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)
plot_qc_distributions(adata, 'qc_before.png', title='Initial QC')
print_qc_summary(adata, label='Before filtering')
``````

**例 2: フィルタリングのみ適用し、他のメトリックの許容値を保持**
``````text
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)

# フィルタハイMT%のセルのみ
high_mt = apply_hard_threshold(adata, 'pct_counts_mt', 10, operator='>')
adata_filtered = filter_cells(adata, ~high_mt)
adata_filtered.write('filtered.h5ad')
``````

**例3:異なるサブセットの異なるしきい値**
``````text
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)

# 型固有のQC(assumes cell_typeメタデータが存在する)を適用します。
neurons = adata.obs['cell_type'] == 'neuron'
other_cells = ~neurons

# ニューロンはMT%を許容する、他の細胞はより厳密なしきい値を使用します
neuron_qc = apply_hard_threshold(adata[neurons], 'pct_counts_mt', 15, operator='>')
other_qc = apply_hard_threshold(adata[other_cells], 'pct_counts_mt', 8, operator='>')
``````

## 推奨事項

1. **フィルタリングで許される** - デフォルトは、意図的にまれな人口を失うことを避けるためにほとんどの細胞を保持するししきい値
2. **視覚化の観点** - 常に前に見直し/プロット後、フィルタリングが生物学的感覚を作ること
3. **データセット固有の要因を考慮する** - 一部の組織は、自然により高いミトコンドリア含有量(例えば、ニューロン、心筋細胞)を有する
4. **遺伝子の注釈をチェックする** - ミトコンドリア遺伝子接頭辞は種によって異なり(マウスのmt-、ヒトのMT-)
5. **必要に応じて反復** - QCパラメータは、特定の実験または組織タイプに基づいて調整を必要とする場合があります

## 参照材料

詳細なQC方法論、パラメータの合理、トラブルシューティングガイダンスについては、`references/scverse_qc_guidelines.md`を参照してください。 この参照は:
- 各QCメトリックの詳細な説明となぜそれが重要であるのか
- MADベースのしきい値と固定された切り株よりも優れている理由のRationale
- QCの可視化(ヒストグラム、バイオリンプロット、スキャッタープロット)を解釈するためのガイドライン
- 遺伝子アノテーションの種別検討
- フィルタリングパラメータを調整する方法
- 高度なQC検討(周囲RNA補正、ダブルト検出)

ユーザーが方法論のより深い理解を必要とするとき、またはQCの問題トラブルシューティングが必要な場合は、この参照をロードします。

## QCの後の次のステップ

典型的な下流の分析のステップ:
- 包囲されたRNAの訂正(SoupX、CellBender)
- 両面検出(scDblFinder)
- 正規化(ログノーマライズ、スクラン)
- 特長選定と寸法削減
- クラスタリングとセルタイプアノテーション

---

<details>
<summary>原文を開く</summary>

````text
---
name: single-cell-rna-qc
description: Performs quality control on single-cell RNA-seq data (.h5ad or .h5 files) using scverse best practices with MAD-based filtering and comprehensive visualizations. Use when users request QC analysis, filtering low-quality cells, assessing data quality, or following scverse/scanpy best practices for single-cell analysis.
---

# Single-Cell RNA-seq Quality Control

Automated QC workflow for single-cell RNA-seq data following scverse best practices.

## When to Use This Skill

Use when users:
- Request quality control or QC on single-cell RNA-seq data
- Want to filter low-quality cells or assess data quality
- Need QC visualizations or metrics
- Ask to follow scverse/scanpy best practices
- Request MAD-based filtering or outlier detection

**Supported input formats:**
- `.h5ad` files (AnnData format from scanpy/Python workflows)
- `.h5` files (10X Genomics Cell Ranger output)

**Default recommendation**: Use Approach 1 (complete pipeline) unless the user has specific custom requirements or explicitly requests non-standard filtering logic.

## Approach 1: Complete QC Pipeline (Recommended for Standard Workflows)

For standard QC following scverse best practices, use the convenience script `scripts/qc_analysis.py`:

```bash
python3 scripts/qc_analysis.py input.h5ad
# or for 10X Genomics .h5 files:
python3 scripts/qc_analysis.py raw_feature_bc_matrix.h5
```

The script automatically detects the file format and loads it appropriately.

**When to use this approach:**
- Standard QC workflow with adjustable thresholds (all cells filtered the same way)
- Batch processing multiple datasets
- Quick exploratory analysis
- User wants the "just works" solution

**Requirements:** anndata, scanpy, scipy, matplotlib, seaborn, numpy

**Parameters:**

Customize filtering thresholds and gene patterns using command-line parameters:
- `--output-dir` - Output directory
- `--mad-counts`, `--mad-genes`, `--mad-mt` - MAD thresholds for counts/genes/MT%
- `--mt-threshold` - Hard mitochondrial % cutoff
- `--min-cells` - Gene filtering threshold
- `--mt-pattern`, `--ribo-pattern`, `--hb-pattern` - Gene name patterns for different species

Use `--help` to see current default values.

**Outputs:**

All files are saved to `<input_basename>_qc_results/` directory by default (or to the directory specified by `--output-dir`):
- `qc_metrics_before_filtering.png` - Pre-filtering visualizations
- `qc_filtering_thresholds.png` - MAD-based threshold overlays
- `qc_metrics_after_filtering.png` - Post-filtering quality metrics
- `<input_basename>_filtered.h5ad` - Clean, filtered dataset ready for downstream analysis
- `<input_basename>_with_qc.h5ad` - Original data with QC annotations preserved

If copying outputs for user access, copy individual files (not the entire directory) so users can preview them directly.

### Workflow Steps

The script performs the following steps:

1. **Calculate QC metrics** - Count depth, gene detection, mitochondrial/ribosomal/hemoglobin content
2. **Apply MAD-based filtering** - Permissive outlier detection using MAD thresholds for counts/genes/MT%
3. **Filter genes** - Remove genes detected in few cells
4. **Generate visualizations** - Comprehensive before/after plots with threshold overlays

## Approach 2: Modular Building Blocks (For Custom Workflows)

For custom analysis workflows or non-standard requirements, use the modular utility functions from `scripts/qc_core.py` and `scripts/qc_plotting.py`:

```python
# Run from scripts/ directory, or add scripts/ to sys.path if needed
import anndata as ad
from qc_core import calculate_qc_metrics, detect_outliers_mad, filter_cells
from qc_plotting import plot_qc_distributions  # Only if visualization needed

adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)
# ... custom analysis logic here
```

**When to use this approach:**
- Different workflow needed (skip steps, change order, apply different thresholds to subsets)
- Conditional logic (e.g., filter neurons differently than other cells)
- Partial execution (only metrics/visualization, no filtering)
- Integration with other analysis steps in a larger pipeline
- Custom filtering criteria beyond what command-line params support

**Available utility functions:**

From `qc_core.py` (core QC operations):
- `calculate_qc_metrics(adata, mt_pattern, ribo_pattern, hb_pattern, inplace=True)` - Calculate QC metrics and annotate adata
- `detect_outliers_mad(adata, metric, n_mads, verbose=True)` - MAD-based outlier detection, returns boolean mask
- `apply_hard_threshold(adata, metric, threshold, operator='>', verbose=True)` - Apply hard cutoffs, returns boolean mask
- `filter_cells(adata, mask, inplace=False)` - Apply boolean mask to filter cells
- `filter_genes(adata, min_cells=20, min_counts=None, inplace=True)` - Filter genes by detection
- `print_qc_summary(adata, label='')` - Print summary statistics

From `qc_plotting.py` (visualization):
- `plot_qc_distributions(adata, output_path, title)` - Generate comprehensive QC plots
- `plot_filtering_thresholds(adata, outlier_masks, thresholds, output_path)` - Visualize filtering thresholds
- `plot_qc_after_filtering(adata, output_path)` - Generate post-filtering plots

**Example custom workflows:**

**Example 1: Only calculate metrics and visualize, don't filter yet**
```python
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)
plot_qc_distributions(adata, 'qc_before.png', title='Initial QC')
print_qc_summary(adata, label='Before filtering')
```

**Example 2: Apply only MT% filtering, keep other metrics permissive**
```python
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)

# Only filter high MT% cells
high_mt = apply_hard_threshold(adata, 'pct_counts_mt', 10, operator='>')
adata_filtered = filter_cells(adata, ~high_mt)
adata_filtered.write('filtered.h5ad')
```

**Example 3: Different thresholds for different subsets**
```python
adata = ad.read_h5ad('input.h5ad')
calculate_qc_metrics(adata, inplace=True)

# Apply type-specific QC (assumes cell_type metadata exists)
neurons = adata.obs['cell_type'] == 'neuron'
other_cells = ~neurons

# Neurons tolerate higher MT%, other cells use stricter threshold
neuron_qc = apply_hard_threshold(adata[neurons], 'pct_counts_mt', 15, operator='>')
other_qc = apply_hard_threshold(adata[other_cells], 'pct_counts_mt', 8, operator='>')
```

## Best Practices

1. **Be permissive with filtering** - Default thresholds intentionally retain most cells to avoid losing rare populations
2. **Inspect visualizations** - Always review before/after plots to ensure filtering makes biological sense
3. **Consider dataset-specific factors** - Some tissues naturally have higher mitochondrial content (e.g., neurons, cardiomyocytes)
4. **Check gene annotations** - Mitochondrial gene prefixes vary by species (mt- for mouse, MT- for human)
5. **Iterate if needed** - QC parameters may need adjustment based on the specific experiment or tissue type

## Reference Materials

For detailed QC methodology, parameter rationale, and troubleshooting guidance, see `references/scverse_qc_guidelines.md`. This reference provides:
- Detailed explanations of each QC metric and why it matters
- Rationale for MAD-based thresholds and why they're better than fixed cutoffs
- Guidelines for interpreting QC visualizations (histograms, violin plots, scatter plots)
- Species-specific considerations for gene annotations
- When and how to adjust filtering parameters
- Advanced QC considerations (ambient RNA correction, doublet detection)

Load this reference when users need deeper understanding of the methodology or when troubleshooting QC issues.

## Next Steps After QC

Typical downstream analysis steps:
- Ambient RNA correction (SoupX, CellBender)
- Doublet detection (scDblFinder)
- Normalization (log-normalize, scran)
- Feature selection and dimensionality reduction
- Clustering and cell type annotation
````

</details>
