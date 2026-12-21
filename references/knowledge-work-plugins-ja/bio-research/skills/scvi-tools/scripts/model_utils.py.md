# Pythonの処理　model_utils.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/scripts/model_utils.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/scripts/model_utils.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　スクビツールモデルのトレーニングと評価のためのユーティリティ機能。
- `17行`　ヒトとマウスの両方のデータをミトコンドリア遺伝子を特定します。
- `19行`　一般的な接頭辞を扱います:
- `21行`　- マウス:mt-またはm-(mt-Co1、Mt-Nd1)
- `25行`　ミツトコンドリア遺伝子を示すボレアン配列
- `45行`　scvi-toolsモデルのAnnDataを用意します。
- `50行`　生数データ
- `52行`　バッチ情報のためのコラム
- `54行`　変数遺伝子の数
- `56行`　細胞ごとの最小遺伝子
- `58行`　細胞ごとの最大遺伝子
- `60行`　最大ミトコンドリアパーセンテージ
- `62行`　遺伝子ごとの最小細胞
- `64行`　データのコピーを返す
- `68行`　scvi-tools のAnnData の準備
- `73行`　QCメトリックの計算
- `77行`　フィルターセル
- `82行`　フィルター遺伝子
- `85行`　生のカウントを貯えて下さい
- `88行`　HVG 選択
- `98行`　味を正常化する必要があります。 non-seurat_v3
- `102行`　Xにカウントを復元
- `105行`　HVG へのサブセット
- `108行`　print(f"Prepared AnnData: {adata.shape}") の記述
- `126行`　鉄道スクビやスカニブモデル。
- `131行`　数層で準備されたデータ
- `133行`　バッチカラム
- `135行`　セル型ラベル(提供時、スカニブを使用)
- `137行`　意地の寸法
- `139行`　エンコーダ/デコーダレイヤー
- `141行`　最高のトレーニングのエポック
- `143行`　早期停止の使用
- `145行`　利用できる場合GPUを使用して下さい
- `149行`　訓練されたモデル
- `153行`　セットアップAnnData
- `161行`　列車のスカビは最初に最初に
- `172行`　初期化のスカンビ
- `180行`　店舗の表現
- `183行`　列車のスカビだけ
- `194行`　店舗の表現
- `207行`　基本的なメトリックを使用して統合品質を評価します。
- `212行`　統合データ
- `214行`　バッチカラム
- `216行`　セル型カラム
- `218行`　埋め込むためのobsmのキー
- `222行`　メトリックの辞書
- `233行`　シルエットスコア
- `235行`　セルタイプシルエット(より高い=より良い分離)
- `238行`　バッチシルエット(より低い=より良い混合)
- `241行`　alerts.warn(f"Silhouette 計算に失敗しました: {e}")
- `243行`　近隣のバッチ混合
- `257行`　alerts.warn(f"Batch 混合計算が失敗しました: {e}")
- `269行`　マーカー遺伝子をscVIの差動式で取得します。
- `273行`　モデル : スカビモデル
- `274行`　訓練されたscVI/scANVIモデル
- `276行`　トレーニングに使用するデータ
- `278行`　細胞をグループ化するカラム
- `280行`　グループごとのトップマーカーの数
- `284行`　{group の辞書: [ marker_genes ]}
- `290行`　このグループと残りの部分のDE結果を得る
- `296行`　フィルターとソート
- `309行`　プロットモデルのトレーニング履歴。
- `313行`　モデル : スカビモデル
- `314行`　訓練されたモデル
- `316行`　フィギュアを保存するためのパス
- `323行`　もし " elbo_train" が model.history で指定されている場合:
- `325行`　もし " elbo_validation" が model.history で指定されている場合:
- `330行`　アクセシビリティ[0] .set_title (「トレーニングロス」)
- `333行`　もし " reconstruction_loss_train" が model.history で指定されている場合:
- `335行`　もし " reconstruction_loss_validation" が model.history で指定されている場合:
- `338行`　アクセシド[1] .set_ylabel (再建損失)
- `340行`　アクセシド[1] .set_title (再建損失)
- `359行`　モデル、加工データ、可視化を保存します。
- `363行`　モデル : スカビモデル
- `364行`　訓練されたモデル
- `366行`　処理されたデータを潜在表現で処理
- `368行`　出力ディレクトリパス
- `370行`　訓練されたモデルを保存
- `372行`　処理されたアンデータを保存する
- `374行`　UMAPプロットを生成し保存
- `382行`　モデルを保存
- `386行`　print(f) 保存されたモデル { model_path }")
- `388行`　AnnData の保存
- `392行`　印刷(f)AnnData を { adata_path } に保存します。
- `394行`　必要に応じて UMAP を生成します。
- `396行`　使用する埋め込み条件を決定する
- `397行`　adata.obsm で " X_scANVI" を ":
- `399行`　elif " X_scVI" は adata.obsm で:
- `405行`　隣人やUMAPが提示されていない場合
- `406行`　" X_umap" が adata.obsm でない場合:
- `413行`　利用可能な場合、バッチでプロット
- `414行`　batch_cols = [c は c.lower() の "batch" が c.obs.columns の場合、 adata.obs.columns で c.
- `418行`　クラスターによるプロット
- `419行`　adata.obs で "leiden" がない場合:
- `427行`　print(f"UMAP のプロットを { に保存 plot_path }")
- `432行`　利用可能なデータに基づいて、最高のスキャビツールモデルを提案します。
- `437行`　分析するデータ
- `441行`　モデルの推奨と推論でストリング
- `445行`　複数のモジュールデータをチェック
- `446行`　adata.obsm の ' protein_expression ' が指定されている場合:
- `449行`　'reason': 'CITE-seq のデータ検出 (タンパク質 + RNA)',
- `453行`　adata.layers の 'spliced' と adata.layers の 'unspliced' で指定されている場合は、
- `456行`　'reason': 'RNA 速度データが検出される (spliced + 未指定)',
- `460行`　ATACデータインジケーターのチェック
- `464行`　'reason': f' の多数の機能 ({ adata.n_vars }) ATAC-seq ピークを提案します。
- `468行`　ラベルのチェック
- `469行`　label_cols = c.lower() または c.lower() の c.lower() または c.lower() の 'label' が c.lower() の場合、 adata.obs.columns で c.obs.columns または 'label' を c.lower() に指定する
- `472行`　バッチ情報をチェック
- `473行`　batch_cols = [c は c.lower() の btch が c.lower() か 'sample' で c.lower() の場合、 adata.obs.columns で c.lower() または 'sample' を c.lower() に置き換える。]
- `480行`　'reason': f'Batch info ({{{{{}}}}}}) '{{{ batch_cols [0]}) + ラベル ({{{{{}}}}) label_cols [0]} が利用可能',
- `486行`　'reason': f'Batch info ({{{{{}}}}}}) '{{{ batch_cols [0]}) あり、ラベルなし
- `492行`　'reason':'標準scRNA-seq解析'、
- `496行`　優先順位でソート
- `499行`　フォーマット出力
- `500行`　行 = ["Recommended model(優先順位順):"]]
- `514行`　標準メトリックを使用して複数の統合方法を比較します。
- `519行`　obsm の統合埋め込みデータ
- `521行`　障害物におけるバッチカラム
- `523行`　obsのセル型カラム
- `525行`　obsm のキーを比較する (デフォルト: auto-detect)
- `529行`　{embedding の辞書: {metric: value}}
- `533行`　自動検出埋め込み
- `535行`　embedding_keys = [adata.obsm.keys() の k の k の
- `536行`　k.startswith('X_') と 'umap' が k.lower() でない場合
- `551行`　シルエットスコア
- `555行`　組み合わせたスコア(ラベル保存の高値、バッチ分離率が下回る=上)
- `573行`　潜在的表現に関する迅速なクラスタリングパイプライン。
- `578行`　潜在表現のデータ
- `580行`　obsm のキー(指定されていない場合の自動検出scVI/scANVI)
- `582行`　レイデンクラスタリングの解像度
- `584行`　グラフの隣人数
- `588行`　隣人、UMAP、および留まらないクラスタリングのAnnData
- `592行`　自動検出式表現
- `594行`　adata.obsm で " X_scANVI" を ":
- `596行`　elif " X_scVI" は adata.obsm で:
- `598行`　elif " X_totalVI" は adata.obsm で:
- `600行`　elif " X_PeakVI" は adata.obsm で:
- `602行`　elif " X_MultiVI" は adata.obsm で:
- `605行`　ValueError("obsmで見つけられるscvi-toolsのembedding無し")を上げて下さい
- `607行`　印刷(f)「見積書」 { use_rep }")
- `609行`　隣人への通勤
- `615行`　レイデンクラスタリング
- `624行`　print("scvi-toolsモデルユーティリティ")
- `625行`　print("\nAvailable 関数:")
- `626行`　print(" - prepare_adata : 標準データの準備(QC、HVG、レイヤー設定))
- `627行`　print(" - train_scvi : スタティックスクレイブまたは、拡張可能なデフォルトでスカニブをトレイン)
- `628行`　print(" - evaluate_integration : 計算バッチ混合とシルエットメトリック)
- `629行`　print(" - get_marker_genes : scVI の差動式を用いた抽出マーカー)
- `630行`　print(" - plot_training_history : トレーニングコンバージェンスを可視化する)
- `631行`　print(" - save_results : モデル、データ、可視化を保存します)
- `632行`　print(" - auto_select_model : データを最適なモデルを提案する")
- `633行`　print(" - compare_integrations : 複数の統合埋め込みを比較する)
- `634行`　print(" - quick_clustering : 潜在表現のクイッククラスタリング)

---

## 原文

````text
#!/usr/bin/env python3
"""
Utility functions for scvi-tools model training and evaluation.

Usage:
    from model_utils import prepare_adata, train_scvi, evaluate_integration
"""

import numpy as np
import scanpy as sc
from typing import Optional, List, Dict, Tuple
import warnings


def get_mito_genes(adata) -> np.ndarray:
    """
    Identify mitochondrial genes for both human and mouse data.

    Handles common prefixes:
    - Human: MT- (e.g., MT-CO1, MT-ND1)
    - Mouse: mt- or Mt- (e.g., mt-Co1, Mt-Nd1)

    Returns
    -------
    Boolean array indicating mitochondrial genes
    """
    return (
        adata.var_names.str.startswith('MT-') |
        adata.var_names.str.startswith('mt-') |
        adata.var_names.str.startswith('Mt-')
    )


def prepare_adata(
    adata,
    batch_key: Optional[str] = None,
    n_top_genes: int = 2000,
    min_genes: int = 200,
    max_genes: int = 5000,
    max_mito_pct: float = 20.0,
    min_cells: int = 3,
    copy: bool = True
):
    """
    Prepare AnnData for scvi-tools models.
    
    Parameters
    ----------
    adata : AnnData
        Raw count data
    batch_key : str, optional
        Column for batch information
    n_top_genes : int
        Number of highly variable genes
    min_genes : int
        Minimum genes per cell
    max_genes : int
        Maximum genes per cell
    max_mito_pct : float
        Maximum mitochondrial percentage
    min_cells : int
        Minimum cells per gene
    copy : bool
        Return copy of data
        
    Returns
    -------
    AnnData prepared for scvi-tools
    """
    if copy:
        adata = adata.copy()
    
    # Calculate QC metrics
    adata.var['mt'] = get_mito_genes(adata)
    sc.pp.calculate_qc_metrics(adata, qc_vars=['mt'], inplace=True)
    
    # Filter cells
    adata = adata[adata.obs['n_genes_by_counts'] >= min_genes].copy()
    adata = adata[adata.obs['n_genes_by_counts'] <= max_genes].copy()
    adata = adata[adata.obs['pct_counts_mt'] < max_mito_pct].copy()
    
    # Filter genes
    sc.pp.filter_genes(adata, min_cells=min_cells)
    
    # Store raw counts
    adata.layers["counts"] = adata.X.copy()
    
    # HVG selection
    if batch_key and batch_key in adata.obs.columns:
        sc.pp.highly_variable_genes(
            adata,
            n_top_genes=n_top_genes,
            flavor="seurat_v3",
            batch_key=batch_key,
            layer="counts"
        )
    else:
        # Need to normalize for non-seurat_v3 flavor
        sc.pp.normalize_total(adata, target_sum=1e4)
        sc.pp.log1p(adata)
        sc.pp.highly_variable_genes(adata, n_top_genes=n_top_genes)
        # Restore counts to X
        adata.X = adata.layers["counts"].copy()
    
    # Subset to HVGs
    adata = adata[:, adata.var['highly_variable']].copy()
    
    print(f"Prepared AnnData: {adata.shape}")
    if batch_key:
        print(f"Batches: {adata.obs[batch_key].nunique()}")
    
    return adata


def train_scvi(
    adata,
    batch_key: Optional[str] = None,
    labels_key: Optional[str] = None,
    n_latent: int = 30,
    n_layers: int = 2,
    max_epochs: int = 200,
    early_stopping: bool = True,
    use_gpu: bool = True
):
    """
    Train scVI or scANVI model.
    
    Parameters
    ----------
    adata : AnnData
        Prepared data with counts layer
    batch_key : str, optional
        Batch column
    labels_key : str, optional
        Cell type labels (uses scANVI if provided)
    n_latent : int
        Latent dimensions
    n_layers : int
        Encoder/decoder layers
    max_epochs : int
        Maximum training epochs
    early_stopping : bool
        Use early stopping
    use_gpu : bool
        Use GPU if available
        
    Returns
    -------
    Trained model
    """
    import scvi
    
    # Setup AnnData
    scvi.model.SCVI.setup_anndata(
        adata,
        layer="counts",
        batch_key=batch_key
    )
    
    if labels_key and labels_key in adata.obs.columns:
        # Train scVI first
        scvi_model = scvi.model.SCVI(
            adata,
            n_latent=n_latent,
            n_layers=n_layers
        )
        scvi_model.train(
            max_epochs=max_epochs,
            early_stopping=early_stopping
        )
        
        # Initialize scANVI
        model = scvi.model.SCANVI.from_scvi_model(
            scvi_model,
            labels_key=labels_key,
            unlabeled_category="Unknown"
        )
        model.train(max_epochs=max_epochs // 4)
        
        # Store representation
        adata.obsm["X_scANVI"] = model.get_latent_representation()
    else:
        # Train scVI only
        model = scvi.model.SCVI(
            adata,
            n_latent=n_latent,
            n_layers=n_layers
        )
        model.train(
            max_epochs=max_epochs,
            early_stopping=early_stopping
        )
        
        # Store representation
        adata.obsm["X_scVI"] = model.get_latent_representation()
    
    return model


def evaluate_integration(
    adata,
    batch_key: str,
    label_key: str,
    embedding_key: str = "X_scVI"
) -> Dict[str, float]:
    """
    Evaluate integration quality using basic metrics.
    
    Parameters
    ----------
    adata : AnnData
        Integrated data
    batch_key : str
        Batch column
    label_key : str
        Cell type column
    embedding_key : str
        Key in obsm for embedding
        
    Returns
    -------
    Dictionary of metrics
    """
    from sklearn.metrics import silhouette_score
    from sklearn.neighbors import NearestNeighbors
    
    X = adata.obsm[embedding_key]
    batch = adata.obs[batch_key].values
    labels = adata.obs[label_key].values
    
    metrics = {}
    
    # Silhouette scores
    try:
        # Cell type silhouette (higher = better separation)
        metrics["silhouette_label"] = silhouette_score(X, labels)
        
        # Batch silhouette (lower = better mixing)
        metrics["silhouette_batch"] = silhouette_score(X, batch)
    except Exception as e:
        warnings.warn(f"Silhouette calculation failed: {e}")
    
    # Batch mixing in neighbors
    try:
        nn = NearestNeighbors(n_neighbors=50)
        nn.fit(X)
        distances, indices = nn.kneighbors(X)
        
        batch_mixing = []
        for i in range(len(X)):
            neighbor_batches = batch[indices[i]]
            unique_batches = len(np.unique(neighbor_batches))
            batch_mixing.append(unique_batches / len(np.unique(batch)))
        
        metrics["batch_mixing"] = np.mean(batch_mixing)
    except Exception as e:
        warnings.warn(f"Batch mixing calculation failed: {e}")
    
    return metrics


def get_marker_genes(
    model,
    adata,
    groupby: str,
    n_genes: int = 10
) -> Dict[str, List[str]]:
    """
    Get marker genes using scVI differential expression.
    
    Parameters
    ----------
    model : scvi model
        Trained scVI/scANVI model
    adata : AnnData
        Data used for training
    groupby : str
        Column to group cells by
    n_genes : int
        Number of top markers per group
        
    Returns
    -------
    Dictionary of {group: [marker_genes]}
    """
    markers = {}
    groups = adata.obs[groupby].unique()
    
    for group in groups:
        # Get DE results for this group vs rest
        de_results = model.differential_expression(
            groupby=groupby,
            group1=group
        )
        
        # Filter and sort
        de_sig = de_results[
            (de_results["is_de_fdr_0.05"] == True) &
            (de_results["lfc_mean"] > 0.5)
        ].sort_values("lfc_mean", ascending=False)
        
        markers[group] = de_sig.index[:n_genes].tolist()
    
    return markers


def plot_training_history(model, save_path: Optional[str] = None):
    """
    Plot model training history.
    
    Parameters
    ----------
    model : scvi model
        Trained model
    save_path : str, optional
        Path to save figure
    """
    import matplotlib.pyplot as plt
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    
    # ELBO
    if "elbo_train" in model.history:
        axes[0].plot(model.history["elbo_train"], label="Train")
    if "elbo_validation" in model.history:
        axes[0].plot(model.history["elbo_validation"], label="Validation")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("ELBO")
    axes[0].legend()
    axes[0].set_title("Training Loss")
    
    # Reconstruction
    if "reconstruction_loss_train" in model.history:
        axes[1].plot(model.history["reconstruction_loss_train"], label="Train")
    if "reconstruction_loss_validation" in model.history:
        axes[1].plot(model.history["reconstruction_loss_validation"], label="Validation")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Reconstruction Loss")
    axes[1].legend()
    axes[1].set_title("Reconstruction Loss")
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
    
    return fig


def save_results(
    model,
    adata,
    output_dir: str,
    save_model: bool = True,
    save_adata: bool = True,
    plot_umap: bool = True
):
    """
    Save model, processed data, and visualization.

    Parameters
    ----------
    model : scvi model
        Trained model
    adata : AnnData
        Processed data with latent representation
    output_dir : str
        Output directory path
    save_model : bool
        Save the trained model
    save_adata : bool
        Save the processed AnnData
    plot_umap : bool
        Generate and save UMAP plot
    """
    import os
    import scanpy as sc
    import matplotlib.pyplot as plt

    os.makedirs(output_dir, exist_ok=True)

    # Save model
    if save_model:
        model_path = os.path.join(output_dir, "model")
        model.save(model_path)
        print(f"Model saved to {model_path}")

    # Save AnnData
    if save_adata:
        adata_path = os.path.join(output_dir, "adata_processed.h5ad")
        adata.write(adata_path)
        print(f"AnnData saved to {adata_path}")

    # Generate UMAP if needed
    if plot_umap:
        # Determine which embedding to use
        if "X_scANVI" in adata.obsm:
            rep_key = "X_scANVI"
        elif "X_scVI" in adata.obsm:
            rep_key = "X_scVI"
        else:
            rep_key = None

        if rep_key is not None:
            # Compute neighbors and UMAP if not present
            if "X_umap" not in adata.obsm:
                sc.pp.neighbors(adata, use_rep=rep_key)
                sc.tl.umap(adata)

            # Plot
            fig, axes = plt.subplots(1, 2, figsize=(12, 5))

            # Plot by batch if available
            batch_cols = [c for c in adata.obs.columns if 'batch' in c.lower()]
            if batch_cols:
                sc.pl.umap(adata, color=batch_cols[0], ax=axes[0], show=False, title="By Batch")

            # Plot by cluster
            if "leiden" not in adata.obs:
                sc.tl.leiden(adata)
            sc.pl.umap(adata, color="leiden", ax=axes[1], show=False, title="Clusters")

            plt.tight_layout()
            plot_path = os.path.join(output_dir, "umap.png")
            plt.savefig(plot_path, dpi=150, bbox_inches="tight")
            plt.close()
            print(f"UMAP plot saved to {plot_path}")


def auto_select_model(adata) -> str:
    """
    Suggest the best scvi-tools model based on available data.

    Parameters
    ----------
    adata : AnnData
        Data to analyze

    Returns
    -------
    String with model recommendation and reasoning
    """
    suggestions = []

    # Check for multi-modal data
    if 'protein_expression' in adata.obsm:
        suggestions.append({
            'model': 'totalVI',
            'reason': 'CITE-seq data detected (protein + RNA)',
            'priority': 1
        })

    if 'spliced' in adata.layers and 'unspliced' in adata.layers:
        suggestions.append({
            'model': 'veloVI',
            'reason': 'RNA velocity data detected (spliced + unspliced)',
            'priority': 1
        })

    # Check for ATAC data indicators
    if adata.n_vars > 100000:  # Many peaks suggest ATAC
        suggestions.append({
            'model': 'PeakVI',
            'reason': f'Large number of features ({adata.n_vars}) suggests ATAC-seq peaks',
            'priority': 2
        })

    # Check for labels
    label_cols = [c for c in adata.obs.columns if 'cell' in c.lower() or 'type' in c.lower() or 'label' in c.lower()]
    has_labels = len(label_cols) > 0

    # Check for batch info
    batch_cols = [c for c in adata.obs.columns if 'batch' in c.lower() or 'sample' in c.lower()]
    has_batch = len(batch_cols) > 0

    if has_batch:
        if has_labels:
            suggestions.append({
                'model': 'scANVI',
                'reason': f'Batch info ({batch_cols[0]}) + labels ({label_cols[0]}) available',
                'priority': 1
            })
        else:
            suggestions.append({
                'model': 'scVI',
                'reason': f'Batch info ({batch_cols[0]}) available, no labels',
                'priority': 1
            })
    else:
        suggestions.append({
            'model': 'scVI',
            'reason': 'Standard scRNA-seq analysis',
            'priority': 2
        })

    # Sort by priority
    suggestions.sort(key=lambda x: x['priority'])

    # Format output
    lines = ["Recommended models (in order of priority):"]
    for i, s in enumerate(suggestions, 1):
        lines.append(f"  {i}. {s['model']}: {s['reason']}")

    return "\n".join(lines)


def compare_integrations(
    adata,
    batch_key: str,
    label_key: str,
    embedding_keys: List[str] = None
) -> Dict[str, Dict[str, float]]:
    """
    Compare multiple integration methods using standard metrics.

    Parameters
    ----------
    adata : AnnData
        Data with integration embeddings in obsm
    batch_key : str
        Batch column in obs
    label_key : str
        Cell type column in obs
    embedding_keys : list, optional
        Keys in obsm to compare (default: auto-detect)

    Returns
    -------
    Dictionary of {embedding: {metric: value}}
    """
    from sklearn.metrics import silhouette_score

    # Auto-detect embeddings
    if embedding_keys is None:
        embedding_keys = [k for k in adata.obsm.keys()
                         if k.startswith('X_') and 'umap' not in k.lower()]

    results = {}

    for key in embedding_keys:
        if key not in adata.obsm:
            continue

        X = adata.obsm[key]
        batch = adata.obs[batch_key].values
        labels = adata.obs[label_key].values

        metrics = {}

        try:
            # Silhouette scores
            metrics["silhouette_label"] = silhouette_score(X, labels)
            metrics["silhouette_batch"] = silhouette_score(X, batch)

            # Combined score (higher label preservation, lower batch separation = better)
            metrics["integration_score"] = metrics["silhouette_label"] - metrics["silhouette_batch"]

        except Exception as e:
            metrics["error"] = str(e)

        results[key] = metrics

    return results


def quick_clustering(
    adata,
    use_rep: str = None,
    resolution: float = 1.0,
    n_neighbors: int = 15
):
    """
    Quick clustering pipeline on latent representation.

    Parameters
    ----------
    adata : AnnData
        Data with latent representation
    use_rep : str, optional
        Key in obsm (auto-detects scVI/scANVI if not specified)
    resolution : float
        Leiden clustering resolution
    n_neighbors : int
        Number of neighbors for graph

    Returns
    -------
    AnnData with neighbors, UMAP, and leiden clustering
    """
    import scanpy as sc

    # Auto-detect representation
    if use_rep is None:
        if "X_scANVI" in adata.obsm:
            use_rep = "X_scANVI"
        elif "X_scVI" in adata.obsm:
            use_rep = "X_scVI"
        elif "X_totalVI" in adata.obsm:
            use_rep = "X_totalVI"
        elif "X_PeakVI" in adata.obsm:
            use_rep = "X_PeakVI"
        elif "X_MultiVI" in adata.obsm:
            use_rep = "X_MultiVI"
        else:
            raise ValueError("No scvi-tools embedding found in obsm")

    print(f"Using representation: {use_rep}")

    # Compute neighbors
    sc.pp.neighbors(adata, use_rep=use_rep, n_neighbors=n_neighbors)

    # UMAP
    sc.tl.umap(adata)

    # Leiden clustering
    sc.tl.leiden(adata, resolution=resolution)

    print(f"Found {adata.obs['leiden'].nunique()} clusters")

    return adata


if __name__ == "__main__":
    print("scvi-tools model utilities")
    print("\nAvailable functions:")
    print("  - prepare_adata: Standard data preparation (QC, HVG, layer setup)")
    print("  - train_scvi: Train scVI or scANVI with sensible defaults")
    print("  - evaluate_integration: Compute batch mixing and silhouette metrics")
    print("  - get_marker_genes: Extract markers using scVI differential expression")
    print("  - plot_training_history: Visualize training convergence")
    print("  - save_results: Save model, data, and visualizations")
    print("  - auto_select_model: Suggest best model for your data")
    print("  - compare_integrations: Compare multiple integration embeddings")
    print("  - quick_clustering: Quick clustering on latent representation")
````
