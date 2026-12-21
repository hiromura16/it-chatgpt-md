# 問題への対処

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/references/troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/references/troubleshooting.md`

# 問題への対処

一般的なnfコアパイプラインの問題の迅速な修正。

## コンテンツ
- 出口コード
- HPC/Singularity の問題
- パイプラインの失敗
- RNA-seq の特定
- サークの特定
- ATAC-seq の特定
- 資源管理
- サポートの利用

## 出口コード

リソースの問題を示す共通の出口コード([nf-core ドキュメント](https://nf-co.re/docs/usage/troubleshooting/crash_halfway)ごとに):

| コード | 原因 | 修正方法 |
|------|-------|-----|
| 137 | メモリの外 | `--max_memory '32.GB'` または `'64.GB'` WGS の |
| 143 | メモリの外 | `--max_memory '32.GB'` または `'64.GB'` WGS の |
| 104, 134, 139, 247 | メモリの外 | 増加 `--max_memory` |
| 1 | 一般的なエラー | チェック `.nextflow.log` 詳しくは |

ほとんどのパイプラインは、2x と自動再試行し、失敗する前に 3x リソースを処理します。

## HPC/Singularity の問題

### シンギュラリティキャッシュの問題
``````text
export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"
mkdir -p $NXF_SINGULARITY_CACHEDIR
``````

### Docker ではなく Singularity を使用する
Docker なしで HPC システムで、Singularity を使用します:
``````text
nextflow run nf-core/<pipeline> -profile singularity ...
``````

> **注意:** : 基本的な環境設定(Docker、Nextflow、Javaインストール)については、SKILL.mdのステップ1でインライン指示を参照してください。

## パイプラインの失敗

### 容器の引き失敗
- ネットワーク接続をチェック
- 試してみる: `-profile singularity` 代わりに Docker
- オフラインの場合: `nf-core download &lt;pipeline> -r &lt;version>`

### 「こんなファイルがない」エラー
- サンプルシートで**絶対パス**を使用する
- ファイルが存在していることを確認します。 `ls /path/to/file`

### 作業しない履歴
``````text
# 作業ディレクトリが存在することを確認します
ls -la work/

# 強制クリーンリスタート(キャッシュをロス)
rm -rf work/ .nextflow*
nextflow run nf-core/<pipeline> ...
``````

## RNA-seq の特定

### STAR インデックスが失敗する
- メモリの増加: `--max_memory '64.GB'`
- または事前に構築されたものを提供する: `--star_index /path/to/star/`

### 低い直線率
- ゲノムが種にマッチすることを確認する
- アダプターの汚染のためのFastQCを点検して下さい
- 異なるアライナを試す: `--aligner hisat2`

### 強度検出が失敗します
- 明示的に指定する: `--strandedness reverse`
- 共通値: `forward` , `reverse` , `unstranded`

## サークの特定

### BQSR が失敗する
- ゲノムの既知のサイトをチェック
- 標準外参照をスキップする: `--skip_bqsr`

### Mutect2 は変種しません
- 腫瘍/正常ペアリングを検証する
- サンプルシートをチェック `status` カラム: 0=normal、1=tumor

### WGSのメモリ不足
``````text
--max_memory '128.GB' --max_cpus 16
``````

### DeepVariant GPUの問題
- NVIDIA Docker ランタイムの設定
- CPUモード(遅い)を使うか、または

## ATAC-seq の特定

### 低いFRiPのスコア
- ライブラリの複雑性をチェックする `plotFingerprint/`
- 転写を上回る5月

### 少数のピークと呼ばれる
- 低いしきい値: `--macs_qvalue 0.1`
- 広いピークを使用してください。 `--narrow_peak false`

### 高い重複
- 低い入力サンプルのための正常な
- デフォルトでパイプラインを削除
- より深いシーケンシングを検討する

## 資源管理

### リソースの制限を設定する
``````text
--max_cpus 8 --max_memory '32.GB' --max_time '24.h'
``````

### 利用可能なリソースをチェックする
``````text
# CPUs
nproc

# メモリ
free -h

# ディスク
df -h .
``````

## サポートの利用

1. エラー詳細については、`.nextflow.log`をチェックしてください。
2. nf-core Slack を検索: https://nf-co.re/join
3. GitHubで公開する: https://github.com/nf-core/&lt;pipeline >/issues

---

<details>
<summary>原文を開く</summary>

````text
# Troubleshooting

Quick fixes for common nf-core pipeline issues.

## Contents
- [Exit Codes](#exit-codes)
- [HPC/Singularity Issues](#hpcsingularity-issues)
- [Pipeline Failures](#pipeline-failures)
- [RNA-seq Specific](#rna-seq-specific)
- [Sarek Specific](#sarek-specific)
- [ATAC-seq Specific](#atac-seq-specific)
- [Resource Management](#resource-management)
- [Getting Help](#getting-help)

## Exit Codes

Common exit codes indicating resource issues (per [nf-core docs](https://nf-co.re/docs/usage/troubleshooting/crash_halfway)):

| Code | Cause | Fix |
|------|-------|-----|
| 137 | Out of memory | `--max_memory '32.GB'` or `'64.GB'` for WGS |
| 143 | Out of memory | `--max_memory '32.GB'` or `'64.GB'` for WGS |
| 104, 134, 139, 247 | Out of memory | Increase `--max_memory` |
| 1 | General error | Check `.nextflow.log` for details |

Most pipelines auto-retry with 2x then 3x resources before failing.

## HPC/Singularity Issues

### Singularity cache issues
```bash
export NXF_SINGULARITY_CACHEDIR="$HOME/.singularity/cache"
mkdir -p $NXF_SINGULARITY_CACHEDIR
```

### Using Singularity instead of Docker
On HPC systems without Docker, use Singularity:
```bash
nextflow run nf-core/<pipeline> -profile singularity ...
```

> **Note**: For basic environment setup (Docker, Nextflow, Java installation), see the inline instructions in Step 1 of SKILL.md.

## Pipeline Failures

### Container pull failed
- Check network connectivity
- Try: `-profile singularity` instead of docker
- For offline: `nf-core download <pipeline> -r <version>`

### "No such file" errors
- Use **absolute paths** in samplesheet
- Verify files exist: `ls /path/to/file`

### Resume not working
```bash
# Check work directory exists
ls -la work/

# Force clean restart (loses cache)
rm -rf work/ .nextflow*
nextflow run nf-core/<pipeline> ...
```

## RNA-seq Specific

### STAR index fails
- Increase memory: `--max_memory '64.GB'`
- Or provide pre-built: `--star_index /path/to/star/`

### Low alignment rate
- Verify genome matches species
- Check FastQC for adapter contamination
- Try different aligner: `--aligner hisat2`

### Strandedness detection fails
- Specify explicitly: `--strandedness reverse`
- Common values: `forward`, `reverse`, `unstranded`

## Sarek Specific

### BQSR fails
- Check known sites for genome
- Skip for non-standard references: `--skip_bqsr`

### Mutect2 no variants
- Verify tumor/normal pairing
- Check samplesheet `status` column: 0=normal, 1=tumor

### Out of memory for WGS
```bash
--max_memory '128.GB' --max_cpus 16
```

### DeepVariant GPU issues
- Ensure NVIDIA Docker runtime configured
- Or use CPU mode (slower)

## ATAC-seq Specific

### Low FRiP score
- Check library complexity in `plotFingerprint/`
- May indicate over-transposition

### Few peaks called
- Lower threshold: `--macs_qvalue 0.1`
- Use broad peaks: `--narrow_peak false`

### High duplicates
- Normal for low-input samples
- Pipeline removes by default
- Consider deeper sequencing

## Resource Management

### Set resource limits
```bash
--max_cpus 8 --max_memory '32.GB' --max_time '24.h'
```

### Check available resources
```bash
# CPUs
nproc

# Memory
free -h

# Disk
df -h .
```

## Getting Help

1. Check `.nextflow.log` for error details
2. Search nf-core Slack: https://nf-co.re/join
3. Open issue on GitHub: https://github.com/nf-core/<pipeline>/issues
````

</details>
