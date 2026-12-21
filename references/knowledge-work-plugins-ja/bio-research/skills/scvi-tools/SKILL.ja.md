# scvi-toolsで解析する

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/scvi-tools/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/scvi-tools/SKILL.md`

## 定義情報

- 登録名　`scvi-tools`
- 用途　単一セル解析のスクビツールを用いたディープラーニング ユーザーは、(1)データ統合とscvi / scanviによるバッチ補正を必要とするときにこのスキルを使用する必要があります。, (2) PeakVIでATAC-seq分析, (3) CITE-seq多項目解析, (4) マルチVIを用いたマルチオムRNA + ATAC解析, (5) DestVIとの空間的トランスクリプト論の解体, (6) ラベル転送と参考マッピング, (7) velo,VIとRNA速度 または (8) ディープラーニングベースの単一セルメソッド。 トリガーには、scVI、scavi、TotalVI、 PeakVI、MultiVI、DestVI、veloVI、sysVI、scArches、バリエーションオートエンコーダ、VAE、バッチ補正、データ統合、マルチモーダル、CITE-seq、マルチオム、参照マッピング、レイトンスペースが含まれます。


# ディープラーニングスキルを習得するスクラブツール

単一セルゲノムにおける確率モデルの主軸であるスバイツールを用いたディープラーニングベースの単細胞解析のための指導を行ないます。

## 使い方のスキル

1. 下のモデル/ワークフローテーブルから適切なワークフローを特定
2. 対応する参照ファイルを詳細ステップとコードを読み込む
3. 共通コードを書き換えることを避けるために `scripts/`のスクリプトを使用する
4. インストールやGPUの問題については、 `references/environment_setup.md` を参照してください。
5. デバッグ用、相談用 `references/troubleshooting.md`

## このスキルを使う場面

- スクヴィ・ツール、scVI、scancvi、または関連するモデルが記載されている場合
- ディープラーニングベースのバッチ修正や統合が必要な場合
- 多品種データ(CITE-seq、multiome)を扱う場合
- 参照マッピングやラベル転送が必要な場合
- ATAC-seq または空間トランスクリプトデータを解析するとき
- 単一セルデータの潜在表現を学習するとき

## モデル選定ガイド

| データ型 | 仕様 | 第一次使用事例 |
|-----------|-------|------------------|
| スクRNA-seq | **scVI** | 監視されていない統合、DEのインピーテーション |
| ラベル:scRNA-seq + | **scANVI** | ラベル転送、半指示された統合 |
| CITE-seq(RNA+タンパク質) | **totalVI** | 多品種統合、タンパク質の消毒 |
| カタチ | **PeakVI** | クロマチンのアクセシビリティの分析 |
| マルチオム(RNA+ATAC) | **MultiVI** | 共同死亡率分析 |
| 空間+scRNA参照 | **DestVI** | 細胞型変形 |
| RNA速度 | **veloVI** | トランスクリプション動的 |
| クロステクノロジー | **sysVI** | システムレベルのバッチ補正 |

## ワークフロー参照ファイル

| 作業の流れ | 参照ファイル | 説明 |
|----------|---------------|-------------|
| 環境設定 | `references/environment_setup.md` | インストール、GPU、バージョン情報 |
| データの準備 | `references/data_preparation.md` | 任意のモデルのデータのフォーマット |
| ScRNAの統合 | `references/scrna_integration.md` | scVI/scANVI バッチ補正 |
| ATAC-seq分析 | `references/atac_peakvi.md` | アクセシビリティのための PeakVI |
| CITE-seq分析 | `references/citeseq_totalvi.md` | タンパク質+RNAの合計VI |
| 多項分析 | `references/multiome_multivi.md` | RNA+ATAC用マルチVI |
| 空間の変容 | `references/spatial_deconvolution.md` | DestVI空間解析 |
| ラベル転送 | `references/label_transfer.md` | リファレンスマッピング |
| スカレースマッピング | `references/scarches_mapping.md` | Query-to-referenceマッピング |
| バッチ修正 | `references/batch_correction_sysvi.md` | 高度なバッチ方法 |
| RNAの速度 | `references/rna_velocity_velovi.md` | veloVI ダイナミクス |
| 問題への対処 | `references/troubleshooting.md` | 共通の問題とソリューション |

## CLIスクリプト

一般的なワークフロー用のモジュールスクリプト。必要に応じて一緒にチェーンしたり変更したりできます。

### パイプラインスクリプト

| スクリプト | 目的 | 使い方 |
|--------|---------|-------|
| `prepare_data.py` | QCのフィルター、HVGの選択 | `python scripts/prepare_data.py raw.h5ad prepared.h5ad --batch-key batch` |
| `train_model.py` | 任意のスクラブツールモデルをトレイン | `python scripts/train_model.py prepared.h5ad results/ --model scvi` |
| `cluster_embed.py` | Neighbors, UMAP, Leiden | `python scripts/cluster_embed.py adata.h5ad results/` |
| `differential_expression.py` | DE解析 | `python scripts/differential_expression.py model/ adata.h5ad de.csv --groupby leiden` |
| `transfer_labels.py` | ラベルの転送とscancvi | `python scripts/transfer_labels.py ref_model/ query.h5ad results/` |
| `integrate_datasets.py` | マルチデータセットの統合 | `python scripts/integrate_datasets.py results/ data1.h5ad data2.h5ad` |
| `validate_adata.py` | データ互換性をチェック | `python scripts/validate_adata.py data.h5ad --batch-key batch` |

### ワークフロー例

``````text
# 1. 入力データを検証
python scripts/validate_adata.py raw.h5ad --batch-key batch --suggest

# 2. データを準備(QC、HVG選択)
python scripts/prepare_data.py raw.h5ad prepared.h5ad --batch-key batch --n-hvgs 2000

# 3. 鉄道模型
python scripts/train_model.py prepared.h5ad results/ --model scvi --batch-key batch

# 4. クラスタと視覚化
python scripts/cluster_embed.py results/adata_trained.h5ad results/ --resolution 0.8

# 5. 差分表現
python scripts/differential_expression.py results/model results/adata_clustered.h5ad results/de.csv --groupby leiden
``````

### Pythonユーティリティ

`scripts/model_utils.py` は、カスタムワークフローのインポート可能な機能を提供します。

| 機能: | 目的 |
|----------|---------|
| `prepare_adata()` | データの準備(QC、HVGの層の組み立て) |
| `train_scvi()` | 列車のscviまたはscancvi |
| `evaluate_integration()` | 統合メトリックの計算 |
| `get_marker_genes()` | エキス DEマーカー |
| `save_results()` | モデル、データ、プロットを保存 |
| `auto_select_model()` | 最高のモデルを提案 |
| `quick_clustering()` | 近隣 + UMAP + レイデン |

## 重要な要件

1. **必要な未加工計算** : 整数データを必要とするスクビツールモデル
``````text
   adata.layers["counts"] = adata.X.copy()  # 正規化の前に
   scvi.model.SCVI.setup_anndata(adata, layer="counts")
``````

2. **HVG 選択** : 2000-4000 の高変数遺伝子を使用する
``````text
   sc.pp.highly_variable_genes(adata, n_top_genes=2000, batch_key="batch", layer="counts", flavor="seurat_v3")
   adata = adata[:, adata.var['highly_variable']].copy()
``````

3. **バッチ情報** : 統合のために batch_key を指定
``````text
   scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
``````

## クイック意思決定ツリー

``````text
sRNA-seqデータを統合する必要がありますか?
├── セル型ラベルはありますか? → scavi (references/ label_transfer.md )
└──ラベルなし? → scVI (references/ scrna_integration.md )

複数のモジュールデータがありますか?
├── CITE-seq(RNA+タンパク質)? → TotalVI (references/ citeseq_totalvi.md )
├── 多重化(RNA + ATAC)? → マルチVI (references/ multiome_multivi.md )
└──スカタC-seqだけ? → PeakVI (参考文献/ atac_peakvi.md)

空間データはありますか?
└── セル型変形が必要? → DestVI (references/ spatial_deconvolution.md )

事前に参照モデルを準備してみませんか?
└── 参照先のマップクエリー → scArches (references/ scarches_mapping.md )

RNA速度が必要ですか?
└── veloVI (参考文献/ rna_velocity_velovi.md )

強力なクロステクノロジーのバッチ効果?
└── sysVI (参考文献/ batch_correction_sysvi.md )
``````

## 主要リソース

- [ドキュメントのスクレイツール](https://docs.scvi-tools.org/)
- [チュートリアル](https://docs.scvi-tools.org/en/stable/tutorials/index.html)
- [モデルハブ](https://huggingface.co/scvi-tools)
- [GitHub の問題](https://github.com/scverse/scvi-tools/issues)

---

<details>
<summary>原文を開く</summary>

````text
---
name: scvi-tools
description: Deep learning for single-cell analysis using scvi-tools. This skill should be used when users need (1) data integration and batch correction with scVI/scANVI, (2) ATAC-seq analysis with PeakVI, (3) CITE-seq multi-modal analysis with totalVI, (4) multiome RNA+ATAC analysis with MultiVI, (5) spatial transcriptomics deconvolution with DestVI, (6) label transfer and reference mapping with scANVI/scArches, (7) RNA velocity with veloVI, or (8) any deep learning-based single-cell method. Triggers include mentions of scVI, scANVI, totalVI, PeakVI, MultiVI, DestVI, veloVI, sysVI, scArches, variational autoencoder, VAE, batch correction, data integration, multi-modal, CITE-seq, multiome, reference mapping, latent space.
---

# scvi-tools Deep Learning Skill

This skill provides guidance for deep learning-based single-cell analysis using scvi-tools, the leading framework for probabilistic models in single-cell genomics.

## How to Use This Skill

1. Identify the appropriate workflow from the model/workflow tables below
2. Read the corresponding reference file for detailed steps and code
3. Use scripts in `scripts/` to avoid rewriting common code
4. For installation or GPU issues, consult `references/environment_setup.md`
5. For debugging, consult `references/troubleshooting.md`

## When to Use This Skill

- When scvi-tools, scVI, scANVI, or related models are mentioned
- When deep learning-based batch correction or integration is needed
- When working with multi-modal data (CITE-seq, multiome)
- When reference mapping or label transfer is required
- When analyzing ATAC-seq or spatial transcriptomics data
- When learning latent representations of single-cell data

## Model Selection Guide

| Data Type | Model | Primary Use Case |
|-----------|-------|------------------|
| scRNA-seq | **scVI** | Unsupervised integration, DE, imputation |
| scRNA-seq + labels | **scANVI** | Label transfer, semi-supervised integration |
| CITE-seq (RNA+protein) | **totalVI** | Multi-modal integration, protein denoising |
| scATAC-seq | **PeakVI** | Chromatin accessibility analysis |
| Multiome (RNA+ATAC) | **MultiVI** | Joint modality analysis |
| Spatial + scRNA reference | **DestVI** | Cell type deconvolution |
| RNA velocity | **veloVI** | Transcriptional dynamics |
| Cross-technology | **sysVI** | System-level batch correction |

## Workflow Reference Files

| Workflow | Reference File | Description |
|----------|---------------|-------------|
| Environment Setup | `references/environment_setup.md` | Installation, GPU, version info |
| Data Preparation | `references/data_preparation.md` | Formatting data for any model |
| scRNA Integration | `references/scrna_integration.md` | scVI/scANVI batch correction |
| ATAC-seq Analysis | `references/atac_peakvi.md` | PeakVI for accessibility |
| CITE-seq Analysis | `references/citeseq_totalvi.md` | totalVI for protein+RNA |
| Multiome Analysis | `references/multiome_multivi.md` | MultiVI for RNA+ATAC |
| Spatial Deconvolution | `references/spatial_deconvolution.md` | DestVI spatial analysis |
| Label Transfer | `references/label_transfer.md` | scANVI reference mapping |
| scArches Mapping | `references/scarches_mapping.md` | Query-to-reference mapping |
| Batch Correction | `references/batch_correction_sysvi.md` | Advanced batch methods |
| RNA Velocity | `references/rna_velocity_velovi.md` | veloVI dynamics |
| Troubleshooting | `references/troubleshooting.md` | Common issues and solutions |

## CLI Scripts

Modular scripts for common workflows. Chain together or modify as needed.

### Pipeline Scripts

| Script | Purpose | Usage |
|--------|---------|-------|
| `prepare_data.py` | QC, filter, HVG selection | `python scripts/prepare_data.py raw.h5ad prepared.h5ad --batch-key batch` |
| `train_model.py` | Train any scvi-tools model | `python scripts/train_model.py prepared.h5ad results/ --model scvi` |
| `cluster_embed.py` | Neighbors, UMAP, Leiden | `python scripts/cluster_embed.py adata.h5ad results/` |
| `differential_expression.py` | DE analysis | `python scripts/differential_expression.py model/ adata.h5ad de.csv --groupby leiden` |
| `transfer_labels.py` | Label transfer with scANVI | `python scripts/transfer_labels.py ref_model/ query.h5ad results/` |
| `integrate_datasets.py` | Multi-dataset integration | `python scripts/integrate_datasets.py results/ data1.h5ad data2.h5ad` |
| `validate_adata.py` | Check data compatibility | `python scripts/validate_adata.py data.h5ad --batch-key batch` |

### Example Workflow

```bash
# 1. Validate input data
python scripts/validate_adata.py raw.h5ad --batch-key batch --suggest

# 2. Prepare data (QC, HVG selection)
python scripts/prepare_data.py raw.h5ad prepared.h5ad --batch-key batch --n-hvgs 2000

# 3. Train model
python scripts/train_model.py prepared.h5ad results/ --model scvi --batch-key batch

# 4. Cluster and visualize
python scripts/cluster_embed.py results/adata_trained.h5ad results/ --resolution 0.8

# 5. Differential expression
python scripts/differential_expression.py results/model results/adata_clustered.h5ad results/de.csv --groupby leiden
```

### Python Utilities

The `scripts/model_utils.py` provides importable functions for custom workflows:

| Function | Purpose |
|----------|---------|
| `prepare_adata()` | Data preparation (QC, HVG, layer setup) |
| `train_scvi()` | Train scVI or scANVI |
| `evaluate_integration()` | Compute integration metrics |
| `get_marker_genes()` | Extract DE markers |
| `save_results()` | Save model, data, plots |
| `auto_select_model()` | Suggest best model |
| `quick_clustering()` | Neighbors + UMAP + Leiden |

## Critical Requirements

1. **Raw counts required**: scvi-tools models require integer count data
   ```python
   adata.layers["counts"] = adata.X.copy()  # Before normalization
   scvi.model.SCVI.setup_anndata(adata, layer="counts")
   ```

2. **HVG selection**: Use 2000-4000 highly variable genes
   ```python
   sc.pp.highly_variable_genes(adata, n_top_genes=2000, batch_key="batch", layer="counts", flavor="seurat_v3")
   adata = adata[:, adata.var['highly_variable']].copy()
   ```

3. **Batch information**: Specify batch_key for integration
   ```python
   scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="batch")
   ```

## Quick Decision Tree

```
Need to integrate scRNA-seq data?
├── Have cell type labels? → scANVI (references/label_transfer.md)
└── No labels? → scVI (references/scrna_integration.md)

Have multi-modal data?
├── CITE-seq (RNA + protein)? → totalVI (references/citeseq_totalvi.md)
├── Multiome (RNA + ATAC)? → MultiVI (references/multiome_multivi.md)
└── scATAC-seq only? → PeakVI (references/atac_peakvi.md)

Have spatial data?
└── Need cell type deconvolution? → DestVI (references/spatial_deconvolution.md)

Have pre-trained reference model?
└── Map query to reference? → scArches (references/scarches_mapping.md)

Need RNA velocity?
└── veloVI (references/rna_velocity_velovi.md)

Strong cross-technology batch effects?
└── sysVI (references/batch_correction_sysvi.md)
```

## Key Resources

- [scvi-tools Documentation](https://docs.scvi-tools.org/)
- [scvi-tools Tutorials](https://docs.scvi-tools.org/en/stable/tutorials/index.html)
- [Model Hub](https://huggingface.co/scvi-tools)
- [GitHub Issues](https://github.com/scverse/scvi-tools/issues)
````

</details>
