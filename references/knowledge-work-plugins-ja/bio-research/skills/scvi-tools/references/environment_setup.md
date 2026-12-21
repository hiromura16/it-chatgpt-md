# scvi-toolsのための環境のセットアップ

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/references/environment_setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/references/environment_setup.md`

# scvi-toolsのための環境のセットアップ

この参照は、scvi-tools のインストールと環境設定をカバーします。

## インストールオプション

### 選択肢1:コンダ環境(推奨)

``````text
# GPUサポートで環境を創造
conda create -n scvi-env python=3.10
conda activate scvi-env

# インストールスクラブ
pip install scvi-tools

# GPU 加速(大型データセット推奨)
pip install torch --index-url https://download.pytorch.org/whl/cu118

# 一般的な依存関係
pip install scanpy leidenalg
``````

### オプション2: ピップのみ

``````text
# 仮想環境を作成する
python -m venv scvi-env
source scvi-env/bin/activate  # Linux/Mac
# scvi-env\Scripts\activate # Windows

# インストール
pip install scvi-tools scanpy
``````

### 選択3:空間分析サポートを使って

``````text
conda create -n scvi-spatial python=3.10
conda activate scvi-spatial

pip install scvi-tools scanpy squidpy
``````

### Option 4: MuData サポートを使って(複数の)

``````text
pip install scvi-tools mudata muon
``````

## インストールを検証

``````text
import scvi
import torch
import scanpy as sc

print(f"scvi-tools version: {scvi.__version__}")
print(f"scanpy version: {sc.__version__}")
print(f"PyTorch version: {torch.__version__}")
print(f"GPU available: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"GPU device: {torch.cuda.get_device_name(0)}")
    print(f"GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
``````

## GPU の設定

### CUDA のバージョンを確認してください。

``````text
nvidia-smi
nvcc --version
``````

### PyTorch CUDA バージョン

| CUDAバージョン | PyTorch コマンドをインストールする |
|--------------|------------------------|
| CUDA 11.8の特長 | `pip install torch --index-url https://download.pytorch.org/whl/cu118` |
| CUDA 12.1の特長 | `pip install torch --index-url https://download.pytorch.org/whl/cu121` |
| CPUのみ | `pip install torch --index-url https://download.pytorch.org/whl/cpu` |

### メモリ管理

``````text
import torch

# モデル間のGPUキャッシュをクリア
torch.cuda.empty_cache()

# メモリ使用状況を監視
print(f"Allocated: {torch.cuda.memory_allocated() / 1e9:.2f} GB")
print(f"Cached: {torch.cuda.memory_reserved() / 1e9:.2f} GB")
``````

## よくある問題

| 問題 | 原因 | 解決方法 |
|-------|-------|----------|
| `CUDA out of memory` | GPUメモリの排出 | 減らして下さい batch_sizeを、より小さいモデル使用して下さい |
| `No GPU detected` | CUDA は取付けません | PyTorch のマッチング CUDA ツールキットをインストールする |
| `Version mismatch` | パイトーチ/CUDAの互換性 | 正しいCUDAバージョンでPyTorchを再インストールする |
| `Import error scvi` | 依存関係を欠く | `pip install scvi-tools[all]` |

## ジュピターセットアップ

``````text
# Jupyterカーネルをインストールする
pip install ipykernel
python -m ipykernel install --user --name scvi-env --display-name "scvi-tools"

# インタラクティブなプロットのために
pip install matplotlib seaborn
``````

## 推奨パッケージバージョン

再現性、ピンバージョン:

``````text
pip install \
    scvi-tools>=1.0.0 \
    scanpy>=1.9.0 \
    anndata>=0.9.0 \
    torch>=2.0.0
``````

## バージョンの互換性ガイド

### scvi-tools 1.x と 0.x API の変更

1.xリリースでは、変更の中断が導入されました。主な違い:

| 運営会社 | 0.x API (非推奨) | 1.x API (current) |
|-----------|---------------------|-------------------|
| セットアップデータ | `scvi.data.setup_anndata(adata, ...)` | `scvi.model.SCVI.setup_anndata(adata, ...)` |
| データの登録 | `scvi.data.register_tensor_from_anndata(...)` | に構築 `setup_anndata` |
| セットアップを見る | `scvi.data.view_anndata_setup(adata)` | `scvi.model.SCVI.view_anndata_setup(adata)` |

### 0.xから1.xへの移行

``````text
# 旧(0.x) - DEPRECATED
import scvi
scvi.data.setup_anndata(adata, layer="counts", batch_key="batch")
model = scvi.model.SCVI(adata)

# 新規 (1.x) - 特許取得済
import scvi
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
model = scvi.model.SCVI(adata)
``````

### モデル仕様設定(1.x)

各モデルは独自のセットアップ方法を持っています。

``````text
# scVI
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")

# scANVI
scvi.model.SCANVI.setup_anndata(adata, layer="counts", batch_key="batch", labels_key="cell_type")

# totalVI
scvi.model.TOTALVI.setup_anndata(adata, layer="counts", protein_expression_obsm_key="protein")

# マルチVI(MuData を使用する)
scvi.model.MULTIVI.setup_mudata(mdata, rna_layer="counts", atac_layer="counts")

# PeakVI
scvi.model.PEAKVI.setup_anndata(adata, batch_key="batch")

# veloVI
scvi.external.VELOVI.setup_anndata(adata, spliced_layer="spliced", unspliced_layer="unspliced")
``````

### 最小バージョン要件

| パッケージ | 最小バージョン | 補足 |
|---------|-----------------|-------|
| scvi-tools | 1.0.0 | 現在の API に必要な |
| スキャンピー | 1.9.0 | HVG選択改善 |
| コンテンツ | 0.9.0 | MuData のサポートの改善 |
| トーチ | 2.0.0 | パフォーマンス改善 |
| ムダタ | 0.2.0 | マルチVI 必須 |
| スキャベロ | 0.2.5 | veloVIに必要な |

### お使いのバージョンをチェック

``````text
import scvi
import scanpy as sc
import anndata
import torch

print(f"scvi-tools: {scvi.__version__}")
print(f"scanpy: {sc.__version__}")
print(f"anndata: {anndata.__version__}")
print(f"torch: {torch.__version__}")

# 1.x API を使用した場合のチェック
if hasattr(scvi.model.SCVI, 'setup_anndata'):
    print("Using scvi-tools 1.x API")
else:
    print("WARNING: Using deprecated 0.x API - please upgrade")
``````

### 既知の互換性の問題

| 問題 | 欠陥のあるバージョン | 解決方法 |
|-------|-------------------|----------|
| `setup_anndata` 見つかりませんでした | スキャビツール &lt; 1.0 | 1.0+ へのアップグレード |
| MuData エラー | 泥田 &lt; 0.2 | `pip install mudata>=0.2.0` |
| CUDAバージョンの不一致 | どんなことでも | CUDA の PyTorch を再インストールする |
| numpy 2.0 の問題 | 2024年初期ビルド | `pip install numpy&lt;2.0` |

### スクヴィ・ツールのアップグレード

``````text
# 最新アップグレード
pip install --upgrade scvi-tools

# すべての依存関係をアップグレードする
pip install --upgrade scvi-tools scanpy anndata torch

# 問題がある場合、インストールをクリーンにして下さい
pip uninstall scvi-tools
pip cache purge
pip install scvi-tools
``````

## インストールのテスト

``````text
# サンプルデータによる迅速なテスト
import scvi
import scanpy as sc

# ロードテストデータセット
adata = scvi.data.heart_cell_atlas_subsampled()
print(f"Loaded test data: {adata.shape}")

# セットアップとモデルの作成(テストをクイック)
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="cell_source")
model = scvi.model.SCVI(adata, n_latent=10)
print("Model created successfully")

# クイックトレーニングテスト(1EPoch)
model.train(max_epochs=1)
print("Training works!")
``````

---

<details>
<summary>原文を開く</summary>

````text
# Environment Setup for scvi-tools

This reference covers installation and environment configuration for scvi-tools.

## Installation Options

### Option 1: Conda Environment (Recommended)

```bash
# Create environment with GPU support
conda create -n scvi-env python=3.10
conda activate scvi-env

# Install scvi-tools
pip install scvi-tools

# For GPU acceleration (recommended for large datasets)
pip install torch --index-url https://download.pytorch.org/whl/cu118

# Common dependencies
pip install scanpy leidenalg
```

### Option 2: Pip Only

```bash
# Create virtual environment
python -m venv scvi-env
source scvi-env/bin/activate  # Linux/Mac
# scvi-env\Scripts\activate   # Windows

# Install
pip install scvi-tools scanpy
```

### Option 3: With Spatial Analysis Support

```bash
conda create -n scvi-spatial python=3.10
conda activate scvi-spatial

pip install scvi-tools scanpy squidpy
```

### Option 4: With MuData Support (Multiome)

```bash
pip install scvi-tools mudata muon
```

## Verify Installation

```python
import scvi
import torch
import scanpy as sc

print(f"scvi-tools version: {scvi.__version__}")
print(f"scanpy version: {sc.__version__}")
print(f"PyTorch version: {torch.__version__}")
print(f"GPU available: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"GPU device: {torch.cuda.get_device_name(0)}")
    print(f"GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
```

## GPU Configuration

### Check CUDA Version

```bash
nvidia-smi
nvcc --version
```

### PyTorch CUDA Versions

| CUDA Version | PyTorch Install Command |
|--------------|------------------------|
| CUDA 11.8 | `pip install torch --index-url https://download.pytorch.org/whl/cu118` |
| CUDA 12.1 | `pip install torch --index-url https://download.pytorch.org/whl/cu121` |
| CPU only | `pip install torch --index-url https://download.pytorch.org/whl/cpu` |

### Memory Management

```python
import torch

# Clear GPU cache between models
torch.cuda.empty_cache()

# Monitor memory usage
print(f"Allocated: {torch.cuda.memory_allocated() / 1e9:.2f} GB")
print(f"Cached: {torch.cuda.memory_reserved() / 1e9:.2f} GB")
```

## Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| `CUDA out of memory` | GPU memory exhausted | Reduce batch_size, use smaller model |
| `No GPU detected` | CUDA not installed | Install CUDA toolkit matching PyTorch |
| `Version mismatch` | PyTorch/CUDA incompatibility | Reinstall PyTorch with correct CUDA version |
| `Import error scvi` | Missing dependencies | `pip install scvi-tools[all]` |

## Jupyter Setup

```bash
# Install Jupyter kernel
pip install ipykernel
python -m ipykernel install --user --name scvi-env --display-name "scvi-tools"

# For interactive plots
pip install matplotlib seaborn
```

## Recommended Package Versions

For reproducibility, pin versions:

```bash
pip install \
    scvi-tools>=1.0.0 \
    scanpy>=1.9.0 \
    anndata>=0.9.0 \
    torch>=2.0.0
```

## Version Compatibility Guide

### scvi-tools 1.x vs 0.x API Changes

The 1.x release introduced breaking changes. Key differences:

| Operation | 0.x API (deprecated) | 1.x API (current) |
|-----------|---------------------|-------------------|
| Setup data | `scvi.data.setup_anndata(adata, ...)` | `scvi.model.SCVI.setup_anndata(adata, ...)` |
| Register data | `scvi.data.register_tensor_from_anndata(...)` | Built into `setup_anndata` |
| View setup | `scvi.data.view_anndata_setup(adata)` | `scvi.model.SCVI.view_anndata_setup(adata)` |

### Migration from 0.x to 1.x

```python
# OLD (0.x) - DEPRECATED
import scvi
scvi.data.setup_anndata(adata, layer="counts", batch_key="batch")
model = scvi.model.SCVI(adata)

# NEW (1.x) - CURRENT
import scvi
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
model = scvi.model.SCVI(adata)
```

### Model-Specific Setup (1.x)

Each model has its own setup method:

```python
# scVI
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")

# scANVI
scvi.model.SCANVI.setup_anndata(adata, layer="counts", batch_key="batch", labels_key="cell_type")

# totalVI
scvi.model.TOTALVI.setup_anndata(adata, layer="counts", protein_expression_obsm_key="protein")

# MultiVI (uses MuData)
scvi.model.MULTIVI.setup_mudata(mdata, rna_layer="counts", atac_layer="counts")

# PeakVI
scvi.model.PEAKVI.setup_anndata(adata, batch_key="batch")

# veloVI
scvi.external.VELOVI.setup_anndata(adata, spliced_layer="spliced", unspliced_layer="unspliced")
```

### Minimum Version Requirements

| Package | Minimum Version | Notes |
|---------|-----------------|-------|
| scvi-tools | 1.0.0 | Required for current API |
| scanpy | 1.9.0 | HVG selection improvements |
| anndata | 0.9.0 | Improved MuData support |
| torch | 2.0.0 | Performance improvements |
| mudata | 0.2.0 | Required for MultiVI |
| scvelo | 0.2.5 | Required for veloVI |

### Check Your Versions

```python
import scvi
import scanpy as sc
import anndata
import torch

print(f"scvi-tools: {scvi.__version__}")
print(f"scanpy: {sc.__version__}")
print(f"anndata: {anndata.__version__}")
print(f"torch: {torch.__version__}")

# Check if using 1.x API
if hasattr(scvi.model.SCVI, 'setup_anndata'):
    print("Using scvi-tools 1.x API")
else:
    print("WARNING: Using deprecated 0.x API - please upgrade")
```

### Known Compatibility Issues

| Issue | Affected Versions | Solution |
|-------|-------------------|----------|
| `setup_anndata` not found | scvi-tools < 1.0 | Upgrade to 1.0+ |
| MuData errors | mudata < 0.2 | `pip install mudata>=0.2.0` |
| CUDA version mismatch | Any | Reinstall PyTorch for your CUDA |
| numpy 2.0 issues | Early 2024 builds | `pip install numpy<2.0` |

### Upgrading scvi-tools

```bash
# Upgrade to latest
pip install --upgrade scvi-tools

# Upgrade all dependencies
pip install --upgrade scvi-tools scanpy anndata torch

# If you have issues, clean install
pip uninstall scvi-tools
pip cache purge
pip install scvi-tools
```

## Testing Installation

```python
# Quick test with sample data
import scvi
import scanpy as sc

# Load test dataset
adata = scvi.data.heart_cell_atlas_subsampled()
print(f"Loaded test data: {adata.shape}")

# Setup and create model (quick test)
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="cell_source")
model = scvi.model.SCVI(adata, n_latent=10)
print("Model created successfully")

# Quick training test (1 epoch)
model.train(max_epochs=1)
print("Training works!")
```
````

</details>
