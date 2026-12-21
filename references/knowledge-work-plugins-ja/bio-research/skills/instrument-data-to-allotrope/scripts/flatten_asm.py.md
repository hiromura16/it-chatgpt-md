# Pythonの処理　flatten_asm.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/scripts/flatten_asm.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/scripts/flatten_asm.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　フラットテン ASM JSON から 2D CSV
- `5行`　階層的なAllotropeシンプルなモデル(ASM)JSONをフラットな表形式に変換
- `6行`　LIMS のインポート、スプレッドシート分析、データベースの読み込みに適しています。
- `28行`　「「文書構造から ASM の技法タイプを検知」」
- `30行`　もし key.endswith("-aggregate-document") の場合:
- `31行`　戻りキー.replace("-aggregate-document", "")
- `35行`　def flatten_value (値: 任意の, 接頭辞: str = "") -> Dict[str, Any]:
- `37行`　値の量を1つのASM値をフラットにし、値の量を処理します。
- `39行`　{ column_name : value} のインデックスを返す
- `44行`　値の "value" の場合:
- `45行`　値の datum パターン
- `47行`　値の "unit" の場合:
- `50行`　ネストされたディクター - 再発
- `53行`　nested_prefix = f"{prefix}_{ clean_key }" 接頭辞が他の場合 clean_key
- `56行`　配列 - アイテムのデータキューブやリストになる可能性があります
- `58行`　オブジェクトのリスト - これは葉レベルでは起こりません
- `61行`　シンプルな配列 - JSON 文字列として格納
- `64行`　Scalar 値
- `71行`　「ASMのデバイス・インストラメント情報を引き出す」
- `88行`　フラットテン ASM JSON 行の辞書のリスト。
- `90行`　各測定はメタデータで繰り返される1列になります。
- `95行`　デバイス情報抽出(全列に共有)
- `97行`　device_info = {k: k の v, v で device_info.items () v が None} でない場合
- `99行`　測定にナビゲート
- `107行`　測定の集計を得る
- `110行`　一般的な測定メタデータを抽出する
- `113行`　キー == "測定ドキュメント" の場合:
- `118行`　elif インスタンス(値、ディクテーション)と値(値)
- `120行`　値の "unit" の場合:
- `123行`　各測定を行として抽出して下さい
- `140行`　ASMをフラットにし、CSVファイルへ書き込む。
- `143行`　asm: ASM JSON辞書をパース
- `144行`　output_path : 出力CSVのパス
- `148行`　CSV出力にはパンダが必要です。インストールしてください: pip install pandas
- `154行`　print(「警告:平坦化した測定値なし」)
- `155行`　ヘッダーで空のCSVを作成する
- `156行`　open( output_path , "w") を f として指定します。
- `157行`　f.write("# ASM\n で見つかった測定値なし")
- `162行`　読みやすくするためのカラムを並べ替える
- `178行`　残り = c が c でなければ df.columns の c は ordered_cols にない
- `186行`　ASMをフラットにし、行と列で辞書として返します。
- `188行`　ノンCSV出力や加工に便利な機能です。
- `198行`　"rows": 行列のコロンの [[row.get(col)] の列の行の [
- `203行`　「メインエントリーポイント」
- `206行`　パーサ = argparse.ArgumentParser(description="Flatten ASM JSON から CSV")
- `207行`　parser.add_argument(「入力」、ヘルプ「入力ASM JSONファイル」)
- `209行`　"--output", "-o", help="Output CSV パス (デフォルト: input_flat.csv )"
- `215行`　help="Output 形式 (デフォルト: csv)",
- `222行`　print(f"Error: ファイルが未発見: {args.input}")
- `225行`　ASM をロードして下さい
- `229行`　出力パスを決定する
- `233行`　args.format == "csv" が ".flat.csv" の場合、suffix = ".flat.csv" は ".flat.json" となります。
- `236行`　フラットテンと書き
- `237行`　args.format == "csv" の場合:
- `241行`　open( output_path , "w") を f として指定します。
- `244行`　print(f"Flattened output に書かれています: { output_path }")
- `246行`　レポートの統計

---

## 原文

````text
#!/usr/bin/env python3
"""
Flatten ASM JSON to 2D CSV

Converts hierarchical Allotrope Simple Model (ASM) JSON to flat tabular format
suitable for LIMS import, spreadsheet analysis, or database loading.

Usage:
    python flatten_asm.py <input_asm.json> [--output OUTPUT.csv]
"""

import json
import sys
import re
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

try:
    import pandas as pd

    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False


def detect_technique(asm: Dict[str, Any]) -> str:
    """Detect the ASM technique type from document structure."""
    for key in asm.keys():
        if key.endswith("-aggregate-document"):
            return key.replace("-aggregate-document", "")
    return "generic"


def flatten_value(value: Any, prefix: str = "") -> Dict[str, Any]:
    """
    Flatten a single ASM value, handling value datum patterns.

    Returns dict of {column_name: value}
    """
    result = {}

    if isinstance(value, dict):
        if "value" in value:
            # Value datum pattern
            result[prefix] = value["value"]
            if "unit" in value:
                result[f"{prefix}_unit"] = value["unit"]
        else:
            # Nested dict - recurse
            for k, v in value.items():
                clean_key = k.replace("-", "_")
                nested_prefix = f"{prefix}_{clean_key}" if prefix else clean_key
                result.update(flatten_value(v, nested_prefix))
    elif isinstance(value, list):
        # Array - could be data cube or list of items
        if len(value) > 0 and isinstance(value[0], dict):
            # List of objects - this shouldn't happen at leaf level
            result[prefix] = json.dumps(value)
        else:
            # Simple array - store as JSON string
            result[prefix] = json.dumps(value)
    else:
        # Scalar value
        result[prefix] = value

    return result


def extract_device_info(asm: Dict[str, Any], technique: str) -> Dict[str, Any]:
    """Extract device/instrument information from ASM."""
    agg_key = f"{technique}-aggregate-document"
    agg_doc = asm.get(agg_key, {})

    device = agg_doc.get("device-system-document", {})

    return {
        "instrument_serial_number": device.get("device-identifier"),
        "instrument_model": device.get("model-number"),
        "instrument_manufacturer": device.get("product-manufacturer"),
        "software_name": device.get("software-name"),
        "software_version": device.get("software-version"),
    }


def flatten_asm(asm: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Flatten ASM JSON to list of row dictionaries.

    Each measurement becomes one row with metadata repeated.
    """
    technique = detect_technique(asm)
    rows = []

    # Extract device info (shared across all rows)
    device_info = extract_device_info(asm, technique)
    device_info = {k: v for k, v in device_info.items() if v is not None}

    # Navigate to measurements
    agg_key = f"{technique}-aggregate-document"
    agg_doc = asm.get(agg_key, {})

    doc_key = f"{technique}-document"
    technique_docs = agg_doc.get(doc_key, [])

    for doc in technique_docs:
        # Get measurement aggregate
        meas_agg = doc.get("measurement-aggregate-document", {})

        # Extract common measurement metadata
        common_meta = {}
        for key, value in meas_agg.items():
            if key == "measurement-document":
                continue
            clean_key = key.replace("-", "_")
            if isinstance(value, (str, int, float, bool)):
                common_meta[clean_key] = value
            elif isinstance(value, dict) and "value" in value:
                common_meta[clean_key] = value["value"]
                if "unit" in value:
                    common_meta[f"{clean_key}_unit"] = value["unit"]

        # Extract each measurement as a row
        measurements = meas_agg.get("measurement-document", [])
        for meas in measurements:
            row = {**device_info, **common_meta}

            for key, value in meas.items():
                clean_key = key.replace("-", "_")
                flattened = flatten_value(value, clean_key)
                row.update(flattened)

            rows.append(row)

    return rows


def flatten_asm_to_csv(asm: Dict[str, Any], output_path: str) -> None:
    """
    Flatten ASM and write to CSV file.

    Args:
        asm: Parsed ASM JSON dictionary
        output_path: Path for output CSV
    """
    if not PANDAS_AVAILABLE:
        raise ImportError(
            "pandas is required for CSV output. Install with: pip install pandas"
        )

    rows = flatten_asm(asm)

    if not rows:
        print("Warning: No measurements found to flatten")
        # Create empty CSV with header
        with open(output_path, "w") as f:
            f.write("# No measurements found in ASM\n")
        return

    df = pd.DataFrame(rows)

    # Reorder columns for readability
    priority_cols = [
        "sample_identifier",
        "sample_id",
        "well_location",
        "well_position",
        "measurement_time",
        "measurement_datetime",
        "analyst",
    ]

    ordered_cols = []
    for col in priority_cols:
        if col in df.columns:
            ordered_cols.append(col)

    remaining = [c for c in df.columns if c not in ordered_cols]
    df = df[ordered_cols + remaining]

    df.to_csv(output_path, index=False)


def flatten_asm_to_dict(asm: Dict[str, Any]) -> Dict[str, Any]:
    """
    Flatten ASM and return as dictionary with rows and columns.

    Useful for non-CSV outputs or further processing.
    """
    rows = flatten_asm(asm)

    if not rows:
        return {"columns": [], "rows": []}

    columns = list(rows[0].keys())
    return {
        "columns": columns,
        "rows": [[row.get(col) for col in columns] for row in rows],
    }


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description="Flatten ASM JSON to CSV")
    parser.add_argument("input", help="Input ASM JSON file")
    parser.add_argument(
        "--output", "-o", help="Output CSV path (default: input_flat.csv)"
    )
    parser.add_argument(
        "--format",
        choices=["csv", "json"],
        default="csv",
        help="Output format (default: csv)",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {args.input}")
        sys.exit(1)

    # Load ASM
    with open(input_path) as f:
        asm = json.load(f)

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        suffix = ".flat.csv" if args.format == "csv" else ".flat.json"
        output_path = str(input_path.with_suffix("")) + suffix

    # Flatten and write
    if args.format == "csv":
        flatten_asm_to_csv(asm, output_path)
    else:
        result = flatten_asm_to_dict(asm)
        with open(output_path, "w") as f:
            json.dump(result, f, indent=2)

    print(f"Flattened output written to: {output_path}")

    # Report stats
    rows = flatten_asm(asm)
    print(f"  Rows: {len(rows)}")
    if rows:
        print(f"  Columns: {len(rows[0])}")


if __name__ == "__main__":
    main()
````
