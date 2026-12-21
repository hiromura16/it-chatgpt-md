# ScRNA-seq とscviとscancviとの統合

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/scrna_integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/scrna_integration.md`

# ScRNA-seq とscviとscancviとの統合

本リファレンスでは、scVI(監視されていない)とscavi(セルタイプラベルを指示したセミスーパー)を使用して、バッチ補正とデータセットの統合について説明します。

## 概要

単一セルのデータセットは、多くの場合、以下のバッチ効果があります。
- 別の寄付者/患者
- 異なる実験バッチ
- 異なる技術(10x v2対v3)
- 異なる研究

生物学的変化が保存される間、バッチ効果が削除される共有された潜水空間をscVIとscanciが学べます。

## どのモデルを使うか

| 仕様 | いつ使うか | ラベル 必要とされる |
|-------|----------|---------------|
| **scVI** | ラベルなし、実験分析 | いいえ |
| **scANVI** | 部分的/完全なラベルを持って下さい、よりよい保存を望みます | はい(一部OK) |

## 連携ワークフロー

### ステップ1:データの準備

``````text
import scvi
import scanpy as sc

# データの読み込み
adata1 = sc.read_h5ad("dataset1.h5ad")
adata2 = sc.read_h5ad("dataset2.h5ad")

# バッチアノテーションを追加
adata1.obs["batch"] = "batch1"
adata2.obs["batch"] = "batch2"

# サブカテゴリー
adata = sc.concat([adata1, adata2], label="batch")

# 生数を把握する
# データの正規化が行われる場合は、.rawから復元します
if hasattr(adata, 'raw') and adata.raw is not None:
    adata = adata.raw.to_adata()

# ストア数
adata.layers["counts"] = adata.X.copy()
``````

### ステップ2:バッチ間でHVG選択

``````text
# バッチを考慮してHVGを選択
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    flavor="seurat_v3",
    batch_key="batch",
    layer="counts"
)

# HVG へのサブセット
adata = adata[:, adata.var["highly_variable"]].copy()
``````

### ステップ3:セットアップと列車scVI

``````text
# データをscVIで登録する
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch"
)

# モデルを作成する
model = scvi.model.SCVI(
    adata,
    n_latent=30,          # 意地の寸法
    n_layers=2,           # エンコーダ/デコーダー深さ
    gene_likelihood="nb"  # 負のbinomial (または "zinb")
)

# 電車
model.train(
    max_epochs=200,
    early_stopping=True,
    early_stopping_patience=10,
    batch_size=128
)

# プロットのトレーニング履歴
model.history["elbo_train"].plot()
``````

### ステップ4:統合的表現を取得する

``````text
# 潜在的表現をゲット
adata.obsm["X_scVI"] = model.get_latent_representation()

# 集約・可視化に活用
sc.pp.neighbors(adata, use_rep="X_scVI", n_neighbors=15)
sc.tl.umap(adata)
sc.tl.leiden(adata, resolution=1.0)

# 統合を可視化
sc.pl.umap(adata, color=["batch", "leiden"], ncols=2)
``````

### ステップ5:モデルを保存

``````text
# 後で使用するためにモデルを保存します
model.save("scvi_model/")

# ロードモデル
model = scvi.model.SCVI.load("scvi_model/", adata=adata)
``````

## scancvi統合ワークフロー

より優れた生物学的保存のために、セル型ラベルでscVIを拡張します。

### ステップ1:ラベルでデータを作成する

``````text
# ラベルは adata.obs にする必要があります。
# ラベルのないセルに「未知」を使う
print(adata.obs["cell_type"].value_counts())

# 部分的にラベル付けされたデータのため
# マーク非標識細胞
adata.obs["cell_type_scanvi"] = adata.obs["cell_type"].copy()
# adata.obs.loc[ unlabeled_mask , " cell_type_scanvi" = "不明"
``````

### ステップ2:オプションA - スクラッチからスカンVIをトレイン

``````text
# セットアップは、スカンバイ
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    labels_key="cell_type"
)

# モデルを作成する
scanvi_model = scvi.model.SCANVI(
    adata,
    n_latent=30,
    n_layers=2
)

# 電車
scanvi_model.train(max_epochs=200)
``````

### ステップ2:オプションB - scVIからscanviを初期化(推奨)

``````text
# ファースト・トレイン・スカビ
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
scvi_model = scvi.model.SCVI(adata, n_latent=30)
scvi_model.train(max_epochs=200)

# スカビからスカンビを初期化
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    labels_key="cell_type",
    unlabeled_category="Unknown"  # 部分的にラベル付けされたデータのため
)

# ファインチューン・スカンヴィ(飼料のエポックが必要)
scanvi_model.train(max_epochs=50)
``````

### ステップ3:結果を入手する

``````text
# 意図的な表現
adata.obsm["X_scANVI"] = scanvi_model.get_latent_representation()

# ラベルのないセルの予測ラベル
predictions = scanvi_model.predict()
adata.obs["predicted_cell_type"] = predictions

# 予測能力
soft_predictions = scanvi_model.predict(soft=True)

# 可視化
sc.pp.neighbors(adata, use_rep="X_scANVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color=["batch", "cell_type", "predicted_cell_type"])
``````

## 統合品質を比較する

### 視覚評価

``````text
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# 統合前(PCAの場合)
sc.pp.pca(adata)
sc.pl.pca(adata, color="batch", ax=axes[0], title="Before (PCA)", show=False)

# 後スカビ
sc.pp.neighbors(adata, use_rep="X_scVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch", ax=axes[1], title="After scVI", show=False)

# スカニビの後
sc.pp.neighbors(adata, use_rep="X_scANVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch", ax=axes[2], title="After scANVI", show=False)

plt.tight_layout()
``````

### 量的メトリック(シブ)

``````text
# pip install scib-metrics

from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "X_scVI", "X_scANVI"]
)

bm.benchmark()
bm.plot_results_table()
``````

## 差動式

scVI は、バッチ効果のアカウントを差分式に提供します。

``````text
# グループ間のDE
de_results = model.differential_expression(
    groupby="cell_type",
    group1="T cells",
    group2="B cells"
)

# 重要なフィルタ
de_sig = de_results[
    (de_results["is_de_fdr_0.05"] == True) &
    (abs(de_results["lfc_mean"]) > 1)
]

print(de_sig.head(20))
``````

## 高度な:複数のCategoricalのコワリエーツ

``````text
# バッチを超えて追加のコワリを含ま
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    categorical_covariate_keys=["donor", "technology"]
)

model = scvi.model.SCVI(adata, n_latent=30)
model.train()
``````

## トレーニングのヒント

### 大型データセット(100kセル)用

``````text
model.train(
    max_epochs=100,      # 必要とされる羽根のエポック
    batch_size=256,      # より大きいバッチ
    train_size=0.9,      # 検証の制限
    early_stopping=True
)
``````

### 小さなデータセット(&lt;10kセル)

``````text
model = scvi.model.SCVI(
    adata,
    n_latent=10,         # より小さい潜在空間
    n_layers=1,          # シンプルモデル
    dropout_rate=0.2     # 正規化のさらなる
)

model.train(
    max_epochs=400,
    batch_size=64
)
``````

### モニタリングトレーニング

``````text
# トレーニングカーブをチェック
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot(model.history["elbo_train"], label="Train")
ax.plot(model.history["elbo_validation"], label="Validation")
ax.set_xlabel("Epoch")
ax.set_ylabel("ELBO")
ax.legend()

# 過度なことなく、コンバージェンスを見る
``````

## 完全なパイプライン

``````text
def integrate_datasets(
    adatas,
    batch_key="batch",
    labels_key=None,
    n_top_genes=2000,
    n_latent=30
):
    """
    Integrate multiple scRNA-seq datasets.
    
    Parameters
    ----------
    adatas : dict
        Dictionary of {batch_name: AnnData}
    batch_key : str
        Key for batch annotation
    labels_key : str, optional
        Key for cell type labels (uses scANVI if provided)
    n_top_genes : int
        Number of HVGs
    n_latent : int
        Latent dimensions
        
    Returns
    -------
    AnnData with integrated representation
    """
    import scvi
    import scanpy as sc
    
    # バッチラベルを追加し、連結
    for batch_name, adata in adatas.items():
        adata.obs[batch_key] = batch_name
    
    adata = sc.concat(list(adatas.values()), label=batch_key)
    
    # ストア数
    adata.layers["counts"] = adata.X.copy()
    
    # HVG 選択
    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=n_top_genes,
        flavor="seurat_v3",
        batch_key=batch_key,
        layer="counts"
    )
    adata = adata[:, adata.var["highly_variable"]].copy()
    
    # 鉄道模型
    if labels_key and labels_key in adata.obs.columns:
        # 利用するスカニヴィ
        scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
        scvi_model = scvi.model.SCVI(adata, n_latent=n_latent)
        scvi_model.train(max_epochs=200)
        
        model = scvi.model.SCANVI.from_scvi_model(
            scvi_model,
            labels_key=labels_key,
            unlabeled_category="Unknown"
        )
        model.train(max_epochs=50)
        rep_key = "X_scANVI"
    else:
        # 利用するScVI
        scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
        model = scvi.model.SCVI(adata, n_latent=n_latent)
        model.train(max_epochs=200)
        rep_key = "X_scVI"
    
    # 表現を追加
    adata.obsm[rep_key] = model.get_latent_representation()
    
    # 隣人とUMAPを通す
    sc.pp.neighbors(adata, use_rep=rep_key)
    sc.tl.umap(adata)
    sc.tl.leiden(adata)
    
    return adata, model

# 使い方
adatas = {
    "study1": sc.read_h5ad("study1.h5ad"),
    "study2": sc.read_h5ad("study2.h5ad"),
    "study3": sc.read_h5ad("study3.h5ad")
}

adata_integrated, model = integrate_datasets(
    adatas,
    labels_key="cell_type"
)

sc.pl.umap(adata_integrated, color=["batch", "leiden", "cell_type"])
``````

## 問題への対処

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| バッチは混合しません | 共有遺伝子数が少ない | HVGs をもっと使用し、遺伝子の重複をチェック |
| 過剰補正 | 生物学的変化の削除 | ラベルでscanVIを使う |
| トレーニングダイバージ | 学習率が高すぎる | lr を削減し、増加します。 batch_size |
| ナインロス | 悪いデータ | ゼロセル/遺伝子のチェック |
| メモリエラー | 多すぎる細胞 | 削減 batch_size、GPUの使用 |

---

<details>
<summary>原文を開く</summary>

````text
# scRNA-seq Integration with scVI and scANVI

This reference covers batch correction and dataset integration using scVI (unsupervised) and scANVI (semi-supervised with cell type labels).

## Overview

Single-cell datasets often have batch effects from:
- Different donors/patients
- Different experimental batches
- Different technologies (10x v2 vs v3)
- Different studies

scVI and scANVI learn a shared latent space where batch effects are removed while biological variation is preserved.

## When to Use Which Model

| Model | Use When | Labels Needed |
|-------|----------|---------------|
| **scVI** | No labels available, exploratory analysis | No |
| **scANVI** | Have partial/full labels, want better preservation | Yes (partial OK) |

## scVI Integration Workflow

### Step 1: Prepare Data

```python
import scvi
import scanpy as sc

# Load datasets
adata1 = sc.read_h5ad("dataset1.h5ad")
adata2 = sc.read_h5ad("dataset2.h5ad")

# Add batch annotation
adata1.obs["batch"] = "batch1"
adata2.obs["batch"] = "batch2"

# Concatenate
adata = sc.concat([adata1, adata2], label="batch")

# Ensure we have raw counts
# If data is normalized, recover from .raw
if hasattr(adata, 'raw') and adata.raw is not None:
    adata = adata.raw.to_adata()

# Store counts
adata.layers["counts"] = adata.X.copy()
```

### Step 2: HVG Selection Across Batches

```python
# Select HVGs considering batch
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=2000,
    flavor="seurat_v3",
    batch_key="batch",
    layer="counts"
)

# Subset to HVGs
adata = adata[:, adata.var["highly_variable"]].copy()
```

### Step 3: Setup and Train scVI

```python
# Register data with scVI
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch"
)

# Create model
model = scvi.model.SCVI(
    adata,
    n_latent=30,          # Latent dimensions
    n_layers=2,           # Encoder/decoder depth
    gene_likelihood="nb"  # negative binomial (or "zinb")
)

# Train
model.train(
    max_epochs=200,
    early_stopping=True,
    early_stopping_patience=10,
    batch_size=128
)

# Plot training history
model.history["elbo_train"].plot()
```

### Step 4: Get Integrated Representation

```python
# Get latent representation
adata.obsm["X_scVI"] = model.get_latent_representation()

# Use for clustering and visualization
sc.pp.neighbors(adata, use_rep="X_scVI", n_neighbors=15)
sc.tl.umap(adata)
sc.tl.leiden(adata, resolution=1.0)

# Visualize integration
sc.pl.umap(adata, color=["batch", "leiden"], ncols=2)
```

### Step 5: Save Model

```python
# Save model for later use
model.save("scvi_model/")

# Load model
model = scvi.model.SCVI.load("scvi_model/", adata=adata)
```

## scANVI Integration Workflow

scANVI extends scVI with cell type labels for better biological preservation.

### Step 1: Prepare Data with Labels

```python
# Labels should be in adata.obs
# Use "Unknown" for unlabeled cells
print(adata.obs["cell_type"].value_counts())

# For partially labeled data
# Mark unlabeled cells
adata.obs["cell_type_scanvi"] = adata.obs["cell_type"].copy()
# adata.obs.loc[unlabeled_mask, "cell_type_scanvi"] = "Unknown"
```

### Step 2: Option A - Train scANVI from Scratch

```python
# Setup for scANVI
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    labels_key="cell_type"
)

# Create model
scanvi_model = scvi.model.SCANVI(
    adata,
    n_latent=30,
    n_layers=2
)

# Train
scanvi_model.train(max_epochs=200)
```

### Step 2: Option B - Initialize scANVI from scVI (Recommended)

```python
# First train scVI
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
scvi_model = scvi.model.SCVI(adata, n_latent=30)
scvi_model.train(max_epochs=200)

# Initialize scANVI from scVI
scanvi_model = scvi.model.SCANVI.from_scvi_model(
    scvi_model,
    labels_key="cell_type",
    unlabeled_category="Unknown"  # For partially labeled data
)

# Fine-tune scANVI (fewer epochs needed)
scanvi_model.train(max_epochs=50)
```

### Step 3: Get Results

```python
# Latent representation
adata.obsm["X_scANVI"] = scanvi_model.get_latent_representation()

# Predicted labels for unlabeled cells
predictions = scanvi_model.predict()
adata.obs["predicted_cell_type"] = predictions

# Prediction probabilities
soft_predictions = scanvi_model.predict(soft=True)

# Visualization
sc.pp.neighbors(adata, use_rep="X_scANVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color=["batch", "cell_type", "predicted_cell_type"])
```

## Comparing Integration Quality

### Visual Assessment

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Before integration (on PCA)
sc.pp.pca(adata)
sc.pl.pca(adata, color="batch", ax=axes[0], title="Before (PCA)", show=False)

# After scVI
sc.pp.neighbors(adata, use_rep="X_scVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch", ax=axes[1], title="After scVI", show=False)

# After scANVI
sc.pp.neighbors(adata, use_rep="X_scANVI")
sc.tl.umap(adata)
sc.pl.umap(adata, color="batch", ax=axes[2], title="After scANVI", show=False)

plt.tight_layout()
```

### Quantitative Metrics (scib)

```python
# pip install scib-metrics

from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "X_scVI", "X_scANVI"]
)

bm.benchmark()
bm.plot_results_table()
```

## Differential Expression

scVI provides differential expression that accounts for batch effects:

```python
# DE between groups
de_results = model.differential_expression(
    groupby="cell_type",
    group1="T cells",
    group2="B cells"
)

# Filter significant
de_sig = de_results[
    (de_results["is_de_fdr_0.05"] == True) &
    (abs(de_results["lfc_mean"]) > 1)
]

print(de_sig.head(20))
```

## Advanced: Multiple Categorical Covariates

```python
# Include additional covariates beyond batch
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="batch",
    categorical_covariate_keys=["donor", "technology"]
)

model = scvi.model.SCVI(adata, n_latent=30)
model.train()
```

## Training Tips

### For Large Datasets (>100k cells)

```python
model.train(
    max_epochs=100,      # Fewer epochs needed
    batch_size=256,      # Larger batches
    train_size=0.9,      # Less validation
    early_stopping=True
)
```

### For Small Datasets (<10k cells)

```python
model = scvi.model.SCVI(
    adata,
    n_latent=10,         # Smaller latent space
    n_layers=1,          # Simpler model
    dropout_rate=0.2     # More regularization
)

model.train(
    max_epochs=400,
    batch_size=64
)
```

### Monitoring Training

```python
# Check training curves
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot(model.history["elbo_train"], label="Train")
ax.plot(model.history["elbo_validation"], label="Validation")
ax.set_xlabel("Epoch")
ax.set_ylabel("ELBO")
ax.legend()

# Should see convergence without overfitting
```

## Complete Pipeline

```python
def integrate_datasets(
    adatas,
    batch_key="batch",
    labels_key=None,
    n_top_genes=2000,
    n_latent=30
):
    """
    Integrate multiple scRNA-seq datasets.
    
    Parameters
    ----------
    adatas : dict
        Dictionary of {batch_name: AnnData}
    batch_key : str
        Key for batch annotation
    labels_key : str, optional
        Key for cell type labels (uses scANVI if provided)
    n_top_genes : int
        Number of HVGs
    n_latent : int
        Latent dimensions
        
    Returns
    -------
    AnnData with integrated representation
    """
    import scvi
    import scanpy as sc
    
    # Add batch labels and concatenate
    for batch_name, adata in adatas.items():
        adata.obs[batch_key] = batch_name
    
    adata = sc.concat(list(adatas.values()), label=batch_key)
    
    # Store counts
    adata.layers["counts"] = adata.X.copy()
    
    # HVG selection
    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=n_top_genes,
        flavor="seurat_v3",
        batch_key=batch_key,
        layer="counts"
    )
    adata = adata[:, adata.var["highly_variable"]].copy()
    
    # Train model
    if labels_key and labels_key in adata.obs.columns:
        # Use scANVI
        scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
        scvi_model = scvi.model.SCVI(adata, n_latent=n_latent)
        scvi_model.train(max_epochs=200)
        
        model = scvi.model.SCANVI.from_scvi_model(
            scvi_model,
            labels_key=labels_key,
            unlabeled_category="Unknown"
        )
        model.train(max_epochs=50)
        rep_key = "X_scANVI"
    else:
        # Use scVI
        scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key=batch_key)
        model = scvi.model.SCVI(adata, n_latent=n_latent)
        model.train(max_epochs=200)
        rep_key = "X_scVI"
    
    # Add representation
    adata.obsm[rep_key] = model.get_latent_representation()
    
    # Compute neighbors and UMAP
    sc.pp.neighbors(adata, use_rep=rep_key)
    sc.tl.umap(adata)
    sc.tl.leiden(adata)
    
    return adata, model

# Usage
adatas = {
    "study1": sc.read_h5ad("study1.h5ad"),
    "study2": sc.read_h5ad("study2.h5ad"),
    "study3": sc.read_h5ad("study3.h5ad")
}

adata_integrated, model = integrate_datasets(
    adatas,
    labels_key="cell_type"
)

sc.pl.umap(adata_integrated, color=["batch", "leiden", "cell_type"])
```

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Batches not mixing | Too few shared genes | Use more HVGs, check gene overlap |
| Over-correction | Biological variation removed | Use scANVI with labels |
| Training diverges | Learning rate too high | Reduce lr, increase batch_size |
| NaN loss | Bad data | Check for all-zero cells/genes |
| Memory error | Too many cells | Reduce batch_size, use GPU |
````

</details>
