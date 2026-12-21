# Pythonの処理　qc_analysis.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/single-cell-rna-qc/scripts/qc_analysis.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/single-cell-rna-qc/scripts/qc_analysis.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　単一セルRNA-seqデータの品質制御解析
- `4行`　以下から、スバルのベストプラクティスをフォロー:
- `7行`　これは、QCワークフローを完全に実行する便利なスクリプトです。
- `8行`　モジュラー関数は、 qc_core.py と qc_plotting.py から。
- `17行`　モジュラーユーティリティをインポート
- `33行`　print(「単セルRNA-seq品質管理分析」)
- `36行`　デフォルトパラメータ(真理の単一ソース)
- `46行`　コマンドライン引数をパースする
- `48行`　description='Quality 制御解析(単一セル RNA-seq データ),
- `60行`　parser.add_argument (' input_file ', help='Input .h5ad または .h5 ファイル (10X Genomics 形式)')
- `61行`　parser.add_argument ('--output-dir', type=str, help='Output ディレクトリ (デフォルト: `&lt;input_basename>` _qc_results')'))
- `62行`　parser.add_argument ('--mad-counts', type=float, default= DEFAULT_MAD_COUNTS , help=f'MAD の合計カウント数の閾値 (デフォルト: { DEFAULT_MAD_COUNTS)')
- `63行`　parser.add_argument ('-mad-genes', type=float, default= DEFAULT_MAD_GENES , help=f'MAD は遺伝子カウントの閾値 (デフォルト: { DEFAULT_MAD_GENES)')
- `64行`　parser.add_argument ('--mad-mt', type=float, default= DEFAULT_MAD_MT , mitochondrial パーセンテージの help=f'MAD のしきい値 (デフォルト: { DEFAULT_MAD_MT)'))
- `65行`　parser.add_argument ('-mt-threshold', type=float, default= DEFAULT_MT_THRESHOLD , mitochondrial パーセンテージのヘルドなしきい値 (デフォルト: { DEFAULT_MT_THRESHOLD)')
- `66行`　parser.add_argument ('-min-cells', type=int, default= DEFAULT_MIN_CELLS , help=f'Minimum 遺伝子フィルタリング用セル (デフォルト: { DEFAULT_MIN_CELLS })')
- `67行`　parser.add_argument ('-mt-pattern', type=str, default= DEFAULT_MT_PATTERN ), help=f'Comma-separated mitochondrial 遺伝子接頭辞 (デフォルト: "{ DEFAULT_MT_PATTERN"))')
- `68行`　parser.add_argument ('--ribo-pattern', type=str, default= DEFAULT_RIBO_PATTERN ), help=f'Comma-separated ribosomal 遺伝子接頭辞 (デフォルト: "{ DEFAULT_RIBO_PATTERN"))')
- `69行`　parser.add_argument ('-hb-pattern', type=str, default= DEFAULT_HB_PATTERN , help=f'Hemoglobin 遺伝子正規表現パターン (デフォルト: "{ DEFAULT_HB_PATTERN"))))
- `73行`　入力ファイルが存在することを確認します
- `75行`　print(f"\nError: ファイル '{ args.input_file }' が見つかりません!")
- `81行`　出力ディレクトリの設定
- `88行`　print(f"\nOutput ディレクトリ: { output_dir }")
- `90行`　ディスプレイパラメータ
- `92行`　印刷(f) MADのしきい値: counts={ args.mad_counts }, genes={ args.mad_genes }, MT%={ args.mad_mt}
- `93行`　プリント(f) MT硬いしきいしきいしさしさ: { args.mt_threshold }%")
- `94行`　遺伝子フィルタリング用プリント(f) 分数計: { args.min_cells }")
- `95行`　プリント(f) Gene パターン: MT={ args.mt_pattern }, Ribo={ args.ribo_pattern })
- `97行`　データをロードする
- `98行`　print("\n[1/5] 読み込みデータ...")
- `101行`　場合 file_ext == '.h5ad':
- `103行`　.h5ad のファイル: { adata.n_obs } のセル × { adata.n_vars } 遺伝子
- `107行`　変数名を一意に(例えば10Xデータが遺伝子名を重複している)
- `110行`　print(f"\nError: 未サポートのファイル形式 '{ file_ext }'.expected .h5ad または .h5")
- `113行`　比較のためのオリジナルのカウントを貯えて下さい
- `117行`　QCメトリックの計算
- `118行`　print("\n[2/5] QCメトリックの計算...")
- `124行`　印刷(f) {adata.var['mt'].sum()} mitochondrialgenes(パターン:{ args.mt_pattern })")
- `125行`　print(f) は {adata.var['ribo'].sum()} のリボソーム遺伝子 (パターン: { args.ribo_pattern }) を 見つけました。
- `126行`　print(f) は {adata.var['hb'].sum()} hemoglobin 遺伝子 (パターン: { args.hb_pattern }) のことを明らかにしました。
- `128行`　print_qc_summary (adata, label='QC メトリックスサマリー(フィルタリング前)))
- `130行`　事前フィルタリング可視化
- `131行`　print("\n[3/5] QC の可視化を...")
- `136行`　MAD ベースのフィルタリングを適用
- `137行`　print("\n[4/5] MAD ベースのフィルタリング境界を適用...")
- `139行`　各メトリックのアウトレイヤを検知
- `144行`　移住者コンテンツのハードなしきい値を適用
- `145行`　プリント(f"\n ミトコンドリアコンテンツのハードなしきい値を適用します。(>{ args.mt_threshold%):")
- `148行`　MTフィルタ(MAD + 硬いしきい値)を組み合わせる
- `151行`　全体的なろ過の決定
- `158行`　print(f"\n 総セルがQCに失敗しました: {(~adata.obs[' pass_qc ')} ({(~adata.obs[' pass_qc '])).sum()/ adata.n_obs *100:.2f}%)")")
- `159行`　print(f" QCを渡るセル: {adata.obs[' pass_qc '].sum()} ({adata.obs[' pass_qc '] ').sum()/ adata.n_obs *100:.2f}%)")
- `161行`　フィルタリングのしきい値を視覚化
- `178行`　フィルターを適用します。
- `179行`　print("\n[5/5] フィルタを適用...")
- `181行`　印刷(f) フィルタリング後のセル: { adata_filtered.n_obs } (削除された{ n_cells_original - adata_filtered.n_obs)")
- `183行`　フィルター遺伝子
- `184行`　print(f"\n 遺伝子を &lt;{ args.min_cells } で検出する)
- `186行`　印刷(f) フィルタリング後遺伝子: { adata_filtered.n_vars } (削除された{ n_genes_original - adata_filtered.n_vars)")
- `188行`　集計統計を生成
- `190行`　print("QCサマリー")
- `193行`　print("\nBefore フィルタリング:")
- `197行`　print("\nAfter フィルタリング:")
- `201行`　print_qc_summary ( adata_filtered , label='\nFiltered data QCメトリック)
- `203行`　アフターフィルタの可視化
- `208行`　フィルタされたデータを保存
- `209行`　print("\nSaving フィルタリングされたデータ...")
- `215行`　またQCの注釈とろ過されていないデータを救います
- `217行`　print(f) 保存: { output_with_qc } (QC アノテーションの元のデータ)
- `220行`　print(「品質管理分析完了!」)
- `222行`　print(f"\nAll 結果が保存されました: { output_dir }/")
- `223行`　print("\nGenerated files:") は、次のようにします。
- `224行`　print(" 1. qc_metrics_before_filtering.png - 初期QCビジュアライゼーション)
- `225行`　print(" 2. qc_filtering_thresholds.png - MAD ベースのしきい値の可視化)
- `226行`　print(" 3. qc_metrics_after_filtering.png - QCの可視化を後ろ過する)
- `227行`　印刷(f) 4. { base_name }_filtered.h5ad - フィルタリングされたデータセット
- `228行`　print(f"5. { base_name }_with_qc.h5ad - QCアノテーションによるオリジナルのデータセット)
- `230行`　print(" - 周囲のRNA補正(SoupX)を検討する)
- `231行`　print(" - 二重検出 (scDblFinder) を検討してください。
- `232行`　print(" - 正規化と下流解析でプロセッシング)

---

## 原文

````text
#!/usr/bin/env python3
"""
Quality Control Analysis for Single-Cell RNA-seq Data
Following scverse best practices from:
https://www.sc-best-practices.org/preprocessing_visualization/quality_control.html

This is a convenience script that runs a complete QC workflow using the
modular functions from qc_core.py and qc_plotting.py.
"""

import anndata as ad
import scanpy as sc
import sys
import os
import argparse

# Import our modular utilities
from qc_core import (
    calculate_qc_metrics,
    detect_outliers_mad,
    apply_hard_threshold,
    filter_cells,
    filter_genes,
    print_qc_summary
)
from qc_plotting import (
    plot_qc_distributions,
    plot_filtering_thresholds,
    plot_qc_after_filtering
)

print("=" * 80)
print("Single-Cell RNA-seq Quality Control Analysis")
print("=" * 80)

# Default parameters (single source of truth)
DEFAULT_MAD_COUNTS = 5
DEFAULT_MAD_GENES = 5
DEFAULT_MAD_MT = 3
DEFAULT_MT_THRESHOLD = 8
DEFAULT_MIN_CELLS = 20
DEFAULT_MT_PATTERN = 'mt-,MT-'
DEFAULT_RIBO_PATTERN = 'Rpl,Rps,RPL,RPS'
DEFAULT_HB_PATTERN = '^Hb[^(p)]|^HB[^(P)]'

# Parse command-line arguments
parser = argparse.ArgumentParser(
    description='Quality Control Analysis for Single-Cell RNA-seq Data',
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog="""
Examples:
  python3 qc_analysis.py data.h5ad
  python3 qc_analysis.py raw_feature_bc_matrix.h5
  python3 qc_analysis.py data.h5ad --mad-counts 4 --mad-genes 4 --mad-mt 2.5
  python3 qc_analysis.py data.h5ad --mt-threshold 10 --min-cells 10
  python3 qc_analysis.py data.h5ad --mt-pattern "^mt-" --ribo-pattern "^Rpl,^Rps"
    """
)

parser.add_argument('input_file', help='Input .h5ad or .h5 file (10X Genomics format)')
parser.add_argument('--output-dir', type=str, help='Output directory (default: <input_basename>_qc_results)')
parser.add_argument('--mad-counts', type=float, default=DEFAULT_MAD_COUNTS, help=f'MAD threshold for total counts (default: {DEFAULT_MAD_COUNTS})')
parser.add_argument('--mad-genes', type=float, default=DEFAULT_MAD_GENES, help=f'MAD threshold for gene counts (default: {DEFAULT_MAD_GENES})')
parser.add_argument('--mad-mt', type=float, default=DEFAULT_MAD_MT, help=f'MAD threshold for mitochondrial percentage (default: {DEFAULT_MAD_MT})')
parser.add_argument('--mt-threshold', type=float, default=DEFAULT_MT_THRESHOLD, help=f'Hard threshold for mitochondrial percentage (default: {DEFAULT_MT_THRESHOLD})')
parser.add_argument('--min-cells', type=int, default=DEFAULT_MIN_CELLS, help=f'Minimum cells for gene filtering (default: {DEFAULT_MIN_CELLS})')
parser.add_argument('--mt-pattern', type=str, default=DEFAULT_MT_PATTERN, help=f'Comma-separated mitochondrial gene prefixes (default: "{DEFAULT_MT_PATTERN}")')
parser.add_argument('--ribo-pattern', type=str, default=DEFAULT_RIBO_PATTERN, help=f'Comma-separated ribosomal gene prefixes (default: "{DEFAULT_RIBO_PATTERN}")')
parser.add_argument('--hb-pattern', type=str, default=DEFAULT_HB_PATTERN, help=f'Hemoglobin gene regex pattern (default: "{DEFAULT_HB_PATTERN}")')

args = parser.parse_args()

# Verify input file exists
if not os.path.exists(args.input_file):
    print(f"\nError: File '{args.input_file}' not found!")
    sys.exit(1)

input_file = args.input_file
base_name = os.path.splitext(os.path.basename(input_file))[0]

# Set up output directory
if args.output_dir:
    output_dir = args.output_dir
else:
    output_dir = f"{base_name}_qc_results"

os.makedirs(output_dir, exist_ok=True)
print(f"\nOutput directory: {output_dir}")

# Display parameters
print(f"\nParameters:")
print(f"  MAD thresholds: counts={args.mad_counts}, genes={args.mad_genes}, MT%={args.mad_mt}")
print(f"  MT hard threshold: {args.mt_threshold}%")
print(f"  Min cells for gene filtering: {args.min_cells}")
print(f"  Gene patterns: MT={args.mt_pattern}, Ribo={args.ribo_pattern}")

# Load the data
print("\n[1/5] Loading data...")
file_ext = os.path.splitext(input_file)[1].lower()

if file_ext == '.h5ad':
    adata = ad.read_h5ad(input_file)
    print(f"Loaded .h5ad file: {adata.n_obs} cells × {adata.n_vars} genes")
elif file_ext == '.h5':
    adata = sc.read_10x_h5(input_file)
    print(f"Loaded 10X .h5 file: {adata.n_obs} cells × {adata.n_vars} genes")
    # Make variable names unique (10X data sometimes has duplicate gene names)
    adata.var_names_make_unique()
else:
    print(f"\nError: Unsupported file format '{file_ext}'. Expected .h5ad or .h5")
    sys.exit(1)

# Store original counts for comparison
n_cells_original = adata.n_obs
n_genes_original = adata.n_vars

# Calculate QC metrics
print("\n[2/5] Calculating QC metrics...")
calculate_qc_metrics(adata, mt_pattern=args.mt_pattern,
                     ribo_pattern=args.ribo_pattern,
                     hb_pattern=args.hb_pattern,
                     inplace=True)

print(f"  Found {adata.var['mt'].sum()} mitochondrial genes (pattern: {args.mt_pattern})")
print(f"  Found {adata.var['ribo'].sum()} ribosomal genes (pattern: {args.ribo_pattern})")
print(f"  Found {adata.var['hb'].sum()} hemoglobin genes (pattern: {args.hb_pattern})")

print_qc_summary(adata, label='QC Metrics Summary (before filtering)')

# Create before-filtering visualizations
print("\n[3/5] Creating QC visualizations...")
before_plot = os.path.join(output_dir, 'qc_metrics_before_filtering.png')
plot_qc_distributions(adata, before_plot, title='Quality Control Metrics - Before Filtering')
print(f"  Saved: {before_plot}")

# Apply MAD-based filtering
print("\n[4/5] Applying MAD-based filtering thresholds...")

# Detect outliers for each metric
adata.obs['outlier_counts'] = detect_outliers_mad(adata, 'total_counts', args.mad_counts)
adata.obs['outlier_genes'] = detect_outliers_mad(adata, 'n_genes_by_counts', args.mad_genes)
adata.obs['outlier_mt'] = detect_outliers_mad(adata, 'pct_counts_mt', args.mad_mt)

# Apply hard threshold for mitochondrial content
print(f"\n  Applying hard threshold for mitochondrial content (>{args.mt_threshold}%):")
high_mt_mask = apply_hard_threshold(adata, 'pct_counts_mt', args.mt_threshold, operator='>')

# Combine MT filters (MAD + hard threshold)
adata.obs['outlier_mt'] = adata.obs['outlier_mt'] | high_mt_mask

# Overall filtering decision
adata.obs['pass_qc'] = ~(
    adata.obs['outlier_counts'] |
    adata.obs['outlier_genes'] |
    adata.obs['outlier_mt']
)

print(f"\n  Total cells failing QC: {(~adata.obs['pass_qc']).sum()} ({(~adata.obs['pass_qc']).sum()/adata.n_obs*100:.2f}%)")
print(f"  Cells passing QC: {adata.obs['pass_qc'].sum()} ({adata.obs['pass_qc'].sum()/adata.n_obs*100:.2f}%)")

# Visualize filtering thresholds
outlier_masks = {
    'total_counts': adata.obs['outlier_counts'].values,
    'n_genes_by_counts': adata.obs['outlier_genes'].values,
    'pct_counts_mt': adata.obs['outlier_mt'].values
}

thresholds = {
    'total_counts': {'n_mads': args.mad_counts},
    'n_genes_by_counts': {'n_mads': args.mad_genes},
    'pct_counts_mt': {'n_mads': args.mad_mt, 'hard': args.mt_threshold}
}

threshold_plot = os.path.join(output_dir, 'qc_filtering_thresholds.png')
plot_filtering_thresholds(adata, outlier_masks, thresholds, threshold_plot)
print(f"\n  Saved: {threshold_plot}")

# Apply filtering
print("\n[5/5] Applying filters...")
adata_filtered = filter_cells(adata, adata.obs['pass_qc'].values, inplace=False)
print(f"  Cells after filtering: {adata_filtered.n_obs} (removed {n_cells_original - adata_filtered.n_obs})")

# Filter genes
print(f"\n  Filtering genes detected in <{args.min_cells} cells...")
filter_genes(adata_filtered, min_cells=args.min_cells, inplace=True)
print(f"  Genes after filtering: {adata_filtered.n_vars} (removed {n_genes_original - adata_filtered.n_vars})")

# Generate summary statistics
print("\n" + "=" * 80)
print("QC Summary")
print("=" * 80)

print("\nBefore filtering:")
print(f"  Cells: {n_cells_original}")
print(f"  Genes: {n_genes_original}")

print("\nAfter filtering:")
print(f"  Cells: {adata_filtered.n_obs} ({adata_filtered.n_obs/n_cells_original*100:.1f}% retained)")
print(f"  Genes: {adata_filtered.n_vars} ({adata_filtered.n_vars/n_genes_original*100:.1f}% retained)")

print_qc_summary(adata_filtered, label='\nFiltered data QC metrics')

# Create after-filtering visualizations
after_plot = os.path.join(output_dir, 'qc_metrics_after_filtering.png')
plot_qc_after_filtering(adata_filtered, after_plot)
print(f"\n  Saved: {after_plot}")

# Save filtered data
print("\nSaving filtered data...")
output_filtered = os.path.join(output_dir, f'{base_name}_filtered.h5ad')
output_with_qc = os.path.join(output_dir, f'{base_name}_with_qc.h5ad')
adata_filtered.write(output_filtered)
print(f"  Saved: {output_filtered}")

# Also save the unfiltered data with QC annotations
adata.write(output_with_qc)
print(f"  Saved: {output_with_qc} (original data with QC annotations)")

print("\n" + "=" * 80)
print("Quality Control Analysis Complete!")
print("=" * 80)
print(f"\nAll results saved to: {output_dir}/")
print("\nGenerated files:")
print("  1. qc_metrics_before_filtering.png - Initial QC visualizations")
print("  2. qc_filtering_thresholds.png - MAD-based threshold visualization")
print("  3. qc_metrics_after_filtering.png - Post-filtering QC visualizations")
print(f"  4. {base_name}_filtered.h5ad - Filtered dataset")
print(f"  5. {base_name}_with_qc.h5ad - Original dataset with QC annotations")
print("\nNext steps:")
print("  - Consider ambient RNA correction (SoupX)")
print("  - Consider doublet detection (scDblFinder)")
print("  - Proceed with normalization and downstream analysis")
````
