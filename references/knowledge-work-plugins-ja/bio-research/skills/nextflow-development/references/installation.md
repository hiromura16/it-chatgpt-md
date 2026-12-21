# インストール

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/installation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/installation.md`

# インストール

## コンテンツ
- クイックインストール
- Docker のセットアップ
- 単一性の設定(HPC)
- nfコアツール(オプション)
- インストールを検証
- 共通の問題

## クイックインストール

``````text
# ネクストフロー
curl -s https://get.nextflow.io | bash
mv nextflow ~/bin/
export PATH="$HOME/bin:$PATH"

# 検証
nextflow -version
java -version  # 要求して下さい 11+
``````

## Docker のセットアップ

### リリース
``````text
sudo apt-get update && sudo apt-get install docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
# ログアウトして、バックアップ
``````

### macOS
Docker デスクトップをダウンロード: https://docker.com/products/docker-desktop

### 検証
``````text
docker run hello-world
``````

## 単一性の設定(HPC)

``````text
# Ubuntu/Debian
sudo apt-get install singularity-container

# またはコンダビア
conda install -c conda-forge singularity
``````

### キャッシュの設定
``````text
export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"
mkdir -p $NXF_SINGULARITY_CACHEDIR
echo 'export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"' >> ~/.bashrc
``````

## nfコアツール(オプション)

``````text
pip install nf-core
``````

便利なコマンド:
``````text
nf-core list                    # 利用可能なパイプライン
nf-core launch rnaseq           # インタラクティブパラメータ選択
nf-core download rnaseq -r 3.14.0  # オフラインでの使用のためのダウンロード
``````

## インストールを検証

``````text
nextflow run nf-core/demo -profile test,docker --outdir test_demo
ls test_demo/
``````

## 共通の問題

**Java バージョンが間違っている:**
``````text
export JAVA_HOME=/path/to/java11
``````

**ドッカー権限は拒否されました:**
``````text
sudo usermod -aG docker $USER
# ログアウトして、バックアップ
``````

**次流が見つかりません:**
``````text
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
``````

---

<details>
<summary>原文を開く</summary>

````text
# Installation

## Contents
- [Quick install](#quick-install)
- [Docker setup](#docker-setup)
- [Singularity setup (HPC)](#singularity-setup-hpc)
- [nf-core tools (optional)](#nf-core-tools-optional)
- [Verify installation](#verify-installation)
- [Common issues](#common-issues)

## Quick install

```bash
# Nextflow
curl -s https://get.nextflow.io | bash
mv nextflow ~/bin/
export PATH="$HOME/bin:$PATH"

# Verify
nextflow -version
java -version  # Requires 11+
```

## Docker setup

### Linux
```bash
sudo apt-get update && sudo apt-get install docker.io
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
# Log out and back in
```

### macOS
Download Docker Desktop: https://docker.com/products/docker-desktop

### Verify
```bash
docker run hello-world
```

## Singularity setup (HPC)

```bash
# Ubuntu/Debian
sudo apt-get install singularity-container

# Or via conda
conda install -c conda-forge singularity
```

### Configure cache
```bash
export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"
mkdir -p $NXF_SINGULARITY_CACHEDIR
echo 'export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"' >> ~/.bashrc
```

## nf-core tools (optional)

```bash
pip install nf-core
```

Useful commands:
```bash
nf-core list                    # Available pipelines
nf-core launch rnaseq           # Interactive parameter selection
nf-core download rnaseq -r 3.14.0  # Download for offline use
```

## Verify installation

```bash
nextflow run nf-core/demo -profile test,docker --outdir test_demo
ls test_demo/
```

## Common issues

**Java version wrong:**
```bash
export JAVA_HOME=/path/to/java11
```

**Docker permission denied:**
```bash
sudo usermod -aG docker $USER
# Log out and back in
```

**Nextflow not found:**
```bash
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```
````

</details>
