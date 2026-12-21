# フィールド分類ガイド

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/references/field_classification_guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/references/field_classification_guide.md`

# フィールド分類ガイド

このガイドは、機器のデータフィールドを正しい ASM ドキュメントの場所に分類するのに役立ちます。このガイドでは、原材料の出力を Allotrope Simple Model 構造にマッピングする際に使用します。

## ASM 文書階層

``````text
`<technique>` -aggregate-document
├── デバイスシステムドキュメント # 機器ハードウェア情報
├── データシステムドキュメント # ソフトウェア/コンバージョン情報
├── `<technique>` -document[] # パーラン/シーケンスデータ
│ ├──分析 # 分析した人
│ ├──計測-aggregate-document
│ ├──計測時間
│ ├──計測ドキュメント[] # 個人測定
│ │ ├── サンプルドキュメント
│ │ ├── デバイス制御アグレゲートドキュメント
│ │ │ └──【測定分野】
│ └── [集計レベルメタデータ]
│ ├── 加工データアグレゲートドキュメント
│ └── 加工データドキュメント[]
│ ├── データ処理ドキュメント
│ │ └── [加工結果]
│ └── 計算データ集計-ドキュメント
│ └── 計算データドキュメント[]
``````

## フィールド分類カテゴリ

### 1. 装置・機器情報 → `device-system-document`

ハードウェアとファームウェアの詳細は、物理的な機器について詳しく説明しています。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| 器械の名前 | `model-number` | 「Vi-CELL BLU」、ナノドロップワン |
| シリアル番号 | `equipment-serial-number` | 「VCB-12345」,「SN001234」 |
| 製造メーカー | `product-manufacturer` | 「ベックマン・コールター」、サーモフィッシャー |
| ファームウェアバージョン | `firmware-version` | "v2.1.3" |
| デバイスID | `device-identifier` | "Instrument_01" |
| 取扱ブランド | `brand-name` | 「ベックマン・コールター」 |

**ルール:** 値が物理的機器を記述し、実行間で変更しない場合は、`device-system-document` になります。

---

### 2. ソフトウェア・データシステム情報 → `data-system-document`

取得、解析、変換に用いられるソフトウェアに関する情報

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| ソフトウェア名 | `software-name` | 「Chromeleon」、「Gen5」 |
| ソフトウェアバージョン | `software-version` | "7.3.2" |
| ファイル名 | `file-name` | "experiment_001.xlsx" |
| ファイルパス | `file-identifier` | "/data/runs/2024-01-15/" |
| データベースID | `ASM-converter-name` | "allotropy v0.1.55" の使い方 |

**ルール:** 値がソフトウェア、ファイルメタデータ、またはデータの実証を記述する場合、それは`data-system-document`に行きます。

---

### 3. サンプル情報 → `sample-document`

分析される生物的/化学的サンプルに関するメタデータ。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| サンプルID | `sample-identifier` | " Sample_A , "LIMS-001234" , "LIMS" , "LIMS-001234" , ", "LIMS-001234" , ", "," , "LIMS-001234" , ", "," ," , "LIMS-" ," ," , "LIMS |
| サンプル名 | `written-name` | 「チョセル文化の日5」 |
| サンプルタイプ/ロール | `sample-role-type` | 「未知のサンプルロール」、「サンプルロールの制御」 |
| バッチID | `batch-identifier` | 「Batch-2024-001」のコンセプト |
| 説明 | `description` | 「プロテイン式サンプル」 |
| 井戸の位置 | `location-identifier` | "A1", "B3" |

**ルール:** 値が測定されたもの(方法ではない)を識別または説明した場合、それは`sample-document`になります。

---

### 4. デバイスコントロール設定 → `device-control-aggregate-document`

計測時に使用される計測器の設定とパラメータ。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| 注入の容積 | `sample-volume-setting` | 10 µL |
| 波長: 波長 | `detector-wavelength-setting` | 254 nmの |
| 温度 | `compartment-temperature` | 37°C |
| 流量 | `flow-rate` | 1.0 mL/min |
| 露光時間 | `exposure-duration-setting` | 500ミリ秒 |
| 探知器の利益 | `detector-gain-setting` | 1.5 |
| 照明 | `illumination-setting` | 80% |

**ルール:** 値が設定可能な計測パラメータで測定に影響する場合、それは`device-control-aggregate-document`になります。

---

### 5. 環境条件→ `device-control-document`または技術固有の

測定中の周囲または制御された環境変数。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| 周囲温度 | `ambient-temperature` | 22.5°C |
| 湿度: 8 | `ambient-relative-humidity` | 45% |
| コラムの温度 | `compartment-temperature` | 30°C |
| サンプル温度 | `sample-temperature` | 4°C |
| 電気泳動の臨時雇用者 | (技術特化) | 26.4°C |

**ルール:** 測定品質に影響を及ぼす環境条件は、デバイス制御や技術固有の場所で行ってください。

---

### 6. 未加工測定データ → `measurement-document`

直接機器の読み込み - 「地上の真実」データ。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| 吸収性 | `absorbance` | 0.523 AUの |
| 蛍光性 | `fluorescence` | 12500 RFUの |
| セルカウント | `total-cell-count` | 2.5e6 セル |
| ピークエリア | `peak-area` | 1234.5 mAU・分 |
| 保持時間 | `retention-time` | 5.67 分 |
| Ct 値 | `cycle-threshold-result` | 24.5 |
| 集中(測定) | `mass-concentration` | 1.5 mg/mL |

**ルール:** この解析の他の値から計算されていない直接的な計測値が読み込まれた場合は、`measurement-document` になります。

---

### 7. 計算/派生したデータ → `calculated-data-aggregate-document`

生の測定から計算される値。

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| 確率% | `calculated-result` | 95.2% |
| 集中(stdのカーブから) | `calculated-result` | 125 ng/μL |
| 比率(260/280) | `calculated-result` | 1.89 |
| 相対的な量 | `calculated-result` | 2.5x |
| % 回復 | `calculated-result` | 98.7% |
| 温度:CV% | `calculated-result` | 2.3% |

**計算されたデータ文書構造:**
``````text
{
  "calculated-data-name": "viability",
  "calculated-result": {"value": 95.2, "unit": "%"},
  "calculation-description": "viable cells / total cells * 100"
}
``````

**ルール:** この解析で他の測定値から計算された場合には、`calculated-data-aggregate-document` になります。`calculation-description` を省略します。

---

### 8. 処理/分析データ → `processed-data-aggregate-document`

データ処理アルゴリズム(ピーク統合、セル分類など)から取得

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| ピークリスト | `peak-list` | 統合ピーク結果 |
| セルサイズ分布 | `cell-diameter-distribution` | ヒストグラムのデータ |
| ベースライン補正データ | (処理データドキュメント内) | 修正されたスペクトル |
| 出口のカーブ | (処理データドキュメント内) | 標準的なカーブの適合 |

**関連する `data-processing-document`:**
``````text
{
  "cell-type-processing-method": "trypan blue exclusion",
  "cell-density-dilution-factor": {"value": 2, "unit": "(unitless)"},
  "minimum-cell-diameter-setting": {"value": 5, "unit": "µm"},
  "maximum-cell-diameter-setting": {"value": 50, "unit": "µm"}
}
``````

**ルール:** 値がアルゴリズムや処理方法から生データに適用される場合、 `processed-data-aggregate-document` 処理パラメータを `data-processing-document` .

---

### 9. タイミング/タイムスタンプ → 各種場所

| タイムスタンプタイプ | 所在地:東京都 | ASM の分野 |
|----------------|----------|-----------|
| 測定の時間 | `measurement-document` | `measurement-time` |
| スタートタイムの実行 | `analysis-sequence-document` | `analysis-sequence-start-time` |
| 終了時間を実行します | `analysis-sequence-document` | `analysis-sequence-end-time` |
| データ輸出時間 | `data-system-document` | (カスタム) |

**ルール:** ISO 8601 形式を使用する: `2024-01-15T10:30:00Z`

---

### 10.アナリスト・オペレーター情報 → `&lt;technique>-document`

| フィールドタイプ | ASM の分野 | 使用例 |
|------------|-----------|----------|
| オペレータ名 | `analyst` | ジャンパー |
| 投稿者: | (習慣か延長) | パンディング |

**ルール:** 個々の測定ではなく、技術文書レベルでアナリストが進行します。

---

## 決定の木

``````text
ここは、この分野です。

投資額は?
├──ハードウェア仕様 → デバイスシステムドキュメント
└──ソフトウェア/ファイル → データシステムドキュメント

シャンパーニュ?
└── サンプルID、名前、種類、バッチ→サンプルドキュメント

投資設定?
└── 設定可能なパラメータ → デバイス制御アグレゲートドキュメント

エンタープライズコンテンツ
└──温度・湿度等 → デバイス制御ドキュメント

直進する?
└── 原点出力→測定ドキュメント

複雑な価値?
├──他の測定値から計算されたデータドキュメント
└──処理アルゴリズムから加工データドキュメントまで

タイミング?
├── 測定時→測定時-document.measurement-time
└── 起動/終了時 → 解析シーケンスドキュメント

誰がそれをデジタル化しますか?
└── オペレーター/アナリスト → `<technique>` -document.analyst
``````

## 一般的な機器-対ASMマッピング

> **注意:** これらのマッピングは、 [ベンチリングallotropyライブラリ](https://github.com/Benchling-Open-Source/allotropy/tree/main/src/allotropy/parsers) から派生しています。 権限のあるマッピングについては、パーサソースコードを特定の機器に相談してください。

### セルカウンター(Vi-CELL BLU)
*出典: `allotropy/parsers/beckman_vi_cell_blu/vi_cell_blu_structure.py`

| 器械分野 | ASM の分野 |
|-----------------|-----------|
| サンプルID | `sample_identifier` |
| 分析日時/時間 | `measurement_time` |
| 解析による | `analyst` |
| 可燃性(%) | `viability` |
| 可燃性(x10^6)の細胞/mL | `viable_cell_density` |
| 合計(x10^6) 細胞/mL | `total_cell_density` |
| セルカウント | `total_cell_count` |
| 可視細胞 | `viable_cell_count` |
| 平均直径(μm) | `average_total_cell_diameter` |
| 平均実行径(μm) | `average_live_cell_diameter` |
| 平均的な円周 | `average_total_cell_circularity` |
| セルタイプ | `cell_type_processing_method`(データ処理) |
| 希釈液 | `cell_density_dilution_factor`(データ処理) |
| 最少/最高の直径 | `minimum/maximum_cell_diameter_setting`(データ処理) |

### 分光度計(ナノドrop)
| 器械分野 | ASM の分野 |
|-----------------|-----------|
| サンプル名 | `sample_identifier` |
| A260, A280 | `absorbance`(波長あり) |
| コンテンツ | `mass_concentration` |
| 260/280の比率 | `a260_a280_ratio` |
| パスレン | `pathlength` |

### プレートリーダー
| 器械分野 | ASM の分野 |
|-----------------|-----------|
| まあさ | `location_identifier` |
| サンプル タイプ | `sample_role_type` |
| Absorbance/OD | `absorbance` |
| 蛍光性 | `fluorescence` |
| プレートID | `container_identifier` |

### クロマトグラフィー(HPLC)
| 器械分野 | ASM の分野 |
|-----------------|-----------|
| サンプルID | `sample_identifier` |
| 注入の容積 | `injection_volume` |
| 保持時間 | `retention_time` |
| ピークエリア | `peak_area` |
| ピークの高さ | `peak_height` |
| コラムの臨時雇用者 | `column_oven_temperature` |
| 流量 | `flow_rate` |

## ユニットの処理

ソースデータに明示的に存在するユニットのみを使用します。値が指定された単位を持たない場合:
- 単位値として `(unitless)` を使う
- ドメイン知識に基づく単位を推論しない

## 計算されたデータ追跡性

計算された値を生成するときは、ソースデータを`data-source-aggregate-document`でリンクします。

``````text
{
    "calculated-data-name": "DIN",
    "calculated-result": {"value": 5.8, "unit": "(unitless)"},
    "calculated-data-identifier": "TEST_ID_147",
    "data-source-aggregate-document": {
        "data-source-document": [{
            "data-source-identifier": "TEST_ID_145",
            "data-source-feature": "sample"
        }]
    }
}
``````

これを宣言する: "DIN 5.8 は、サンプルから `TEST_ID_145` で計算された。"

**なぜこの問題なのか:**
- **監査** : 特定の生データから価値が得られる
- **デバッグ** : 予期しない結果をソースに戻す
- **再処理** : アルゴリズムが変更されたかどうかを再解析する入力を知る

**独自のIDを以下のように割り当てます。**
- 測定値、ピーク値、地域、および計算値
- 一貫したネーミングパターン(例: `INSTRUMENT_TYPE_TEST_ID_N`)を使用する

これは、二方向横断的:計算された→生、または生→すべての派生した値からトレースを有効にします。

---

## ネストされた文書構造(気候)

ネストされた構造で包まれるべきときに、測定文書に直接「フラット」フィールドがよくある。これによりスキーマのコンプライアンスを遮断し、意味のあるコンテキストを失います。

### なぜネスティング・マッターズ

ASM は、グループ化のためのネストされた文書を使用します。

| ドキュメント | 目的 | コンテンツ |
|----------|---------|----------|
| `sample document` | 測定されたもの | ID、場所、プレート識別子のサンプル |
| `device control aggregate document` | 操作方法 | Settings, parameters, techniques |
| `custom information document` | ベンダー固有のフィールド | ASMにマップしない非標準フィールド |

### ドキュメントフィールドのサンプル

これらのフィールドは、測定に平らにされていない`sample document`内にある必要があります。

``````text
// × WRONG - 測定に平らにされたフィールド
{
  "measurement identifier": "TEST_001",
  "sample identifier": "Sample_A",
  "location identifier": "A1",
  "absorbance": {"value": 0.5, "unit": "(unitless)"}
}

// ✅ CORRECT - サンプル文書でネストされたフィールド
{
  "measurement identifier": "TEST_001",
  "sample document": {
    "sample identifier": "Sample_A",
    "location identifier": "A1",
    "well plate identifier": "96WP001"
  },
  "absorbance": {"value": 0.5, "unit": "(unitless)"}
}
``````

**サンプル文書に所在するフィールド:**
- `sample identifier` - サンプルID/名前
- `written name` - 記述例名
- `batch identifier` - バッチ/ロット番号
- `sample role type` - 標準、空白、制御、不明
- `location identifier` - ウェルポジション(A1、B3など)
- `well plate identifier` - プレートバーコード
- `description` - サンプル説明

### デバイス管理文書フィールド

楽器の設定は、内部にする必要があります `device control aggregate document` :

``````text
// × WRONG - デバイス設定をフラットに
{
  "measurement identifier": "TEST_001",
  "device identifier": "Pod1",
  "technique": "Custom",
  "volume": {"value": 26, "unit": "μL"}
}

// ✅ CORRECT - デバイス制御でネストされた設定
{
  "measurement identifier": "TEST_001",
  "device control aggregate document": {
    "device control document": [{
      "device type": "liquid handler",
      "device identifier": "Pod1"
    }]
  },
  "aspiration volume": {"value": 26, "unit": "μL"}
}
``````

**デバイス制御のフィールド:**
- `device type` - デバイスのタイプ
- `device identifier` - デバイスID
- `detector wavelength setting` - 検出のための波長
- `compartment temperature` - 温度設定
- `sample volume setting` - ボリューム設定
- `flow rate` - 流量設定

### カスタム情報文書

標準ASM用語にマップしないベンダー固有のフィールドは、 `custom information document` で行きます:

``````text
"device control document": [{
  "device type": "liquid handler",
  "custom information document": {
    "probe": "2",
    "pod": "Pod1",
    "source labware name": "Inducer",
    "destination labware name": "GRP1"
  }
}]
``````

### 液体のハンドル:移動のペアリング

液体ハンドラでは、測定は、完全な転送(アスピレート+分散)を表し、別の操作ではありません。

``````text
// 〇 WRONG - 攻撃と分散のための個別のレコード
[
  {"measurement identifier": "OP_001", "transfer type": "Aspirate", "volume": {"value": 26, "unit": "μL"}},
  {"measurement identifier": "OP_002", "transfer type": "Dispense", "volume": {"value": 26, "unit": "μL"}}
]

// ✅ CORRECT - ソースと宛先のシングルレコード
{
  "measurement identifier": "TRANSFER_001",
  "sample document": {
    "source well location identifier": "1",
    "destination well location identifier": "2",
    "source well plate identifier": "96WP001",
    "destination well plate identifier": "96WP002"
  },
  "aspiration volume": {"value": 26, "unit": "μL"},
  "transfer volume": {"value": 26, "unit": "μL"}
}
``````

**ペアリングロジック:**
1. プローブ番号で、吸気と分散操作をマッチ
2. マッチしたペアごとの1つの測定を作成
3. 用途 `source_*` フィールドを攻撃する場所
4. 用途 `destination_*` 不在の場所のフィールド
5. 両方を含める `aspiration volume` と `transfer volume`

### クイックリファレンス: ネスティングの決定

``````text
ここは、この分野です。

測定されるサンプルか。
├── サンプルID、名前、バッチ→サンプルドキュメント
├── よく位置づける→サンプルドキュメントの配置識別子
├── プレートバーコード→サンプルドキュメント。ウェルプレート識別子
└── ソース/宛先位置→サンプルドキュメント(プレフィックス付き)

投資設定?
├── 標準設定 → デバイス制御集約文書
└── Vendor 特異 → カスタム情報ドキュメント

測定値の比較
└──測定文書(例、吸収量、ボリューム)の直接

トランスファー操作タイプ?
└── DON'T は「トランスファータイプ」を1つの測定に組み合わせて使います。
    ソース/宛先フィールドではなく
``````

### 検証

ネスティングの問題をチェックするためには、 `validate_asm.py` を使用します。
``````text
python scripts/validate_asm.py output.json --reference known_good.json
``````

バリデータは次のチェックを行います。
- 測定に誤って平らにフィールド
- ミス `sample document` ラッパー
- ミス `device control aggregate document` ラッパー
- ミス `custom information document` ベンダーフィールド
- 液体ハンドラ:ペアリングされたレコードの代わりに別の転送タイプ

## ソース

- [アロトロペシンプルなモデル紹介](https://www.allotrope.org/introduction-to-allotrope-simple-model)
- [ベンチリングallotropyライブラリ](https://github.com/Benchling-Open-Source/allotropy)
- [アリトロペ財団 ASM 概要](https://www.allotrope.org/asm)

---

<details>
<summary>原文を開く</summary>

````text
# Field Classification Guide

This guide helps classify instrument data fields into the correct ASM document locations. Use this when mapping raw instrument output to Allotrope Simple Model structure.

## ASM Document Hierarchy

```
<technique>-aggregate-document
├── device-system-document          # Instrument hardware info
├── data-system-document            # Software/conversion info
├── <technique>-document[]          # Per-run/sequence data
│   ├── analyst                     # Who performed the analysis
│   ├── measurement-aggregate-document
│   │   ├── measurement-time
│   │   ├── measurement-document[]  # Individual measurements
│   │   │   ├── sample-document
│   │   │   ├── device-control-aggregate-document
│   │   │   └── [measurement fields]
│   │   └── [aggregate-level metadata]
│   ├── processed-data-aggregate-document
│   │   └── processed-data-document[]
│   │       ├── data-processing-document
│   │       └── [processed results]
│   └── calculated-data-aggregate-document
│       └── calculated-data-document[]
```

## Field Classification Categories

### 1. Device/Instrument Information → `device-system-document`

Hardware and firmware details about the physical instrument.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Instrument name | `model-number` | "Vi-CELL BLU", "NanoDrop One" |
| Serial number | `equipment-serial-number` | "VCB-12345", "SN001234" |
| Manufacturer | `product-manufacturer` | "Beckman Coulter", "Thermo Fisher" |
| Firmware version | `firmware-version` | "v2.1.3" |
| Device ID | `device-identifier` | "Instrument_01" |
| Brand | `brand-name` | "Beckman Coulter" |

**Rule:** If the value describes the physical instrument and doesn't change between runs, it goes in `device-system-document`.

---

### 2. Software/Data System Information → `data-system-document`

Information about software used for acquisition, analysis, or conversion.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Software name | `software-name` | "Chromeleon", "Gen5" |
| Software version | `software-version` | "7.3.2" |
| File name | `file-name` | "experiment_001.xlsx" |
| File path | `file-identifier` | "/data/runs/2024-01-15/" |
| Database ID | `ASM-converter-name` | "allotropy v0.1.55" |

**Rule:** If the value describes software, file metadata, or data provenance, it goes in `data-system-document`.

---

### 3. Sample Information → `sample-document`

Metadata about the biological/chemical sample being analyzed.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Sample ID | `sample-identifier` | "Sample_A", "LIMS-001234" |
| Sample name | `written-name` | "CHO Cell Culture Day 5" |
| Sample type/role | `sample-role-type` | "unknown sample role", "control sample role" |
| Batch ID | `batch-identifier` | "Batch-2024-001" |
| Description | `description` | "Protein expression sample" |
| Well position | `location-identifier` | "A1", "B3" |

**Rule:** If the value identifies or describes what was measured (not how), it goes in `sample-document`.

---

### 4. Device Control Settings → `device-control-aggregate-document`

Instrument settings and parameters used during measurement.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Injection volume | `sample-volume-setting` | 10 µL |
| Wavelength | `detector-wavelength-setting` | 254 nm |
| Temperature | `compartment-temperature` | 37°C |
| Flow rate | `flow-rate` | 1.0 mL/min |
| Exposure time | `exposure-duration-setting` | 500 ms |
| Detector gain | `detector-gain-setting` | 1.5 |
| Illumination | `illumination-setting` | 80% |

**Rule:** If the value is a configurable instrument parameter that affects measurement, it goes in `device-control-aggregate-document`.

---

### 5. Environmental Conditions → `device-control-document` or technique-specific

Ambient or controlled environmental parameters during measurement.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Ambient temperature | `ambient-temperature` | 22.5°C |
| Humidity | `ambient-relative-humidity` | 45% |
| Column temperature | `compartment-temperature` | 30°C |
| Sample temperature | `sample-temperature` | 4°C |
| Electrophoresis temp | (technique-specific) | 26.4°C |

**Rule:** Environmental conditions that affect measurement quality go with device control or in technique-specific locations.

---

### 6. Raw Measurement Data → `measurement-document`

Direct instrument readings - the "ground truth" data.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Absorbance | `absorbance` | 0.523 AU |
| Fluorescence | `fluorescence` | 12500 RFU |
| Cell count | `total-cell-count` | 2.5e6 cells |
| Peak area | `peak-area` | 1234.5 mAU·min |
| Retention time | `retention-time` | 5.67 min |
| Ct value | `cycle-threshold-result` | 24.5 |
| Concentration (measured) | `mass-concentration` | 1.5 mg/mL |

**Rule:** If the value is a direct instrument reading that wasn't computed from other values in this analysis, it goes in `measurement-document`.

---

### 7. Calculated/Derived Data → `calculated-data-aggregate-document`

Values computed from raw measurements.

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Viability % | `calculated-result` | 95.2% |
| Concentration (from std curve) | `calculated-result` | 125 ng/µL |
| Ratio (260/280) | `calculated-result` | 1.89 |
| Relative quantity | `calculated-result` | 2.5x |
| % Recovery | `calculated-result` | 98.7% |
| CV% | `calculated-result` | 2.3% |

**Calculated data document structure:**
```json
{
  "calculated-data-name": "viability",
  "calculated-result": {"value": 95.2, "unit": "%"},
  "calculation-description": "viable cells / total cells * 100"
}
```

**Rule:** If the value was computed from other measurements in this analysis, it goes in `calculated-data-aggregate-document`. Include `calculation-description` when possible.

---

### 8. Processed/Analyzed Data → `processed-data-aggregate-document`

Results from data processing algorithms (peak integration, cell classification, etc.).

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Peak list | `peak-list` | Integrated peak results |
| Cell size distribution | `cell-diameter-distribution` | Histogram data |
| Baseline-corrected data | (in processed-data-document) | Corrected spectra |
| Fitted curve | (in processed-data-document) | Standard curve fit |

**Associated `data-processing-document`:**
```json
{
  "cell-type-processing-method": "trypan blue exclusion",
  "cell-density-dilution-factor": {"value": 2, "unit": "(unitless)"},
  "minimum-cell-diameter-setting": {"value": 5, "unit": "µm"},
  "maximum-cell-diameter-setting": {"value": 50, "unit": "µm"}
}
```

**Rule:** If the value results from an algorithm or processing method applied to raw data, it goes in `processed-data-aggregate-document` with its processing parameters in `data-processing-document`.

---

### 9. Timing/Timestamps → Various locations

| Timestamp Type | Location | ASM Field |
|----------------|----------|-----------|
| Measurement time | `measurement-document` | `measurement-time` |
| Run start time | `analysis-sequence-document` | `analysis-sequence-start-time` |
| Run end time | `analysis-sequence-document` | `analysis-sequence-end-time` |
| Data export time | `data-system-document` | (custom) |

**Rule:** Use ISO 8601 format: `2024-01-15T10:30:00Z`

---

### 10. Analyst/Operator Information → `<technique>-document`

| Field Type | ASM Field | Examples |
|------------|-----------|----------|
| Operator name | `analyst` | "jsmith" |
| Reviewer | (custom or extension) | "Pending" |

**Rule:** Analyst goes at the technique-document level, not in individual measurements.

---

## Decision Tree

```
Is this field about...

THE INSTRUMENT ITSELF?
├── Hardware specs → device-system-document
└── Software/files → data-system-document

THE SAMPLE?
└── Sample ID, name, type, batch → sample-document

INSTRUMENT SETTINGS?
└── Configurable parameters → device-control-aggregate-document

ENVIRONMENTAL CONDITIONS?
└── Temp, humidity, etc. → device-control-document

A DIRECT READING?
└── Raw instrument output → measurement-document

A COMPUTED VALUE?
├── From other measurements → calculated-data-document
└── From processing algorithm → processed-data-document

TIMING?
├── When measured → measurement-document.measurement-time
└── When run started/ended → analysis-sequence-document

WHO DID IT?
└── Operator/analyst → <technique>-document.analyst
```

## Common Instrument-to-ASM Mappings

> **Note:** These mappings are derived from the [Benchling allotropy library](https://github.com/Benchling-Open-Source/allotropy/tree/main/src/allotropy/parsers). For authoritative mappings, consult the parser source code for your specific instrument.

### Cell Counter (Vi-CELL BLU)
*Source: `allotropy/parsers/beckman_vi_cell_blu/vi_cell_blu_structure.py`*

| Instrument Field | ASM Field |
|-----------------|-----------|
| Sample ID | `sample_identifier` |
| Analysis date/time | `measurement_time` |
| Analysis by | `analyst` |
| Viability (%) | `viability` |
| Viable (x10^6) cells/mL | `viable_cell_density` |
| Total (x10^6) cells/mL | `total_cell_density` |
| Cell count | `total_cell_count` |
| Viable cells | `viable_cell_count` |
| Average diameter (μm) | `average_total_cell_diameter` |
| Average viable diameter (μm) | `average_live_cell_diameter` |
| Average circularity | `average_total_cell_circularity` |
| Cell type | `cell_type_processing_method` (data-processing) |
| Dilution | `cell_density_dilution_factor` (data-processing) |
| Min/Max Diameter | `minimum/maximum_cell_diameter_setting` (data-processing) |

### Spectrophotometer (NanoDrop)
| Instrument Field | ASM Field |
|-----------------|-----------|
| Sample Name | `sample_identifier` |
| A260, A280 | `absorbance` (with wavelength) |
| Concentration | `mass_concentration` |
| 260/280 ratio | `a260_a280_ratio` |
| Pathlength | `pathlength` |

### Plate Reader
| Instrument Field | ASM Field |
|-----------------|-----------|
| Well | `location_identifier` |
| Sample Type | `sample_role_type` |
| Absorbance/OD | `absorbance` |
| Fluorescence | `fluorescence` |
| Plate ID | `container_identifier` |

### Chromatography (HPLC)
| Instrument Field | ASM Field |
|-----------------|-----------|
| Sample ID | `sample_identifier` |
| Injection Volume | `injection_volume` |
| Retention Time | `retention_time` |
| Peak Area | `peak_area` |
| Peak Height | `peak_height` |
| Column Temp | `column_oven_temperature` |
| Flow Rate | `flow_rate` |

## Unit Handling

Only use units explicitly present in source data. If a value has no unit specified:
- Use `(unitless)` as the unit value
- Do NOT infer units based on domain knowledge

## Calculated Data Traceability

When creating calculated values, always link them to their source data using `data-source-aggregate-document`:

```json
{
    "calculated-data-name": "DIN",
    "calculated-result": {"value": 5.8, "unit": "(unitless)"},
    "calculated-data-identifier": "TEST_ID_147",
    "data-source-aggregate-document": {
        "data-source-document": [{
            "data-source-identifier": "TEST_ID_145",
            "data-source-feature": "sample"
        }]
    }
}
```

This declares: "DIN 5.8 was calculated from the sample at `TEST_ID_145`."

**Why this matters:**
- **Audits**: Prove a value came from specific raw data
- **Debugging**: Trace unexpected results back to their source
- **Reprocessing**: Know which inputs to re-analyze if algorithms change

**Assign unique IDs to:**
- Measurements, peaks, regions, and calculated values
- Use a consistent naming pattern (e.g., `INSTRUMENT_TYPE_TEST_ID_N`)

This enables bidirectional traversal: trace from calculated → raw, or raw → all derived values.

---

## Nested Document Structure (Critical)

A common mistake is "flattening" fields directly onto measurement documents when they should be wrapped in nested structures. This breaks schema compliance and loses semantic context.

### Why Nesting Matters

ASM uses nested documents for semantic grouping:

| Document | Purpose | Contains |
|----------|---------|----------|
| `sample document` | What was measured | Sample ID, locations, plate identifiers |
| `device control aggregate document` | How instrument operated | Settings, parameters, techniques |
| `custom information document` | Vendor-specific fields | Non-standard fields that don't map to ASM |

### Sample Document Fields

These fields MUST be inside `sample document`, not flattened on measurement:

```json
// ❌ WRONG - Fields flattened on measurement
{
  "measurement identifier": "TEST_001",
  "sample identifier": "Sample_A",
  "location identifier": "A1",
  "absorbance": {"value": 0.5, "unit": "(unitless)"}
}

// ✅ CORRECT - Fields nested in sample document
{
  "measurement identifier": "TEST_001",
  "sample document": {
    "sample identifier": "Sample_A",
    "location identifier": "A1",
    "well plate identifier": "96WP001"
  },
  "absorbance": {"value": 0.5, "unit": "(unitless)"}
}
```

**Fields belonging in sample document:**
- `sample identifier` - Sample ID/name
- `written name` - Descriptive sample name
- `batch identifier` - Batch/lot number
- `sample role type` - Standard, blank, control, unknown
- `location identifier` - Well position (A1, B3, etc.)
- `well plate identifier` - Plate barcode
- `description` - Sample description

### Device Control Document Fields

Instrument settings MUST be inside `device control aggregate document`:

```json
// ❌ WRONG - Device settings flattened
{
  "measurement identifier": "TEST_001",
  "device identifier": "Pod1",
  "technique": "Custom",
  "volume": {"value": 26, "unit": "μL"}
}

// ✅ CORRECT - Settings nested in device control
{
  "measurement identifier": "TEST_001",
  "device control aggregate document": {
    "device control document": [{
      "device type": "liquid handler",
      "device identifier": "Pod1"
    }]
  },
  "aspiration volume": {"value": 26, "unit": "μL"}
}
```

**Fields belonging in device control:**
- `device type` - Type of device
- `device identifier` - Device ID
- `detector wavelength setting` - Wavelength for detection
- `compartment temperature` - Temperature setting
- `sample volume setting` - Volume setting
- `flow rate` - Flow rate setting

### Custom Information Document

Vendor-specific fields that don't map to standard ASM terms go in `custom information document`:

```json
"device control document": [{
  "device type": "liquid handler",
  "custom information document": {
    "probe": "2",
    "pod": "Pod1",
    "source labware name": "Inducer",
    "destination labware name": "GRP1"
  }
}]
```

### Liquid Handler: Transfer Pairing

For liquid handlers, a measurement represents a complete transfer (aspirate + dispense), not separate operations:

```json
// ❌ WRONG - Separate records for aspirate and dispense
[
  {"measurement identifier": "OP_001", "transfer type": "Aspirate", "volume": {"value": 26, "unit": "μL"}},
  {"measurement identifier": "OP_002", "transfer type": "Dispense", "volume": {"value": 26, "unit": "μL"}}
]

// ✅ CORRECT - Single record with source and destination
{
  "measurement identifier": "TRANSFER_001",
  "sample document": {
    "source well location identifier": "1",
    "destination well location identifier": "2",
    "source well plate identifier": "96WP001",
    "destination well plate identifier": "96WP002"
  },
  "aspiration volume": {"value": 26, "unit": "μL"},
  "transfer volume": {"value": 26, "unit": "μL"}
}
```

**Pairing logic:**
1. Match aspirate and dispense operations by probe number
2. Create one measurement per matched pair
3. Use `source_*` fields for aspirate location
4. Use `destination_*` fields for dispense location
5. Include both `aspiration volume` and `transfer volume`

### Quick Reference: Nesting Decision

```
Is this field about...

THE SAMPLE BEING MEASURED?
├── Sample ID, name, batch → sample document
├── Well position → sample document.location identifier
├── Plate barcode → sample document.well plate identifier
└── Source/destination locations → sample document (with prefixes)

INSTRUMENT SETTINGS?
├── Standard settings → device control aggregate document
└── Vendor-specific → custom information document

A MEASUREMENT VALUE?
└── Direct on measurement document (e.g., absorbance, volume)

TRANSFER OPERATION TYPE?
└── DON'T use "transfer type" - pair into single measurement
    with source/destination fields instead
```

### Validation

Use `validate_asm.py` to check for nesting issues:
```bash
python scripts/validate_asm.py output.json --reference known_good.json
```

The validator checks for:
- Fields incorrectly flattened on measurements
- Missing `sample document` wrapper
- Missing `device control aggregate document` wrapper
- Missing `custom information document` for vendor fields
- Liquid handler: separate transfer types instead of paired records

## Sources

- [Allotrope Simple Model Introduction](https://www.allotrope.org/introduction-to-allotrope-simple-model)
- [Benchling allotropy library](https://github.com/Benchling-Open-Source/allotropy)
- [Allotrope Foundation ASM Overview](https://www.allotrope.org/asm)
````

</details>
