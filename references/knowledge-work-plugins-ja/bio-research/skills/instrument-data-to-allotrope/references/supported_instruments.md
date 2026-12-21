# 対応機器

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/references/supported_instruments.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/references/supported_instruments.md`

# 対応機器

## このスキル変換はどのような機能がありますか?

**Allotropeスキーマにマップする任意の機器データが変換できます。** スキルは、階層のパーシングアプローチを使用します。

1. **ネイティブアソトロピーパーサー**(以下にリスト) - ベンダー固有のフォーマットに対して検証された、最も高い忠実度
2. **適用範囲が広いフォールバックのパーサ** - ASM フィールドに列をマッピングすることで、任意の表データ(CSV、Excel、TXT)を処理する
3. **PDF抽出** - PDFからテーブルを抽出し、柔軟にパーシングを適用します

下記の機器がリストされていない場合、データに認識できる測定フィールド(サンプルID、値、単位、タイムスタンプなど)を ASM のテクニックスキーマにマップする限り、スキルは引き続き変換できます。

---

## ネイティブアオトロピーパーサーによるインスツルメンツ

次の機器は、そのベンダーの列の値でallotropyライブラリ内のパーサを最適化しました。

## セルカウント

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| バックマン・コールターV-CELL BLU | `BECKMAN_VI_CELL_BLU` | .csvの |
| バックマン・コールターV-CELL XR | `BECKMAN_VI_CELL_XR` | .txt, .xls, .xlsx |
| ケモメテックヌクレオビュー NC-200 | `CHEMOMETEC_NUCLEOVIEW` | .xlsxの |
| ケモメテックNCビュー | `CHEMOMETEC_NC_VIEW` | .xlsxの |
| 重力マトリックス | `REVVITY_MATRIX` | .csvの |

## 分光測定(UV-Vis)

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| サーモフィッシャーナノドロープワン | `THERMO_FISHER_NANODROP_ONE` | .csv、.xlsxの |
| サーモフィッシャーナノドロープ8 | `THERMO_FISHER_NANODROP_EIGHT` | .tsv, .txt の一覧 |
| サーモフィッシャーナノドロップ8000 | `THERMO_FISHER_NANODROP_8000` | .csvの |
| 未定のラボ 月極 | `UNCHAINED_LABS_LUNATIC` | .csv、.xlsxの |
| サーモフィッシャー遺伝子30 | `THERMO_FISHER_GENESYS30` | .csvの |

## プレートリーダー(マルチモード、吸光、蛍光)

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| 分子装置SoftMaxプロ | `MOLDEV_SOFTMAX_PRO` | .txt の |
| パーキンエルマー・エンビジョン | `PERKIN_ELMER_ENVISION` | .csvの |
| アクセシビリティーGen5(バイオテック) | `AGILENT_GEN5` | .xlsxの |
| 素晴らしいGen5画像 | `AGILENT_GEN5_IMAGE` | .xlsxの |
| BMGマーズ(CLARIOstar) | `BMG_MARS` | .csv, .txt の |
| BMG LabTechスマートコントロール | `BMG_LABTECH_SMART_CONTROL` | .csvの |
| サーモスカニ | `THERMO_SKANIT` | .xlsxの |
| レクビティカレイド | `REVVITY_KALEIDO` | .csvの |
| テカンマゼラン | `TECAN_MAGELLAN` | .xlsxの |

## ELISA/免疫アッセイ

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| 分子装置SoftMaxプロ | `MOLDEV_SOFTMAX_PRO` | .txt の |
| MSDワークディスカバリーベンチ | `MSD_WORKBENCH` | .txt の |
| MSD 方法マインド | `METHODICAL_MIND` | .xlsxの |
| BMGマーズ | `BMG_MARS` | .csv, .txt の |

## qPCR/PCR

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| 応用バイオシステム QuantStudio | `APPBIO_QUANTSTUDIO` | .xlsxの |
| 応用バイオシステム QuantStudio デザイン & 分析 | `APPBIO_QUANTSTUDIO_DESIGNANALYSIS` | .xlsx、.csv |
| バイオ ロード CFX Maestro | `BIORAD_CFX_MAESTRO` | .csv、.xlsxの |
| ロチェ・ライトカー | `ROCHE_LIGHTCYCLER` | .txt の |

## クロマトグラフィー(HPLC、LC)

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| ウォーターズエンパワー | `WATERS_EMPOWER` | .xmlの |
| サーモフィッシャークロームレオン | `THERMO_FISHER_CHROMELEON` | .xmlの |
| アクセシビリティ | `AGILENT_CHEMSTATION` | .csvの |

## 電気泳動

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| テープの加工 | `AGILENT_TAPESTATION` | .csvの |
| パーキンエルマーラボチップ | `PERKIN_ELMER_LABCHIP` | .csvの |

## フローサイトメトリー

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| BDバイオサイエンス FACSDiva | `BD_BIOSCIENCES_FACSDIVA` | .xmlの |
| FlowJo | `FLOWJO` | .wspの特長 |

## ソリューション分析

| アクセサリー | ベンダーの列 | ファイルの種類 |
|------------|-------------|------------|
| ロチェ・セデックス バイオHT | `ROCHE_CEDEX_BIOHT` | .xlsxの |
| バックマン・コールター・バイオメック | `BECKMAN_COULTER_BIOMEK` | .csvの |

## 自動検出パターン

パターンを使用してファイルの内容から、機器の型を識別しようとするスキル:

### ヴィセル・ブル
- コラムヘッダ:「サンプルID」「対応セル(x10^6セル/mL)」「Viability (%)」
- ファイル構造: 特定の列の順序が付いているCSV

### ヴィセルXR
- コラムヘッダ:「サンプル」、総セル/ml、「変数セル/ml」
- 複数のエクスポート形式をサポート

### NanoDrop
- コラムヘッダ:「サンプル名」「ナクレック酸円錐形」、A260、A280」
- 260/280および260/230の比率のコラム

### プレートリーダー(一般)
- よく識別子(A1-H12パターン)
- 「プレート」「ウェル」「サンプル」の列
- メタデータヘッダでブロックベース構造

### ELISA
- 集中の標準的なカーブ データ
- OD/absorbanceの読書
- Sample/blank/standard 分類

## Vendor Enumsの使用

``````text
from allotropy.parser_factory import Vendor
from allotropy.to_allotrope import allotrope_from_file

# サポートされているすべてのベンダーをリスト
for v in Vendor:
    print(f"{v.name}: {v.value}")

# 変換ファイル
asm = allotrope_from_file("data.csv", Vendor.BECKMAN_VI_CELL_BLU)
``````

## サポートされているステータスの確認

``````text
from allotropy.parser_factory import get_parser

# ベンダー/ファイルコンボがサポートされているかどうかをチェックする
try:
    parser = get_parser(Vendor.BECKMAN_VI_CELL_BLU)
    print("Supported!")
except Exception as e:
    print(f"Not supported: {e}")
``````

---

<details>
<summary>原文を開く</summary>

````text
# Supported Instruments

## What Can This Skill Convert?

**Any instrument data that maps to an Allotrope schema can be converted.** The skill uses a tiered parsing approach:

1. **Native allotropy parsers** (listed below) - Highest fidelity, validated against vendor-specific formats
2. **Flexible fallback parser** - Handles any tabular data (CSV, Excel, TXT) by mapping columns to ASM fields
3. **PDF extraction** - Extracts tables from PDFs, then applies flexible parsing

If your instrument isn't listed below, the skill can still convert it as long as your data contains recognizable measurement fields (sample IDs, values, units, timestamps, etc.) that map to an ASM technique schema.

---

## Instruments with Native Allotropy Parsers

The following instruments have optimized parsers in the allotropy library with their Vendor enum values.

## Cell Counting

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Beckman Coulter Vi-CELL BLU | `BECKMAN_VI_CELL_BLU` | .csv |
| Beckman Coulter Vi-CELL XR | `BECKMAN_VI_CELL_XR` | .txt, .xls, .xlsx |
| ChemoMetec NucleoView NC-200 | `CHEMOMETEC_NUCLEOVIEW` | .xlsx |
| ChemoMetec NC-View | `CHEMOMETEC_NC_VIEW` | .xlsx |
| Revvity Matrix | `REVVITY_MATRIX` | .csv |

## Spectrophotometry (UV-Vis)

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Thermo Fisher NanoDrop One | `THERMO_FISHER_NANODROP_ONE` | .csv, .xlsx |
| Thermo Fisher NanoDrop Eight | `THERMO_FISHER_NANODROP_EIGHT` | .tsv, .txt |
| Thermo Fisher NanoDrop 8000 | `THERMO_FISHER_NANODROP_8000` | .csv |
| Unchained Labs Lunatic | `UNCHAINED_LABS_LUNATIC` | .csv, .xlsx |
| Thermo Fisher Genesys 30 | `THERMO_FISHER_GENESYS30` | .csv |

## Plate Readers (Multi-mode, Absorbance, Fluorescence)

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Molecular Devices SoftMax Pro | `MOLDEV_SOFTMAX_PRO` | .txt |
| PerkinElmer EnVision | `PERKIN_ELMER_ENVISION` | .csv |
| Agilent Gen5 (BioTek) | `AGILENT_GEN5` | .xlsx |
| Agilent Gen5 Image | `AGILENT_GEN5_IMAGE` | .xlsx |
| BMG MARS (CLARIOstar) | `BMG_MARS` | .csv, .txt |
| BMG LabTech Smart Control | `BMG_LABTECH_SMART_CONTROL` | .csv |
| Thermo SkanIt | `THERMO_SKANIT` | .xlsx |
| Revvity Kaleido | `REVVITY_KALEIDO` | .csv |
| Tecan Magellan | `TECAN_MAGELLAN` | .xlsx |

## ELISA / Immunoassay

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Molecular Devices SoftMax Pro | `MOLDEV_SOFTMAX_PRO` | .txt |
| MSD Discovery Workbench | `MSD_WORKBENCH` | .txt |
| MSD Methodical Mind | `METHODICAL_MIND` | .xlsx |
| BMG MARS | `BMG_MARS` | .csv, .txt |

## qPCR / PCR

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Applied Biosystems QuantStudio | `APPBIO_QUANTSTUDIO` | .xlsx |
| Applied Biosystems QuantStudio Design & Analysis | `APPBIO_QUANTSTUDIO_DESIGNANALYSIS` | .xlsx, .csv |
| Bio-Rad CFX Maestro | `BIORAD_CFX_MAESTRO` | .csv, .xlsx |
| Roche LightCycler | `ROCHE_LIGHTCYCLER` | .txt |

## Chromatography (HPLC, LC)

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Waters Empower | `WATERS_EMPOWER` | .xml |
| Thermo Fisher Chromeleon | `THERMO_FISHER_CHROMELEON` | .xml |
| Agilent ChemStation | `AGILENT_CHEMSTATION` | .csv |

## Electrophoresis

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Agilent TapeStation | `AGILENT_TAPESTATION` | .csv |
| PerkinElmer LabChip | `PERKIN_ELMER_LABCHIP` | .csv |

## Flow Cytometry

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| BD Biosciences FACSDiva | `BD_BIOSCIENCES_FACSDIVA` | .xml |
| FlowJo | `FLOWJO` | .wsp |

## Solution Analysis

| Instrument | Vendor Enum | File Types |
|------------|-------------|------------|
| Roche Cedex BioHT | `ROCHE_CEDEX_BIOHT` | .xlsx |
| Beckman Coulter Biomek | `BECKMAN_COULTER_BIOMEK` | .csv |

## Auto-Detection Patterns

The skill attempts to identify instrument type from file contents using these patterns:

### Vi-CELL BLU
- Column headers: "Sample ID", "Viable cells (x10^6 cells/mL)", "Viability (%)"
- File structure: CSV with specific column order

### Vi-CELL XR
- Column headers: "Sample", "Total cells/ml", "Viable cells/ml"
- Multiple export formats supported

### NanoDrop
- Column headers: "Sample Name", "Nucleic Acid Conc.", "A260", "A280"
- 260/280 and 260/230 ratio columns

### Plate Readers (General)
- Well identifiers (A1-H12 pattern)
- "Plate", "Well", "Sample" columns
- Block-based structure with metadata headers

### ELISA
- Standard curve data with concentrations
- OD/absorbance readings
- Sample/blank/standard classification

## Using Vendor Enums

```python
from allotropy.parser_factory import Vendor
from allotropy.to_allotrope import allotrope_from_file

# List all supported vendors
for v in Vendor:
    print(f"{v.name}: {v.value}")

# Convert file
asm = allotrope_from_file("data.csv", Vendor.BECKMAN_VI_CELL_BLU)
```

## Checking Supported Status

```python
from allotropy.parser_factory import get_parser

# Check if a vendor/file combo is supported
try:
    parser = get_parser(Vendor.BECKMAN_VI_CELL_BLU)
    print("Supported!")
except Exception as e:
    print(f"Not supported: {e}")
```
````

</details>
