# Pythonの処理　sample_inference.py

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/utils/sample_inference.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/utils/sample_inference.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `2行`　ファイル名とメタデータがファイル名から不本化されます。
- `4行`　サンプル情報を抽出し、腫瘍/異常状態を検知するモジュールです。
- `5行`　R1/R2 はファイル名のシーケンスからペアを読みます。
- `13行`　R1/R2 パターンを優先スコアで (より高く = 自信が増)
- `15行`　(r'_R1_\d{3}'、10), # _R1_001 (イリューミナ標準)
- `24行`　(r'_R2_\d{3}'、10), # _R2_001 (イリューミナ標準)
- `32行`　腫瘍/正常なキーワード
- `58行`　レーンパターン
- `61行`　患者様/サンプル抽出パターン
- `65行`　r'^(TCGA-\w+-\w+)', # TCGA フォーマット
- `69行`　パターンを複製する
- `73行`　r'[_.]R(\d+)[_.]', # _R1_ (ただし、読み物は R1/R2 ではありません!)
- `74行`　r' [-_]（\d+) $', # sample_1 (最後のリゾート)
- `80行`　filepath からサンプルメタデータを抽出します。
- `83行`　filepath: ファイルのシーケンシングへのパス
- `86行`　ダイク:サンプル、患者、車線(検出可能の場合)
- `90行`　拡張子を取除く
- `99行`　エキスレーン
- `101行`　info['lane'] = f "L{ lane_match.group (1)}" の場合、 lane_match それ以外の "L001"
- `103行`　茎からレーンを外します
- `106行`　R1/R2 インジケーターと、後からすべてを削除します。
- `110行`　トレイル/マルチプルアンダースコアとドットをクリーンアップ
- `114行`　患者IDを抽出する
- `121行`　サンプルはきれいにされた茎です
- `122行`　'sample' の一覧 clean_stem 場合 clean_stem ファイル名.split('.')[0]
- `124行`　抽出されていない場合、サンプルへのデフォルト患者
- `125行`　'patient' が情報にない場合:
- `133行`　腫瘍1または正常(0)のサンプル名からの状態を誘導します。
- `136行`　sample_name : サンプル識別子
- `139行`　1 腫瘍の場合 0 普通の場合は、決定できない場合は None
- `143行`　腫瘍インジケーターをチェック
- `148行`　通常のインジケータをチェック
- `158行`　サンプル名から番号を再現する抽出。
- `161行`　sample_name : サンプル識別子
- `164行`　見つけたと、番号を複製する それ以外の場合は、
- `177行`　「「最もマッチしたパターンスコアを手に入れる」」
- `186行`　「関連ファイルをグループ化するための鍵を生成」
- `191行`　マルチレーンのサンプルのキーにレーンを同梱
- `192行`　レーンの場合 != "L001":
- `199行`　マッチ R1/R2 は、スコアパターンマッチングでペアを読みます。
- `202行`　ファイル名: FileInfoオブジェクトのリスト(file_discoveryから)
- `205行`　マッピング sample_key を {'r1': パス, 'r2': パス, 'info': dict}
- `207行`　ファイルを分類する
- `212行`　filename = file.name が hasattr(file, 'name') の場合には、os.path.basename(str(file)) 以外の os.path.basename です。
- `213行`　filepath = file.path が hasattr(file, 'path') で他の str(file) の場合
- `223行`　明確な表示器は-R1を仮定しません(単一端か標準外の名前をなすこと)
- `226行`　サンプルキーを一致させることでペアをビルドする
- `229行`　R1ファイルを最初に処理する
- `242行`　同じサンプルのための複数のR1ファイル(問題はありません)
- `253行`　R2 マッチングなし R1
- `266行`　患者様をサンプル名からグループ化します。
- `268行`　一般的な接頭辞パターンを分かち合うグループサンプル。
- `271行`　sample_names : サンプル識別子のリスト
- `274行`　ダイクマッピング sample_name へ patient_id
- `279行`　患者様パターンを見つけるようにしてください
- `287行`　デフォルト:各サンプルは独自の患者です

---

## 原文

````text
"""
Sample name and metadata inference from filenames.

This module extracts sample information, detects tumor/normal status,
and matches R1/R2 read pairs from sequencing file names.
"""

import os
import re
from typing import Dict, List, Optional, Tuple


# R1/R2 patterns with priority scores (higher = more confident)
R1_PATTERNS = [
    (r'_R1_\d{3}', 10),      # _R1_001 (Illumina standard)
    (r'_R1[_.]', 8),         # _R1. or _R1_
    (r'\.R1[_.]', 8),        # .R1. or .R1_
    (r'_1[_.]', 5),          # _1. or _1_
    (r'_R1\.f', 6),          # _R1.fastq
    (r'_1\.f', 4),           # _1.fastq
]

R2_PATTERNS = [
    (r'_R2_\d{3}', 10),      # _R2_001 (Illumina standard)
    (r'_R2[_.]', 8),         # _R2. or _R2_
    (r'\.R2[_.]', 8),        # .R2. or .R2_
    (r'_2[_.]', 5),          # _2. or _2_
    (r'_R2\.f', 6),          # _R2.fastq
    (r'_2\.f', 4),           # _2.fastq
]

# Tumor/normal keywords
TUMOR_KEYWORDS = [
    r'\btumou?r\b',
    r'\bmetastasis\b',
    r'\bmet\b',
    r'\bprimary\b',
    r'\bcancer\b',
    r'\bmalignant\b',
    r'[-_]T[-_]',
    r'[-_]T\d*$',
    r'^T\d*[-_]',
]

NORMAL_KEYWORDS = [
    r'\bnormal\b',
    r'\bgermline\b',
    r'\bblood\b',
    r'\bpbmc\b',
    r'\bcontrol\b',
    r'\bhealthy\b',
    r'\bmatched\b',
    r'[-_]N[-_]',
    r'[-_]N\d*$',
    r'^N\d*[-_]',
]

# Lane pattern
LANE_PATTERN = r'[_.]L(\d{3})[_.]'

# Patient/sample extraction patterns
PATIENT_PATTERNS = [
    r'^(P\d+)[-_]',           # P001_sample
    r'^(patient\d+)[-_]',     # patient1_sample
    r'^(TCGA-\w+-\w+)',       # TCGA format
    r'^([A-Z]{2,3}\d{3,})[-_]',  # AB123_sample
]

# Replicate patterns
REPLICATE_PATTERNS = [
    r'[_.]rep(\d+)',          # _rep1, .rep2
    r'[_.]replicate(\d+)',    # _replicate1
    r'[_.]R(\d+)[_.]',        # _R1_ (but not R1/R2 for reads!)
    r'[-_](\d+)$',            # sample_1 (last resort)
]


def extract_sample_info(filepath: str) -> Dict[str, str]:
    """
    Extract sample metadata from filepath.

    Args:
        filepath: Path to sequencing file

    Returns:
        Dict with: sample, patient, lane (if detectable)
    """
    filename = os.path.basename(filepath)

    # Remove extensions
    stem = filename
    for ext in ['.fastq.gz', '.fq.gz', '.fastq', '.fq', '.bam', '.cram', '.bai', '.crai']:
        if stem.lower().endswith(ext):
            stem = stem[:-len(ext)]
            break

    info = {}

    # Extract lane
    lane_match = re.search(LANE_PATTERN, stem)
    info['lane'] = f"L{lane_match.group(1)}" if lane_match else "L001"

    # Remove lane from stem
    clean_stem = re.sub(LANE_PATTERN, '_', stem)

    # Remove R1/R2 indicators and everything after
    for pattern, _ in R1_PATTERNS + R2_PATTERNS:
        clean_stem = re.sub(pattern + r'.*', '', clean_stem, flags=re.IGNORECASE)

    # Clean up trailing/multiple underscores and dots
    clean_stem = re.sub(r'[_.-]+$', '', clean_stem)
    clean_stem = re.sub(r'[_.-]{2,}', '_', clean_stem)

    # Try to extract patient ID
    for pattern in PATIENT_PATTERNS:
        match = re.match(pattern, clean_stem, re.IGNORECASE)
        if match:
            info['patient'] = match.group(1)
            break

    # Sample is the cleaned stem
    info['sample'] = clean_stem if clean_stem else filename.split('.')[0]

    # Default patient to sample if not extracted
    if 'patient' not in info:
        info['patient'] = info['sample']

    return info


def infer_tumor_normal_status(sample_name: str) -> Optional[int]:
    """
    Infer tumor (1) or normal (0) status from sample name.

    Args:
        sample_name: Sample identifier

    Returns:
        1 for tumor, 0 for normal, None if cannot determine
    """
    name_lower = sample_name.lower()

    # Check tumor indicators
    for pattern in TUMOR_KEYWORDS:
        if re.search(pattern, name_lower, re.IGNORECASE):
            return 1

    # Check normal indicators
    for pattern in NORMAL_KEYWORDS:
        if re.search(pattern, name_lower, re.IGNORECASE):
            return 0

    return None


def extract_replicate_number(sample_name: str) -> Optional[int]:
    """
    Extract replicate number from sample name.

    Args:
        sample_name: Sample identifier

    Returns:
        Replicate number if found, None otherwise
    """
    for pattern in REPLICATE_PATTERNS:
        match = re.search(pattern, sample_name, re.IGNORECASE)
        if match:
            try:
                return int(match.group(1))
            except ValueError:
                continue
    return None


def _get_pattern_score(filename: str, patterns: List[Tuple[str, int]]) -> int:
    """Get highest matching pattern score."""
    max_score = 0
    for pattern, score in patterns:
        if re.search(pattern, filename, re.IGNORECASE):
            max_score = max(max_score, score)
    return max_score


def _get_sample_key(filepath: str) -> str:
    """Generate a key for grouping related files."""
    info = extract_sample_info(filepath)
    sample = info['sample']
    lane = info.get('lane', 'L001')

    # Include lane in key for multi-lane samples
    if lane != "L001":
        return f"{sample}_{lane}"
    return sample


def match_read_pairs(files) -> Dict[str, Dict]:
    """
    Match R1/R2 read pairs using scored pattern matching.

    Args:
        files: List of FileInfo objects (from file_discovery)

    Returns:
        Dict mapping sample_key to {'r1': path, 'r2': path, 'info': dict}
    """
    # Classify files
    r1_files = []
    r2_files = []

    for file in files:
        filename = file.name if hasattr(file, 'name') else os.path.basename(str(file))
        filepath = file.path if hasattr(file, 'path') else str(file)

        r1_score = _get_pattern_score(filename, R1_PATTERNS)
        r2_score = _get_pattern_score(filename, R2_PATTERNS)

        if r2_score > r1_score and r2_score > 0:
            r2_files.append((filepath, r2_score))
        elif r1_score > 0:
            r1_files.append((filepath, r1_score))
        else:
            # No clear indicator - assume R1 (single-end or non-standard naming)
            r1_files.append((filepath, 0))

    # Build pairs by matching sample keys
    pairs = {}

    # Process R1 files first
    for r1_path, score in r1_files:
        key = _get_sample_key(r1_path)
        info = extract_sample_info(r1_path)

        if key not in pairs:
            pairs[key] = {
                'r1': r1_path,
                'r2': None,
                'info': info,
                'score': score
            }
        else:
            # Multiple R1 files for same sample (should not happen)
            pairs[key]['r1'] = r1_path

    # Match R2 files
    for r2_path, score in r2_files:
        key = _get_sample_key(r2_path)
        info = extract_sample_info(r2_path)

        if key in pairs:
            pairs[key]['r2'] = r2_path
        else:
            # R2 without matching R1
            pairs[key] = {
                'r1': None,
                'r2': r2_path,
                'info': info,
                'score': score
            }

    return pairs


def infer_patient_groupings(sample_names: List[str]) -> Dict[str, str]:
    """
    Infer patient groupings from sample names.

    Groups samples that share a common prefix pattern.

    Args:
        sample_names: List of sample identifiers

    Returns:
        Dict mapping sample_name to patient_id
    """
    patient_map = {}

    for sample in sample_names:
        # Try to find a patient pattern
        for pattern in PATIENT_PATTERNS:
            match = re.match(pattern, sample, re.IGNORECASE)
            if match:
                patient_map[sample] = match.group(1)
                break

        if sample not in patient_map:
            # Default: each sample is its own patient
            patient_map[sample] = sample

    return patient_map
````
