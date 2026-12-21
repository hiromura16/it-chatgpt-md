# Pythonの処理　validate_adata.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/scripts/validate_adata.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/scripts/validate_adata.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　検証ユーティリティは、Sscvi-tools と AnnData の互換性をチェックします。
- `8行`　モジュールとして輸入するか、またはモジュールとして輸入して下さい
- `23行`　「AnnData検証の結果」
- `32行`　「「エラーを追加(検証失敗をします)」」
- `37行`　「「警告を追加(検証に失敗しない)」
- `41行`　「「改善のための提言」を追加」
- `45行`　「集計レポートを生成」
- `52行`　ステータス = self.is_valid が「FAILED」の場合の「PASSED」
- `57行`　line.append("\n--- データ概要---")
- `91行`　互換性をスキャビツールにAnDataを有効にします。
- `96行`　検証するデータ
- `98行`　カウントを含むレイヤー( None の場合、X をチェック)
- `100行`　期待されるバッチ列のobs
- `102行`　期待されるラベルはobsのコラムを列に分類します
- `104行`　変数遺伝子のチェック
- `108行`　エラー、警告、推奨事項による検証結果
- `115行`　基本情報
- `117行`　result.info["layers"] = adata.layers.keys() が、adata.layers が "None" 以外の場合の一覧(adata.layers.keys())))
- `119行`　データを行なうために、データ行列をチェックする
- `122行`　result.add_error (f"Layer '{layer}'が見つかりません。利用可能な: {list(adata.layers.keys())")}")
- `130行`　チェック なし or 空
- `132行`　result.add_error(データ行列はなし)
- `136行`　result.add_error (f"データ行列は空です: {X.shape}")
- `139行`　チェックの配列に変換
- `142行`　X_check = X.data # ゼロでない値をチェックする
- `147行`　生数のチェック(整数)
- `154行`　「データは整数(必要な数を引く)は含まない」。
- `155行`　「フロート値の境界 - データは正規化される可能性があります。」
- `158行`　「使用 adata.raw.to_adata () 生のカウントを回復するために、」
- `159行`　「または生数の層を指定する」
- `162行`　負の値をチェックする
- `165行`　result.add_error (f"データにはマイナス値(min={ min_val }))が含まれている)
- `167行`　ナイン/インフのチェック
- `176行`　result.add_error(Nan 値を含む)
- `178行`　result.add_error(Inf 値を含む)
- `180行`　データ範囲をチェック
- `186行`　f"最大値が { max_val とても低いです。
- `187行`　「データはログトランスフォームや正規化される場合があります。」
- `190行`　スペーシャリティをチェック
- `197行`　f"データは {sparsity:.1%} のスペーサーのみです。 "
- `198行`　「データ型で想定されると、コンサイダー」
- `201行`　バッチキーをチェック
- `205行`　f" batch_key '{ batch_key }' は、obs に見つかりません。
- `206行`　f"Available カラム:{list(adata.obs.columns)}"
- `214行`　「1バッチだけ見つかりました。バッチ補正は必要ありません」
- `217行`　小さなバッチをチェック
- `222行`　f"{len( small_batches )} のバッチは 50 個のセルより少ない。 "
- `223行`　「コンサイダーの小ロットをマージする」
- `226行`　ラベルキーをチェック
- `230行`　f" labels_key '{ labels_key }' は、obs に見つかりません。
- `231行`　f"Available カラム:{list(adata.obs.columns)}"
- `237行`　希少なラベルのチェック
- `242行`　f"{len( rare_labels )} セルタイプは 30 セル以下です。 "
- `243行`　「学習できない種類の実体」
- `246行`　HVG のチェック
- `248行`　' highly_variable ' が adata.var.columns にない場合:
- `250行`　「変数遺伝子が見つかりません。 実行 sc.pp.highly_variable_genes」() "
- `251行`　「HVGにサブセットして、パフォーマンスを改善」
- `259行`　f「1.」のみ {n_hvg 選択されたHVG。 2000-4000を使用して最高の結果を考える。
- `263行`　f"{ n_hvg 弊社が選定されました。2000-4000に削減すると考えます。
- `264行`　「効率性のために」
- `267行`　遺伝子のカウントをチェック
- `270行`　f"Dataset は { adata.n_vars } 遺伝子です。HVGs (2000-4000) へのサブセット "
- `271行`　「より早くトレーニングとより良い結果のために」
- `274行`　セルカウントをチェック
- `277行`　f「データセットは{ adata.n_obs}のセルのみです。」
- `278行`　「ディープラーニングモデルは、>5000セルで最適に動作します。」
- `281行`　カウント層のチェック
- `282行`　レイヤーが None で、adata.layers に 'counts' がない場合:
- `284行`　正規化の前に、adata.layers['counts'] で生数を格納します。 "
- `285行`　「このデータをスキャビツールに保存する」
- `288行`　生属性をチェックする
- `292行`　"adata.raw が存在します。X が正規化されている場合は、adata.raw.to_adata ()" を使用します。
- `293行`　「生のカウントを回復する」
- `303行`　適切なスクラブツールモデルをデータに基づいて提案します。
- `308行`　分析するデータ
- `310行`　情報による検証結果
- `314行`　モデル提案でストリング
- `318行`　複数のモジュールデータをチェック
- `319行`　adata.obsm の ' protein_expression ' が指定されている場合:
- `320行`　提案.append("totalVI:CITE-seqデータ検出(タンパク質+RNA)")
- `322行`　adata.layers の 'spliced' と adata.layers の 'unspliced' で指定されている場合は、
- `323行`　提案.append(「veloVI:RNA速度データ検出(spliced + unspliced)」))
- `325行`　ラベルのチェック
- `332行`　「scANVI:セル型ラベル(ラベル転送に推奨)との統合」
- `336行`　「scVI: 監視されていないバッチ統合」
- `340行`　「scVI:寸法削減と差動式」
- `344行`　提案.append(「scVI:汎用単細胞解析」)
- `346行`　s の提案に対して "\n.join([f] - {s}" を返す)
- `350行`　「「コンマニッド・ライン・インターフェース」」
- `352行`　説明="Scvi-toolsの互換性のためのValidate AnnData"
- `354行`　parser.add_argument(ファイル、ヘルプ="h5adファイルへのパス")
- `355行`　parser.add_argument(「--layer」、ヘルプ="Layer でチェック (デフォルト:X)")
- `356行`　parser.add_argument(--batch-key)、ヘルプ="Batchカラムをチェックする)
- `357行`　parser.add_argument(--labels-key)、ヘルプ="Labelsカラムをチェックする)
- `365行`　print("Error: scanpy が必要です。インストール先: pip install scanpy")
- `368行`　データの読み込み
- `373行`　print(f"Error 読み込みファイル: {e}")
- `384行`　プリントレポート
- `387行`　提案モデル
- `392行`　出口コード
- `393行`　sys.exit(0 なら result.is_valid その他 1)

---

## 原文

````text
#!/usr/bin/env python3
"""
Validation utilities for checking AnnData compatibility with scvi-tools.

Usage:
    python validate_adata.py data.h5ad

    # Or import as module
    from validate_adata import validate_for_scvi, ValidationResult
    result = validate_for_scvi(adata)
    print(result.summary())
"""

import argparse
import sys
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
import warnings


@dataclass
class ValidationResult:
    """Results from AnnData validation."""

    is_valid: bool = True
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    info: Dict[str, Any] = field(default_factory=dict)
    recommendations: List[str] = field(default_factory=list)

    def add_error(self, msg: str):
        """Add an error (makes validation fail)."""
        self.errors.append(msg)
        self.is_valid = False

    def add_warning(self, msg: str):
        """Add a warning (doesn't fail validation)."""
        self.warnings.append(msg)

    def add_recommendation(self, msg: str):
        """Add a recommendation for improvement."""
        self.recommendations.append(msg)

    def summary(self) -> str:
        """Generate summary report."""
        lines = []
        lines.append("=" * 60)
        lines.append("scvi-tools AnnData Validation Report")
        lines.append("=" * 60)

        # Status
        status = "PASSED" if self.is_valid else "FAILED"
        lines.append(f"\nStatus: {status}")

        # Info
        if self.info:
            lines.append("\n--- Data Summary ---")
            for key, value in self.info.items():
                lines.append(f"  {key}: {value}")

        # Errors
        if self.errors:
            lines.append(f"\n--- Errors ({len(self.errors)}) ---")
            for i, err in enumerate(self.errors, 1):
                lines.append(f"  {i}. {err}")

        # Warnings
        if self.warnings:
            lines.append(f"\n--- Warnings ({len(self.warnings)}) ---")
            for i, warn in enumerate(self.warnings, 1):
                lines.append(f"  {i}. {warn}")

        # Recommendations
        if self.recommendations:
            lines.append(f"\n--- Recommendations ({len(self.recommendations)}) ---")
            for i, rec in enumerate(self.recommendations, 1):
                lines.append(f"  {i}. {rec}")

        lines.append("\n" + "=" * 60)
        return "\n".join(lines)


def validate_for_scvi(
    adata,
    layer: Optional[str] = None,
    batch_key: Optional[str] = None,
    labels_key: Optional[str] = None,
    check_hvg: bool = True
) -> ValidationResult:
    """
    Validate AnnData for scvi-tools compatibility.

    Parameters
    ----------
    adata : AnnData
        Data to validate
    layer : str, optional
        Layer containing counts (if None, checks X)
    batch_key : str, optional
        Expected batch column in obs
    labels_key : str, optional
        Expected labels column in obs
    check_hvg : bool
        Check for highly variable genes

    Returns
    -------
    ValidationResult with errors, warnings, and recommendations
    """
    import numpy as np
    from scipy.sparse import issparse

    result = ValidationResult()

    # Basic info
    result.info["shape"] = f"{adata.n_obs} cells x {adata.n_vars} genes"
    result.info["layers"] = list(adata.layers.keys()) if adata.layers else "None"

    # Get data matrix to check
    if layer is not None:
        if layer not in adata.layers:
            result.add_error(f"Layer '{layer}' not found. Available: {list(adata.layers.keys())}")
            return result
        X = adata.layers[layer]
        result.info["checking"] = f"layer '{layer}'"
    else:
        X = adata.X
        result.info["checking"] = "adata.X"

    # Check for None or empty
    if X is None:
        result.add_error("Data matrix is None")
        return result

    if X.shape[0] == 0 or X.shape[1] == 0:
        result.add_error(f"Data matrix is empty: shape {X.shape}")
        return result

    # Convert to array for checking
    if issparse(X):
        result.info["sparse"] = True
        X_check = X.data  # Just check non-zero values
    else:
        result.info["sparse"] = False
        X_check = X.flatten()

    # Check for raw counts (integers)
    if len(X_check) > 0:
        is_integer = np.allclose(X_check, X_check.astype(int))
        result.info["contains_integers"] = is_integer

        if not is_integer:
            result.add_error(
                "Data does not contain integers (raw counts required). "
                "Found float values - data may be normalized."
            )
            result.add_recommendation(
                "Use adata.raw.to_adata() to recover raw counts, "
                "or specify a layer with raw counts"
            )

    # Check for negative values
    min_val = X.min()
    if min_val < 0:
        result.add_error(f"Data contains negative values (min={min_val})")

    # Check for NaN/Inf
    if issparse(X):
        has_nan = np.isnan(X.data).any()
        has_inf = np.isinf(X.data).any()
    else:
        has_nan = np.isnan(X).any()
        has_inf = np.isinf(X).any()

    if has_nan:
        result.add_error("Data contains NaN values")
    if has_inf:
        result.add_error("Data contains Inf values")

    # Check data range
    max_val = X.max()
    result.info["value_range"] = f"[{min_val}, {max_val}]"

    if max_val < 10:
        result.add_warning(
            f"Maximum value is {max_val}, which is very low. "
            "Data may be log-transformed or normalized."
        )

    # Check sparsity
    if issparse(X):
        sparsity = 1 - (X.nnz / (X.shape[0] * X.shape[1]))
        result.info["sparsity"] = f"{sparsity:.1%}"

        if sparsity < 0.5:
            result.add_warning(
                f"Data is only {sparsity:.1%} sparse. "
                "Consider if this is expected for your data type."
            )

    # Check batch key
    if batch_key is not None:
        if batch_key not in adata.obs.columns:
            result.add_error(
                f"batch_key '{batch_key}' not found in obs. "
                f"Available columns: {list(adata.obs.columns)}"
            )
        else:
            n_batches = adata.obs[batch_key].nunique()
            result.info["n_batches"] = n_batches

            if n_batches == 1:
                result.add_warning(
                    "Only 1 batch found. Batch correction may not be needed."
                )

            # Check for small batches
            batch_counts = adata.obs[batch_key].value_counts()
            small_batches = batch_counts[batch_counts < 50]
            if len(small_batches) > 0:
                result.add_warning(
                    f"{len(small_batches)} batches have fewer than 50 cells. "
                    "Consider merging small batches."
                )

    # Check labels key
    if labels_key is not None:
        if labels_key not in adata.obs.columns:
            result.add_error(
                f"labels_key '{labels_key}' not found in obs. "
                f"Available columns: {list(adata.obs.columns)}"
            )
        else:
            n_labels = adata.obs[labels_key].nunique()
            result.info["n_labels"] = n_labels

            # Check for rare labels
            label_counts = adata.obs[labels_key].value_counts()
            rare_labels = label_counts[label_counts < 30]
            if len(rare_labels) > 0:
                result.add_warning(
                    f"{len(rare_labels)} cell types have fewer than 30 cells. "
                    "Rare types may not be well learned."
                )

    # Check HVG
    if check_hvg:
        if 'highly_variable' not in adata.var.columns:
            result.add_recommendation(
                "No highly variable genes found. Run sc.pp.highly_variable_genes() "
                "and subset to HVGs for better performance."
            )
        else:
            n_hvg = adata.var['highly_variable'].sum()
            result.info["n_hvg"] = n_hvg

            if n_hvg < 1000:
                result.add_warning(
                    f"Only {n_hvg} HVGs selected. Consider using 2000-4000 for best results."
                )
            elif n_hvg > 5000:
                result.add_warning(
                    f"{n_hvg} HVGs selected. Consider reducing to 2000-4000 "
                    "for efficiency."
                )

    # Check gene count
    if adata.n_vars > 30000:
        result.add_recommendation(
            f"Dataset has {adata.n_vars} genes. Subset to HVGs (2000-4000) "
            "for faster training and better results."
        )

    # Check cell count
    if adata.n_obs < 1000:
        result.add_warning(
            f"Dataset has only {adata.n_obs} cells. "
            "Deep learning models work best with >5000 cells."
        )

    # Check for counts layer
    if layer is None and 'counts' not in adata.layers:
        result.add_recommendation(
            "Store raw counts in adata.layers['counts'] before any normalization. "
            "This preserves the original data for scvi-tools."
        )

    # Check for raw attribute
    if adata.raw is not None:
        result.info["has_raw"] = True
        result.add_recommendation(
            "adata.raw exists. If X is normalized, use adata.raw.to_adata() "
            "to recover raw counts."
        )
    else:
        result.info["has_raw"] = False

    return result


def suggest_model(adata, result: ValidationResult) -> str:
    """
    Suggest appropriate scvi-tools model based on data.

    Parameters
    ----------
    adata : AnnData
        Data to analyze
    result : ValidationResult
        Validation result with info

    Returns
    -------
    String with model suggestion
    """
    suggestions = []

    # Check for multi-modal data
    if 'protein_expression' in adata.obsm:
        suggestions.append("totalVI: CITE-seq data detected (protein + RNA)")

    if 'spliced' in adata.layers and 'unspliced' in adata.layers:
        suggestions.append("veloVI: RNA velocity data detected (spliced + unspliced)")

    # Check for labels
    has_labels = result.info.get('n_labels', 0) > 0
    has_batches = result.info.get('n_batches', 0) > 1

    if has_batches:
        if has_labels:
            suggestions.append(
                "scANVI: Integration with cell type labels (recommended for label transfer)"
            )
        else:
            suggestions.append(
                "scVI: Unsupervised batch integration"
            )
    else:
        suggestions.append(
            "scVI: Dimensionality reduction and differential expression"
        )

    if not suggestions:
        suggestions.append("scVI: General-purpose single-cell analysis")

    return "\n".join([f"  - {s}" for s in suggestions])


def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(
        description="Validate AnnData for scvi-tools compatibility"
    )
    parser.add_argument("file", help="Path to h5ad file")
    parser.add_argument("--layer", help="Layer to check (default: X)")
    parser.add_argument("--batch-key", help="Batch column to check")
    parser.add_argument("--labels-key", help="Labels column to check")
    parser.add_argument("--suggest", action="store_true", help="Suggest model type")

    args = parser.parse_args()

    try:
        import scanpy as sc
    except ImportError:
        print("Error: scanpy is required. Install with: pip install scanpy")
        sys.exit(1)

    # Load data
    print(f"Loading {args.file}...")
    try:
        adata = sc.read_h5ad(args.file)
    except Exception as e:
        print(f"Error loading file: {e}")
        sys.exit(1)

    # Validate
    result = validate_for_scvi(
        adata,
        layer=args.layer,
        batch_key=args.batch_key,
        labels_key=args.labels_key
    )

    # Print report
    print(result.summary())

    # Suggest model
    if args.suggest:
        print("\nSuggested models:")
        print(suggest_model(adata, result))

    # Exit code
    sys.exit(0 if result.is_valid else 1)


if __name__ == "__main__":
    main()
````
