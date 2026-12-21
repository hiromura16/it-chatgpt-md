# sysVIによる高度なバッチ補正

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/batch_correction_sysvi.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/batch_correction_sysvi.md`

# sysVIによる高度なバッチ補正

本リファレンスでは、主要な技術や研究の違いを横断したデータを統合する目的で設計されたsysVIを用いたシステムレベルのバッチ補正をカバーしています。

## 概要

sysVI(システム変種推論)は、以下のシナリオでscVIを拡張します。
- バッチ効果は非常に強い(異なる技術)
- 標準的なscVIは生物信号を過誤しました
- 生物学的変化から「システム」効果を分離する必要があります

## sysVIとscVIを使用するとき

| シナリオ | 推奨モデル |
|----------|-------------------|
| 同じ技術、異なったサンプル | scVI |
| 10x v2 対 10x v3 | scVI (通常) |
| 10x 対スマートseq2 | sysVI |
| 異なるシーケンス深さ | 共和党とscVI |
| クロススタディ統合 | sysVI |
| アトラススケールの統合 | sysVI |

## 前提条件

``````text
import scvi
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
``````

## sysVIアーキテクチャの理解

sysVI は、以下のバリエーションを分離します。
1. **生物学的変化** : 細胞の種類、状態、軌跡
2. **システムバリエーション** : テクノロジー、研究、ラボ効果

``````text
                    ┌─────────────────┐
≪ ≪ ≫ ≪ インターコーダ │
                    │                 │
───────── │ │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ ラテント z │
                    │ (生物学) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
───────── │ │
                    │ (調整済み) │
                    └────────┬────────┘
                             │
                    再構築されたカウント
``````

## 基本的なsysVIワークフロー

### ステップ1:データの準備

``````text
# 異なるシステムからデータセットをロードする
adata1 = sc.read_h5ad("10x_data.h5ad")
adata2 = sc.read_h5ad("smartseq_data.h5ad")

# システムラベルの追加
adata1.obs["system"] = "10x"
adata2.obs["system"] = "Smart-seq2"

# バッチラベル(システム内)を追加
# 例えば、各技術内の異なるサンプル

# サブカテゴリー
adata = sc.concat([adata1, adata2])

# 生のカウントを貯えて下さい
adata.layers["counts"] = adata.X.copy()
``````

### ステップ2:HVG選択

``````text
# バッチとシステムの両方を考慮してHVGを選択します
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=4000,  # クロスシステム用の遺伝子
    flavor="seurat_v3",
    batch_key="system",  # HVG のシステムを検討して下さい
    layer="counts"
)

# オプション: システム間の重複を保障して下さい
# HVG は、両方のシステムで表現されているチェック
adata = adata[:, adata.var["highly_variable"]].copy()
``````

### ステップ3:セットアップと列車のsysVI

``````text
# セットアップAnnData
# Note: sysVI はバージョンにより異なるアクセスが可能
# 現在の API の scvi-tools ドキュメントをチェックする

scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",           # 社内システムバッチ
    categorical_covariate_keys=["system"]  # システムレベルの共和性
)

# お使いのバージョンで利用可能な場合、真のsysVIの場合
# scvi.model.SysVI.setup_anndata(...)

# システムの意識でモデルを作成する
model = scvi.model.SCVI(
    adata,
    n_latent=30,
    n_layers=2,
    gene_likelihood="nb"
)

# 電車
model.train(max_epochs=300)
``````

### ステップ4: 抽出の表現

``````text
# 潜在的表現をゲット
adata.obsm["X_integrated"] = model.get_latent_representation()

# クラスタリングと視覚化
sc.pp.neighbors(adata, use_rep="X_integrated")
sc.tl.umap(adata)
sc.tl.leiden(adata)

# 統合チェック
sc.pl.umap(adata, color=["system", "leiden", "cell_type"])
``````

## 代替:ハーモニー+scvi

相互システム統合のために、メソッドを組み合わせることで、うまく機能することができます。

``````text
import scanpy.external as sce

# ファーストランPCA
sc.pp.pca(adata)

# ハーモニーを初期アライメントに適用
sce.pp.harmony_integrate(adata, key="system")

# その後、ハーモニーが間違っていた埋め込む上でscVIを訓練
# または、直接ハーモニー表現を使用する
``````

## 代替:ScVIでコワリエートを使用する

適度なシステム効果のため:

``````text
# 分類的な共和物としてシステムを含んで下さい
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",
    categorical_covariate_keys=["system", "technology_version"]
)

model = scvi.model.SCVI(adata, n_latent=30)
model.train()
``````

## 代替:別々のモデル+統合

非常に異なったシステムのため:

``````text
# 別のモデルをトレイン
scvi.model.SCVI.setup_anndata(adata1, layer="counts", batch_key="sample")
model1 = scvi.model.SCVI(adata1)
model1.train()

scvi.model.SCVI.setup_anndata(adata2, layer="counts", batch_key="sample")
model2 = scvi.model.SCVI(adata2)
model2.train()

# 潜在空間をゲット
adata1.obsm["X_scVI"] = model1.get_latent_representation()
adata2.obsm["X_scVI"] = model2.get_latent_representation()

# CCAまたはハーモニーと同等
# ...追加のアライメントステップ
``````

## クロスシステム統合の評価

### 視覚評価

``````text
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# システムによる色
sc.pl.umap(adata, color="system", ax=axes[0], show=False, title="By System")

# 細胞のタイプによる色
sc.pl.umap(adata, color="cell_type", ax=axes[1], show=False, title="By Cell Type")

# マーカーの式による色
sc.pl.umap(adata, color="CD3D", ax=axes[2], show=False, title="CD3D Expression")

plt.tight_layout()
``````

### 量的メトリック

``````text
# スクシブメトリックの使用
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="system",
    label_key="cell_type",
    embedding_obsm_keys=["X_integrated"]
)

bm.benchmark()

# 主要なメートル:
# - バッチ混合( ASW_batch、グラフ接続)
# - 生物保全(NMI、ARI、 ASW_label)
``````

### LISIスコア

``````text
# ローカルインバースプソンのインデックス
from scib_metrics import lisi

# バッチLISI(より=より良い混合)
batch_lisi = lisi.ilisi_graph(
    adata,
    batch_key="system",
    use_rep="X_integrated"
)

# セルタイプLISI(より低い=より良い保存)
ct_lisi = lisi.clisi_graph(
    adata,
    label_key="cell_type", 
    use_rep="X_integrated"
)

print(f"Batch LISI: {batch_lisi.mean():.3f}")
print(f"Cell type LISI: {ct_lisi.mean():.3f}")
``````

## 特定の課題の処理

### 異なる遺伝子セット

``````text
# 一般的な遺伝子を見つける
common_genes = adata1.var_names.intersection(adata2.var_names)
print(f"Common genes: {len(common_genes)}")

# 数が少ない場合は、遺伝子マッピング
# または欠落遺伝子を課す
``````

### 異なるシーケンシング深さ

``````text
# 連続共和剤として深さを追加します。
adata.obs["log_counts"] = np.log1p(adata.obs["total_counts"])

scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",
    continuous_covariate_keys=["log_counts"]
)
``````

### バランスの取れないセルタイプ

``````text
# システムごとの細胞のタイプ配分をチェックして下さい
import pandas as pd

ct_dist = pd.crosstab(adata.obs["system"], adata.obs["cell_type"], normalize="index")
print(ct_dist)

# バランスが取れていない場合は、次のことを検討してください。
# 1. バランスをとるためのサブサンプル
# 2. ラベルで使用して希少なタイプを保存
``````

## 完全なパイプライン

``````text
def integrate_cross_system(
    adatas: dict,
    system_key: str = "system",
    batch_key: str = "batch",
    cell_type_key: str = "cell_type",
    n_top_genes: int = 4000,
    n_latent: int = 30
):
    """
    Integrate datasets from different technological systems.
    
    Parameters
    ----------
    adatas : dict
        Dictionary of {system_name: AnnData}
    system_key : str
        Key for system annotation
    batch_key : str
        Key for within-system batch
    cell_type_key : str
        Key for cell type labels (optional)
    n_top_genes : int
        Number of HVGs
    n_latent : int
        Latent dimensions
        
    Returns
    -------
    Integrated AnnData with model
    """
    import scvi
    import scanpy as sc
    
    # システムラベルを追加し、連結
    for system_name, adata in adatas.items():
        adata.obs[system_key] = system_name
    
    adata = sc.concat(list(adatas.values()))
    
    # 一般的な遺伝子を見つける
    for name, ad in adatas.items():
        if name == list(adatas.keys())[0]:
            common_genes = set(ad.var_names)
        else:
            common_genes = common_genes.intersection(ad.var_names)
    
    adata = adata[:, list(common_genes)].copy()
    print(f"Common genes: {len(common_genes)}")
    
    # ストア数
    adata.layers["counts"] = adata.X.copy()
    
    # HVG 選択
    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=n_top_genes,
        flavor="seurat_v3",
        batch_key=system_key,
        layer="counts"
    )
    adata = adata[:, adata.var["highly_variable"]].copy()
    
    # 共和化システムによるセットアップ
    scvi.model.SCVI.setup_anndata(
        adata,
        layer="counts",
        batch_key=batch_key if batch_key in adata.obs else None,
        categorical_covariate_keys=[system_key]
    )
    
    # 電車
    model = scvi.model.SCVI(adata, n_latent=n_latent, n_layers=2)
    model.train(max_epochs=300, early_stopping=True)
    
    # 表現をゲット
    adata.obsm["X_integrated"] = model.get_latent_representation()
    
    # クラスタリング
    sc.pp.neighbors(adata, use_rep="X_integrated")
    sc.tl.umap(adata)
    sc.tl.leiden(adata)
    
    return adata, model

# 使い方
adatas = {
    "10x_v3": sc.read_h5ad("10x_v3_data.h5ad"),
    "Smart-seq2": sc.read_h5ad("smartseq_data.h5ad"),
    "Drop-seq": sc.read_h5ad("dropseq_data.h5ad")
}

adata_integrated, model = integrate_cross_system(adatas)

# ビジュアル化
sc.pl.umap(adata_integrated, color=["system", "leiden"])
``````

## 問題への対処

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| システムが混入しない | 効果が強い | より多くの遺伝子を使用して、増加 n_latent |
| 過剰補正 | あまりにも積極的なモデル | 減らして下さい n_layersを、使用して下さいscANVIを削減して下さい |
| 一般的な遺伝子を汚す | 異なるプラットフォーム | 遺伝子名マッピングを使用する |
| 1つのシステム ドミニッツ | 不均衡なサイズ | より大きなデータセット |

## 主参照

- ルーペス・エ・アル.(2018) 「単一セルトランスクリプトのためのディープジェネレーションモデリング」
- Luecken ら。 (2022) 「単一セルゲノムにおけるアトラスレベルのデータ統合をベンチマークする」

---

<details>
<summary>原文を開く</summary>

````text
# Advanced Batch Correction with sysVI

This reference covers system-level batch correction using sysVI, designed for integrating data across major technological or study differences.

## Overview

sysVI (System Variational Inference) extends scVI for scenarios where:
- Batch effects are very strong (different technologies)
- Standard scVI over-corrects biological signal
- You need to separate "system" effects from biological variation

## When to Use sysVI vs scVI

| Scenario | Recommended Model |
|----------|-------------------|
| Same technology, different samples | scVI |
| 10x v2 vs 10x v3 | scVI (usually) |
| 10x vs Smart-seq2 | sysVI |
| Different sequencing depths | scVI with covariates |
| Cross-study integration | sysVI |
| Atlas-scale integration | sysVI |

## Prerequisites

```python
import scvi
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
```

## Understanding sysVI Architecture

sysVI separates variation into:
1. **Biological variation**: Cell type, state, trajectory
2. **System variation**: Technology, study, lab effects

```
                    ┌─────────────────┐
Input counts ──────►│    Encoder      │
                    │                 │
System info ───────►│  (conditioned)  │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │   Latent z      │
                    │  (biological)   │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
System info ───────►│    Decoder      │
                    │  (conditioned)  │
                    └────────┬────────┘
                             │
                    Reconstructed counts
```

## Basic sysVI Workflow

### Step 1: Prepare Data

```python
# Load datasets from different systems
adata1 = sc.read_h5ad("10x_data.h5ad")
adata2 = sc.read_h5ad("smartseq_data.h5ad")

# Add system labels
adata1.obs["system"] = "10x"
adata2.obs["system"] = "Smart-seq2"

# Add batch labels (within system)
# e.g., different samples within each technology

# Concatenate
adata = sc.concat([adata1, adata2])

# Store raw counts
adata.layers["counts"] = adata.X.copy()
```

### Step 2: HVG Selection

```python
# Select HVGs considering both batch and system
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=4000,  # More genes for cross-system
    flavor="seurat_v3",
    batch_key="system",  # Consider system for HVG
    layer="counts"
)

# Optionally: ensure overlap between systems
# Check HVGs are expressed in both systems
adata = adata[:, adata.var["highly_variable"]].copy()
```

### Step 3: Setup and Train sysVI

```python
# Setup AnnData
# Note: sysVI may be accessed differently depending on version
# Check scvi-tools documentation for current API

scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",           # Within-system batches
    categorical_covariate_keys=["system"]  # System-level covariate
)

# For true sysVI (if available in your version)
# scvi.model.SysVI.setup_anndata(...)

# Create model with system awareness
model = scvi.model.SCVI(
    adata,
    n_latent=30,
    n_layers=2,
    gene_likelihood="nb"
)

# Train
model.train(max_epochs=300)
```

### Step 4: Extract Representations

```python
# Get latent representation
adata.obsm["X_integrated"] = model.get_latent_representation()

# Clustering and visualization
sc.pp.neighbors(adata, use_rep="X_integrated")
sc.tl.umap(adata)
sc.tl.leiden(adata)

# Check integration
sc.pl.umap(adata, color=["system", "leiden", "cell_type"])
```

## Alternative: Harmony + scVI

For cross-system integration, combining methods can work well:

```python
import scanpy.external as sce

# First run PCA
sc.pp.pca(adata)

# Apply Harmony for initial alignment
sce.pp.harmony_integrate(adata, key="system")

# Then train scVI on Harmony-corrected embedding
# Or use Harmony representation directly
```

## Alternative: Using Covariates in scVI

For moderate system effects:

```python
# Include system as categorical covariate
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",
    categorical_covariate_keys=["system", "technology_version"]
)

model = scvi.model.SCVI(adata, n_latent=30)
model.train()
```

## Alternative: Separate Models + Integration

For very different systems:

```python
# Train separate models
scvi.model.SCVI.setup_anndata(adata1, layer="counts", batch_key="sample")
model1 = scvi.model.SCVI(adata1)
model1.train()

scvi.model.SCVI.setup_anndata(adata2, layer="counts", batch_key="sample")
model2 = scvi.model.SCVI(adata2)
model2.train()

# Get latent spaces
adata1.obsm["X_scVI"] = model1.get_latent_representation()
adata2.obsm["X_scVI"] = model2.get_latent_representation()

# Align with CCA or Harmony
# ... additional alignment step
```

## Evaluating Cross-System Integration

### Visual Assessment

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Color by system
sc.pl.umap(adata, color="system", ax=axes[0], show=False, title="By System")

# Color by cell type
sc.pl.umap(adata, color="cell_type", ax=axes[1], show=False, title="By Cell Type")

# Color by expression of marker
sc.pl.umap(adata, color="CD3D", ax=axes[2], show=False, title="CD3D Expression")

plt.tight_layout()
```

### Quantitative Metrics

```python
# Using scib-metrics
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="system",
    label_key="cell_type",
    embedding_obsm_keys=["X_integrated"]
)

bm.benchmark()

# Key metrics:
# - Batch mixing (ASW_batch, Graph connectivity)
# - Bio conservation (NMI, ARI, ASW_label)
```

### LISI Scores

```python
# Local Inverse Simpson's Index
from scib_metrics import lisi

# Batch LISI (higher = better mixing)
batch_lisi = lisi.ilisi_graph(
    adata,
    batch_key="system",
    use_rep="X_integrated"
)

# Cell type LISI (lower = better preservation)
ct_lisi = lisi.clisi_graph(
    adata,
    label_key="cell_type", 
    use_rep="X_integrated"
)

print(f"Batch LISI: {batch_lisi.mean():.3f}")
print(f"Cell type LISI: {ct_lisi.mean():.3f}")
```

## Handling Specific Challenges

### Different Gene Sets

```python
# Find common genes
common_genes = adata1.var_names.intersection(adata2.var_names)
print(f"Common genes: {len(common_genes)}")

# If too few, use gene mapping
# Or impute missing genes
```

### Different Sequencing Depths

```python
# Add depth as continuous covariate
adata.obs["log_counts"] = np.log1p(adata.obs["total_counts"])

scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    batch_key="sample",
    continuous_covariate_keys=["log_counts"]
)
```

### Unbalanced Cell Types

```python
# Check cell type distribution per system
import pandas as pd

ct_dist = pd.crosstab(adata.obs["system"], adata.obs["cell_type"], normalize="index")
print(ct_dist)

# If very unbalanced, consider:
# 1. Subsample to balance
# 2. Use scANVI with labels to preserve rare types
```

## Complete Pipeline

```python
def integrate_cross_system(
    adatas: dict,
    system_key: str = "system",
    batch_key: str = "batch",
    cell_type_key: str = "cell_type",
    n_top_genes: int = 4000,
    n_latent: int = 30
):
    """
    Integrate datasets from different technological systems.
    
    Parameters
    ----------
    adatas : dict
        Dictionary of {system_name: AnnData}
    system_key : str
        Key for system annotation
    batch_key : str
        Key for within-system batch
    cell_type_key : str
        Key for cell type labels (optional)
    n_top_genes : int
        Number of HVGs
    n_latent : int
        Latent dimensions
        
    Returns
    -------
    Integrated AnnData with model
    """
    import scvi
    import scanpy as sc
    
    # Add system labels and concatenate
    for system_name, adata in adatas.items():
        adata.obs[system_key] = system_name
    
    adata = sc.concat(list(adatas.values()))
    
    # Find common genes
    for name, ad in adatas.items():
        if name == list(adatas.keys())[0]:
            common_genes = set(ad.var_names)
        else:
            common_genes = common_genes.intersection(ad.var_names)
    
    adata = adata[:, list(common_genes)].copy()
    print(f"Common genes: {len(common_genes)}")
    
    # Store counts
    adata.layers["counts"] = adata.X.copy()
    
    # HVG selection
    sc.pp.highly_variable_genes(
        adata,
        n_top_genes=n_top_genes,
        flavor="seurat_v3",
        batch_key=system_key,
        layer="counts"
    )
    adata = adata[:, adata.var["highly_variable"]].copy()
    
    # Setup with system as covariate
    scvi.model.SCVI.setup_anndata(
        adata,
        layer="counts",
        batch_key=batch_key if batch_key in adata.obs else None,
        categorical_covariate_keys=[system_key]
    )
    
    # Train
    model = scvi.model.SCVI(adata, n_latent=n_latent, n_layers=2)
    model.train(max_epochs=300, early_stopping=True)
    
    # Get representation
    adata.obsm["X_integrated"] = model.get_latent_representation()
    
    # Clustering
    sc.pp.neighbors(adata, use_rep="X_integrated")
    sc.tl.umap(adata)
    sc.tl.leiden(adata)
    
    return adata, model

# Usage
adatas = {
    "10x_v3": sc.read_h5ad("10x_v3_data.h5ad"),
    "Smart-seq2": sc.read_h5ad("smartseq_data.h5ad"),
    "Drop-seq": sc.read_h5ad("dropseq_data.h5ad")
}

adata_integrated, model = integrate_cross_system(adatas)

# Visualize
sc.pl.umap(adata_integrated, color=["system", "leiden"])
```

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Systems don't mix | Effects too strong | Use more genes, increase n_latent |
| Over-correction | Model too aggressive | Reduce n_layers, use scANVI |
| Few common genes | Different platforms | Use gene name mapping |
| One system dominates | Unbalanced sizes | Subsample larger dataset |

## Key References

- Lopez et al. (2018) "Deep generative modeling for single-cell transcriptomics"
- Luecken et al. (2022) "Benchmarking atlas-level data integration in single-cell genomics"
````

</details>
