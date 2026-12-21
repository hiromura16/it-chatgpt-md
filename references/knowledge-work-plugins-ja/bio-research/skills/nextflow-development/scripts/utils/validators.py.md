# Pythonの処理　validators.py

[総合目次](../../../../../README.md) ｜ [生命科学研究](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/utils/validators.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/utils/validators.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `2行`　サンプルシート検証ユーティリティ。
- `4行`　パイプラインの設定に対してサンプルシートの行を検証して、書き込む前に
- `5行`　便利なメッセージで、エラーを早期にキャッチします。
- `17行`　「サンプルシート検証の結果」
- `27行`　「「人読みまとめ」を生成」
- `45行`　「YAMLファイルからパイプライン設定をロード」
- `46行`　このファイルに対してコンフィグディレクトリを検索する
- `63行`　パイプライン要件に対するサンプルシートの行を検証します。
- `66行`　rows: 行の辞書のリスト
- `67行`　パイプライン: パイプライン名(例、'rnaseq'、'sarek')
- `68行`　config: オプションのプリロードされたコンフィグのディクター
- `71行`　エラー、警告、提案による検証結果
- `77行`　提供されていない場合のconfigを荷を積んで下さい
- `82行`　error.append(f"未知のパイプライン:{pipeline}")
- `86行`　required_cols = c.get("必須", False) のカラムで c の項目に [c["name"] が返されます。
- `89行`　error.append("Samplesheet は空です - サンプルが見つかりません")
- `92行`　各行の検証
- `94行`　row_num = i + 2 # ヘッダー行のアカウント
- `96行`　必要な列をチェック
- `98行`　col_config =次(c["name"] == col_name ), None の場合、カラムの c の c の c の
- `100行`　列をスキップし、適用しない条件
- `101行`　条件 col_config と [条件] の場合には、col_config で :
- `102行`　簡単な条件チェック - 今すぐスキップ
- `103行`　完全な実装は条件を評価する
- `106行`　もしcol_nameが行か行かなかった場合col_nameは、Noneまたは行[ col_name ] == "":
- `107行`　デフォルトがあるかどうかチェック
- `108行`　場合 col_config で "default" を col_config :
- `110行`　error.append(f) 読み込み { row_num }: 必須カラム '{ col_name }' を欠く)
- `112行`　有効なパス列が存在します
- `113行`　のための col_name で [" fastq_1 ", " fastq_2 「, 」, 「ベイ」, 「ベイ」
- `117行`　error.append(f) 読み込み { row_num }: ファイルが見つからなかった: {path}
- `121行`　列の値の検証
- `124行`　場合 col_name 行と行で[ col_name ] と "allowed" で col_config :
- `129行`　とりあえず row_num '{値}' の無効な値 col_name }'. "
- `133行`　R1/R2 のペアリング一貫性をチェック
- `137行`　warnings.append(f"Row { row_num }: シングルエンドデータ (R2ファイルなし)")
- `139行`　error.append(f) 読み込み { row_num }: R2 プレゼントが R1 が見つからない場合)
- `141行`　重複したサンプルをチェックする
- `142行`　sample_col = "sample" が行に [0] で "patient" が "sample" の場合の "sample" が "sample" になります。
- `144行`　r の行でサンプル = [r.get(sample_col、 "")
- `145行`　s の重複 = [s の set(samples) の s の を s に s の と s の s の s が s の s の の場合、 s は s の を s の s の の の s の の を で の の の
- `147行`　alerts.append(f"サンプル名を複製する: {duplicates}")
- `149行`　「重複は意図的であるかもしれません(マルチレーンシーケンス)。」
- `150行`　「サンプルグループ化の確認」
- `153行`　パイプライン固有の検証
- `154行`　パイプライン == "sarek" の場合:
- `156行`　elif パイプライン == "atacseq":
- `173行`　「腫瘍/正常ペアリングのサレック固有の検証」
- `174行`　患者によるグループ
- `190行`　ペアリングをチェック
- `192行`　count["tumor"] の場合には、 0 と count["normal"] の == 0 をカウントします。
- `194行`　f"Patient '{patient}': 通常のマッチなしの腫瘍のサンプル。 "
- `195行`　「腫瘍異常と相まって、相性的コールが最適」
- `198行`　f"患者様 '{patient}': 通常のサンプルを追加したり、腫瘍のみモードを使用する。
- `201行`　count["unknown"] の場合には、 0 を
- `203行`　f"Patient '{patient}': {counts['unknown']} 未知のステータスを持つサンプル。 "
- `204行`　「ステータス列を0(通常)または1(腫瘍)に設定する」
- `214行`　「「レプリカのATAC-seq固有の検証」」」
- `215行`　サンプル別グループ(条件)
- `226行`　レプリカをチェック
- `231行`　「Consensusピークは2+のレプリカを必要とします。」
- `234行`　重複した重複する数字をチェック
- `237行`　f"sample '{sample}': 重複して再計算する数値が検出された。"
- `238行`　「それぞれが複製するのは、一意の数字でなければなりません」
- `241行`　すべてのサンプルにR2(ATAC-seqはペアリングエンドが必要です)が含まれていることを確認してください。
- `243行`　もし row.get(" fastq_2") でなければ:
- `245行`　f"Row {i+2}: ATAC-seq はペアリングされたデータを必要とします。 R2 ファイルが見つからない場合。
- `250行`　「ファイルが存在し、アクセス可能かどうか確認」
- `255行`　「パスが絶対かどうか」

---

## 原文

````text
"""
Samplesheet validation utilities.

Validates samplesheet rows against pipeline configuration before writing,
catching errors early with helpful messages.
"""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional
import yaml


@dataclass
class ValidationResult:
    """Result of samplesheet validation."""
    valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)

    def __bool__(self):
        return self.valid

    def summary(self) -> str:
        """Generate human-readable summary."""
        lines = []
        if self.errors:
            lines.append("Errors:")
            for e in self.errors:
                lines.append(f"  - {e}")
        if self.warnings:
            lines.append("Warnings:")
            for w in self.warnings:
                lines.append(f"  - {w}")
        if self.suggestions:
            lines.append("Suggestions:")
            for s in self.suggestions:
                lines.append(f"  - {s}")
        return "\n".join(lines)


def load_pipeline_config(pipeline: str) -> Optional[Dict]:
    """Load pipeline configuration from YAML file."""
    # Find config directory relative to this file
    script_dir = Path(__file__).parent.parent.parent
    config_path = script_dir / "config" / "pipelines" / f"{pipeline}.yaml"

    if not config_path.exists():
        return None

    with open(config_path) as f:
        return yaml.safe_load(f)


def validate_samplesheet(
    rows: List[Dict],
    pipeline: str,
    config: Optional[Dict] = None
) -> ValidationResult:
    """
    Validate samplesheet rows against pipeline requirements.

    Args:
        rows: List of row dictionaries
        pipeline: Pipeline name (e.g., 'rnaseq', 'sarek')
        config: Optional pre-loaded config dict

    Returns:
        ValidationResult with errors, warnings, and suggestions
    """
    errors = []
    warnings = []
    suggestions = []

    # Load config if not provided
    if config is None:
        config = load_pipeline_config(pipeline)

    if config is None:
        errors.append(f"Unknown pipeline: {pipeline}")
        return ValidationResult(valid=False, errors=errors)

    columns = config.get("samplesheet", {}).get("columns", [])
    required_cols = [c["name"] for c in columns if c.get("required", False)]

    if not rows:
        errors.append("Samplesheet is empty - no samples found")
        return ValidationResult(valid=False, errors=errors)

    # Validate each row
    for i, row in enumerate(rows):
        row_num = i + 2  # Account for header row

        # Check required columns
        for col_name in required_cols:
            col_config = next((c for c in columns if c["name"] == col_name), None)

            # Skip columns with conditions that don't apply
            if col_config and "condition" in col_config:
                # Simple condition check - skip for now
                # Full implementation would evaluate conditions
                pass

            if col_name not in row or row[col_name] is None or row[col_name] == "":
                # Check if there's a default
                if col_config and "default" in col_config:
                    continue
                errors.append(f"Row {row_num}: Missing required column '{col_name}'")

        # Validate path columns exist
        for col_name in ["fastq_1", "fastq_2", "bam", "bai"]:
            if col_name in row and row[col_name]:
                path = row[col_name]
                if not os.path.exists(path):
                    errors.append(f"Row {row_num}: File not found: {path}")
                elif not os.path.isfile(path):
                    errors.append(f"Row {row_num}: Not a file: {path}")

        # Validate enum values
        for col_config in columns:
            col_name = col_config["name"]
            if col_name in row and row[col_name] and "allowed" in col_config:
                value = row[col_name]
                allowed = col_config["allowed"]
                if value not in allowed:
                    errors.append(
                        f"Row {row_num}: Invalid value '{value}' for '{col_name}'. "
                        f"Allowed: {allowed}"
                    )

        # Check R1/R2 pairing consistency
        r1 = row.get("fastq_1", "")
        r2 = row.get("fastq_2", "")
        if r1 and not r2:
            warnings.append(f"Row {row_num}: Single-end data (no R2 file)")
        elif r2 and not r1:
            errors.append(f"Row {row_num}: R2 present but R1 missing")

    # Check for duplicate samples
    sample_col = "sample" if "sample" in rows[0] else "patient"
    if sample_col in rows[0]:
        samples = [r.get(sample_col, "") for r in rows]
        duplicates = [s for s in set(samples) if samples.count(s) > 1]
        if duplicates:
            warnings.append(f"Duplicate sample names: {duplicates}")
            suggestions.append(
                "Duplicates may be intentional (multi-lane sequencing). "
                "Verify sample grouping is correct."
            )

    # Pipeline-specific validation
    if pipeline == "sarek":
        _validate_sarek_specific(rows, errors, warnings, suggestions)
    elif pipeline == "atacseq":
        _validate_atacseq_specific(rows, errors, warnings, suggestions)

    return ValidationResult(
        valid=len(errors) == 0,
        errors=errors,
        warnings=warnings,
        suggestions=suggestions
    )


def _validate_sarek_specific(
    rows: List[Dict],
    errors: List[str],
    warnings: List[str],
    suggestions: List[str]
):
    """Sarek-specific validation for tumor/normal pairing."""
    # Group by patient
    patients = {}
    for row in rows:
        patient = row.get("patient", "")
        status = row.get("status")

        if patient not in patients:
            patients[patient] = {"tumor": 0, "normal": 0, "unknown": 0}

        if status == 1:
            patients[patient]["tumor"] += 1
        elif status == 0:
            patients[patient]["normal"] += 1
        else:
            patients[patient]["unknown"] += 1

    # Check pairing
    for patient, counts in patients.items():
        if counts["tumor"] > 0 and counts["normal"] == 0:
            warnings.append(
                f"Patient '{patient}': Tumor sample(s) without matched normal. "
                "Somatic calling works best with paired tumor-normal."
            )
            suggestions.append(
                f"For patient '{patient}': Add a normal sample or use tumor-only mode."
            )

        if counts["unknown"] > 0:
            warnings.append(
                f"Patient '{patient}': {counts['unknown']} sample(s) with unknown status. "
                "Set status column to 0 (normal) or 1 (tumor)."
            )


def _validate_atacseq_specific(
    rows: List[Dict],
    errors: List[str],
    warnings: List[str],
    suggestions: List[str]
):
    """ATAC-seq specific validation for replicates."""
    # Group by sample (condition)
    samples = {}
    for row in rows:
        sample = row.get("sample", "")
        replicate = row.get("replicate", 1)

        if sample not in samples:
            samples[sample] = []

        samples[sample].append(replicate)

    # Check replicates
    for sample, reps in samples.items():
        if len(reps) < 2:
            warnings.append(
                f"Sample '{sample}': Only {len(reps)} replicate(s). "
                "Consensus peaks require 2+ replicates."
            )

        # Check for duplicate replicate numbers
        if len(reps) != len(set(reps)):
            errors.append(
                f"Sample '{sample}': Duplicate replicate numbers detected. "
                "Each replicate must have a unique number."
            )

    # Check all samples have R2 (ATAC-seq requires paired-end)
    for i, row in enumerate(rows):
        if not row.get("fastq_2"):
            errors.append(
                f"Row {i+2}: ATAC-seq requires paired-end data. R2 file missing."
            )


def validate_file_exists(path: str) -> bool:
    """Check if file exists and is accessible."""
    return os.path.isfile(path) and os.access(path, os.R_OK)


def validate_absolute_path(path: str) -> bool:
    """Check if path is absolute."""
    return os.path.isabs(path)
````
