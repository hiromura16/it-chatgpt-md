# Pythonの処理　qc_core.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/single-cell-rna-qc/scripts/qc_core.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/single-cell-rna-qc/scripts/qc_core.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　単一セルRNA-seq品質管理のための中心の実用性機能。
- `5行`　このモジュールは、メトリックの計算とフィルタリングのためのビルディングブロックを提供します
- `19行`　単一セルRNA-seqデータに対してQCメトリックを計算します。
- `24行`　注釈データ行列
- `26行`　コモマ区切りミトコンドリア遺伝子接頭辞 (デフォルト: 'mt-,MT-')
- `28行`　コモマ区切りリボソーム遺伝子接頭辞(デフォルト:'Rpl,Rps,RPL,RPS')
- `30行`　hemoglobin遺伝子のRegexパターン(デフォルト:'^Hb[^(p)]|^HB[^(P)]')
- `32行`　位置で adata を変更します。 (デフォルト: True)
- `36行`　アンデータまたはなし
- `37行`　inplace=False の場合、変更された AnnData を返します。 それ以外の場合は、代わりに置換します。
- `42行`　遺伝子のカテゴリを特定する
- `51行`　QCメトリックの計算
- `66行`　メディウム絶対偏差(MAD)を使用して、アウトリアを検知します。
- `71行`　QCメトリックを用いたデータ行列の注釈
- `73行`　外部の検出に使用する adata.obs のカラム名
- `75行`　しきい値として使用するMADの数
- `77行`　アウトレイラの統計(デフォルト: True)を印刷する
- `82行`　真のブールマスクは、アウターを示します
- `88行`　境界を計算する
- `92行`　アウトリエを識別する
- `104行`　def apply_hard_threshold (adata, metric, threshold, Operator='>', 動詞=True):
- `106行`　硬いしきいしのフィルターを適用します。
- `111行`　注釈データ行列
- `113行`　adata.obs の列名でフィルタリング
- `115行`　値の閾値
- `117行`　比較演算子: '>', '&lt;', '>=', '&lt;=' (デフォルト: '>')
- `119行`　フィルタリング統計(デフォルト: True)を印刷する
- `124行`　True がセルをフィルターアウトするボオランマスク
- `128行`　演算子 == '>' の場合:
- `130行`　elif 演算子 == '&lt;':
- `132行`　elif演算子 == '>=':
- `134行`　elif 演算子 == '&lt;=':
- `137行`　値エラー(f"無効演算子:{operator} を上げます。'>'、'&lt;'、'>='、または '&lt;=') を使用します。
- `141行`　print(f) セルをフィルタリング: {mask.sum()} ({mask.sum()/len( metric_values )*100:.2f}%)")
- `148行`　ブーリアンマスクをベースとしたフィルターセル。
- `153行`　注釈データ行列
- `154行`　マスク:np.ndarrayまたはpd.Series
- `155行`　True が KEEP にセルを示すボレアンマスク
- `157行`　位置でデータを変更します(デフォルト:False)
- `162行`　フィルタリングされたAnnDataオブジェクト
- `165行`　これは実際に少しトリッキーです。AnnDataは、真のインプレースフィルタリングをサポートしていません
- `166行`　コールアが再割り当てされるべきリターン・フィルタされたコピー
- `174行`　検出閾値に基づいて遺伝子をフィルタリングします。
- `179行`　注釈データ行列
- `181行`　遺伝子が検出されるセルの最小数(デフォルト:20)
- `183行`　すべてのセルに最小合計数がカウントされます。
- `185行`　位置で adata を変更します。 (デフォルト: True)
- `189行`　アンデータまたはなし
- `190行`　inplace=False の場合、フィルタリングされた AnnData を返します。
- `205行`　def print_qc_summary (adata, label='') の形式:
- `207行`　QCメトリックのサマリー統計を印刷します。
- `212行`　QCメトリックを用いたデータ行列の注釈
- `214行`　出力に先行するラベル(例えば、'Before filtering'、'After filtering')
- `221行`　adata.obs の ' total_counts ' が指定されている場合:
- `222行`　print(f) セルあたりの平均数: {adata.obs[' total_counts '].mean():.0f}")
- `223行`　print(f) セルあたりのメディア数: {adata.obs[' total_counts '].median():.0f}")
- `225行`　adata.obs の ' n_genes_by_counts ' が指定されている場合:
- `226行`　print(f" はセルごとの遺伝子を意味します: {adata.obs[' n_genes_by_counts '].mean():.0f}")
- `227行`　print(f) セルごとのメディア遺伝子: {adata.obs[' n_genes_by_counts '].median():.0f}")
- `229行`　adata.obs の ' pct_counts_mt ' が指定されている場合:
- `230行`　print(f) 意味 mitochondrial %: {adata.obs[' pct_counts_mt '].mean():.2f}%")
- `232行`　adata.obs の ' pct_counts_ribo ' が指定されている場合:
- `233行`　print(f) 平均リボソーム %: {adata.obs[' pct_counts_ribo '].mean():.2f}%")

---

## 原文

````text
#!/usr/bin/env python3
"""
Core utility functions for single-cell RNA-seq quality control.

This module provides building blocks for metrics calculation and filtering
while following scverse best practices from:
https://www.sc-best-practices.org/preprocessing_visualization/quality_control.html
"""

import anndata as ad
import scanpy as sc
import numpy as np
from scipy.stats import median_abs_deviation


def calculate_qc_metrics(adata, mt_pattern='mt-,MT-', ribo_pattern='Rpl,Rps,RPL,RPS',
                        hb_pattern='^Hb[^(p)]|^HB[^(P)]', inplace=True):
    """
    Calculate QC metrics for single-cell RNA-seq data.

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix
    mt_pattern : str
        Comma-separated mitochondrial gene prefixes (default: 'mt-,MT-')
    ribo_pattern : str
        Comma-separated ribosomal gene prefixes (default: 'Rpl,Rps,RPL,RPS')
    hb_pattern : str
        Regex pattern for hemoglobin genes (default: '^Hb[^(p)]|^HB[^(P)]')
    inplace : bool
        Modify adata in place (default: True)

    Returns
    -------
    AnnData or None
        If inplace=False, returns modified AnnData. Otherwise modifies in place.
    """
    if not inplace:
        adata = adata.copy()

    # Identify gene categories
    mt_prefixes = tuple(mt_pattern.split(','))
    adata.var['mt'] = adata.var_names.str.startswith(mt_prefixes)

    ribo_prefixes = tuple(ribo_pattern.split(','))
    adata.var['ribo'] = adata.var_names.str.startswith(ribo_prefixes)

    adata.var['hb'] = adata.var_names.str.match(hb_pattern)

    # Calculate QC metrics
    sc.pp.calculate_qc_metrics(
        adata,
        qc_vars=['mt', 'ribo', 'hb'],
        percent_top=None,
        log1p=False,
        inplace=True
    )

    if not inplace:
        return adata


def detect_outliers_mad(adata, metric, n_mads, verbose=True):
    """
    Detect outliers using Median Absolute Deviation (MAD).

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix with QC metrics
    metric : str
        Column name in adata.obs to use for outlier detection
    n_mads : float
        Number of MADs to use as threshold
    verbose : bool
        Print outlier statistics (default: True)

    Returns
    -------
    np.ndarray
        Boolean mask where True indicates outliers
    """
    metric_values = adata.obs[metric]
    median = np.median(metric_values)
    mad = median_abs_deviation(metric_values)

    # Calculate bounds
    lower = median - n_mads * mad
    upper = median + n_mads * mad

    # Identify outliers
    outlier_mask = (metric_values < lower) | (metric_values > upper)

    if verbose:
        print(f"  {metric}:")
        print(f"    Median: {median:.2f}, MAD: {mad:.2f}")
        print(f"    Bounds: [{lower:.2f}, {upper:.2f}] ({n_mads} MADs)")
        print(f"    Outliers: {outlier_mask.sum()} cells ({outlier_mask.sum()/len(metric_values)*100:.2f}%)")

    return outlier_mask


def apply_hard_threshold(adata, metric, threshold, operator='>', verbose=True):
    """
    Apply a hard threshold filter.

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix
    metric : str
        Column name in adata.obs to filter on
    threshold : float
        Threshold value
    operator : str
        Comparison operator: '>', '<', '>=', '<=' (default: '>')
    verbose : bool
        Print filtering statistics (default: True)

    Returns
    -------
    np.ndarray
        Boolean mask where True indicates cells to filter out
    """
    metric_values = adata.obs[metric]

    if operator == '>':
        mask = metric_values > threshold
    elif operator == '<':
        mask = metric_values < threshold
    elif operator == '>=':
        mask = metric_values >= threshold
    elif operator == '<=':
        mask = metric_values <= threshold
    else:
        raise ValueError(f"Invalid operator: {operator}. Use '>', '<', '>=', or '<='")

    if verbose:
        print(f"  {metric} {operator} {threshold}:")
        print(f"    Cells filtered: {mask.sum()} ({mask.sum()/len(metric_values)*100:.2f}%)")

    return mask


def filter_cells(adata, mask, inplace=False):
    """
    Filter cells based on a boolean mask.

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix
    mask : np.ndarray or pd.Series
        Boolean mask where True indicates cells to KEEP
    inplace : bool
        Modify adata in place (default: False)

    Returns
    -------
    AnnData
        Filtered AnnData object
    """
    if inplace:
        # This is actually a bit tricky - AnnData doesn't support true inplace filtering
        # Return filtered copy which caller should reassign
        return adata[mask].copy()
    else:
        return adata[mask].copy()


def filter_genes(adata, min_cells=20, min_counts=None, inplace=True):
    """
    Filter genes based on detection thresholds.

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix
    min_cells : int
        Minimum number of cells a gene must be detected in (default: 20)
    min_counts : int, optional
        Minimum total counts across all cells
    inplace : bool
        Modify adata in place (default: True)

    Returns
    -------
    AnnData or None
        If inplace=False, returns filtered AnnData
    """
    if not inplace:
        adata = adata.copy()

    if min_cells is not None:
        sc.pp.filter_genes(adata, min_cells=min_cells)

    if min_counts is not None:
        sc.pp.filter_genes(adata, min_counts=min_counts)

    if not inplace:
        return adata


def print_qc_summary(adata, label=''):
    """
    Print summary statistics for QC metrics.

    Parameters
    ----------
    adata : AnnData
        Annotated data matrix with QC metrics
    label : str
        Label to prepend to output (e.g., 'Before filtering', 'After filtering')
    """
    if label:
        print(f"\n{label}:")
    print(f"  Cells: {adata.n_obs}")
    print(f"  Genes: {adata.n_vars}")

    if 'total_counts' in adata.obs:
        print(f"  Mean counts per cell: {adata.obs['total_counts'].mean():.0f}")
        print(f"  Median counts per cell: {adata.obs['total_counts'].median():.0f}")

    if 'n_genes_by_counts' in adata.obs:
        print(f"  Mean genes per cell: {adata.obs['n_genes_by_counts'].mean():.0f}")
        print(f"  Median genes per cell: {adata.obs['n_genes_by_counts'].median():.0f}")

    if 'pct_counts_mt' in adata.obs:
        print(f"  Mean mitochondrial %: {adata.obs['pct_counts_mt'].mean():.2f}%")

    if 'pct_counts_ribo' in adata.obs:
        print(f"  Mean ribosomal %: {adata.obs['pct_counts_ribo'].mean():.2f}%")
````
