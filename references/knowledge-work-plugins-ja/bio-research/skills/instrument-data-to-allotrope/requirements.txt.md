# 依存関係　requirements.txt

[総合目次](../../../README.md) ｜ [生命科学研究](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/instrument-data-to-allotrope/requirements.txt)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/instrument-data-to-allotrope/requirements.txt`

依存パッケージの指定。パッケージ名とバージョンは原文に従います。

- `1行`　オールトロープスキルへのインストゥルメンタルデータ - ピン化された依存関係
- `3行`　再現性や劣化をピン留めするバージョンです。
- `4行`　このスキルを使用してすべての科学者は、これらの正確なバージョンをインストールする必要があります
- `5行`　同じ入力ファイルから出力される同一の ASM を確実にするため。
- `10行`　Note: 2025-01-05 の版はピン留めしました
- `12行`　コア解析ライブラリ - ネイティブ機器のパーサを提供します
- `15行`　データ操作とファイル読み込み
- `18行`　Excelファイルサポート(.xlsxファイル用のパンダで必須)
- `21行`　PDF解析支援(PDFエクスポート機器向け)
- `24行`　科学計算(オプション、上級分析に推奨)
- `25行`　numpy==1.24.3 # 必要であれば、非コメント
- `26行`　scipy==1.11.1 # 必要に応じて、非推奨

---

## 原文

````text
# Instrument Data to Allotrope Skill - Pinned Dependencies
#
# These versions are pinned for reproducibility and determinism.
# All scientists using this skill should install these exact versions
# to ensure identical ASM output from the same input files.
#
# Installation:
#   pip install -r requirements.txt --break-system-packages
#
# Note: Versions pinned as of 2025-01-05

# Core parsing library - provides native instrument parsers
allotropy==0.1.55

# Data manipulation and file reading
pandas==2.0.3

# Excel file support (required by pandas for .xlsx files)
openpyxl==3.1.2

# PDF parsing support (for instruments that export PDFs)
pdfplumber==0.9.0

# Scientific computing (optional, but recommended for advanced analysis)
# numpy==1.24.3  # Uncomment if needed
# scipy==1.11.1  # Uncomment if needed
````
