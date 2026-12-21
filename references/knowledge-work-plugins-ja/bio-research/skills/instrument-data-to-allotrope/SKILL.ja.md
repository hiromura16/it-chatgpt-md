# 測定機器の出力をAllotrope形式に変換する

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/SKILL.md`

## 定義情報

- 登録名　`instrument-data-to-allotrope`
- 用途　ラボ機器の出力ファイル(PDF、CSV、Excel、TXT)をAllotrope Simple Model(ASM)JSON形式に変換し、2D CSVをフラットにしました。 科学者がLIMSシステム、データレイク、下流分析のために機器データを標準化する必要がある場合は、このスキルを使用します。 機器タイプの自動検出に対応。 出力には、ASM JSON が搭載されているため、簡単にインポートできる CSV や、データエンジニア向けのエクスポート可能な Python コードも含まれています。 一般的なトリガーには、機器ファイル、ラボデータを標準化し、LIMS/ELNシステムへのアップロードのためのデータの準備、または製造パイプライン用のパーサコードを生成することが含まれます。


# 楽器データをAllotropeに変換する

機器ファイルを標準化されたAtotrope Simple Model(ASM)形式に変換し、LIMSアップロード、データレイク、またはデータエンジニアリングチームへの渡送を行います。

> **Note: これは例のスキルです**
>
> このスキルは、スキーマの変換を自動化し、楽器の出力を解析し、生産準備のコードを生成するために、データ工学タスクをサポートできるスキルを発揮します。
>
> **組織のカスタマイズ:**
> - 会社固有のスキーマやオントロジーマッピングを含む`references/`ファイルを変更します。
> - MCP サーバーを使用して、スキーマを定義するシステムに接続します(LIMS、データカタログ、またはスキーマレジストリなど)
> - 独自の機器フォーマットまたは内部データ規格を処理するために`scripts/`を拡張する
>
> このパターンは、フォーマット間で変換したり、組織の基準に対して検証する必要がある場合、データ変換ワークフローに適応できます。

## ワークフローの概要

1. **機器タイプを検知** ファイル内容(自動検出またはユーザー指定)から
2. **パースファイル** オールロティーライブラリ(native)またはフレキシブルフォールバックパーサーの使用
3. **出力を生成**:
   - ASM JSON(全球構造)
   - フラットテンデッドCSV(2Dの表形式)
   - Pythonパーザーコード(データエンジニアハンドオフ用)
4. **配送サービス** 概要と使用説明書のファイル

> **不確実性:** フィールドを ASM にマッピングする方法がわからない場合は、この生データや計算済みですか?デバイスの設定や環境条件?)、明確化のためにユーザーを尋ねます。ガイダンスについては、`references/field_classification_guide.md`を参照してくださいが、曖昧さが残っているときは、推測するのではなく、ユーザで確認します。

## 最初の手順

``````text
# 条件を最初に取付けて下さい
pip install allotropy pandas openpyxl pdfplumber --break-system-packages

# コアコンバージョン
from allotropy.parser_factory import Vendor
from allotropy.to_allotrope import allotrope_from_file

# オールトローピーで変換
asm = allotrope_from_file("instrument_data.csv", Vendor.BECKMAN_VI_CELL_BLU)
``````

## 出力形式の選択

**ASM JSON (デフォルト)** - 腫瘍学のURIと完全な皮質構造
- 最長: ASM、データレイク、長期アーカイブを期待するLIMSシステム
- Allotropeスキーマに対する検証

**フラットテンデッドCSV** - 2D 表表現
- 最適な:JSONサポートのないクイック分析、Excelユーザー、システム
- 各測定はメタデータで繰り返される1列になります

**両方とも** - 両方のフォーマットを最大柔軟性に生成

## 計算されたデータ処理

**重要:** 計算値/決定値から、個別の生の測定。

- **生データ** → `measurement-document` (ダイレクト・インストゥルメント・リーディング)
- **計算されたデータ** → `calculated-data-aggregate-document` (派生した値)

計算された値には、トレーサビリティを経由して含める必要があります `data-source-aggregate-document` :

``````text
"calculated-data-aggregate-document": {
  "calculated-data-document": [{
    "calculated-data-identifier": "SAMPLE_B1_DIN_001",
    "calculated-data-name": "DNA integrity number",
    "calculated-result": {"value": 9.5, "unit": "(unitless)"},
    "data-source-aggregate-document": {
      "data-source-document": [{
        "data-source-identifier": "SAMPLE_B1_MEASUREMENT",
        "data-source-feature": "electrophoresis trace"
      }]
    }
  }]
}
``````

**計算フィールドは、機器タイプで計算します。**
| アクセサリー | 計算された分野 |
|------------|-------------------|
| セルカウンター | 可燃性%、細胞密度希釈調整値 |
| 分光度計 | 濃度(吸収性から)、260/280比 |
| プレートリーダー | 標準曲線、%CV からの集中 |
| 電気泳動 | DIN/RIN、地域濃度、平均サイズ |
| qPCR | 相対的な量、折目の変更 |

生対計算分類に関する詳細なガイダンスは `references/field_classification_guide.md` を参照してください。

## 検証

ユーザに渡す前に ASM の出力を常に検証します。

``````text
python scripts/validate_asm.py output.json
python scripts/validate_asm.py output.json --reference known_good.json  # 参照と比較して下さい
python scripts/validate_asm.py output.json --strict  # 警告をエラーとして扱う
``````

**検証ルール:**
- Allotrope ASM仕様に基づく(2024)年12月
- 最近更新: 2026-01-07
- 出典 https://gitlab.com/allotrope-public/asm

**ソフト検証のアプローチ:**
未知の技術、単位、またはサンプルの役割は、前方互換性を可能にするために**警告**(エラーではありません)を生成します。 Allotropeが2024年12月以降に新しい値を追加した場合、バリデータはブロックしません。手動検証のためにそれらをフラグリングします。 `--strict`モードを使用して、厳格な検証が必要な場合は、警告をエラーとして扱います。

**チェック内容:**
- 正しい技術選択(例えば、マルチアナリントプロファイリング対プレートリーダー)
- フィールド命名規則(スペース区切り、ハイフェナートされていない)
- 計算されたデータはトレーサビリティ( `data-source-aggregate-document`)を持っています
- 測定値と計算値の固有の識別子が存在します
- 必須メタデータ提示
- 有効な単位およびサンプル ロール(未知の価値のための柔らかい検証と)

## 対応機器

リストの完全リストは`references/supported_instruments.md`を参照してください。 主な楽器:

| 分類 | ソリューション |
|----------|-------------|
| セルカウント | Vi-CELL BLU、V-CELL XR、NuccleoCounter |
| 分光器 | NanoDrop One/Eight/8000 , ナナカ |
| プレートリーダー | ソフトマックスプロ、EnVision、Gen5、CLARIOstar |
| ELISA | SoftMax Pro、BMG MARS、MSD Workbench のソフトウェア開発 |
| qPCR | QuantStudio、Bio-Rad CFX(バイオロード) |
| クロマトグラフィー | エムパワー、クロームレオン |

## 検出と解析戦略

### 層 1: ネイティブアソロティーパッシング (PREFERRED)
**まずはアソトロピーを試してみて下さい。** 利用可能なベンダーを直接確認:

``````text
from allotropy.parser_factory import Vendor

# サポートされているすべてのベンダーをリスト
for v in Vendor:
    print(f"{v.name}")

# 一般的なベンダー:
# AGILENT_TAPESTATION_ANALYSIS (TapStation XML 用)
# BECKMAN_VI_CELL_BLU
# THERMO_FISHER_NANODROP_EIGHT
# MOLDEV_SOFTMAX_PRO
# APPBIO_QUANTSTUDIO
# ・・・もっと
``````

**ユーザーがファイルを提供するとき、allotropyがマニュアルの解析に戻る前にサポートしているかどうかを確認してください。** `scripts/convert_to_asm.py` 自動検出は、アソロトロープベンダーのサブセットのみをカバーします。

### 層 2: 柔軟なフォールバックパーシング
**ツールをサポートしていない場合は、allotropy のみを使用してください。** このフォールバック:
- 生成しません。 `calculated-data-aggregate-document`
- 完全トレーサビリティは含まれていません
- ASM構造を簡素化

適用範囲が広いパーサーをと使用して下さい:
- コラム名 ふるまいマッチング
- ヘッダからのユニット抽出
- ファイル構造によるメタデータ抽出

### 層 3: PDF抽出
PDFファイルのみの場合、PDFplumberを使用してテーブルを抽出し、ティア2パーシングを適用します。

## 事前チェックリスト

カスタムパーザーを書く前に、ALWAYS:

1. **オールトロピーがサポートしているかどうかチェック** - 利用可能な場合、ネイティブパーサを使用する
2. **参照 ASM ファイルを見つける** - チェック `references/examples/` またはユーザーを尋ねる
3. **機器固有のガイドのレビュー** - チェック `references/instrument_guides/`
4. **参照に対して検証** - 実行 `validate_asm.py --reference &lt;file>`

## 避けるべき一般的な間違い

| みずき | 正しいアプローチ |
|---------|------------------|
| オブジェクトとしてマニフェスト | URL 文字列を使う |
| 下部ケース検出タイプ | 「前衛」ではなく「前衛」を使う |
| 「放出波長設定」 | 排出のための「デテクター波長設定」を使用して下さい |
| 1つの文書のすべての測定 | 井戸・試料位置によるグループ |
| ミス手順メタデータ | 測定ごとのすべてのデバイス設定を抽出する |

## データエンジニアのコードエクスポート

科学者が手渡すことができるスタンドアローンのPythonスクリプトを生成します。

``````text
# パーサコードのエクスポート
python scripts/export_parser.py --input "data.csv" --vendor "VI_CELL_BLU" --output "parser_script.py"
``````

エクスポートされたスクリプト:
- パンダ/アルバトロピーを超えて外部の依存性がない
- インラインドキュメントが含まれています
- ジュピューターノートで実行できます
- データパイプラインの制作準備は完了です

## ファイル構造

``````text
instrument-data-to-allotrope/
├──SKILL.md # このファイル
├──スクリプト/
│ ├── convert_to_asm.py # 主変換スクリプト
│ ├── flatten_asm.py # ASM → 2D CSV変換
│ ├── export_parser.py # スタンドアローンパーサコードを生成
│ └ validate_asm.py # ASM の出力品質を検証
└──参考文献/
    ├── supported_instruments.md # Vendor enums のフルインストゥルメントリスト
    ├── asm_schema_overview.md # ASM構造参照
    ├── field_classification_guide.md # 異なるフィールドタイプを置く場所
    └── flattening_guide.md # フラットテンディングの仕組み
``````

## 利用事例

### 例1:V-CELL BLUファイル
``````text
ユーザ: 「このセルをアエロト フォーマットにカウントする」
[アップロード viCell_Results.xlsx ]

クラウデ:
1. ヴィセルBLU(95%)の検出
2. オールトロピーネイティブパーサを使用した変換
3. 出力:
   - viCell_Results_asm.json (フルASM)
   - viCell_Results_flat.csv(2D形式)
   - viCell_parser.py (コードのエクスポート)
``````

### 例2:コードハンドオフのリクエスト
``````text
ユーザー:「ナノドロップファイルを解析するためにデータエンジニアコードを付与する必要があります」

クラウデ:
1. 自在に含まれている Python スクリプトを生成
2. サンプル入出力を含む
3. 想定される文書
4. ジュピューターノート版を提供
``````

### 例3: LIMS-ready フラット 出力
``````text
ユーザ: 「このELISAデータをCSVに変換して、LIMSにアップロードできます」

クラウデ:
1. プレートリーダーのデータ
2. 列でフラットなCSVを生成します。
   - sample_identifier, well_position, measurement_value, measurement_unit
   - instrument_serial_number, analysis_datetime, assay_type
3. 一般的なLIMSインポート要件に対して検証
``````

## 実装ノート

### アレルギー性アレルギー症の感染
``````text
pip install allotropy --break-system-packages
``````

### パースの故障の処理
アレルギー性ネイティブパッシングが失敗した場合:
1. デバッグ用のエラーをログに記録する
2. フレキシブルパーザーへのフォールバック
3. ユーザへのメタデータ完全性を低下させるレポート
4. 楽器から異なるフォーマットをエクスポートする提案

### ASM スキーマの検証
利用可能な場合、Allotropeスキーマに対する出力を検証します。
``````text
import jsonschema
# リファレンス内のスキーマ URL/ asm_schema_overview.md
``````

---

<details>
<summary>原文を開く</summary>

````text
---
name: instrument-data-to-allotrope
description: Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV. Use this skill when scientists need to standardize instrument data for LIMS systems, data lakes, or downstream analysis. Supports auto-detection of instrument types. Outputs include full ASM JSON, flattened CSV for easy import, and exportable Python code for data engineers. Common triggers include converting instrument files, standardizing lab data, preparing data for upload to LIMS/ELN systems, or generating parser code for production pipelines.
---

# Instrument Data to Allotrope Converter

Convert instrument files into standardized Allotrope Simple Model (ASM) format for LIMS upload, data lakes, or handoff to data engineering teams.

> **Note: This is an Example Skill**
>
> This skill demonstrates how skills can support your data engineering tasks—automating schema transformations, parsing instrument outputs, and generating production-ready code.
>
> **To customize for your organization:**
> - Modify the `references/` files to include your company's specific schemas or ontology mappings
> - Use an MCP server to connect to systems that define your schemas (e.g., your LIMS, data catalog, or schema registry)
> - Extend the `scripts/` to handle proprietary instrument formats or internal data standards
>
> This pattern can be adapted for any data transformation workflow where you need to convert between formats or validate against organizational standards.

## Workflow Overview

1. **Detect instrument type** from file contents (auto-detect or user-specified)
2. **Parse file** using allotropy library (native) or flexible fallback parser
3. **Generate outputs**:
   - ASM JSON (full semantic structure)
   - Flattened CSV (2D tabular format)
   - Python parser code (for data engineer handoff)
4. **Deliver** files with summary and usage instructions

> **When Uncertain:** If you're unsure how to map a field to ASM (e.g., is this raw data or calculated? device setting or environmental condition?), ask the user for clarification. Refer to `references/field_classification_guide.md` for guidance, but when ambiguity remains, confirm with the user rather than guessing.

## Quick Start

```python
# Install requirements first
pip install allotropy pandas openpyxl pdfplumber --break-system-packages

# Core conversion
from allotropy.parser_factory import Vendor
from allotropy.to_allotrope import allotrope_from_file

# Convert with allotropy
asm = allotrope_from_file("instrument_data.csv", Vendor.BECKMAN_VI_CELL_BLU)
```

## Output Format Selection

**ASM JSON (default)** - Full semantic structure with ontology URIs
- Best for: LIMS systems expecting ASM, data lakes, long-term archival
- Validates against Allotrope schemas

**Flattened CSV** - 2D tabular representation
- Best for: Quick analysis, Excel users, systems without JSON support
- Each measurement becomes one row with metadata repeated

**Both** - Generate both formats for maximum flexibility

## Calculated Data Handling

**IMPORTANT:** Separate raw measurements from calculated/derived values.

- **Raw data** → `measurement-document` (direct instrument readings)
- **Calculated data** → `calculated-data-aggregate-document` (derived values)

Calculated values MUST include traceability via `data-source-aggregate-document`:

```json
"calculated-data-aggregate-document": {
  "calculated-data-document": [{
    "calculated-data-identifier": "SAMPLE_B1_DIN_001",
    "calculated-data-name": "DNA integrity number",
    "calculated-result": {"value": 9.5, "unit": "(unitless)"},
    "data-source-aggregate-document": {
      "data-source-document": [{
        "data-source-identifier": "SAMPLE_B1_MEASUREMENT",
        "data-source-feature": "electrophoresis trace"
      }]
    }
  }]
}
```

**Common calculated fields by instrument type:**
| Instrument | Calculated Fields |
|------------|-------------------|
| Cell counter | Viability %, cell density dilution-adjusted values |
| Spectrophotometer | Concentration (from absorbance), 260/280 ratio |
| Plate reader | Concentrations from standard curve, %CV |
| Electrophoresis | DIN/RIN, region concentrations, average sizes |
| qPCR | Relative quantities, fold change |

See `references/field_classification_guide.md` for detailed guidance on raw vs. calculated classification.

## Validation

Always validate ASM output before delivering to the user:

```bash
python scripts/validate_asm.py output.json
python scripts/validate_asm.py output.json --reference known_good.json  # Compare to reference
python scripts/validate_asm.py output.json --strict  # Treat warnings as errors
```

**Validation Rules:**
- Based on Allotrope ASM specification (December 2024)
- Last updated: 2026-01-07
- Source: https://gitlab.com/allotrope-public/asm

**Soft Validation Approach:**
Unknown techniques, units, or sample roles generate **warnings** (not errors) to allow for forward compatibility. If Allotrope adds new values after December 2024, the validator won't block them—it will flag them for manual verification. Use `--strict` mode to treat warnings as errors if you need stricter validation.

**What it checks:**
- Correct technique selection (e.g., multi-analyte profiling vs plate reader)
- Field naming conventions (space-separated, not hyphenated)
- Calculated data has traceability (`data-source-aggregate-document`)
- Unique identifiers exist for measurements and calculated values
- Required metadata present
- Valid units and sample roles (with soft validation for unknown values)

## Supported Instruments

See `references/supported_instruments.md` for complete list. Key instruments:

| Category | Instruments |
|----------|-------------|
| Cell Counting | Vi-CELL BLU, Vi-CELL XR, NucleoCounter |
| Spectrophotometry | NanoDrop One/Eight/8000, Lunatic |
| Plate Readers | SoftMax Pro, EnVision, Gen5, CLARIOstar |
| ELISA | SoftMax Pro, BMG MARS, MSD Workbench |
| qPCR | QuantStudio, Bio-Rad CFX |
| Chromatography | Empower, Chromeleon |

## Detection & Parsing Strategy

### Tier 1: Native allotropy parsing (PREFERRED)
**Always try allotropy first.** Check available vendors directly:

```python
from allotropy.parser_factory import Vendor

# List all supported vendors
for v in Vendor:
    print(f"{v.name}")

# Common vendors:
# AGILENT_TAPESTATION_ANALYSIS  (for TapeStation XML)
# BECKMAN_VI_CELL_BLU
# THERMO_FISHER_NANODROP_EIGHT
# MOLDEV_SOFTMAX_PRO
# APPBIO_QUANTSTUDIO
# ... many more
```

**When the user provides a file, check if allotropy supports it before falling back to manual parsing.** The `scripts/convert_to_asm.py` auto-detection only covers a subset of allotropy vendors.

### Tier 2: Flexible fallback parsing
**Only use if allotropy doesn't support the instrument.** This fallback:
- Does NOT generate `calculated-data-aggregate-document`
- Does NOT include full traceability
- Produces simplified ASM structure

Use flexible parser with:
- Column name fuzzy matching
- Unit extraction from headers
- Metadata extraction from file structure

### Tier 3: PDF extraction
For PDF-only files, extract tables using pdfplumber, then apply Tier 2 parsing.

## Pre-Parsing Checklist

Before writing a custom parser, ALWAYS:

1. **Check if allotropy supports it** - Use native parser if available
2. **Find a reference ASM file** - Check `references/examples/` or ask user
3. **Review instrument-specific guide** - Check `references/instrument_guides/`
4. **Validate against reference** - Run `validate_asm.py --reference <file>`

## Common Mistakes to Avoid

| Mistake | Correct Approach |
|---------|------------------|
| Manifest as object | Use URL string |
| Lowercase detection types | Use "Absorbance" not "absorbance" |
| "emission wavelength setting" | Use "detector wavelength setting" for emission |
| All measurements in one document | Group by well/sample location |
| Missing procedure metadata | Extract ALL device settings per measurement |

## Code Export for Data Engineers

Generate standalone Python scripts that scientists can hand off:

```python
# Export parser code
python scripts/export_parser.py --input "data.csv" --vendor "VI_CELL_BLU" --output "parser_script.py"
```

The exported script:
- Has no external dependencies beyond pandas/allotropy
- Includes inline documentation
- Can run in Jupyter notebooks
- Is production-ready for data pipelines

## File Structure

```
instrument-data-to-allotrope/
├── SKILL.md                          # This file
├── scripts/
│   ├── convert_to_asm.py            # Main conversion script
│   ├── flatten_asm.py               # ASM → 2D CSV conversion
│   ├── export_parser.py             # Generate standalone parser code
│   └── validate_asm.py              # Validate ASM output quality
└── references/
    ├── supported_instruments.md     # Full instrument list with Vendor enums
    ├── asm_schema_overview.md       # ASM structure reference
    ├── field_classification_guide.md # Where to put different field types
    └── flattening_guide.md          # How flattening works
```

## Usage Examples

### Example 1: Vi-CELL BLU file
```
User: "Convert this cell counting data to Allotrope format"
[uploads viCell_Results.xlsx]

Claude:
1. Detects Vi-CELL BLU (95% confidence)
2. Converts using allotropy native parser
3. Outputs:
   - viCell_Results_asm.json (full ASM)
   - viCell_Results_flat.csv (2D format)
   - viCell_parser.py (exportable code)
```

### Example 2: Request for code handoff
```
User: "I need to give our data engineer code to parse NanoDrop files"

Claude:
1. Generates self-contained Python script
2. Includes sample input/output
3. Documents all assumptions
4. Provides Jupyter notebook version
```

### Example 3: LIMS-ready flattened output
```
User: "Convert this ELISA data to a CSV I can upload to our LIMS"

Claude:
1. Parses plate reader data
2. Generates flattened CSV with columns:
   - sample_identifier, well_position, measurement_value, measurement_unit
   - instrument_serial_number, analysis_datetime, assay_type
3. Validates against common LIMS import requirements
```

## Implementation Notes

### Installing allotropy
```bash
pip install allotropy --break-system-packages
```

### Handling parse failures
If allotropy native parsing fails:
1. Log the error for debugging
2. Fall back to flexible parser
3. Report reduced metadata completeness to user
4. Suggest exporting different format from instrument

### ASM Schema Validation
Validate output against Allotrope schemas when available:
```python
import jsonschema
# Schema URLs in references/asm_schema_overview.md
```
````

</details>
