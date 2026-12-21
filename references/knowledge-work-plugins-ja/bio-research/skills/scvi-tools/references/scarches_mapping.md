# 参照はscArchesとマッピングします

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/scarches_mapping.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/scarches_mapping.md`

# 参照はscArchesとマッピングします

この参照は、クエリデータをマッピングするためのスクレイグを使用して、スクラッチから再トレインせずに事前に訓練された参照モデルにカバーします。

## 概要

スクアーチェ(単一セルアーキテクチャ手術)は、以下の機能を有効にします。
- 既存の参照アトラスに新しいデータをマッピング
- 新規バッチ/学習モデルの拡張
- 完全リトレインなしで学習を転送する
- クエリを統合しながら参照構造を維持

## いつscArchesを使うか

| シナリオ | アプローチ |
|----------|----------|
| 既存のアトラスへの地図のクエリ | クエリマッピング |
| 新規データでアトラスを拡張する | スカレースモデル手術 |
| 未使用モデルあり | ゼロからスカニビをトレイン |
| 参照と非常に異なるクエリ | 再訓練を検討する |

## 前提条件

``````text
import scvi
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
``````

## ワークフロー1: 事前研修された参照にクエリをマップする

### ステップ1: 事前拘束された参照モデルをロードする

``````text
# 保存した参照モデルをロード
# モデルは、スキャビツールで訓練されている必要があります
reference_model = scvi.model.SCVI.load("reference_model/")

# ラベル転送用のまたはscanVIをロードする
reference_model = scvi.model.SCANVI.load("reference_scanvi_model/")

# モデル情報をチェック
print(f"Model type: {type(reference_model)}")
print(f"Training data shape: {reference_model.adata.shape}")
``````

### ステップ2:クエリデータの準備

``````text
# クエリデータをロードする
adata_query = sc.read_h5ad("query_data.h5ad")

# 臨床:参照へのマッチ遺伝子
reference_genes = reference_model.adata.var_names
query_genes = adata_query.var_names

# オーバーラップをチェック
common_genes = reference_genes.intersection(query_genes)
print(f"Reference genes: {len(reference_genes)}")
print(f"Query genes: {len(query_genes)}")
print(f"Overlap: {len(common_genes)}")

# 遺伝子を参照するためのサブセットクエリ
adata_query = adata_query[:, reference_genes].copy()

# 欠損遺伝子の処理(ゼロスで自動的に埋め込まれる) prepare_query_anndata )
``````

### ステップ3:クエリAnnDataの準備

``````text
# 生のカウントを貯えて下さい
adata_query.layers["counts"] = adata_query.X.copy()

# マッピングのためのクエリを用意する
# クエリデータ構造を整列して参照に合わせます。
scvi.model.SCVI.prepare_query_anndata(adata_query, reference_model)
``````

### ステップ4: クエリモデルを作成する

``````text
# 参照からクエリモデルを作成する
# 参照重量で初期化
query_model = scvi.model.SCVI.load_query_data(
    adata_query,
    reference_model
)

# クエリモデルが継承します。
# - 参照の建築
# - 参照エンコーダ重量(デフォルトでfrozen)
# - クエリー用にデコーダが微調整されます
``````

### ステップ5: クエリ上でのファインツー

``````text
# クエリモデルの微調整
# これは、クエリ固有の効果のためのデコーダー重量を調整します
query_model.train(
    max_epochs=200,
    plan_kwargs={
        "weight_decay": 0.0  # 微調整のためのより少ない正規化
    }
)

# トレーニングをチェック
query_model.history['elbo_train'].plot()
``````

### ステップ6: クエリの表現を取得する

``````text
# 潜在的表現をゲット
# クエリセルは参照と同じ空間に埋め込まれています
adata_query.obsm["X_scVI"] = query_model.get_latent_representation()

# ビジュアル化
sc.pp.neighbors(adata_query, use_rep="X_scVI")
sc.tl.umap(adata_query)
sc.pl.umap(adata_query, color=['cell_type', 'batch'])
``````

## ワークフロー 2: ラベル転送でマッピングするスカニブクエリ

参照からクエリへのセル型ラベルの転送のために:

### ステップ1:scanVIリファレンスを読み込む

``````text
# 参照は、scancVIモデル(ラベルで訓練)でなければなりません
reference_scanvi = scvi.model.SCANVI.load("scanvi_reference/")

# 利用可能なラベルをチェックする
print("Reference cell types:")
print(reference_scanvi.adata.obs['cell_type'].value_counts())
``````

### ステップ2: 準備とマップクエリ

``````text
# クエリの準備
adata_query.layers["counts"] = adata_query.X.copy()
adata_query = adata_query[:, reference_scanvi.adata.var_names].copy()

scvi.model.SCANVI.prepare_query_anndata(adata_query, reference_scanvi)

# クエリモデルを作成する
query_scanvi = scvi.model.SCANVI.load_query_data(
    adata_query,
    reference_scanvi
)

# ファインチューン
query_scanvi.train(
    max_epochs=100,
    plan_kwargs={"weight_decay": 0.0}
)
``````

### ステップ3:予測を入手

``````text
# 予測セルタイプ
predictions = query_scanvi.predict()
adata_query.obs["predicted_cell_type"] = predictions

# 予測確率を得られる
soft_predictions = query_scanvi.predict(soft=True)
adata_query.obs["prediction_confidence"] = soft_predictions.max(axis=1)

# 意図的な表現
adata_query.obsm["X_scANVI"] = query_scanvi.get_latent_representation()

# 予測を可視化
sc.pp.neighbors(adata_query, use_rep="X_scANVI")
sc.tl.umap(adata_query)
sc.pl.umap(adata_query, color=['predicted_cell_type', 'prediction_confidence'])
``````

### ステップ4:予測を評価する

``````text
# 予測の分布
print(adata_query.obs['predicted_cell_type'].value_counts())

# 機密情報
print(f"Mean confidence: {adata_query.obs['prediction_confidence'].mean():.3f}")
print(f"Low confidence (<0.5): {(adata_query.obs['prediction_confidence'] < 0.5).sum()}")

# 低い自信予測をフィルタリング
high_conf = adata_query[adata_query.obs['prediction_confidence'] >= 0.7].copy()
print(f"High confidence cells: {len(high_conf)} ({len(high_conf)/len(adata_query)*100:.1f}%)")
``````

## ワークフロー3:モデル手術(参照を延長)

既存の参照モデルを新しいデータで拡張します。

### ステップ1:参照層を凍結する

``````text
# ロード参照モデル
reference_model = scvi.model.SCVI.load("reference_model/")

# 参照表現を取得する(手術の前に)
adata_ref = reference_model.adata
adata_ref.obsm["X_scVI_before"] = reference_model.get_latent_representation()
``````

### ステップ2:コンバインドされたデータの準備

``````text
# バッチ情報の追加
adata_ref.obs["dataset"] = "reference"
adata_query.obs["dataset"] = "query"

# コンバイン
adata_combined = sc.concat([adata_ref, adata_query])
adata_combined.layers["counts"] = adata_combined.X.copy()
``````

### ステップ3:手術アプローチ

``````text
# オプション A: 使用 load_query_data (推奨)
scvi.model.SCVI.prepare_query_anndata(adata_query, reference_model)
extended_model = scvi.model.SCVI.load_query_data(adata_query, reference_model)
extended_model.train(max_epochs=200)

# オプションB: 組み合わせたデータで再トレイン(クエリが大きい場合)
# これは、正確に参照を保存しませんが、より良い結果を与える可能性があります
scvi.model.SCVI.setup_anndata(
    adata_combined,
    layer="counts",
    batch_key="dataset"
)
new_model = scvi.model.SCVI(adata_combined, n_latent=30)
new_model.train(max_epochs=200)
``````

## ジョイント・ビジュアライゼーション

参照を視覚化し、一緒にクエリー:

``````text
# 潜在的表現を取得する
adata_ref.obsm["X_scVI"] = reference_model.get_latent_representation()
adata_query.obsm["X_scVI"] = query_model.get_latent_representation()

# 視覚化のコンバイン
adata_ref.obs["source"] = "reference"
adata_query.obs["source"] = "query"
adata_combined = sc.concat([adata_ref, adata_query])

# 計算ジョイント UMAP
sc.pp.neighbors(adata_combined, use_rep="X_scVI")
sc.tl.umap(adata_combined)

# ビジュアル化
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

sc.pl.umap(adata_combined, color="source", ax=axes[0], show=False, title="Source")
sc.pl.umap(adata_combined, color="cell_type", ax=axes[1], show=False, title="Cell Type")
sc.pl.umap(adata_combined, color="batch", ax=axes[2], show=False, title="Batch")

plt.tight_layout()
``````

## パブリックアトラスモデルの使用

### HuggingFaceモデルハブから

``````text
from huggingface_hub import hf_hub_download

# モデルファイルのダウンロード
model_dir = hf_hub_download(
    repo_id="scvi-tools/model-name",  # 実際のレポで置換
    filename="model.pt",
    local_dir="./downloaded_model/"
)

# ロードモデル
atlas_model = scvi.model.SCANVI.load(model_dir)
``````

### セルックスジーンから

``````text
# 多くのセルックスGeneデータセットは、あらかじめ訓練されたモデルを提供します
# データのセットのドキュメントをモデルの可用性にチェック
# https://cellxgene.cziscience.com/

# ワークフロー例:
# 1. 参照データセットとモデルをダウンロード
# 2. ロードモデル:モデル=scvi.model.SCANVI.load(" cellxgene_model /")
# 3. 上記の手順を使用してクエリデータをマップ
``````

## 完全なパイプライン

``````text
def map_query_to_reference(
    adata_query,
    reference_model_path,
    model_type="scanvi",
    max_epochs=100,
    confidence_threshold=0.5
):
    """
    Map query data to pre-trained reference model.

    Parameters
    ----------
    adata_query : AnnData
        Query data with raw counts
    reference_model_path : str
        Path to saved reference model
    model_type : str
        "scvi" or "scanvi"
    max_epochs : int
        Fine-tuning epochs
    confidence_threshold : float
        Minimum prediction confidence (for scANVI)

    Returns
    -------
    Mapped AnnData with predictions (if scANVI)
    """
    import scvi

    # 負荷参照
    if model_type == "scanvi":
        reference_model = scvi.model.SCANVI.load(reference_model_path)
        ModelClass = scvi.model.SCANVI
    else:
        reference_model = scvi.model.SCVI.load(reference_model_path)
        ModelClass = scvi.model.SCVI

    # クエリの準備
    adata_query = adata_query.copy()
    adata_query = adata_query[:, reference_model.adata.var_names].copy()
    adata_query.layers["counts"] = adata_query.X.copy()

    # 地図のクエリ
    ModelClass.prepare_query_anndata(adata_query, reference_model)
    query_model = ModelClass.load_query_data(adata_query, reference_model)

    # ファインチューン
    query_model.train(
        max_epochs=max_epochs,
        plan_kwargs={"weight_decay": 0.0}
    )

    # 結果を得る
    rep_key = "X_scANVI" if model_type == "scanvi" else "X_scVI"
    adata_query.obsm[rep_key] = query_model.get_latent_representation()

    if model_type == "scanvi":
        adata_query.obs["predicted_cell_type"] = query_model.predict()
        soft = query_model.predict(soft=True)
        adata_query.obs["prediction_confidence"] = soft.max(axis=1)
        adata_query.obs["confident"] = adata_query.obs["prediction_confidence"] >= confidence_threshold

    # UMAP を計算する
    sc.pp.neighbors(adata_query, use_rep=rep_key)
    sc.tl.umap(adata_query)

    return adata_query, query_model


# 使い方
adata_mapped, model = map_query_to_reference(
    adata_query,
    "reference_scanvi_model/",
    model_type="scanvi"
)

# ビジュアル化
sc.pl.umap(adata_mapped, color=['predicted_cell_type', 'prediction_confidence'])
``````

## 問題への対処

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| 遺伝子の不一致 | 遺伝子の命名とは | 遺伝子IDの変換(エンビルド⇔シンボル) |
| 自信が少ない方 | Query には新しいタイプがあります。 | 手動で低機密セルを注釈付け |
| ポーアマッピング | クエリは異なり | 組み合わせたデータで再トレーニングを検討 |
| メモリエラー | 大きい照会 | バッチ処理 |
| バージョンの不一致 | 異なるscvi-toolsバージョン | 参照の訓練として同じバージョンを使用 |

## 主参照

- Lotfollahi ら. (2022) 「単一セルデータを転送学習によるアトラスを参照する」
- Xu ら. (2021) 「強力な調和と深層遺伝子モデルを用いた単一セルトランスクリプトデータの注釈」

---

<details>
<summary>原文を開く</summary>

````text
# Reference Mapping with scArches

This reference covers using scArches for mapping query data to pre-trained reference models without retraining from scratch.

## Overview

scArches (single-cell architecture surgery) enables:
- Mapping new data to existing reference atlases
- Extending models with new batches/studies
- Transfer learning without full retraining
- Preserving reference structure while integrating query

## When to Use scArches

| Scenario | Approach |
|----------|----------|
| Map query to existing atlas | scArches query mapping |
| Extend atlas with new data | scArches model surgery |
| No pre-trained model available | Train scANVI from scratch |
| Query very different from reference | Consider retraining |

## Prerequisites

```python
import scvi
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
```

## Workflow 1: Map Query to Pre-Trained Reference

### Step 1: Load Pre-Trained Reference Model

```python
# Load saved reference model
# The model must have been trained with scvi-tools
reference_model = scvi.model.SCVI.load("reference_model/")

# Or load scANVI for label transfer
reference_model = scvi.model.SCANVI.load("reference_scanvi_model/")

# Check model info
print(f"Model type: {type(reference_model)}")
print(f"Training data shape: {reference_model.adata.shape}")
```

### Step 2: Prepare Query Data

```python
# Load query data
adata_query = sc.read_h5ad("query_data.h5ad")

# CRITICAL: Match genes to reference
reference_genes = reference_model.adata.var_names
query_genes = adata_query.var_names

# Check overlap
common_genes = reference_genes.intersection(query_genes)
print(f"Reference genes: {len(reference_genes)}")
print(f"Query genes: {len(query_genes)}")
print(f"Overlap: {len(common_genes)}")

# Subset query to reference genes
adata_query = adata_query[:, reference_genes].copy()

# Handle missing genes (filled with zeros automatically by prepare_query_anndata)
```

### Step 3: Prepare Query AnnData

```python
# Store raw counts
adata_query.layers["counts"] = adata_query.X.copy()

# Prepare query for mapping
# This aligns the query data structure to match the reference
scvi.model.SCVI.prepare_query_anndata(adata_query, reference_model)
```

### Step 4: Create Query Model

```python
# Create query model from reference
# This initializes with reference weights
query_model = scvi.model.SCVI.load_query_data(
    adata_query,
    reference_model
)

# The query model inherits:
# - Reference architecture
# - Reference encoder weights (frozen by default)
# - Decoder is fine-tuned for query
```

### Step 5: Fine-Tune on Query

```python
# Fine-tune the query model
# This adjusts decoder weights for query-specific effects
query_model.train(
    max_epochs=200,
    plan_kwargs={
        "weight_decay": 0.0  # Less regularization for fine-tuning
    }
)

# Check training
query_model.history['elbo_train'].plot()
```

### Step 6: Get Query Representation

```python
# Get latent representation
# Query cells are embedded in same space as reference
adata_query.obsm["X_scVI"] = query_model.get_latent_representation()

# Visualize
sc.pp.neighbors(adata_query, use_rep="X_scVI")
sc.tl.umap(adata_query)
sc.pl.umap(adata_query, color=['cell_type', 'batch'])
```

## Workflow 2: scANVI Query Mapping with Label Transfer

For transferring cell type labels from reference to query:

### Step 1: Load scANVI Reference

```python
# Reference must be scANVI model (trained with labels)
reference_scanvi = scvi.model.SCANVI.load("scanvi_reference/")

# Check available labels
print("Reference cell types:")
print(reference_scanvi.adata.obs['cell_type'].value_counts())
```

### Step 2: Prepare and Map Query

```python
# Prepare query
adata_query.layers["counts"] = adata_query.X.copy()
adata_query = adata_query[:, reference_scanvi.adata.var_names].copy()

scvi.model.SCANVI.prepare_query_anndata(adata_query, reference_scanvi)

# Create query model
query_scanvi = scvi.model.SCANVI.load_query_data(
    adata_query,
    reference_scanvi
)

# Fine-tune
query_scanvi.train(
    max_epochs=100,
    plan_kwargs={"weight_decay": 0.0}
)
```

### Step 3: Get Predictions

```python
# Predict cell types
predictions = query_scanvi.predict()
adata_query.obs["predicted_cell_type"] = predictions

# Get prediction probabilities
soft_predictions = query_scanvi.predict(soft=True)
adata_query.obs["prediction_confidence"] = soft_predictions.max(axis=1)

# Latent representation
adata_query.obsm["X_scANVI"] = query_scanvi.get_latent_representation()

# Visualize predictions
sc.pp.neighbors(adata_query, use_rep="X_scANVI")
sc.tl.umap(adata_query)
sc.pl.umap(adata_query, color=['predicted_cell_type', 'prediction_confidence'])
```

### Step 4: Evaluate Predictions

```python
# Distribution of predictions
print(adata_query.obs['predicted_cell_type'].value_counts())

# Confidence statistics
print(f"Mean confidence: {adata_query.obs['prediction_confidence'].mean():.3f}")
print(f"Low confidence (<0.5): {(adata_query.obs['prediction_confidence'] < 0.5).sum()}")

# Filter low-confidence predictions
high_conf = adata_query[adata_query.obs['prediction_confidence'] >= 0.7].copy()
print(f"High confidence cells: {len(high_conf)} ({len(high_conf)/len(adata_query)*100:.1f}%)")
```

## Workflow 3: Model Surgery (Extending Reference)

Extend an existing reference model with new data:

### Step 1: Freeze Reference Layers

```python
# Load reference model
reference_model = scvi.model.SCVI.load("reference_model/")

# Get reference representation (before surgery)
adata_ref = reference_model.adata
adata_ref.obsm["X_scVI_before"] = reference_model.get_latent_representation()
```

### Step 2: Prepare Combined Data

```python
# Add batch information
adata_ref.obs["dataset"] = "reference"
adata_query.obs["dataset"] = "query"

# Combine
adata_combined = sc.concat([adata_ref, adata_query])
adata_combined.layers["counts"] = adata_combined.X.copy()
```

### Step 3: Surgery Approach

```python
# Option A: Use load_query_data (recommended)
scvi.model.SCVI.prepare_query_anndata(adata_query, reference_model)
extended_model = scvi.model.SCVI.load_query_data(adata_query, reference_model)
extended_model.train(max_epochs=200)

# Option B: Retrain with combined data (if query is large)
# This doesn't preserve reference exactly but may give better results
scvi.model.SCVI.setup_anndata(
    adata_combined,
    layer="counts",
    batch_key="dataset"
)
new_model = scvi.model.SCVI(adata_combined, n_latent=30)
new_model.train(max_epochs=200)
```

## Joint Visualization

Visualize reference and query together:

```python
# Get latent representations
adata_ref.obsm["X_scVI"] = reference_model.get_latent_representation()
adata_query.obsm["X_scVI"] = query_model.get_latent_representation()

# Combine for visualization
adata_ref.obs["source"] = "reference"
adata_query.obs["source"] = "query"
adata_combined = sc.concat([adata_ref, adata_query])

# Compute joint UMAP
sc.pp.neighbors(adata_combined, use_rep="X_scVI")
sc.tl.umap(adata_combined)

# Visualize
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

sc.pl.umap(adata_combined, color="source", ax=axes[0], show=False, title="Source")
sc.pl.umap(adata_combined, color="cell_type", ax=axes[1], show=False, title="Cell Type")
sc.pl.umap(adata_combined, color="batch", ax=axes[2], show=False, title="Batch")

plt.tight_layout()
```

## Using Public Atlas Models

### From HuggingFace Model Hub

```python
from huggingface_hub import hf_hub_download

# Download model files
model_dir = hf_hub_download(
    repo_id="scvi-tools/model-name",  # Replace with actual repo
    filename="model.pt",
    local_dir="./downloaded_model/"
)

# Load model
atlas_model = scvi.model.SCANVI.load(model_dir)
```

### From CellxGene

```python
# Many CellxGene datasets provide pre-trained models
# Check dataset documentation for model availability
# https://cellxgene.cziscience.com/

# Example workflow:
# 1. Download reference dataset and model
# 2. Load model: model = scvi.model.SCANVI.load("cellxgene_model/")
# 3. Map your query data using steps above
```

## Complete Pipeline

```python
def map_query_to_reference(
    adata_query,
    reference_model_path,
    model_type="scanvi",
    max_epochs=100,
    confidence_threshold=0.5
):
    """
    Map query data to pre-trained reference model.

    Parameters
    ----------
    adata_query : AnnData
        Query data with raw counts
    reference_model_path : str
        Path to saved reference model
    model_type : str
        "scvi" or "scanvi"
    max_epochs : int
        Fine-tuning epochs
    confidence_threshold : float
        Minimum prediction confidence (for scANVI)

    Returns
    -------
    Mapped AnnData with predictions (if scANVI)
    """
    import scvi

    # Load reference
    if model_type == "scanvi":
        reference_model = scvi.model.SCANVI.load(reference_model_path)
        ModelClass = scvi.model.SCANVI
    else:
        reference_model = scvi.model.SCVI.load(reference_model_path)
        ModelClass = scvi.model.SCVI

    # Prepare query
    adata_query = adata_query.copy()
    adata_query = adata_query[:, reference_model.adata.var_names].copy()
    adata_query.layers["counts"] = adata_query.X.copy()

    # Map query
    ModelClass.prepare_query_anndata(adata_query, reference_model)
    query_model = ModelClass.load_query_data(adata_query, reference_model)

    # Fine-tune
    query_model.train(
        max_epochs=max_epochs,
        plan_kwargs={"weight_decay": 0.0}
    )

    # Get results
    rep_key = "X_scANVI" if model_type == "scanvi" else "X_scVI"
    adata_query.obsm[rep_key] = query_model.get_latent_representation()

    if model_type == "scanvi":
        adata_query.obs["predicted_cell_type"] = query_model.predict()
        soft = query_model.predict(soft=True)
        adata_query.obs["prediction_confidence"] = soft.max(axis=1)
        adata_query.obs["confident"] = adata_query.obs["prediction_confidence"] >= confidence_threshold

    # Compute UMAP
    sc.pp.neighbors(adata_query, use_rep=rep_key)
    sc.tl.umap(adata_query)

    return adata_query, query_model


# Usage
adata_mapped, model = map_query_to_reference(
    adata_query,
    "reference_scanvi_model/",
    model_type="scanvi"
)

# Visualize
sc.pl.umap(adata_mapped, color=['predicted_cell_type', 'prediction_confidence'])
```

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Gene mismatch | Different gene naming | Convert gene IDs (Ensembl ↔ Symbol) |
| Many low-confidence | Query has novel types | Manually annotate low-confidence cells |
| Poor mapping | Query too different | Consider retraining with combined data |
| Memory error | Large query | Process in batches |
| Version mismatch | Different scvi-tools version | Use same version as reference training |

## Key References

- Lotfollahi et al. (2022) "Mapping single-cell data to reference atlases by transfer learning"
- Xu et al. (2021) "Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models"
````

</details>
