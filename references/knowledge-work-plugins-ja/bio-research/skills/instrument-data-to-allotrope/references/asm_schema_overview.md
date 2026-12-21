# ASM スキーマの概要

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/references/asm_schema_overview.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/references/asm_schema_overview.md`

# ASM スキーマの概要

Allotrope Simple Model(ASM)は、ラボの計測データを意味するJSONベースの標準で、セマンティックな一貫性を保ちます。

## コアコンセプト

### 構造:
ASM は階層構造の文書構造を使用します。
- **マンフェスト** - オントロジーとスキーマへのリンク
- **コンテンツ** - 技術の実際の測定データ

### 主要コンポーネント

``````text
{
  "$asm.manifest": {
    "vocabulary": ["http://purl.allotrope.org/voc/afo/REC/2023/09/"],
    "contexts": ["http://purl.allotrope.org/json-ld/afo-context-REC-2023-09.jsonld"]
  },
  "<technique>-aggregate-document": {
    "device-system-document": { ... },
    "<technique>-document": [
      {
        "measurement-aggregate-document": {
          "measurement-document": [ ... ]
        }
      }
    ]
  }
}
``````

## 必須メタデータ文書

### データシステム文書
ASM 出力は、以下の文書を含む必要があります。
- `ASM file identifier` : 出力ファイル名
- `data system instance identifier` : システムIDまたは「N/A」
- `file name` : ソース入力ファイル名
- `UNC path` : ソースファイルへのパス
- `ASM converter name` : パーサ識別子 (例: " allotropy_beckman_coulter_biomek")
- `ASM converter version` : バージョン文字列
- `software name` : ソースファイルを生成するインストゥルメントソフトウェア

### デバイスシステム文書
ASM 出力は、以下の文書を含む必要があります。
- `equipment serial number` : 主軸シリアル
- `product manufacturer` : ベンダー名
- `device document` : サブコンポーネントの配列(プローブ、ポッドなど)
  - `device type` : 標準化型(例「液体ハンドラプローブヘッド」)
  - `device identifier` : 論理名(例、"Pod1"、シリアル番号なし)
  - `equipment serial number` : コンポーネントのシリアル
  - `product manufacturer` : コンポーネントベンダー

## ASM の技術が利用できる

ASM の公式リポジトリには、 **65 個の技術回路図** が含まれます。

``````text
吸収性、自動抵抗器、バランス、bgaの結合類縁、バルク密度、
細胞カウント、細胞培養分析装置、クロマトグラフィー、コードリーダー、導電性、
導電性、統合、dsc、dvs、電子版画、
電子分光器、電気泳動、流れ細胞測定、蛍光、
泡高さ、泡qualification、fplc、ftirのガスクロマトグラフィー、gc-ms、光沢、
熱タック、インピーダンス、lc-msの軽いobscurationの液体クロマトグラフィー、
損失乾燥、内腔、質量分析、代謝物分析装置、
多analyteプロファイリング、nephelometry、nmr、光学imaging、光学顕微鏡のコピー、
耐圧性、オーブンkf、pcr、ph、プレートリーダー、圧力監視、psd、ポンプ、
raman、rheometry、sem、解決analyzerの特定の回転、spectrophotometry、
かき混ぜ、表面区域分析、タブレット堅さ、温度監視、
抗張テスト、熱心分析、titration、紫外absorbance、
x-ray-powder-diffraction
``````

参照: https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm

## テクニックによる一般的なASMのスキーマ

以下は頻繁に使用される技術のための細部です:

### セルカウント
シェマ: `cell-counting/REC/2024/09/cell-counting.schema.json`

主分野:
- `viable-cell-density` (セル/mL)
- `viability` (パーセント)
- `total-cell-count`
- `dead-cell-count`
- `cell-diameter-distribution-datum`

### 分光測定(UV-Vis)
シェマ: `spectrophotometry/REC/2024/06/spectrophotometry.schema.json`

主分野:
- `absorbance` (寸法が不在)
- `wavelength` (nm)
- `transmittance` (パーセント)
- `pathlength` (cm)
- `concentration` ユニット

### プレートリーダー
シェマ: `plate-reader/REC/2024/06/plate-reader.schema.json`

主分野:
- `absorbance`
- `fluorescence`
- `luminescence`
- `well-location` (A1-H12)
- `plate-identifier`

### qPCR
シェマ: `pcr/REC/2024/06/pcr.schema.json`

主分野:
- `cycle-threshold-result`
- `amplification-efficiency`
- `melt-curve-datum`
- `target-DNA-description`

### クロマトグラフィー
シェマ: `liquid-chromatography/REC/2023/09/liquid-chromatography.schema.json`

主分野:
- `retention-time` (分)
- `peak-area`
- `peak-height`
- `peak-width`
- `chromatogram-data-cube`

## データパターン

### 価値の量
単位が付いている簡単な価値:
``````text
{
  "value": 1.5,
  "unit": "mL"
}
``````

### ダイアモンド・デム
関連値の収集:
``````text
{
  "measurement-aggregate-document": {
    "measurement-document": [
      { "viable-cell-density": {"value": 2.5e6, "unit": "(cell/mL)"} },
      { "viability": {"value": 95.2, "unit": "%"} }
    ]
  }
}
``````

### データキューブ
多次元配列データ:
``````text
{
  "cube-structure": {
    "dimensions": [{"@componentDatatype": "double", "concept": "elapsed time"}],
    "measures": [{"@componentDatatype": "double", "concept": "absorbance"}]
  },
  "data": {
    "dimensions": [[0, 1, 2, 3, 4]],
    "measures": [[0.1, 0.2, 0.3, 0.4, 0.5]]
  }
}
``````

## 検証

正規スキーマに対してASM出力を検証します。

``````text
import json
import jsonschema
from urllib.request import urlopen

# ASMの出力を荷を積んで下さい
with open("output.json") as f:
    asm = json.load(f)

# manifest からスキーマ URL を取得する
schema_url = asm.get("$asm.manifest", {}).get("$ref")

# 検証(シンプル化 - より複雑な検証)
# Note: フル検証では$refリファレンスを解決する必要があります
``````

## シェマリポジトリ

オフィシャルスキーマ: https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm

スキーマの構造:
``````text
json-schemas/adm/
├──セルカウント/
│   └── REC/2024/09/
│ └──セルカウント.schema.json
├── スペクトトロメトリー/
│   └── REC/2024/06/
│ └── spectrophotometry.schema.json の使い方
├── プレートリーダー/
│   └── REC/2024/06/
│ └── プレートリーダー.schema.json
└── ...
``````

## よくある問題

### ミスフィールド
すべての機器のエクスポートには、ASM フィールドが含まれているわけではありません。レポートの完全性:
``````text
def report_completeness(asm, expected_fields):
    found = set(extract_all_fields(asm))
    missing = expected_fields - found
    return len(found) / len(expected_fields) * 100
``````

### ユニットバリエーション
機器は、異なる単位のフォーマットを使用する場合があります。allotropyライブラリはこれらを正規化します:
- 「セル/mL」→「(セル/mL)」
- "%" → "%"
- nm → "nm" は、

### 日付形式
ASMはISO 8601: `2024-01-15T10:30:00Z`を使用しています。

---

<details>
<summary>原文を開く</summary>

````text
# ASM Schema Overview

The Allotrope Simple Model (ASM) is a JSON-based standard for representing laboratory instrument data with semantic consistency.

## Core Concepts

### Structure
ASM uses a hierarchical document structure:
- **Manifest** - Links to ontologies and schemas
- **Data** - The actual measurement data organized by technique

### Key Components

```json
{
  "$asm.manifest": {
    "vocabulary": ["http://purl.allotrope.org/voc/afo/REC/2023/09/"],
    "contexts": ["http://purl.allotrope.org/json-ld/afo-context-REC-2023-09.jsonld"]
  },
  "<technique>-aggregate-document": {
    "device-system-document": { ... },
    "<technique>-document": [
      {
        "measurement-aggregate-document": {
          "measurement-document": [ ... ]
        }
      }
    ]
  }
}
```

## Required Metadata Documents

### data system document
Every ASM output MUST include this document with:
- `ASM file identifier`: Output filename
- `data system instance identifier`: System ID or "N/A"
- `file name`: Source input filename
- `UNC path`: Path to source file
- `ASM converter name`: Parser identifier (e.g., "allotropy_beckman_coulter_biomek")
- `ASM converter version`: Version string
- `software name`: Instrument software that generated the source file

### device system document
Every ASM output MUST include this document with:
- `equipment serial number`: Main instrument serial
- `product manufacturer`: Vendor name
- `device document`: Array of sub-components (probes, pods, etc.)
  - `device type`: Standardized type (e.g., "liquid handler probe head")
  - `device identifier`: Logical name (e.g., "Pod1", not serial number)
  - `equipment serial number`: Component serial
  - `product manufacturer`: Component vendor

## Available ASM Techniques

The official ASM repository includes **65 technique schemas**:

```
absorbance, automated-reactors, balance, bga, binding-affinity, bulk-density,
cell-counting, cell-culture-analyzer, chromatography, code-reader, conductance,
conductivity, disintegration, dsc, dvs, electronic-lab-notebook,
electronic-spectrometry, electrophoresis, flow-cytometry, fluorescence,
foam-height, foam-qualification, fplc, ftir, gas-chromatography, gc-ms, gloss,
hot-tack, impedance, lc-ms, light-obscuration, liquid-chromatography,
loss-on-drying, luminescence, mass-spectrometry, metabolite-analyzer,
multi-analyte-profiling, nephelometry, nmr, optical-imaging, optical-microscopy,
osmolality, oven-kf, pcr, ph, plate-reader, pressure-monitoring, psd, pumping,
raman, rheometry, sem, solution-analyzer, specific-rotation, spectrophotometry,
stirring, surface-area-analysis, tablet-hardness, temperature-monitoring,
tensile-test, thermogravimetric-analysis, titration, ultraviolet-absorbance,
x-ray-powder-diffraction
```

See: https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm

## Common ASM Schemas by Technique

Below are details for frequently-used techniques:

### Cell Counting
Schema: `cell-counting/REC/2024/09/cell-counting.schema.json`

Key fields:
- `viable-cell-density` (cells/mL)
- `viability` (percentage)
- `total-cell-count`
- `dead-cell-count`
- `cell-diameter-distribution-datum`

### Spectrophotometry (UV-Vis)
Schema: `spectrophotometry/REC/2024/06/spectrophotometry.schema.json`

Key fields:
- `absorbance` (dimensionless)
- `wavelength` (nm)
- `transmittance` (percentage)
- `pathlength` (cm)
- `concentration` with units

### Plate Reader
Schema: `plate-reader/REC/2024/06/plate-reader.schema.json`

Key fields:
- `absorbance`
- `fluorescence`
- `luminescence`
- `well-location` (A1-H12)
- `plate-identifier`

### qPCR
Schema: `pcr/REC/2024/06/pcr.schema.json`

Key fields:
- `cycle-threshold-result`
- `amplification-efficiency`
- `melt-curve-datum`
- `target-DNA-description`

### Chromatography
Schema: `liquid-chromatography/REC/2023/09/liquid-chromatography.schema.json`

Key fields:
- `retention-time` (minutes)
- `peak-area`
- `peak-height`
- `peak-width`
- `chromatogram-data-cube`

## Data Patterns

### Value Datum
Simple value with unit:
```json
{
  "value": 1.5,
  "unit": "mL"
}
```

### Aggregate Datum
Collection of related values:
```json
{
  "measurement-aggregate-document": {
    "measurement-document": [
      { "viable-cell-density": {"value": 2.5e6, "unit": "(cell/mL)"} },
      { "viability": {"value": 95.2, "unit": "%"} }
    ]
  }
}
```

### Data Cube
Multi-dimensional array data:
```json
{
  "cube-structure": {
    "dimensions": [{"@componentDatatype": "double", "concept": "elapsed time"}],
    "measures": [{"@componentDatatype": "double", "concept": "absorbance"}]
  },
  "data": {
    "dimensions": [[0, 1, 2, 3, 4]],
    "measures": [[0.1, 0.2, 0.3, 0.4, 0.5]]
  }
}
```

## Validation

Validate ASM output against official schemas:

```python
import json
import jsonschema
from urllib.request import urlopen

# Load ASM output
with open("output.json") as f:
    asm = json.load(f)

# Get schema URL from manifest
schema_url = asm.get("$asm.manifest", {}).get("$ref")

# Validate (simplified - real validation more complex)
# Note: Full validation requires resolving $ref references
```

## Schema Repository

Official schemas: https://gitlab.com/allotrope-public/asm/-/tree/main/json-schemas/adm

Schema structure:
```
json-schemas/adm/
├── cell-counting/
│   └── REC/2024/09/
│       └── cell-counting.schema.json
├── spectrophotometry/
│   └── REC/2024/06/
│       └── spectrophotometry.schema.json
├── plate-reader/
│   └── REC/2024/06/
│       └── plate-reader.schema.json
└── ...
```

## Common Issues

### Missing Fields
Not all instrument exports contain all ASM fields. Report completeness:
```python
def report_completeness(asm, expected_fields):
    found = set(extract_all_fields(asm))
    missing = expected_fields - found
    return len(found) / len(expected_fields) * 100
```

### Unit Variations
Instruments may use different unit formats. The allotropy library normalizes these:
- "cells/mL" → "(cell/mL)"
- "%" → "%"
- "nm" → "nm"

### Date Formats
ASM uses ISO 8601: `2024-01-15T10:30:00Z`
````

</details>
