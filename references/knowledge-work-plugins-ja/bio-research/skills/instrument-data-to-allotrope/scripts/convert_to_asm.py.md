# Pythonの処理　convert_to_asm.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/scripts/convert_to_asm.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/scripts/convert_to_asm.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　ASMコンバーターへの計測データ
- `5行`　ラボ機器の出力ファイルをAtotrope Simple Model(ASM)JSON形式に変換します。
- `6行`　支持されていないフォーマットのための器械のタイプおよびフォールバックの解析の自動検出を支えて下さい。
- `22行`　インストールされていない場合、エラーを回避するためにレイジーインポート
- `42行`　機器識別のための検出パターン
- `46行`　「サンプルID」
- `47行`　「細胞のカスタマイズ」
- `49行`　「総セル」
- `50行`　「平均直径」
- `52行`　「キーワード」: [「Vi-CELL BLU」「Beckman Coulter」]
- `57行`　「コラム」: [「サンプル」「全細胞/ml」「可変セル/ml」「可視率(%)」]
- `58行`　「キーワード」: [「Vi-CELL XR」「Cell Viability Analyzer」],
- `63行`　「コラム」: [「サンプル名」「ナクレ酸コンC」、A260」「A280」「260/280」)、
- `64行`　「キーワード」: [「ナノドローイト」, 「ナノドロップ8」],
- `69行`　「コラム」: [「サンプル名」「ナクレ酸(ng/uL)」「A260」「A280」]、
- `70行`　「キーワード」: [「ナノドロップワン」「ナノドロップ」],
- `76行`　「キーワード」: [「SoftMax Pro」「SpectraMax」「Molecular Device」] ,
- `82行`　「キーワード」: [「BMG LABTECH」「MARS」「CLARIOSTAR」「PHERASTAR」]
- `93行`　「コラム」: [「ウェル」「サンプル名」「ターゲット名」「CT」「Ct 意味」]、
- `94行`　「キーワード」: [「クワントスタジオ」「応用バイオシステム」「qPCR」]
- `105行`　ファイル内容から自動検出された機器タイプ。
- `108行`　のタプル (1 vendor_name , confidence_score )
- `109行`　confidence_score 0-100 は 0
- `115行`　提供されていない場合のファイルコンテンツを読む
- `118行`　[.xlsx] の拡張子、 ".xls" の場合:
- `126行`　と open(filepath, "r", encoding="utf-8", error="ignore") を f として指定します。
- `129行`　print(f"Warning: 検出用のファイルを読み込むことができません: {e}")
- `138行`　ファイル拡張子パターンをチェックする
- `139行`　パターンのパターンは、.get(" file_patterns", []) で:
- `144行`　列ヘッダーをチェックする
- `146行`　パターンのコリング.get("columns", []) の場合:
- `152行`　キーワードをチェックする
- `153行`　キーワードのパターン.get("keywords", []):
- `159行`　最良のマッチを返す
- `169行`　allotropyライブラリを使用してファイルを変換します。
- `172行`　変換が失敗した場合 ASM 辞書または None
- `178行`　"Warning: allotropy がインストールされていない。 Run: pip install allotropy --break-system-packages"
- `185行`　print(f"Warning: Vendor { vendor_name } は allotropy に見つかりません)
- `191行`　print(f"Allotropy変換が失敗しました: {e}")
- `197行`　ファイル用の決定的なタイムスタンプを取得します。
- `198行`　再現性のためにファイル変更時間を使用します。
- `201行`　ISO 形式のタイムスタンプ文字列
- `212行`　「「実績のある追跡のためにファイルのSHA256ハッシュを計算する」」
- `214行`　と open(filepath, "rb") を f として:
- `221行`　「インストールされたライブラリの「バージョンを取得する」」」
- `237行`　再現性や監査証書のASMに実証済みのメタデータを追加します。
- `239行`　このメタデータでは、以下のようなことができます。
- `240行`　- 変換月を後日生成する
- `241行`　- 生成されたデータのバージョンを決定する
- `242行`　- 規制遵守のためのデータの監査
- `249行`　" pandas_version": pd.__version___ が pd でなければ " NOT_INSTALLED",
- `254行`　" parser_used ":"フォールバック" の場合 used_fallback 他「allotropy」,
- `257行`　「警告」:警告または[]、
- `265行`　アレルギーが失敗したときに、柔軟にフォールバックパーサ。
- `266行`　解析されたデータから ASM のような構造を作成します。
- `268行`　**警告:** このパーサーは、以下のASMを単純化します。
- `269行`　- 生対計算されたデータを区別しません
- `270行`　- LACKSの器械制御変数(温度、波長、等)
- `271行`　- 規制要件(GxP)と互換性がない
- `272行`　- 実験分析のみに使用すべき、生産LIMSの輸入
- `276行`　print(「警告: 柔軟な解析のためにインストールされていないパンダ」)
- `283行`　拡張子に基づくファイルを読む
- `284行`　[.xlsx] の拡張子、 ".xls" の場合:
- `286行`　elif拡張子 == ".tsv":
- `288行`　elif拡張子 == ".csv":
- `293行`　ASM のような構造を造る
- `298行`　print(f"柔軟な解析に失敗しました: {e}")
- `304行`　パースされたDataFrameからASMのようなJSON構造を構築します。
- `308行`　検出されたタイプから技術を決定する
- `310行`　なら " VI_CELL" で detected_type :
- `312行`　elif "NANODROP" で detected_type :
- `314行`　["]の[" MOLDEV_SOFTMAX_PRO "、" BMG_MARS"、" AGILENT_GEN5"のelif detected_type in ["]:
- `316行`　elif "QUANTSTUDIO" で detected_type :
- `319行`　ベース構造の構築
- `331行`　detected_type.split "_" が "_" の場合の "_" は、 detected_type ほか「未知」
- `345行`　DataFrameから測定値を追加
- `355行`　カラム名をクリーンに
- `359行`　数値値の処理
- `372行`　「メインエントリーポイント」
- `376行`　description="ASM フォーマットに機器データを変換する"
- `378行`　parser.add_argument(「入力」、ヘルプ="入力ファイルパス)
- `380行`　"--vendor", help="Vendor enum name (提供されていない場合は自動検出)"
- `383行`　"--output", "-o", help="Output ファイルパス (デフォルト: input_asm.json )"
- `386行`　"--flatten", action="store_true", help="Also は、フラットな CSV を生成します。
- `391行`　help="Allow は、簡略化されたパーサ (メタデータが引き起こされた) にフォールバックします。
- `396行`　help="Skip 自動検証(推奨しない)"
- `401行`　自信の低い検出でもヘルプ="強制変換",
- `408行`　print(f"Error: ファイルが未発見: {args.input}")
- `413行`　提供されているベンダーの検出または使用
- `417行`　print(f"指定したベンダーの使い方:{vendor}")
- `420行`　print(f" 検出された機器: {vendor} (confidence: {confidence}%)")
- `422行`　自信のしきい値を強化する
- `425行`　f"ERROR: 検出の自信が低い({{confidence}%)。続行できません。
- `427行`　print(" --vendor を明示的に指定してください。")
- `430行`　warning_msg = f「警告:低信頼検出({自信}%)」)
- `434行`　print("-force を使ってとにかく進む (推奨しない).")
- `437行`　まずはアソトロピーをお試しください
- `441行`　フレキシブルパーザーへのフォールバック
- `444行`　print(「ALLOTROPY PARSING FAILED - 中古メタダターパーサーを調達」)
- `446行`　print("Output は欠きます:")
- `447行`　print(" - 計算されたデータトレーサビリティ")
- `448行`　print(" - デバイス制御設定")
- `449行`　print(" - メタデータ処理)
- `450行`　print("\nnot は以下に適していません)
- `451行`　print(" - 規制投稿")
- `452行`　print(" - LIMS の検証でインポート)
- `457行`　"ERROR: アレルギー解析が失敗しました。--allow-fallback を使って続行します"
- `459行`　print("simplified parser, しかし、出力は必須メタデータがないことに注意してください)
- `460行`　print(GxP 準拠用)
- `465行`　warnings.append(「フォールバックパーサを使用-メタデータ削減」)
- `468行`　print("Error: ファイルを変換できません")
- `471行`　実証済みのメタデータを追加
- `476行`　出力パスを決定する
- `482行`　仮ファイルへの書き込みを最初に
- `486行`　open( temp_path , "w") を f として指定します。
- `489行`　スキップされていない限り検証
- `499行`　print(「VALIDATION FAILED」) の使い方
- `507行`　テンプファイルを削除します
- `509行`　print("\nValidation が失敗しました。出力ファイルが見つかりませんでした。")
- `513行`　print("\nValidation 警告:")
- `516行`　print("Validation が渡されました。")
- `519行`　「Warning: validate_asm.pyが見つかりません。検証をスキップします。」
- `520行`　「検証スクリプトを追加してみよう」
- `523行`　テンプファイルを最終位置に移動する
- `525行`　プリント(f)ASM出力:{ output_path}
- `528行`　エラー時にテンプファイルをクリーンアップ
- `533行`　任意に平らに
- `539行`　印刷(f) に書かれたCSVを: { flat_path } に固定しました。

---

## 原文

````text
#!/usr/bin/env python3
"""
Instrument Data to ASM Converter

Converts laboratory instrument output files to Allotrope Simple Model (ASM) JSON format.
Supports auto-detection of instrument types and fallback parsing for unsupported formats.

Usage:
    python convert_to_asm.py <input_file> [--vendor VENDOR] [--output OUTPUT]
"""

import json
import sys
import re
import hashlib
import importlib.metadata
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
from datetime import datetime


# Lazy imports to avoid errors if not installed
def get_allotropy():
    try:
        from allotropy.parser_factory import Vendor
        from allotropy.to_allotrope import allotrope_from_file, allotrope_from_io

        return Vendor, allotrope_from_file, allotrope_from_io
    except ImportError:
        return None, None, None


def get_pandas():
    try:
        import pandas as pd

        return pd
    except ImportError:
        return None


# Detection patterns for instrument identification
DETECTION_PATTERNS = {
    "BECKMAN_VI_CELL_BLU": {
        "columns": [
            "Sample ID",
            "Viable cells",
            "Viability",
            "Total cells",
            "Average diameter",
        ],
        "keywords": ["Vi-CELL BLU", "Beckman Coulter"],
        "file_patterns": [r".*\.csv$"],
        "confidence_boost": 20,
    },
    "BECKMAN_VI_CELL_XR": {
        "columns": ["Sample", "Total cells/ml", "Viable cells/ml", "Viability (%)"],
        "keywords": ["Vi-CELL XR", "Cell Viability Analyzer"],
        "file_patterns": [r".*\.(txt|xls|xlsx)$"],
        "confidence_boost": 20,
    },
    "THERMO_FISHER_NANODROP_EIGHT": {
        "columns": ["Sample Name", "Nucleic Acid Conc.", "A260", "A280", "260/280"],
        "keywords": ["NanoDrop Eight", "NanoDrop 8"],
        "file_patterns": [r".*\.(tsv|txt)$"],
        "confidence_boost": 15,
    },
    "THERMO_FISHER_NANODROP_ONE": {
        "columns": ["Sample Name", "Nucleic Acid(ng/uL)", "A260", "A280"],
        "keywords": ["NanoDrop One", "NanoDrop"],
        "file_patterns": [r".*\.(csv|xlsx)$"],
        "confidence_boost": 15,
    },
    "MOLDEV_SOFTMAX_PRO": {
        "columns": ["Well", "Sample", "Values", "Mean", "SD"],
        "keywords": ["SoftMax Pro", "SpectraMax", "Molecular Devices"],
        "file_patterns": [r".*\.txt$"],
        "confidence_boost": 15,
    },
    "BMG_MARS": {
        "columns": ["Well", "Content", "Conc.", "Mean", "SD", "CV"],
        "keywords": ["BMG LABTECH", "MARS", "CLARIOstar", "PHERAstar"],
        "file_patterns": [r".*\.(csv|txt)$"],
        "confidence_boost": 15,
    },
    "AGILENT_GEN5": {
        "columns": ["Well", "Read", "Time", "Temperature"],
        "keywords": ["Gen5", "BioTek", "Synergy"],
        "file_patterns": [r".*\.xlsx$"],
        "confidence_boost": 15,
    },
    "APPBIO_QUANTSTUDIO": {
        "columns": ["Well", "Sample Name", "Target Name", "CT", "Ct Mean"],
        "keywords": ["QuantStudio", "Applied Biosystems", "qPCR"],
        "file_patterns": [r".*\.xlsx$"],
        "confidence_boost": 15,
    },
}


def detect_instrument_type(
    filepath: str, file_content: Optional[str] = None
) -> Tuple[str, float]:
    """
    Auto-detect instrument type from file contents.

    Returns:
        Tuple of (vendor_name, confidence_score)
        confidence_score is 0-100
    """
    path = Path(filepath)
    filename = path.name.lower()
    extension = path.suffix.lower()

    # Read file content if not provided
    if file_content is None:
        try:
            if extension in [".xlsx", ".xls"]:
                pd = get_pandas()
                if pd:
                    df = pd.read_excel(filepath, nrows=50)
                    file_content = df.to_string() + "\n" + "\n".join(df.columns)
                else:
                    file_content = ""
            else:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    file_content = f.read(10000)  # First 10KB
        except Exception as e:
            print(f"Warning: Could not read file for detection: {e}")
            file_content = ""

    content_lower = file_content.lower()
    scores = {}

    for vendor, patterns in DETECTION_PATTERNS.items():
        score = 0

        # Check file extension patterns
        for pattern in patterns.get("file_patterns", []):
            if re.match(pattern, filename, re.IGNORECASE):
                score += 10
                break

        # Check column headers
        columns_found = 0
        for col in patterns.get("columns", []):
            if col.lower() in content_lower:
                columns_found += 1
        if columns_found > 0:
            score += min(50, columns_found * 15)

        # Check keywords
        for keyword in patterns.get("keywords", []):
            if keyword.lower() in content_lower:
                score += patterns.get("confidence_boost", 10)

        scores[vendor] = min(100, score)

    # Return best match
    if scores:
        best = max(scores.items(), key=lambda x: x[1])
        return best[0], best[1]

    return "UNKNOWN", 0


def convert_with_allotropy(filepath: str, vendor_name: str) -> Optional[Dict[str, Any]]:
    """
    Convert file using allotropy library.

    Returns:
        ASM dictionary or None if conversion fails
    """
    Vendor, allotrope_from_file, _ = get_allotropy()

    if Vendor is None:
        print(
            "Warning: allotropy not installed. Run: pip install allotropy --break-system-packages"
        )
        return None

    try:
        vendor = getattr(Vendor, vendor_name, None)
        if vendor is None:
            print(f"Warning: Vendor {vendor_name} not found in allotropy")
            return None

        asm = allotrope_from_file(filepath, vendor)
        return asm
    except Exception as e:
        print(f"Allotropy conversion failed: {e}")
        return None


def get_deterministic_timestamp(filepath: str) -> str:
    """
    Get deterministic timestamp for file.
    Uses file modification time for reproducibility.

    Returns:
        ISO format timestamp string
    """
    try:
        path = Path(filepath)
        mtime = path.stat().st_mtime
        return datetime.fromtimestamp(mtime).isoformat()
    except Exception:
        return "TIMESTAMP_NOT_AVAILABLE"


def calculate_file_hash(filepath: str) -> str:
    """Calculate SHA256 hash of file for provenance tracking."""
    try:
        with open(filepath, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except Exception:
        return "HASH_NOT_AVAILABLE"


def get_library_version(library: str) -> str:
    """Get version of installed library."""
    try:
        return importlib.metadata.version(library)
    except Exception:
        return "VERSION_NOT_AVAILABLE"


def add_provenance_metadata(
    asm: Dict[str, Any],
    filepath: str,
    vendor: str,
    confidence: float,
    used_fallback: bool,
    warnings: list = None,
) -> Dict[str, Any]:
    """
    Add provenance metadata to ASM for reproducibility and audit trail.

    This metadata enables:
    - Reproducing conversions months later
    - Determining which version generated data
    - Auditing data lineage for regulatory compliance
    """
    pd = get_pandas()

    asm["$conversion_metadata"] = {
        "skill_version": "1.0.0",
        "allotropy_version": get_library_version("allotropy"),
        "pandas_version": pd.__version__ if pd else "NOT_INSTALLED",
        "conversion_timestamp_utc": datetime.utcnow().isoformat(),
        "input_file_sha256": calculate_file_hash(filepath),
        "input_file_size_bytes": Path(filepath).stat().st_size,
        "input_file_name": Path(filepath).name,
        "parser_used": "fallback" if used_fallback else "allotropy",
        "detection_confidence": confidence,
        "vendor_detected": vendor,
        "warnings": warnings or [],
    }

    return asm


def flexible_parse(filepath: str, detected_type: str) -> Optional[Dict[str, Any]]:
    """
    Flexible fallback parser when allotropy fails.
    Creates ASM-like structure from parsed data.

    **WARNING:** This parser creates simplified ASM that:
    - Does NOT distinguish raw vs. calculated data
    - LACKS instrument control parameters (temperature, wavelengths, etc.)
    - MAY NOT be compatible with regulatory requirements (GxP)
    - Should be used for exploratory analysis only, not production LIMS import
    """
    pd = get_pandas()
    if pd is None:
        print("Warning: pandas not installed for flexible parsing")
        return None

    path = Path(filepath)
    extension = path.suffix.lower()

    try:
        # Read file based on extension
        if extension in [".xlsx", ".xls"]:
            df = pd.read_excel(filepath, engine="openpyxl")
        elif extension == ".tsv":
            df = pd.read_csv(filepath, sep="\t")
        elif extension == ".csv":
            df = pd.read_csv(filepath)
        else:
            df = pd.read_csv(filepath, sep=None, engine="python")

        # Build ASM-like structure
        asm = build_flexible_asm(df, detected_type, filepath)
        return asm

    except Exception as e:
        print(f"Flexible parsing failed: {e}")
        return None


def build_flexible_asm(df, detected_type: str, filepath: str) -> Dict[str, Any]:
    """
    Build ASM-like JSON structure from parsed DataFrame.
    """
    timestamp = get_deterministic_timestamp(filepath)

    # Determine technique from detected type
    technique = "generic"
    if "VI_CELL" in detected_type:
        technique = "cell-counting"
    elif "NANODROP" in detected_type:
        technique = "spectrophotometry"
    elif detected_type in ["MOLDEV_SOFTMAX_PRO", "BMG_MARS", "AGILENT_GEN5"]:
        technique = "plate-reader"
    elif "QUANTSTUDIO" in detected_type:
        technique = "pcr"

    # Build base structure
    asm = {
        "$asm.manifest": {
            "vocabulary": ["http://purl.allotrope.org/voc/afo/REC/2023/09/"],
            "contexts": [
                "http://purl.allotrope.org/json-ld/afo-context-REC-2023-09.jsonld"
            ],
        },
        f"{technique}-aggregate-document": {
            "device-system-document": {
                "device-identifier": "FLEXIBLE_PARSER",
                "product-manufacturer": (
                    detected_type.split("_")[0] if "_" in detected_type else "Unknown"
                ),
            },
            f"{technique}-document": [
                {
                    "measurement-aggregate-document": {
                        "measurement-time": timestamp,
                        "measurement-document": [],
                    }
                }
            ],
        },
    }

    # Add measurements from DataFrame
    measurements = asm[f"{technique}-aggregate-document"][f"{technique}-document"][0][
        "measurement-aggregate-document"
    ]["measurement-document"]

    for _, row in df.iterrows():
        meas = {}
        for col in df.columns:
            value = row[col]
            if pd.notna(value):
                # Clean column name
                clean_col = str(col).lower().replace(" ", "-").replace("_", "-")
                clean_col = re.sub(r"[^a-z0-9-]", "", clean_col)

                # Handle numeric values
                if isinstance(value, (int, float)):
                    meas[clean_col] = {"value": value, "unit": "(unitless)"}
                else:
                    meas[clean_col] = str(value)

        if meas:
            measurements.append(meas)

    return asm


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Convert instrument data to ASM format"
    )
    parser.add_argument("input", help="Input file path")
    parser.add_argument(
        "--vendor", help="Vendor enum name (auto-detected if not provided)"
    )
    parser.add_argument(
        "--output", "-o", help="Output file path (default: input_asm.json)"
    )
    parser.add_argument(
        "--flatten", action="store_true", help="Also generate flattened CSV"
    )
    parser.add_argument(
        "--allow-fallback",
        action="store_true",
        help="Allow fallback to simplified parser (reduced metadata)",
    )
    parser.add_argument(
        "--skip-validation",
        action="store_true",
        help="Skip automatic validation (not recommended)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force conversion even with low confidence detection",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {args.input}")
        sys.exit(1)

    warnings = []

    # Detect or use provided vendor
    if args.vendor:
        vendor = args.vendor.upper()
        confidence = 100
        print(f"Using specified vendor: {vendor}")
    else:
        vendor, confidence = detect_instrument_type(str(input_path))
        print(f"Detected instrument: {vendor} (confidence: {confidence}%)")

        # Enforce confidence thresholds
        if confidence < 30:
            print(
                f"ERROR: Detection confidence too low ({confidence}%). Cannot proceed."
            )
            print("Please specify --vendor explicitly.")
            sys.exit(1)
        elif confidence < 60:
            warning_msg = f"WARNING: Low confidence detection ({confidence}%)."
            print(warning_msg)
            warnings.append(warning_msg)
            if not args.force:
                print("Use --force to proceed anyway (not recommended).")
                sys.exit(1)

    # Try allotropy first
    asm = convert_with_allotropy(str(input_path), vendor)
    used_fallback = False

    # Fall back to flexible parser
    if asm is None:
        print("\n" + "=" * 60)
        print("ALLOTROPY PARSING FAILED - USING REDUCED METADATA PARSER")
        print("=" * 60)
        print("Output will lack:")
        print("  - Calculated data traceability")
        print("  - Device control settings")
        print("  - Data processing metadata")
        print("\nNot suitable for:")
        print("  - Regulatory submissions")
        print("  - LIMS import with validation")
        print("=" * 60 + "\n")

        if not args.allow_fallback:
            print(
                "ERROR: Allotropy parsing failed. Use --allow-fallback to continue with"
            )
            print("simplified parser, but note that output will lack required metadata")
            print("for GxP compliance.")
            sys.exit(1)

        asm = flexible_parse(str(input_path), vendor)
        used_fallback = True
        warnings.append("Used fallback parser - reduced metadata")

    if asm is None:
        print("Error: Could not convert file")
        sys.exit(1)

    # Add provenance metadata
    asm = add_provenance_metadata(
        asm, str(input_path), vendor, confidence, used_fallback, warnings
    )

    # Determine output path
    if args.output:
        output_path = Path(args.output)
    else:
        output_path = input_path.with_suffix(".asm.json")

    # Write to temporary file first
    temp_path = output_path.with_suffix(".tmp")

    try:
        with open(temp_path, "w") as f:
            json.dump(asm, f, indent=2, default=str)

        # Validate unless skipped
        if not args.skip_validation:
            print("Running validation...")
            try:
                from validate_asm import validate_asm

                result = validate_asm(str(temp_path))

                if not result.is_valid():
                    print("\n" + "=" * 60)
                    print("VALIDATION FAILED")
                    print("=" * 60)
                    for error in result.errors:
                        print(f"ERROR: {error}")
                    for warning in result.warnings:
                        print(f"WARNING: {warning}")
                    print("=" * 60)

                    # Remove temp file
                    temp_path.unlink()
                    print("\nValidation failed. Output file not created.")
                    sys.exit(1)
                else:
                    if result.warnings:
                        print("\nValidation warnings:")
                        for warning in result.warnings:
                            print(f"  WARNING: {warning}")
                    print("Validation passed.")
            except ImportError:
                print(
                    "Warning: validate_asm.py not found. Skipping validation. "
                    "Consider adding validation script."
                )

        # Move temp file to final location
        temp_path.replace(output_path)
        print(f"ASM output written to: {output_path}")

    except Exception as e:
        # Clean up temp file on error
        if temp_path.exists():
            temp_path.unlink()
        raise e

    # Optionally flatten
    if args.flatten:
        from flatten_asm import flatten_asm_to_csv

        flat_path = input_path.with_suffix(".flat.csv")
        flatten_asm_to_csv(asm, str(flat_path))
        print(f"Flattened CSV written to: {flat_path}")


if __name__ == "__main__":
    main()
````
