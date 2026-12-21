# スクビツールのトラブルシューティングガイド

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/troubleshooting.md`

# スクビツールのトラブルシューティングガイド

本リファレンスでは、全てのスキャビツールモデルにおける一般的な問題を診断・解決するための統合ガイドを提供します。

## 速い診断

| シンプトム | 同様に原因 | クイックフィックス |
|---------|--------------|-----------|
| 「Xは整数を含まなければならない」 | X の正規化データ | 利用条件 `layer="counts"` セットアップ |
| メモリからCUDA | GPUメモリの排出 | 減らして下さい `batch_size`を、より小さいモデル使用して下さい |
| トレーニングロスはNanです | 悪いデータか学習率 | ゼロセル/遺伝子のチェック |
| バッチは混合しません | 共有機能が少ない | HVGs を増加させ、遺伝子の重複をチェック |
| 過剰補正 | トーオアグレッシブ統合 | ラベルでscanVIを使う |
| インポートエラー | 依存関係を欠く | `pip install scvi-tools[all]` |

## データフォーマットの問題

### 問題: Seurat からの CITE-seq タンパク質データが CLR 正規化

**原因** : Seuratの `NormalizeData(normalization.method = "CLR")` は、生のADT数を変換します。 TotalVIは、タンパク質データに対する生の整数を必要とします。

**症状**:
- タンパク質値は整数ではなく
- タンパク質値には負の数字が含まれています
- 模型訓練は、悪い結果をもたらす

**解決方法**:
``````text
# タンパク質データが正規化されているかどうかチェック
protein = adata.obsm["protein_expression"]
print(f"Min value: {protein.min()}")  # 生数が0の場合
print(f"Contains integers: {np.allclose(protein, protein.astype(int))}")

# Seurat からインポートする場合は、生のカウントアッセイを使用し、正規化されていないものを使用してください。
# R/Seurat では、RNA アッセイのカウントスロットをエクスポートし、データスロットではなく
# GetAssayData( seurat_obj , assay = "ADT", slot = "counts")
``````

### 課題:「レイヤーが見つかりません」または「Xは整数を含まなければなりません」

**原因** : スクビツールは、正規化データではなく、生の整数を要求します。

**解決方法**:
``````text
# X が整数を持っているかどうかをチェック
import numpy as np
print(f"X max: {adata.X.max()}")
print(f"Contains integers: {np.allclose(adata.X.data, adata.X.data.astype(int))}")

# 正規化なら、生から回復
if hasattr(adata, 'raw') and adata.raw is not None:
    adata = adata.raw.to_adata()

# または既存のカウント層を使用する
adata.layers["counts"] = adata.X.copy()
scvi.model.SCVI.setup_anndata(adata, layer="counts")
``````

### 問題: 行列のエラーをスパース

**原因** : 互換性のないスパール形式または高密度配列が期待できます。

**解決方法**:
``````text
from scipy.sparse import csr_matrix

# CSR形式への変換(対応)
if hasattr(adata.X, 'toarray'):
    adata.X = csr_matrix(adata.X)

# または十分な小さい場合密接に変えて下さい
if adata.n_obs * adata.n_vars < 1e8:
    adata.X = adata.X.toarray()
``````

### 課題:Nan または Inf のデータをデータに

**原因** : 値が不足したり、破損したデータを破損している。

**解決方法**:
``````text
import numpy as np

# 問題のチェック
X = adata.X.toarray() if hasattr(adata.X, 'toarray') else adata.X
print(f"NaN count: {np.isnan(X).sum()}")
print(f"Inf count: {np.isinf(X).sum()}")
print(f"Negative count: {(X < 0).sum()}")

# 置換 NaN/Inf と 0
X = np.nan_to_num(X, nan=0, posinf=0, neginf=0)
X = np.clip(X, 0, None)  # 非負傷性を確保
adata.X = csr_matrix(X)
``````

### 発行: batch_key または labels_key が見つからない場合

**原因** : adata.obs のカラム名が不一致

**解決方法**:
``````text
# 利用可能な列のリスト
print(adata.obs.columns.tolist())

# 類似名の確認
for col in adata.obs.columns:
    if 'batch' in col.lower() or 'sample' in col.lower():
        print(f"Potential batch column: {col}")
``````

## GPUとメモリの問題

### 問題:記憶のCUDA

**原因** : GPUメモリにモデルやバッチが合わない

**ソリューション**(注文で試行)

``````text
# 1. バッチサイズを削減
model.train(batch_size=64)  # デフォルトは128です

# 2. 小規模なモデルアーキテクチャを使用する
model = scvi.model.SCVI(
    adata,
    n_latent=10,   # デフォルトは10-30です
    n_layers=1     # デフォルトは1-2です
)

# 3. 遺伝子を数少ない遺伝子にサブセット
sc.pp.highly_variable_genes(adata, n_top_genes=1500)
adata = adata[:, adata.var['highly_variable']].copy()

# 4. モデル間のGPUキャッシュをクリア
import torch
torch.cuda.empty_cache()

# 5. GPUが小さい場合はCPUを使用
model.train(accelerator="cpu")
``````

### 問題:GPUが検出されない

**原因** : CUDAがインストールされていないか、バージョンの不一致。

**診断薬**:
``````text
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA version: {torch.version.cuda}")
``````

**解決方法**:
``````text
# チェックシステム CUDA
nvidia-smi
nvcc --version

# マッチングCUDAでPyTorchを再インストール
pip install torch --index-url https://download.pytorch.org/whl/cu118  # CUDA 11.8のため
# または
pip install torch --index-url https://download.pytorch.org/whl/cu121  # CUDA 12.1用
``````

### 課題:大きなデータセットでメモリエラー

**原因** : システムRAMのデータセットが大きすぎます。

**ソリューション**:
``````text
# 1. チャンクでの処理(非常に大きなデータの場合)
# 初期探査用サブサンプル
adata_sample = adata[np.random.choice(adata.n_obs, 50000, replace=False)].copy()

# 2. AnnData のバックアップモードを使用する
adata = sc.read_h5ad("large_data.h5ad", backed='r')

# 3. 遺伝子数を積極的に削減
adata = adata[:, adata.var['highly_variable']].copy()
``````

## トレーニングの問題

### 課題:トレーニングロスはNNです

**原因** : 数値的な不安定性、悪いデータ、学習率の問題。

**ソリューション**:
``````text
# 1. 問題のある細胞/遺伝子をチェック
sc.pp.filter_cells(adata, min_genes=200)
sc.pp.filter_genes(adata, min_cells=3)

# 2. ゼロカウントでセルを除去
adata = adata[adata.X.sum(axis=1) > 0].copy()

# 3. グラデーションクリッピング(スクラブツールにビルド)
model.train(max_epochs=200, early_stopping=True)
``````

### 課題: トレーニングはコンバージしません

**原因** : 十分なエポック、過小数、データの問題。

**ソリューション**:
``````text
# 1. 長い列車
model.train(max_epochs=400)

# 2. トレーニングカーブをチェック
import matplotlib.pyplot as plt
plt.plot(model.history['elbo_train'])
plt.plot(model.history['elbo_validation'])
plt.xlabel('Epoch')
plt.ylabel('ELBO')
plt.legend(['Train', 'Validation'])

# 3. データのサイズを調整する
# 小さなデータ(<10kセル):小型モデル
model = scvi.model.SCVI(adata, n_latent=10, n_layers=1, dropout_rate=0.2)

# 大容量データ(>100kセル):より大きいモデルを使うことができます
model = scvi.model.SCVI(adata, n_latent=30, n_layers=2)
``````

### 課題: 過度化(有給損失増加)

**原因** : 複雑すぎたり、長いものも訓練されたりする。

**ソリューション**:
``````text
# 1. 早期停止を有効に
model.train(early_stopping=True, early_stopping_patience=10)

# 2. 正規化を追加
model = scvi.model.SCVI(adata, dropout_rate=0.2)

# 3. モデルの複雑性を削減
model = scvi.model.SCVI(adata, n_layers=1)
``````

## 統合の問題

### 課題:バッチはミックスしません

**原因** : 共有機能、強い生物学的差、または技術的な問題が少ない。

**ソリューション**:
``````text
# 1. バッチ間の遺伝子重複をチェック
for batch in adata.obs['batch'].unique():
    batch_genes = adata[adata.obs['batch'] == batch].var_names
    print(f"{batch}: {len(batch_genes)} genes")

# 2. HVG の使用
sc.pp.highly_variable_genes(adata, n_top_genes=4000, batch_key="batch")

# 3. 長い列車
model.train(max_epochs=400)

# 4. 潜在寸法を増加
model = scvi.model.SCVI(adata, n_latent=50)
``````

### 課題:過誤(生態信号が失われた)

**原因** : 機種が多すぎると削除されます。

**ソリューション**:
``````text
# 1. セル型ラベルでscanVIを使う
scvi.model.SCANVI.from_scvi_model(scvi_model, labels_key="cell_type")

# 2. モデル容量を削減
model = scvi.model.SCVI(adata, n_latent=10)

# 3. 代わりに、カテゴリーのコワリエートを使用してください。 batch_key
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["batch"]  # より少なく積極的な batch_key
)
``````

### 課題: 1 つのバッチはクラスターを支配します

**原因** : バランスの取れないバッチサイズや不完全な統合。

**ソリューション**:
``````text
# 1. バッチ分布をチェック
print(adata.obs['batch'].value_counts())

# 2. バランスをとるためのサブサンプル
from sklearn.utils import resample
balanced = []
min_size = adata.obs['batch'].value_counts().min()
for batch in adata.obs['batch'].unique():
    batch_data = adata[adata.obs['batch'] == batch]
    balanced.append(batch_data[np.random.choice(len(batch_data), min_size, replace=False)])
adata_balanced = sc.concat(balanced)
``````

## モデル固有の問題

### scANVI: 貧しいラベルの転送

**ソリューション**:
``````text
# 1. ラベルの配布をチェック
print(adata.obs['cell_type'].value_counts())

# 2. 自信が低い細胞に知られていない
adata.obs.loc[adata.obs['prediction_score'] < 0.5, 'cell_type'] = 'Unknown'

# 3. スカニビより長い前に、より長いトレインスカビ
scvi_model.train(max_epochs=300)
scanvi_model = scvi.model.SCANVI.from_scvi_model(scvi_model, labels_key="cell_type")
scanvi_model.train(max_epochs=100)
``````

### TotalVI: ノイジータンパク質信号

**ソリューション**:
``````text
# 1. 除染されたタンパク質値を使用する
_, protein_denoised = model.get_normalized_expression(return_mean=True)

# 2. チェックの isotype 制御
# 磯型制御は低式を持たなければならない
for i, name in enumerate(adata.uns["protein_names"]):
    if 'isotype' in name.lower():
        print(f"{name}: mean={adata.obsm['protein_expression'][:, i].mean():.1f}")
``````

### PeakVI: 貧しいクラスタリング

**ソリューション**:
``````text
# 1. より変数のピークを使用する
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.05)
adata = adata[:, selector.fit(adata.X).get_support()].copy()

# 2. データを結合
adata.X = (adata.X > 0).astype(np.float32)
``````

### MultiVI: モーダリティ間の異なるセルカウント

**ソリューション**:
``````text
# 同じセルを同じ順序で確認する
common_cells = adata_rna.obs_names.intersection(adata_atac.obs_names)
adata_rna = adata_rna[common_cells].copy()
adata_atac = adata_atac[common_cells].copy()
``````

### DestVI: 貧乏

**ソリューション**:
``````text
# 1. 遺伝子の重複をチェック
common_genes = adata_ref.var_names.intersection(adata_spatial.var_names)
print(f"Common genes: {len(common_genes)}")  # 必要はあります >1000

# 2. 組織にマッチした参照を使用する
# 参照は空間データで期待されるすべてのセルタイプを含むべきです

# 3. 参照の質を点検して下さい
print(adata_ref.obs['cell_type'].value_counts())
``````

## バージョンの互換性

### scvi-tools 1.x と 0.x API の変更

主相違:
``````text
# 0.x API の
scvi.data.setup_anndata(adata, ...)

# 1.x API (current)
scvi.model.SCVI.setup_anndata(adata, ...)
``````

### 版のチェック
``````text
import scvi
import scanpy as sc
import anndata
import torch

print(f"scvi-tools: {scvi.__version__}")
print(f"scanpy: {sc.__version__}")
print(f"anndata: {anndata.__version__}")
print(f"torch: {torch.__version__}")
``````

### 推奨バージョン(2024)年後半
``````text
スクビツール>=1.0.0
scanpy>=1.9.0 をスキャン
ユーザ名: .0
トーチ>=2.0.0
``````

## サポートの利用

1. **ドキュメントのチェック**: https://docs.scvi-tools.org/
2. **GitHubの問題**: https://github.com/scverse/scvi-tools/issues
3. **ディスカッションフォーラム**: https://discourse.scverse.org/
4. **チュートリアル**: https://docs.scvi-tools.org/en/stable/tutorials/index.html

報告の問題が発生した場合は、以下を含む:
- スクビツールバージョン(scvi-tools version) `scvi.__version__` )
- Python バージョン
- 完全なエラートレースバック
- 最小限の再現性例

---

<details>
<summary>原文を開く</summary>

````text
# Troubleshooting Guide for scvi-tools

This reference provides a consolidated guide for diagnosing and resolving common issues across all scvi-tools models.

## Quick Diagnosis

| Symptom | Likely Cause | Quick Fix |
|---------|--------------|-----------|
| "X should contain integers" | Normalized data in X | Use `layer="counts"` in setup |
| CUDA out of memory | GPU memory exhausted | Reduce `batch_size`, use smaller model |
| Training loss is NaN | Bad data or learning rate | Check for all-zero cells/genes |
| Batches not mixing | Too few shared features | Increase HVGs, check gene overlap |
| Over-correction | Too aggressive integration | Use scANVI with labels |
| Import error | Missing dependencies | `pip install scvi-tools[all]` |

## Data Format Issues

### Issue: CITE-seq protein data from Seurat is CLR-normalized

**Cause**: Seurat's `NormalizeData(normalization.method = "CLR")` transforms raw ADT counts. totalVI requires raw integer counts for protein data.

**Symptoms**:
- Protein values are not integers
- Protein values contain negative numbers
- Model training produces poor results

**Solution**:
```python
# Check if protein data is normalized
protein = adata.obsm["protein_expression"]
print(f"Min value: {protein.min()}")  # Should be 0 if raw counts
print(f"Contains integers: {np.allclose(protein, protein.astype(int))}")

# If importing from Seurat, use the raw counts assay, not the normalized one
# In R/Seurat, export the RNA assay's counts slot, not the data slot
# GetAssayData(seurat_obj, assay = "ADT", slot = "counts")
```

### Issue: "layer not found" or "X should contain integers"

**Cause**: scvi-tools requires raw integer counts, not normalized data.

**Solution**:
```python
# Check if X contains integers
import numpy as np
print(f"X max: {adata.X.max()}")
print(f"Contains integers: {np.allclose(adata.X.data, adata.X.data.astype(int))}")

# If normalized, recover from raw
if hasattr(adata, 'raw') and adata.raw is not None:
    adata = adata.raw.to_adata()

# Or use existing counts layer
adata.layers["counts"] = adata.X.copy()
scvi.model.SCVI.setup_anndata(adata, layer="counts")
```

### Issue: Sparse matrix errors

**Cause**: Incompatible sparse format or dense array expected.

**Solution**:
```python
from scipy.sparse import csr_matrix

# Convert to CSR format (most compatible)
if hasattr(adata.X, 'toarray'):
    adata.X = csr_matrix(adata.X)

# Or convert to dense if small enough
if adata.n_obs * adata.n_vars < 1e8:
    adata.X = adata.X.toarray()
```

### Issue: NaN or Inf values in data

**Cause**: Missing values or corrupted data.

**Solution**:
```python
import numpy as np

# Check for issues
X = adata.X.toarray() if hasattr(adata.X, 'toarray') else adata.X
print(f"NaN count: {np.isnan(X).sum()}")
print(f"Inf count: {np.isinf(X).sum()}")
print(f"Negative count: {(X < 0).sum()}")

# Replace NaN/Inf with 0
X = np.nan_to_num(X, nan=0, posinf=0, neginf=0)
X = np.clip(X, 0, None)  # Ensure non-negative
adata.X = csr_matrix(X)
```

### Issue: batch_key or labels_key not found

**Cause**: Column name mismatch in adata.obs.

**Solution**:
```python
# List available columns
print(adata.obs.columns.tolist())

# Check for similar names
for col in adata.obs.columns:
    if 'batch' in col.lower() or 'sample' in col.lower():
        print(f"Potential batch column: {col}")
```

## GPU and Memory Issues

### Issue: CUDA out of memory

**Cause**: Model or batch doesn't fit in GPU memory.

**Solutions** (try in order):

```python
# 1. Reduce batch size
model.train(batch_size=64)  # Default is 128

# 2. Use smaller model architecture
model = scvi.model.SCVI(
    adata,
    n_latent=10,   # Default is 10-30
    n_layers=1     # Default is 1-2
)

# 3. Subset to fewer genes
sc.pp.highly_variable_genes(adata, n_top_genes=1500)
adata = adata[:, adata.var['highly_variable']].copy()

# 4. Clear GPU cache between models
import torch
torch.cuda.empty_cache()

# 5. Use CPU if GPU is too small
model.train(accelerator="cpu")
```

### Issue: No GPU detected

**Cause**: CUDA not installed or version mismatch.

**Diagnosis**:
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA version: {torch.version.cuda}")
```

**Solution**:
```bash
# Check system CUDA
nvidia-smi
nvcc --version

# Reinstall PyTorch with matching CUDA
pip install torch --index-url https://download.pytorch.org/whl/cu118  # For CUDA 11.8
# Or
pip install torch --index-url https://download.pytorch.org/whl/cu121  # For CUDA 12.1
```

### Issue: Memory error with large datasets

**Cause**: Dataset too large for system RAM.

**Solutions**:
```python
# 1. Process in chunks (for very large data)
# Subsample for initial exploration
adata_sample = adata[np.random.choice(adata.n_obs, 50000, replace=False)].copy()

# 2. Use backed mode for AnnData
adata = sc.read_h5ad("large_data.h5ad", backed='r')

# 3. Reduce gene count aggressively
adata = adata[:, adata.var['highly_variable']].copy()
```

## Training Issues

### Issue: Training loss is NaN

**Cause**: Numerical instability, bad data, or learning rate issues.

**Solutions**:
```python
# 1. Check for problematic cells/genes
sc.pp.filter_cells(adata, min_genes=200)
sc.pp.filter_genes(adata, min_cells=3)

# 2. Remove cells with zero counts
adata = adata[adata.X.sum(axis=1) > 0].copy()

# 3. Use gradient clipping (built into scvi-tools)
model.train(max_epochs=200, early_stopping=True)
```

### Issue: Training doesn't converge

**Cause**: Insufficient epochs, poor hyperparameters, or data issues.

**Solutions**:
```python
# 1. Train longer
model.train(max_epochs=400)

# 2. Check training curves
import matplotlib.pyplot as plt
plt.plot(model.history['elbo_train'])
plt.plot(model.history['elbo_validation'])
plt.xlabel('Epoch')
plt.ylabel('ELBO')
plt.legend(['Train', 'Validation'])

# 3. Adjust model size for data size
# Small data (<10k cells): smaller model
model = scvi.model.SCVI(adata, n_latent=10, n_layers=1, dropout_rate=0.2)

# Large data (>100k cells): can use larger model
model = scvi.model.SCVI(adata, n_latent=30, n_layers=2)
```

### Issue: Overfitting (validation loss increases)

**Cause**: Model too complex or trained too long.

**Solutions**:
```python
# 1. Enable early stopping
model.train(early_stopping=True, early_stopping_patience=10)

# 2. Add regularization
model = scvi.model.SCVI(adata, dropout_rate=0.2)

# 3. Reduce model complexity
model = scvi.model.SCVI(adata, n_layers=1)
```

## Integration Issues

### Issue: Batches don't mix

**Cause**: Too few shared features, strong biological differences, or technical issues.

**Solutions**:
```python
# 1. Check gene overlap between batches
for batch in adata.obs['batch'].unique():
    batch_genes = adata[adata.obs['batch'] == batch].var_names
    print(f"{batch}: {len(batch_genes)} genes")

# 2. Use more HVGs
sc.pp.highly_variable_genes(adata, n_top_genes=4000, batch_key="batch")

# 3. Train longer
model.train(max_epochs=400)

# 4. Increase latent dimensions
model = scvi.model.SCVI(adata, n_latent=50)
```

### Issue: Over-correction (biological signal lost)

**Cause**: Model removes too much variation.

**Solutions**:
```python
# 1. Use scANVI with cell type labels
scvi.model.SCANVI.from_scvi_model(scvi_model, labels_key="cell_type")

# 2. Reduce model capacity
model = scvi.model.SCVI(adata, n_latent=10)

# 3. Use categorical covariates instead of batch_key
scvi.model.SCVI.setup_anndata(
    adata,
    layer="counts",
    categorical_covariate_keys=["batch"]  # Less aggressive than batch_key
)
```

### Issue: One batch dominates clusters

**Cause**: Unbalanced batch sizes or incomplete integration.

**Solutions**:
```python
# 1. Check batch distribution
print(adata.obs['batch'].value_counts())

# 2. Subsample to balance
from sklearn.utils import resample
balanced = []
min_size = adata.obs['batch'].value_counts().min()
for batch in adata.obs['batch'].unique():
    batch_data = adata[adata.obs['batch'] == batch]
    balanced.append(batch_data[np.random.choice(len(batch_data), min_size, replace=False)])
adata_balanced = sc.concat(balanced)
```

## Model-Specific Issues

### scANVI: Poor label transfer

**Solutions**:
```python
# 1. Check label distribution
print(adata.obs['cell_type'].value_counts())

# 2. Use Unknown for low-confidence cells
adata.obs.loc[adata.obs['prediction_score'] < 0.5, 'cell_type'] = 'Unknown'

# 3. Train scVI longer before scANVI
scvi_model.train(max_epochs=300)
scanvi_model = scvi.model.SCANVI.from_scvi_model(scvi_model, labels_key="cell_type")
scanvi_model.train(max_epochs=100)
```

### totalVI: Noisy protein signal

**Solutions**:
```python
# 1. Use denoised protein values
_, protein_denoised = model.get_normalized_expression(return_mean=True)

# 2. Check isotype controls
# Isotype controls should have low expression
for i, name in enumerate(adata.uns["protein_names"]):
    if 'isotype' in name.lower():
        print(f"{name}: mean={adata.obsm['protein_expression'][:, i].mean():.1f}")
```

### PeakVI: Poor clustering

**Solutions**:
```python
# 1. Use more variable peaks
from sklearn.feature_selection import VarianceThreshold
selector = VarianceThreshold(threshold=0.05)
adata = adata[:, selector.fit(adata.X).get_support()].copy()

# 2. Binarize data
adata.X = (adata.X > 0).astype(np.float32)
```

### MultiVI: Different cell counts between modalities

**Solutions**:
```python
# Ensure same cells in same order
common_cells = adata_rna.obs_names.intersection(adata_atac.obs_names)
adata_rna = adata_rna[common_cells].copy()
adata_atac = adata_atac[common_cells].copy()
```

### DestVI: Poor deconvolution

**Solutions**:
```python
# 1. Check gene overlap
common_genes = adata_ref.var_names.intersection(adata_spatial.var_names)
print(f"Common genes: {len(common_genes)}")  # Should be >1000

# 2. Use tissue-matched reference
# Reference should contain all cell types expected in spatial data

# 3. Check reference quality
print(adata_ref.obs['cell_type'].value_counts())
```

## Version Compatibility

### scvi-tools 1.x vs 0.x API changes

Key differences:
```python
# 0.x API
scvi.data.setup_anndata(adata, ...)

# 1.x API (current)
scvi.model.SCVI.setup_anndata(adata, ...)
```

### Check versions
```python
import scvi
import scanpy as sc
import anndata
import torch

print(f"scvi-tools: {scvi.__version__}")
print(f"scanpy: {sc.__version__}")
print(f"anndata: {anndata.__version__}")
print(f"torch: {torch.__version__}")
```

### Recommended versions (as of late 2024)
```
scvi-tools>=1.0.0
scanpy>=1.9.0
anndata>=0.9.0
torch>=2.0.0
```

## Getting Help

1. **Check documentation**: https://docs.scvi-tools.org/
2. **GitHub issues**: https://github.com/scverse/scvi-tools/issues
3. **Discourse forum**: https://discourse.scverse.org/
4. **Tutorials**: https://docs.scvi-tools.org/en/stable/tutorials/index.html

When reporting issues, include:
- scvi-tools version (`scvi.__version__`)
- Python version
- Full error traceback
- Minimal reproducible example
````

</details>
