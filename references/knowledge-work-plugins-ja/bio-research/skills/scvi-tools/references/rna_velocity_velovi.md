# veloVIによるRNA Velocity

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/rna_velocity_velovi.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/rna_velocity_velovi.md`

# veloVIによるRNA Velocity

従来の速度方式で改善するディープラーニングアプローチであるveloVIを用いたRNA速度解析を参考にしています。

## 概要

RNA速度は、モデリングによる細胞の将来の状態を推定します。
- **RNAを非使用** : 新しく渡された、イントロンが含まれている
- **RNAをスプライシング** : 成熟したmRNA、イントロン除去

合併しないようにする際の比は、遺伝子が規制されているか、あるいは逆に規定されているかを示す。

## なぜveloVI?

従来の方法(velocyto、scVelo)には制限があります。
- 着実な状態か動的モデルを仮定して下さい
- ノイズに敏感
- バッチ効果を扱いません

veloVI は、以下のアドレスで対応します。
- 確率的モデリング
- より優れた不確実性定量化
- フレームワークとSKVIとの統合

## 前提条件

``````text
import scvi
import scvelo as scv
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
print(f"scvelo version: {scv.__version__}")
``````

## ステップ1: スライスされた/未指定のカウントを生成します

### BAMファイル(velocyto)から

``````text
# セルレンジャー出力でvelocytoを実行
velocyto run10x /path/to/cellranger_output /path/to/genes.gtf

# 出力: velocyto.loom ファイルとスプライド/非指定レイヤー
``````

### kb-python(kallisto|bustools) から

``````text
# kallisto を使用したより高速な代替
kb count \
    --workflow lamanno \
    -i index.idx \
    -g t2g.txt \
    -c1 spliced_t2c.txt \
    -c2 unspliced_t2c.txt \
    -x 10xv3 \
    -o output \
    R1.fastq.gz R2.fastq.gz
``````

## ステップ2:速度データをロードする

``````text
# velocytoからloomファイルをロードする
adata = scv.read("velocyto_output.loom")

# もしくは kb-python から読み込む
adata = sc.read_h5ad("adata.h5ad")
# adata.layers["spliced"] でスプライシング
# adata.layers["unspliced"] で指定されていない

# レイヤチェック
print("Available layers:", list(adata.layers.keys()))
print(f"Spliced shape: {adata.layers['spliced'].shape}")
print(f"Unspliced shape: {adata.layers['unspliced'].shape}")
``````

### 既存のAnnDataとマージ

``````text
# 別の織機とh5adがある場合
ldata = scv.read("velocyto.loom")
adata = sc.read_h5ad("processed.h5ad")

# 速度データを処理したデータにマージする
adata = scv.utils.merge(adata, ldata)
``````

## ステップ3:速度のための前処理

``````text
# フィルターおよびnormalize
scv.pp.filter_and_normalize(
    adata,
    min_shared_counts=20,
    n_top_genes=2000
)

# 計算の瞬間(ScVelo比較用)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
``````

## ステップ4:veloVIを実行します

### セットアップAnnData

``````text
# veloVIのセットアップ
scvi.model.VELOVI.setup_anndata(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced"
)
``````

### 鉄道モデル

``````text
# veloVIモデルの作成と訓練
vae = scvi.model.VELOVI(adata)

vae.train(
    max_epochs=500,
    early_stopping=True,
    batch_size=256
)

# トレーニングをチェック
vae.history["elbo_train"].plot()
``````

### 速度推定値を取得する

``````text
# 潜在時間を取得する
latent_time = vae.get_latent_time(n_samples=25)
adata.obs["veloVI_latent_time"] = latent_time

# 速度を得る
velocities = vae.get_velocity(n_samples=25)
adata.layers["veloVI_velocity"] = velocities

# 式の状態を取得する
adata.layers["veloVI_expression"] = vae.get_expression_fit(n_samples=25)
``````

## ステップ5:Velocityを視覚化

### 速度の合理化

``````text
# 計算速度グラフ
scv.tl.velocity_graph(adata, vkey="veloVI_velocity")

# UMAP の Plot ストリームライン
scv.pl.velocity_embedding_stream(
    adata,
    basis="umap",
    vkey="veloVI_velocity",
    color="cell_type"
)
``````

### 速度の矢

``````text
# 個々のセル矢印
scv.pl.velocity_embedding(
    adata,
    basis="umap",
    vkey="veloVI_velocity",
    arrow_length=3,
    arrow_size=2,
    color="cell_type"
)
``````

### 待ち時間

``````text
# 潜水時間(速度からのpseudotime)をプロットして下さい
sc.pl.umap(adata, color="veloVI_latent_time", cmap="viridis")
``````

## ステップ6:scVeloと比較

``````text
# 比較のための標準scVeloを実行します
scv.tl.velocity(adata, mode="dynamical")
scv.tl.velocity_graph(adata)

# 速度フィールドを比較する
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

scv.pl.velocity_embedding_stream(
    adata, basis="umap", ax=axes[0], 
    title="scVelo", show=False
)

scv.pl.velocity_embedding_stream(
    adata, basis="umap", vkey="veloVI_velocity",
    ax=axes[1], title="veloVI", show=False
)

plt.tight_layout()
``````

## ステップ7:遺伝子レベルの解析

### 速度の段階の肖像画

``````text
# 特定の遺伝子のためのプロットフェーズポートレート
genes = ["SOX2", "PAX6", "DCX", "NEUROD1"]

scv.pl.velocity(
    adata,
    var_names=genes,
    vkey="veloVI_velocity",
    colorbar=True
)
``````

### Gene Dynamics(遺伝子の動的)

``````text
# 潜在時間を超えるPlot式
for gene in genes:
    fig, ax = plt.subplots(figsize=(6, 4))
    
    sc.pl.scatter(
        adata,
        x="veloVI_latent_time",
        y=gene,
        color="cell_type",
        ax=ax,
        show=False
    )
    ax.set_xlabel("Latent Time")
    ax.set_ylabel(f"{gene} Expression")
``````

### ドライバー ジェニエス

``````text
# 遺伝子の運転速度を見つける
scv.tl.rank_velocity_genes(
    adata,
    vkey="veloVI_velocity",
    groupby="cell_type"
)

# クラスターごとにトップ遺伝子を取得
df = scv.get_df(adata, "rank_velocity_genes/names")
print(df.head(10))
``````

## ステップ8:不確実性定量

veloVIは不確実性を推定します:

``````text
# 不確実性で速度を得る
velocity_mean, velocity_std = vae.get_velocity(
    n_samples=100,
    return_mean=True,
    return_numpy=True
)

# 不確実性を保ちましょう
adata.layers["velocity_uncertainty"] = velocity_std

# 不確実性を視覚化
adata.obs["mean_velocity_uncertainty"] = velocity_std.mean(axis=1)
sc.pl.umap(adata, color="mean_velocity_uncertainty")
``````

## 完全なパイプライン

``````text
def run_velocity_analysis(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced",
    n_top_genes=2000,
    max_epochs=500
):
    """
    Complete RNA velocity analysis with veloVI.
    
    Parameters
    ----------
    adata : AnnData
        Data with spliced/unspliced layers
    spliced_layer : str
        Layer name for spliced counts
    unspliced_layer : str
        Layer name for unspliced counts
    n_top_genes : int
        Number of velocity genes
    max_epochs : int
        Training epochs
        
    Returns
    -------
    AnnData with velocity and model
    """
    import scvi
    import scvelo as scv
    import scanpy as sc
    
    adata = adata.copy()
    
    # プリプロセッシング
    scv.pp.filter_and_normalize(
        adata,
        min_shared_counts=20,
        n_top_genes=n_top_genes
    )
    
    # 計算の瞬間(視覚化のために必要)
    scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
    
    # セットアップveloVI
    scvi.model.VELOVI.setup_anndata(
        adata,
        spliced_layer=spliced_layer,
        unspliced_layer=unspliced_layer
    )
    
    # 電車
    model = scvi.model.VELOVI(adata)
    model.train(max_epochs=max_epochs, early_stopping=True)
    
    # 結果を得る
    adata.obs["latent_time"] = model.get_latent_time(n_samples=25)
    adata.layers["velocity"] = model.get_velocity(n_samples=25)
    
    # 視覚化のための計算速度グラフ
    scv.tl.velocity_graph(adata, vkey="velocity")
    
    # 提示されていない場合のUMAPを計算して下さい
    if "X_umap" not in adata.obsm:
        sc.pp.neighbors(adata)
        sc.tl.umap(adata)
    
    return adata, model

# 使い方
adata_velocity, model = run_velocity_analysis(adata)

# ビジュアル化
scv.pl.velocity_embedding_stream(
    adata_velocity,
    basis="umap",
    vkey="velocity",
    color="cell_type"
)

sc.pl.umap(adata_velocity, color="latent_time")
``````

## 高度: バッチ エイウェアの速度

``````text
# マルチバッチデータには、モデル内のバッチが含まれます
scvi.model.VELOVI.setup_anndata(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced",
    batch_key="batch"
)

model = scvi.model.VELOVI(adata)
model.train()
``````

## 通訳実績

### よい速度信号

- ストリームラインは予想される差別化をフォロー
- 既知の生物学とラテン時間相関
- フェーズポートレートは、明確なダイナミクスを示しています

### 気孔速度信号

- ランダム/チャオティック・ストリームライン
- 既知のマーカーと相関関係なし
- 示されるかもしれません:
  - 不十分な不特定な読み取り
  - 安定した状態でのセル
  - 技術的な問題

## 問題への対処

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| 速度信号無し | 低い未指定のカウント | 深さをシーケンスチェックし、kb-python を使う |
| 逆方向方向 | 間違ったルートの割り当て | 手動で根幹細胞をセット |
| ノイジー・ストリームラインズ | 遺伝子の多すぎる | 削減 n_top_genes |
| メモリエラー | 大容量データセット | 削減 batch_size |

## 主参照

- Gayoso ら。 (2023) 「単一セルのRNA速度解析のための転写ダイナミクスの深いジェネレーションモデリング」
- ラ・マンノら。(2018)「単細胞のRNA速度」
- ベルゲン ら. (2020) 「動的モデリングによる細胞状態を過渡するRNA速度の一般化」

---

<details>
<summary>原文を開く</summary>

````text
# RNA Velocity with veloVI

This reference covers RNA velocity analysis using veloVI, a deep learning approach that improves upon traditional velocity methods.

## Overview

RNA velocity estimates the future state of cells by modeling:
- **Unspliced RNA**: Newly transcribed, contains introns
- **Spliced RNA**: Mature mRNA, introns removed

The ratio of unspliced to spliced indicates whether a gene is being upregulated or downregulated.

## Why veloVI?

Traditional methods (velocyto, scVelo) have limitations:
- Assume steady-state or dynamical model
- Sensitive to noise
- Don't handle batch effects

veloVI addresses these with:
- Probabilistic modeling
- Better uncertainty quantification
- Integration with scVI framework

## Prerequisites

```python
import scvi
import scvelo as scv
import scanpy as sc
import numpy as np

print(f"scvi-tools version: {scvi.__version__}")
print(f"scvelo version: {scv.__version__}")
```

## Step 1: Generate Spliced/Unspliced Counts

### From BAM Files (velocyto)

```bash
# Run velocyto on Cell Ranger output
velocyto run10x /path/to/cellranger_output /path/to/genes.gtf

# Output: velocyto.loom file with spliced/unspliced layers
```

### From kb-python (kallisto|bustools)

```bash
# Faster alternative using kallisto
kb count \
    --workflow lamanno \
    -i index.idx \
    -g t2g.txt \
    -c1 spliced_t2c.txt \
    -c2 unspliced_t2c.txt \
    -x 10xv3 \
    -o output \
    R1.fastq.gz R2.fastq.gz
```

## Step 2: Load Velocity Data

```python
# Load loom file from velocyto
adata = scv.read("velocyto_output.loom")

# Or load from kb-python
adata = sc.read_h5ad("adata.h5ad")
# Spliced in adata.layers["spliced"]
# Unspliced in adata.layers["unspliced"]

# Check layers
print("Available layers:", list(adata.layers.keys()))
print(f"Spliced shape: {adata.layers['spliced'].shape}")
print(f"Unspliced shape: {adata.layers['unspliced'].shape}")
```

### Merge with Existing AnnData

```python
# If you have separate loom and h5ad
ldata = scv.read("velocyto.loom")
adata = sc.read_h5ad("processed.h5ad")

# Merge velocity data into processed adata
adata = scv.utils.merge(adata, ldata)
```

## Step 3: Preprocessing for Velocity

```python
# Filter and normalize
scv.pp.filter_and_normalize(
    adata,
    min_shared_counts=20,
    n_top_genes=2000
)

# Compute moments (for scVelo comparison)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
```

## Step 4: Run veloVI

### Setup AnnData

```python
# Setup for veloVI
scvi.model.VELOVI.setup_anndata(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced"
)
```

### Train Model

```python
# Create and train veloVI model
vae = scvi.model.VELOVI(adata)

vae.train(
    max_epochs=500,
    early_stopping=True,
    batch_size=256
)

# Check training
vae.history["elbo_train"].plot()
```

### Get Velocity Estimates

```python
# Get latent time
latent_time = vae.get_latent_time(n_samples=25)
adata.obs["veloVI_latent_time"] = latent_time

# Get velocity
velocities = vae.get_velocity(n_samples=25)
adata.layers["veloVI_velocity"] = velocities

# Get expression states
adata.layers["veloVI_expression"] = vae.get_expression_fit(n_samples=25)
```

## Step 5: Visualize Velocity

### Velocity Streamlines

```python
# Compute velocity graph
scv.tl.velocity_graph(adata, vkey="veloVI_velocity")

# Plot streamlines on UMAP
scv.pl.velocity_embedding_stream(
    adata,
    basis="umap",
    vkey="veloVI_velocity",
    color="cell_type"
)
```

### Velocity Arrows

```python
# Individual cell arrows
scv.pl.velocity_embedding(
    adata,
    basis="umap",
    vkey="veloVI_velocity",
    arrow_length=3,
    arrow_size=2,
    color="cell_type"
)
```

### Latent Time

```python
# Plot latent time (pseudotime from velocity)
sc.pl.umap(adata, color="veloVI_latent_time", cmap="viridis")
```

## Step 6: Compare with scVelo

```python
# Run standard scVelo for comparison
scv.tl.velocity(adata, mode="dynamical")
scv.tl.velocity_graph(adata)

# Compare velocity fields
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

scv.pl.velocity_embedding_stream(
    adata, basis="umap", ax=axes[0], 
    title="scVelo", show=False
)

scv.pl.velocity_embedding_stream(
    adata, basis="umap", vkey="veloVI_velocity",
    ax=axes[1], title="veloVI", show=False
)

plt.tight_layout()
```

## Step 7: Gene-Level Analysis

### Velocity Phase Portraits

```python
# Plot phase portrait for specific genes
genes = ["SOX2", "PAX6", "DCX", "NEUROD1"]

scv.pl.velocity(
    adata,
    var_names=genes,
    vkey="veloVI_velocity",
    colorbar=True
)
```

### Gene Dynamics

```python
# Plot expression over latent time
for gene in genes:
    fig, ax = plt.subplots(figsize=(6, 4))
    
    sc.pl.scatter(
        adata,
        x="veloVI_latent_time",
        y=gene,
        color="cell_type",
        ax=ax,
        show=False
    )
    ax.set_xlabel("Latent Time")
    ax.set_ylabel(f"{gene} Expression")
```

### Driver Genes

```python
# Find genes driving velocity
scv.tl.rank_velocity_genes(
    adata,
    vkey="veloVI_velocity",
    groupby="cell_type"
)

# Get top genes per cluster
df = scv.get_df(adata, "rank_velocity_genes/names")
print(df.head(10))
```

## Step 8: Uncertainty Quantification

veloVI provides uncertainty estimates:

```python
# Get velocity with uncertainty
velocity_mean, velocity_std = vae.get_velocity(
    n_samples=100,
    return_mean=True,
    return_numpy=True
)

# Store uncertainty
adata.layers["velocity_uncertainty"] = velocity_std

# Visualize uncertainty
adata.obs["mean_velocity_uncertainty"] = velocity_std.mean(axis=1)
sc.pl.umap(adata, color="mean_velocity_uncertainty")
```

## Complete Pipeline

```python
def run_velocity_analysis(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced",
    n_top_genes=2000,
    max_epochs=500
):
    """
    Complete RNA velocity analysis with veloVI.
    
    Parameters
    ----------
    adata : AnnData
        Data with spliced/unspliced layers
    spliced_layer : str
        Layer name for spliced counts
    unspliced_layer : str
        Layer name for unspliced counts
    n_top_genes : int
        Number of velocity genes
    max_epochs : int
        Training epochs
        
    Returns
    -------
    AnnData with velocity and model
    """
    import scvi
    import scvelo as scv
    import scanpy as sc
    
    adata = adata.copy()
    
    # Preprocessing
    scv.pp.filter_and_normalize(
        adata,
        min_shared_counts=20,
        n_top_genes=n_top_genes
    )
    
    # Compute moments (needed for some visualizations)
    scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
    
    # Setup veloVI
    scvi.model.VELOVI.setup_anndata(
        adata,
        spliced_layer=spliced_layer,
        unspliced_layer=unspliced_layer
    )
    
    # Train
    model = scvi.model.VELOVI(adata)
    model.train(max_epochs=max_epochs, early_stopping=True)
    
    # Get results
    adata.obs["latent_time"] = model.get_latent_time(n_samples=25)
    adata.layers["velocity"] = model.get_velocity(n_samples=25)
    
    # Compute velocity graph for visualization
    scv.tl.velocity_graph(adata, vkey="velocity")
    
    # Compute UMAP if not present
    if "X_umap" not in adata.obsm:
        sc.pp.neighbors(adata)
        sc.tl.umap(adata)
    
    return adata, model

# Usage
adata_velocity, model = run_velocity_analysis(adata)

# Visualize
scv.pl.velocity_embedding_stream(
    adata_velocity,
    basis="umap",
    vkey="velocity",
    color="cell_type"
)

sc.pl.umap(adata_velocity, color="latent_time")
```

## Advanced: Batch-Aware Velocity

```python
# For multi-batch data, include batch in model
scvi.model.VELOVI.setup_anndata(
    adata,
    spliced_layer="spliced",
    unspliced_layer="unspliced",
    batch_key="batch"
)

model = scvi.model.VELOVI(adata)
model.train()
```

## Interpreting Results

### Good Velocity Signal

- Streamlines follow expected differentiation
- Latent time correlates with known biology
- Phase portraits show clear dynamics

### Poor Velocity Signal

- Random/chaotic streamlines
- No correlation with known markers
- May indicate:
  - Insufficient unspliced reads
  - Cells at steady state
  - Technical issues

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| No velocity signal | Low unspliced counts | Check sequencing depth, use kb-python |
| Reversed direction | Wrong root assignment | Manually set root cells |
| Noisy streamlines | Too many genes | Reduce n_top_genes |
| Memory error | Large dataset | Reduce batch_size |

## Key References

- Gayoso et al. (2023) "Deep generative modeling of transcriptional dynamics for RNA velocity analysis in single cells"
- La Manno et al. (2018) "RNA velocity of single cells"
- Bergen et al. (2020) "Generalizing RNA velocity to transient cell states through dynamical modeling"
````

</details>
