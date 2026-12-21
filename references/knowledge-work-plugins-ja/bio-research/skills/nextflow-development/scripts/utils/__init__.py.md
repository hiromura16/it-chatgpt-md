# Pythonの処理　__init__.py

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/utils/__init__.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/utils/__init__.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `2行`　nfコアパイプラインの展開のためのユーティリティモジュール。
- `5行`　ncbi_utils : NCBI/GEO/SRA データ取得とユーティリティのダウンロード
- `6行`　file_discovery : FASTQ、BAM、CRAMファイル
- `7行`　sample_inference : 抽出サンプル情報、腫瘍/正常を検出する
- `8行`　バリデータ: 書いている前にサンプルシートを検証
- `11行`　GEO/SRAデータ取得用NCBIユーティリティ
- `28行`　ファイル検出ユーティリティ
- `31行`　サンプル推論ユーティリティ
- `39行`　検証ユーティリティ

---

## 原文

````text
"""
Utility modules for nf-core pipeline deployment.

Modules:
    ncbi_utils: NCBI/GEO/SRA data fetching and download utilities
    file_discovery: Find FASTQ, BAM, and CRAM files
    sample_inference: Extract sample info, detect tumor/normal
    validators: Validate samplesheets before writing
"""

# NCBI utilities for GEO/SRA data acquisition
from .ncbi_utils import (
    check_network_access,
    fetch_geo_metadata,
    fetch_sra_study_accession,
    fetch_sra_run_info,
    fetch_sra_run_info_detailed,
    fetch_bioproject_from_geo,
    fetch_ena_fastq_urls,
    download_file,
    fetch_pubmed_metadata,
    format_file_size,
    estimate_download_size,
    group_samples_by_type,
    format_sample_groups_table,
)

# File discovery utilities
from .file_discovery import discover_files, FileInfo, count_files_by_type

# Sample inference utilities
from .sample_inference import (
    extract_sample_info,
    infer_tumor_normal_status,
    match_read_pairs,
    extract_replicate_number
)

# Validation utilities
from .validators import validate_samplesheet, ValidationResult

__all__ = [
    # ncbi_utils
    'check_network_access',
    'fetch_geo_metadata',
    'fetch_sra_study_accession',
    'fetch_sra_run_info',
    'fetch_sra_run_info_detailed',
    'fetch_bioproject_from_geo',
    'fetch_ena_fastq_urls',
    'download_file',
    'fetch_pubmed_metadata',
    'format_file_size',
    'estimate_download_size',
    'group_samples_by_type',
    'format_sample_groups_table',
    # file_discovery
    'discover_files',
    'FileInfo',
    'count_files_by_type',
    # sample_inference
    'extract_sample_info',
    'infer_tumor_normal_status',
    'match_read_pairs',
    'extract_replicate_number',
    # validators
    'validate_samplesheet',
    'ValidationResult',
]
````
