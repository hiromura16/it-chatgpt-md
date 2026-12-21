# Pythonの処理　sra_geo_fetch.py

[総合目次](../../../../README.md) ｜ [生命科学研究](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/bio-research/skills/nextflow-development/scripts/sra_geo_fetch.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`bio-research/skills/nextflow-development/scripts/sra_geo_fetch.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　GEO/SRAデータフェッチャー
- `5行`　NCBI GEO/SRAから生シーケンシングデータをダウンロードし、nfコアパイプラインの準備を行います。
- `32行`　パスにutilsを追加
- `48行`　ログの設定
- `55行`　ゲノムマッピングをロード
- `62行`　「GEO勉強に関する情報」
- `74行`　「「構成からゲノムマッピングに生体をロード」」
- `82行`　config.get('organisms', {}) を返す
- `84行`　Fallback: YAML を手動でパースする
- `89行`　生物ブロックのための単純なregex解析
- `99行`　「生物名をベースとしたゲノムを集約する」
- `102行`　ダイレクトマッチ
- `104行`　return genome_map [organism].get('genome') を返す
- `106行`　ケースインセンティブ検索
- `110行`　戻り情報.get('genome')
- `111行`　エイリアスをチェック
- `114行`　戻り情報.get('genome')
- `116行`　一般的なフォールバック
- `125行`　「カエノリハビチリン」:「WBcel235」、
- `127行`　「アラビドープシス・サルアナ」:「TAIR10」、
- `135行`　「ライブラリ戦略に基づく「nf-coreパイプラインを集約」」
- `149行`　return pipeline_map.get (strategy, 'rnaseq') を返します。
- `153行`　「「ディスプレイ学習情報」」
- `158行`　ネットワークをチェック
- `161行`　print(f"\n`∀ネットワークの問題が検出されました:\n { network_msg })
- `163行`　GEOメタデータの取得
- `166行`　print(f"\n× は { geo_id } のメタデータを取得できませんでした)
- `169行`　SRAのスタディアクセスを取得する
- `172行`　詳細情報を入手
- `176行`　基本方法へのフォールバック
- `179行`　種類別グループサンプル
- `180行`　グループ = group_samples_by_type (実行) 他の {} を実行した場合
- `182行`　ゲノムとパイプラインを提案する
- `186行`　第一次データ型を決定する
- `193行`　ダウンロードサイズを見積もります
- `196行`　ディスプレイ情報
- `202行`　print(f"SRA Study: { sra_study または "not found'}")
- `205行`　print(f"Genome: {genome または "Unknown (manual Selection required)'}")
- `208行`　サンプルグループテーブルを表示
- `212行`　metadata.get('summary') の場合:
- `220行`　ダウンロードのヒントを表示する
- `222行`　print("\n◀ 特定のサブセットをダウンロードするには、次のようにします。)
- `226行`　学習情報を保存する JSON
- `235行`　'groups': {k: {**v, 'runs': None, ' gsm_ids ': list(v.get(' gsm_ids ', [])} は k の v で、グループ内の v はグループ内で実行されます。
- `241行`　open( output_path , 'w') を f として指定します。
- `243行`　印刷(f"\n 学習情報: { output_path })
- `249行`　「インタラクティブな選択を学習した上でのサンプルグループを表示」
- `252行`　print(f"\nFetching サンプルグループ { geo_id }...")
- `254行`　詳細情報を入手
- `260行`　print(f"\n× なし { geo_id })
- `263行`　グループサンプル
- `268行`　インタラクティブな選択のための出力
- `269行`　print("\n 利用可能なグループ --subset オプション:")
- `270行`　i の場合、(キー、情報) 列挙(ソート(groups.items()、key=lambda x: -x[1]['count']))、 1):
- `274行`　リクエストされた場合にはJSONに保存
- `289行`　' srr_ids ': [r['srr'] の r の info['runs'] の
- `291行`　open( output_path , 'w') を f として指定します。
- `293行`　印刷(f"\n グループは、保存先: { output_path })
- `299行`　「「全てのサンプルをリストして、勉強中」
- `306行`　print(f"\n× なし { geo_id })
- `309行`　指定された場合はフィルターを適用します
- `312行`　strategy_filter = filter_parts [0].upper() の場合 filter_parts その他 なし
- `313行`　layout_filter = filter_parts [1].upper() がレン() の場合 filter_parts ) > 1 その他 なし
- `317行`　もしstrategy_filter と run.get(' library_strategy ', '').upper() != strategy_filter の場合:
- `319行`　もしlayout_filter と run.get('layout', '').upper() != layout_filter
- `334行`　要求されるとTSVとして出力して下さい
- `337行`　open( output_path , 'w') を f として指定します。
- `342行`　print(f"\n を 保存するリスト: { output_path })
- `348行`　「""FASTQファイル" を 1 つダウンロード」
- `358行`　「「内部的にサンプルグループを選択」」
- `363行`　print("ダウンロードするサンプルグループを出力)
- `375行`　print(f"\n [0] グループ内の g に対して、すべての ({sum(g['count')] をダウンロードします。)} サンプル)
- `379行`　選択 = 入力("\nEnter 選択 (0-{}): ".format(sorted_groups))).strip()
- `389行`　print("無効な選択、ダウンロードすべての")
- `392行`　print("\nInvalid 入力、ダウンロードするすべて)
- `397行`　「ENAからFASTQファイルをダウンロード」
- `404行`　詳細な実行情報を入手(SuperSeriesのBioProjectフォールバックを含む)
- `411行`　print(f)× 未実行 { geo_id }")
- `414行`　実行からすべてのユニークなSRAのスタディを収集します(スーパーシリーズは複数の場合があります)
- `415行`　sra_studies = set(r.get(') ' の sra_study r.get(') が実行中の r の ', '') sra_study '))
- `417行`　print(f"××) は SRA の勉強を { geo_id } に見つけることができませんでした。
- `421行`　print(f"SuperSeries は {len( sra_studies )} SRA の調査で検出しました: {', '.join(ソート済み( sra_studies ))}")
- `423行`　print(f)SRA スタディ: {list() sra_studies )[0]}")
- `425行`　グループサンプル
- `428行`　複数のタイプが存在する場合のサンプルグループを表示する
- `432行`　ハンドルサブセットの選択
- `435行`　複数のグループとサブセットが指定されていない場合のインタラクティブモード
- `439行`　すべてのSRAの学習からENA FASTQ URLを入手
- `440行`　print("\nFetching FASTQ URL から ENA...")
- `449行`　print("× は ENA で見つかった FASTQ URL はありません)
- `450行`　print("Tip: SRAツールキットを直接使用して、あらかじめfetch + fastq-dump")
- `453行`　指定された場合はフィルターを適用します
- `456行`　strategy_filter = filter_parts [0].upper() の場合 filter_parts その他 なし
- `457行`　layout_filter = filter_parts [1].upper() がレン() の場合 filter_parts ) > 1 その他 なし
- `461行`　もしstrategy_filter と run.get(' library_strategy ', '').upper() != strategy_filter の場合:
- `463行`　もしlayout_filter と run.get('layout', '').upper() != layout_filter
- `467行`　fastq_urls = {srr: srr の URL, urls の fastq_urls.items () に srr が filtered_srrs の場合
- `468行`　print(f"\n  フィルタリング へ {len() fastq_urls )} はマッチ \"{ を実行します selected_subset }\"")
- `470行`　ファイルをダウンロードする
- `471行`　total_files = urlsの合計(fastq_urls.values)
- `472行`　print(f"\n  {len( fastq_urls)} が実行されます。{ total_files } FASTQ ファイルをダウンロードするファイル")
- `474行`　既存のファイルをチェックする
- `487行`　print(f" ✓ {existing} ファイルが既に存在して、スキッピング")
- `490行`　print("\n✅ 既にダウンロードした全てのファイル!)
- `493行`　print(f) ↓ {len( downloads_needed )} ファイルのダウンロード
- `496行`　ファイルのダウンロード
- `501行`　並列ダウンロード
- `511行`　成功が「○○」の場合、ステータス = "✓"
- `518行`　順次ダウンロード
- `530行`　print(f"\n  要約:")
- `540行`　print(f"\n✅ にダウンロードしたすべてのファイル: { output_dir })
- `542行`　メタデータを保存
- `551行`　open( metadata_path , 'w') を f として指定します。
- `558行`　""nf-core パイプラインのサンプルシートを生成する""
- `563行`　print(f"\nGenerating サンプルシート { geo_id }...")
- `565行`　実行情報の取得
- `568行`　print(f)× 未実行 { geo_id }")
- `571行`　サンプルネーミング用のGEOメタデータを入手
- `573行`　メタデータが「未知」以外の場合、 'organism', 'Unknown' を 実体 = metadata.get('organism', 'Unknown')
- `576行`　パイプラインをデータから検出する
- `577行`　r.get(' library_strategy ', 'RNA-SEQ') の実行時に設定する
- `578行`　primary_strategy = 'RNA-SEQ' 以外の戦略がなければリスト(戦略)[0]
- `579行`　パイプライン = args.pipeline または suggest_pipeline ( primary_strategy )
- `581行`　ローカルFASTQファイルへのSRRマップ
- `587行`　FASTQファイルを探す
- `588行`　レイアウト == 'PAIRED' の場合:
- `592行`　logger.warning(f"FASTQファイルは {srr} に見つかりません)
- `606行`　logger.warning(f"FASTQ file が {srr} に見つかりませんでした)
- `617行`　print(f)× で見つかった FASTQ ファイルなし { fastq_dir }")
- `620行`　サンプル名を生成
- `621行`　GSM ID から意味のある名前を伝えたり、SRR を使用するようにしてください。
- `624行`　SRRアクセスにデフォルト
- `627行`　サンプルシートを書く
- `628行`　open( output_path , 'w') を f として指定します。
- `629行`　パイプライン == 'rnaseq' の場合:
- `634行`　elif パイプライン == 'atacseq':
- `640行`　汎用形式
- `646行`　print(f"\n✅ 生成サンプルシート { output_path }")
- `652行`　print(f"\n◀ 推奨コマンド:")
- `653行`　print(f" nextflow は nf-core/{pipeline} \\") を実行します。
- `655行`　print(f" --outdir 結果 \\")
- `658行`　print(f" -profileドッカー")
- `665行`　説明="GEO/SRAデータをダウンロードしてnfコアパイプラインの準備"
- `669行`　%(prog)s info GSE110004 # サンプルグループで勉強情報を入手
- `670行`　%(prog)sグループ GSE110004 # 選択のためのサンプルグループを表示
- `671行`　%(prog)s リスト GSE110004 --filter RNA-Seq # リスト RNA-seq が実行されます
- `672行`　%(prog)sはGSE110004 -o ./fastq -iをダウンロード # インタラクティブな選択でダウンロード
- `673行`　%(prog)sはGSE110004 -o ./fastq --subset "RNA-Seq:PAIRED"をダウンロードします。
- `674行`　%(prog) データシート GSE110004 \\
- `675行`　--fastq-dir ./fastq -o サンプルシート.csv # サンプルシートを生成します
- `681行`　情報コマンド
- `682行`　info_parser = subparsers.add_parser ('info', help='サンプルグループで学習情報を表示')
- `683行`　info_parser.add_argument (' geo_id ', help='GEO のアクセシビリティ (例えば, GSE110004)')
- `684行`　info_parser.add_argument ('--output-json', '-o', help='JSONファイルへの情報を保存')
- `686行`　グループコマンド
- `687行`　groups_parser = subparsers.add_parser ('groups', help=' インタラクティブな選択のサンプルグループを表示する')
- `689行`　groups_parser.add_argument ('---output', '-o', help='SaveグループをJSONファイルに保存します)
- `691行`　リストコマンド
- `692行`　list_parser = subparsers.add_parser ('list', help='List サンプルと実行')
- `694行`　list_parser.add_argument ('-filter', '-f', help='Filter by 戦略:layout(例:RNA-Seq:PAIRED)')))
- `697行`　ダウンロードコマンド
- `698行`　dl_parser = subparsers.add_parser ('download', help='FASTQファイルをダウンロード')
- `700行`　dl_parser.add_argument ('--output', '-o', require=True, help='Outputディレクトリ')
- `701行`　dl_parser.add_argument ('--subset', '-s', help='Filter サブセット (例:RNA-Seq:PAIRED)'))
- `703行`　help='Interactively は、サンプルグループを選択してダウンロードします。
- `707行`　サンプルシートコマンド
- `708行`　ss_parser = subparsers.add_parser ('samplesheet', help=' のサンプルシートを生成します。')
- `710行`　ss_parser.add_argument ('-fastq-dir', '-f', required=True, help='FASTQファイルでディレクトリー)
- `711行`　ss_parser.add_argument ('--output', '-o', default='samplesheet.csv', help='Output サンプルシート')
- `712行`　ss_parser.add_argument ('--pipeline', '-p', help='Target パイプライン (指定しない場合は自動検出)')

---

## 原文

````text
#!/usr/bin/env python3
"""
GEO/SRA Data Fetcher
====================
Download raw sequencing data from NCBI GEO/SRA and prepare for nf-core pipelines.

Usage:
    python sra_geo_fetch.py info <GEO_ID>              # Get study information
    python sra_geo_fetch.py list <GEO_ID>              # List all samples/runs
    python sra_geo_fetch.py download <GEO_ID> -o DIR   # Download FASTQ files
    python sra_geo_fetch.py samplesheet <GEO_ID> ...   # Generate samplesheet

Examples:
    python sra_geo_fetch.py info GSE110004
    python sra_geo_fetch.py list GSE110004 --filter "RNA-Seq:PAIRED"
    python sra_geo_fetch.py download GSE110004 -o ./fastq --parallel 4
    python sra_geo_fetch.py samplesheet GSE110004 --fastq-dir ./fastq -o samplesheet.csv
"""

import argparse
import json
import logging
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

# Add utils to path
sys.path.insert(0, str(Path(__file__).parent))
from utils.ncbi_utils import (
    check_network_access,
    fetch_geo_metadata,
    fetch_sra_study_accession,
    fetch_sra_run_info,
    fetch_sra_run_info_detailed,
    fetch_ena_fastq_urls,
    download_file,
    format_file_size,
    estimate_download_size,
    group_samples_by_type,
    format_sample_groups_table,
)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s'
)
logger = logging.getLogger(__name__)

# Load genome mapping
SCRIPT_DIR = Path(__file__).parent
GENOMES_FILE = SCRIPT_DIR / "config" / "genomes.yaml"


@dataclass
class StudyInfo:
    """Information about a GEO study."""
    geo_id: str
    title: str
    organism: str
    n_samples: int
    summary: str
    sra_study: Optional[str]
    suggested_genome: Optional[str]
    suggested_pipeline: Optional[str]


def load_genome_mapping() -> Dict:
    """Load organism to genome mapping from config."""
    if not GENOMES_FILE.exists():
        return {}

    try:
        import yaml
        with open(GENOMES_FILE) as f:
            config = yaml.safe_load(f)
        return config.get('organisms', {})
    except ImportError:
        # Fallback: parse YAML manually for simple cases
        mapping = {}
        try:
            with open(GENOMES_FILE) as f:
                content = f.read()
            # Simple regex parsing for organism blocks
            pattern = r'"([^"]+)":\s*\n\s*genome:\s*"([^"]+)"'
            for match in re.finditer(pattern, content):
                mapping[match.group(1)] = {'genome': match.group(2)}
        except Exception:
            pass
        return mapping


def suggest_genome(organism: str) -> Optional[str]:
    """Suggest a genome based on organism name."""
    genome_map = load_genome_mapping()

    # Direct match
    if organism in genome_map:
        return genome_map[organism].get('genome')

    # Case-insensitive search
    organism_lower = organism.lower()
    for org_name, info in genome_map.items():
        if org_name.lower() == organism_lower:
            return info.get('genome')
        # Check aliases
        aliases = info.get('aliases', [])
        if any(alias.lower() == organism_lower for alias in aliases):
            return info.get('genome')

    # Common fallbacks
    fallbacks = {
        'homo sapiens': 'GRCh38',
        'human': 'GRCh38',
        'mus musculus': 'GRCm39',
        'mouse': 'GRCm39',
        'saccharomyces cerevisiae': 'R64-1-1',
        'yeast': 'R64-1-1',
        'drosophila melanogaster': 'BDGP6',
        'caenorhabditis elegans': 'WBcel235',
        'danio rerio': 'GRCz11',
        'arabidopsis thaliana': 'TAIR10',
        'rattus norvegicus': 'Rnor_6.0',
    }

    return fallbacks.get(organism_lower)


def suggest_pipeline(library_strategy: str, library_source: str = '') -> str:
    """Suggest nf-core pipeline based on library strategy."""
    strategy = library_strategy.upper()

    pipeline_map = {
        'RNA-SEQ': 'rnaseq',
        'ATAC-SEQ': 'atacseq',
        'CHIP-SEQ': 'chipseq',
        'WGS': 'sarek',
        'WXS': 'sarek',
        'AMPLICON': 'ampliseq',
        'BISULFITE-SEQ': 'methylseq',
        'HI-C': 'hic',
    }

    return pipeline_map.get(strategy, 'rnaseq')


def cmd_info(args):
    """Display study information."""
    geo_id = args.geo_id.upper()

    print(f"\nFetching information for {geo_id}...")

    # Check network
    network_ok, network_msg = check_network_access()
    if not network_ok:
        print(f"\n⚠️  Network issues detected:\n{network_msg}")

    # Get GEO metadata
    metadata = fetch_geo_metadata(geo_id)
    if not metadata:
        print(f"\n❌ Could not fetch metadata for {geo_id}")
        return 1

    # Get SRA study accession
    sra_study = fetch_sra_study_accession(geo_id)

    # Get detailed run info
    print("Fetching SRA run information...")
    runs = fetch_sra_run_info_detailed(geo_id)
    if not runs:
        # Fallback to basic method
        runs = fetch_sra_run_info(geo_id)

    # Group samples by type
    groups = group_samples_by_type(runs) if runs else {}

    # Suggest genome and pipeline
    organism = metadata.get('organism', 'Unknown')
    genome = suggest_genome(organism)

    # Determine primary data type
    primary_strategy = 'RNA-SEQ'
    if groups:
        primary_group = max(groups.items(), key=lambda x: x[1]['count'])
        primary_strategy = primary_group[1]['strategy']
    pipeline = suggest_pipeline(primary_strategy)

    # Estimate download size
    est_size = estimate_download_size(runs)

    # Display info
    print("\n" + "━" * 70)
    print(f"{geo_id}: {metadata.get('title', 'N/A')}")
    print("━" * 70)
    print(f"Organism:     {organism}")
    print(f"Samples:      {metadata.get('n_samples', 'N/A')}")
    print(f"SRA Study:    {sra_study or 'Not found'}")
    print(f"Runs:         {len(runs)}")
    print(f"Est. Size:    ~{format_file_size(est_size)}")
    print(f"Genome:       {genome or 'Unknown (manual selection required)'}")
    print(f"Pipeline:     nf-core/{pipeline} (suggested)")

    # Show sample groups table
    if groups:
        print(format_sample_groups_table(groups))

    if metadata.get('summary'):
        summary = metadata['summary']
        if len(summary) > 300:
            summary = summary[:297] + "..."
        print(f"\nSummary:\n  {summary}")

    print("━" * 70)

    # Show download hints
    if len(groups) > 1:
        print("\n💡 To download a specific subset, use:")
        for key in sorted(groups.keys()):
            print(f"   --subset \"{key}\"")

    # Save study info JSON
    if args.output_json:
        info = {
            'geo_id': geo_id,
            'title': metadata.get('title'),
            'organism': organism,
            'n_samples': metadata.get('n_samples'),
            'sra_study': sra_study,
            'n_runs': len(runs),
            'groups': {k: {**v, 'runs': None, 'gsm_ids': list(v.get('gsm_ids', []))} for k, v in groups.items()},
            'suggested_genome': genome,
            'suggested_pipeline': pipeline,
            'summary': metadata.get('summary'),
        }
        output_path = Path(args.output_json)
        with open(output_path, 'w') as f:
            json.dump(info, f, indent=2)
        print(f"\n📄 Study info saved to: {output_path}")

    return 0


def cmd_groups(args):
    """Display sample groups in a study for interactive selection."""
    geo_id = args.geo_id.upper()

    print(f"\nFetching sample groups for {geo_id}...")

    # Get detailed run info
    runs = fetch_sra_run_info_detailed(geo_id)
    if not runs:
        runs = fetch_sra_run_info(geo_id)

    if not runs:
        print(f"\n❌ No runs found for {geo_id}")
        return 1

    # Group samples
    groups = group_samples_by_type(runs)

    print(format_sample_groups_table(groups))

    # Output for interactive selection
    print("\n📋 Available groups for --subset option:")
    for i, (key, info) in enumerate(sorted(groups.items(), key=lambda x: -x[1]['count']), 1):
        size_str = format_file_size(info['size_estimate'])
        print(f"  {i}. \"{key}\" - {info['count']} samples (~{size_str})")

    # Save to JSON if requested
    if args.output:
        output_path = Path(args.output)
        output_data = {
            'geo_id': geo_id,
            'groups': {}
        }
        for key, info in groups.items():
            output_data['groups'][key] = {
                'count': info['count'],
                'gsm_range': info['gsm_range'],
                'gsm_ids': info.get('gsm_ids', []),
                'size_estimate': info['size_estimate'],
                'strategy': info['strategy'],
                'layout': info['layout'],
                'srr_ids': [r['srr'] for r in info['runs']],
            }
        with open(output_path, 'w') as f:
            json.dump(output_data, f, indent=2)
        print(f"\n📄 Groups saved to: {output_path}")

    return 0


def cmd_list(args):
    """List all samples and runs in a study."""
    geo_id = args.geo_id.upper()

    print(f"\nFetching run list for {geo_id}...")

    runs = fetch_sra_run_info(geo_id)
    if not runs:
        print(f"\n❌ No runs found for {geo_id}")
        return 1

    # Apply filter if specified
    if args.filter:
        filter_parts = args.filter.split(':')
        strategy_filter = filter_parts[0].upper() if filter_parts else None
        layout_filter = filter_parts[1].upper() if len(filter_parts) > 1 else None

        filtered = []
        for run in runs:
            if strategy_filter and run.get('library_strategy', '').upper() != strategy_filter:
                continue
            if layout_filter and run.get('layout', '').upper() != layout_filter:
                continue
            filtered.append(run)
        runs = filtered

    print(f"\n{'SRR':<15} {'GSM':<12} {'Layout':<8} {'Strategy':<12} {'Size':>10}")
    print("-" * 60)

    for run in runs:
        size = format_file_size(run.get('bases', 0) // 4)
        print(f"{run['srr']:<15} {run.get('gsm', 'N/A'):<12} {run.get('layout', 'N/A'):<8} "
              f"{run.get('library_strategy', 'N/A'):<12} {size:>10}")

    print(f"\nTotal: {len(runs)} runs")

    # Output as TSV if requested
    if args.output:
        output_path = Path(args.output)
        with open(output_path, 'w') as f:
            f.write("run_accession\tgsm\tlayout\tlibrary_strategy\tbases\n")
            for run in runs:
                f.write(f"{run['srr']}\t{run.get('gsm', '')}\t{run.get('layout', '')}\t"
                        f"{run.get('library_strategy', '')}\t{run.get('bases', 0)}\n")
        print(f"\n📄 Run list saved to: {output_path}")

    return 0


def download_fastq_file(url: str, output_path: Path, timeout: int = 600) -> Tuple[str, bool]:
    """Download a single FASTQ file."""
    filename = output_path.name
    if output_path.exists():
        return filename, True  # Already exists

    success = download_file(url, output_path, timeout=timeout, show_progress=False)
    return filename, success


def interactive_select_group(groups: Dict[str, Dict]) -> Optional[str]:
    """Interactively select a sample group."""
    if len(groups) <= 1:
        return None  # No selection needed

    print("\n" + "=" * 60)
    print("  SELECT SAMPLE GROUP TO DOWNLOAD")
    print("=" * 60)

    sorted_groups = sorted(groups.items(), key=lambda x: -x[1]['count'])

    for i, (key, info) in enumerate(sorted_groups, 1):
        size_str = format_file_size(info['size_estimate'])
        print(f"\n  [{i}] {info['strategy']} ({info['layout'].lower()})")
        print(f"      Samples: {info['count']}")
        print(f"      GSM: {info['gsm_range']}")
        print(f"      Size: ~{size_str}")

    print(f"\n  [0] Download ALL ({sum(g['count'] for g in groups.values())} samples)")
    print("-" * 60)

    try:
        choice = input("\nEnter selection (0-{}): ".format(len(sorted_groups))).strip()
        choice_num = int(choice)

        if choice_num == 0:
            return None  # Download all
        elif 1 <= choice_num <= len(sorted_groups):
            selected_key = sorted_groups[choice_num - 1][0]
            print(f"\n✓ Selected: {selected_key}")
            return selected_key
        else:
            print("Invalid selection, downloading all.")
            return None
    except (ValueError, EOFError, KeyboardInterrupt):
        print("\nInvalid input, downloading all.")
        return None


def cmd_download(args):
    """Download FASTQ files from ENA."""
    geo_id = args.geo_id.upper()
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nPreparing download for {geo_id}...")

    # Get detailed run info (includes BioProject fallback for SuperSeries)
    print("Fetching SRA run information...")
    runs = fetch_sra_run_info_detailed(geo_id)
    if not runs:
        runs = fetch_sra_run_info(geo_id)

    if not runs:
        print(f"❌ No runs found for {geo_id}")
        return 1

    # Collect all unique SRA studies from runs (SuperSeries may have multiple)
    sra_studies = set(r.get('sra_study', '') for r in runs if r.get('sra_study'))
    if not sra_studies:
        print(f"❌ Could not find any SRA studies for {geo_id}")
        return 1

    if len(sra_studies) > 1:
        print(f"SuperSeries detected with {len(sra_studies)} SRA studies: {', '.join(sorted(sra_studies))}")
    else:
        print(f"SRA Study: {list(sra_studies)[0]}")

    # Group samples
    groups = group_samples_by_type(runs)

    # Show sample groups if multiple types exist
    if len(groups) > 1:
        print(format_sample_groups_table(groups))

    # Handle subset selection
    selected_subset = args.subset

    # Interactive mode if multiple groups and no subset specified
    if args.interactive and len(groups) > 1 and not selected_subset:
        selected_subset = interactive_select_group(groups)

    # Get ENA FASTQ URLs from all SRA studies
    print("\nFetching FASTQ URLs from ENA...")
    fastq_urls = {}
    for sra_study in sorted(sra_studies):
        study_urls = fetch_ena_fastq_urls(sra_study)
        if study_urls:
            print(f"  {sra_study}: {len(study_urls)} runs")
            fastq_urls.update(study_urls)

    if not fastq_urls:
        print("❌ No FASTQ URLs found in ENA")
        print("Tip: Try using SRA toolkit directly with prefetch + fasterq-dump")
        return 1

    # Apply filter if specified
    if selected_subset:
        filter_parts = selected_subset.split(':')
        strategy_filter = filter_parts[0].upper() if filter_parts else None
        layout_filter = filter_parts[1].upper() if len(filter_parts) > 1 else None

        filtered_srrs = set()
        for run in runs:
            if strategy_filter and run.get('library_strategy', '').upper() != strategy_filter:
                continue
            if layout_filter and run.get('layout', '').upper() != layout_filter:
                continue
            filtered_srrs.add(run['srr'])

        fastq_urls = {srr: urls for srr, urls in fastq_urls.items() if srr in filtered_srrs}
        print(f"\n📦 Filtered to {len(fastq_urls)} runs matching \"{selected_subset}\"")

    # Count files to download
    total_files = sum(len(urls) for urls in fastq_urls.values())
    print(f"\n📦 Found {len(fastq_urls)} runs, {total_files} FASTQ files to download")

    # Check for existing files
    existing = 0
    downloads_needed = []
    for srr, urls in fastq_urls.items():
        for url in urls:
            filename = url.split('/')[-1]
            filepath = output_dir / filename
            if filepath.exists():
                existing += 1
            else:
                downloads_needed.append((url, filepath))

    if existing:
        print(f"  ✓ {existing} files already exist, skipping")

    if not downloads_needed:
        print("\n✅ All files already downloaded!")
        return 0

    print(f"  ↓ {len(downloads_needed)} files to download")
    print()

    # Download files
    successful = 0
    failed = []

    if args.parallel > 1:
        # Parallel download
        with ThreadPoolExecutor(max_workers=args.parallel) as executor:
            futures = {
                executor.submit(download_fastq_file, url, filepath): filepath
                for url, filepath in downloads_needed
            }

            for i, future in enumerate(as_completed(futures), 1):
                filepath = futures[future]
                filename, success = future.result()
                status = "✓" if success else "✗"
                print(f"  [{i}/{len(downloads_needed)}] {status} {filename}")
                if success:
                    successful += 1
                else:
                    failed.append(filename)
    else:
        # Sequential download
        for i, (url, filepath) in enumerate(downloads_needed, 1):
            filename = filepath.name
            print(f"  [{i}/{len(downloads_needed)}] Downloading {filename}...")
            success = download_file(url, filepath, timeout=args.timeout)
            if success:
                successful += 1
                print(f"    ✓ Done")
            else:
                failed.append(filename)
                print(f"    ✗ Failed")

    print(f"\n📊 Download summary:")
    print(f"  ✓ Successful: {successful + existing}")
    print(f"  ✗ Failed: {len(failed)}")

    if failed:
        print(f"\nFailed downloads:")
        for f in failed:
            print(f"  - {f}")
        return 1

    print(f"\n✅ All files downloaded to: {output_dir}")

    # Save metadata
    metadata_path = output_dir / "download_metadata.json"
    metadata = {
        'geo_id': geo_id,
        'sra_studies': sorted(sra_studies),
        'n_runs': len(fastq_urls),
        'n_files': total_files,
        'output_dir': str(output_dir.absolute()),
    }
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2)

    return 0


def cmd_samplesheet(args):
    """Generate samplesheet for nf-core pipeline."""
    geo_id = args.geo_id.upper()
    fastq_dir = Path(args.fastq_dir)
    output_path = Path(args.output)

    print(f"\nGenerating samplesheet for {geo_id}...")

    # Get run info
    runs = fetch_sra_run_info(geo_id)
    if not runs:
        print(f"❌ No runs found for {geo_id}")
        return 1

    # Get GEO metadata for sample naming
    metadata = fetch_geo_metadata(geo_id)
    organism = metadata.get('organism', 'Unknown') if metadata else 'Unknown'
    genome = suggest_genome(organism)

    # Detect pipeline from data
    strategies = set(r.get('library_strategy', 'RNA-SEQ') for r in runs)
    primary_strategy = list(strategies)[0] if strategies else 'RNA-SEQ'
    pipeline = args.pipeline or suggest_pipeline(primary_strategy)

    # Map SRR to local FASTQ files
    samples = []
    for run in runs:
        srr = run['srr']
        layout = run.get('layout', 'PAIRED')

        # Find FASTQ files
        if layout == 'PAIRED':
            r1 = fastq_dir / f"{srr}_1.fastq.gz"
            r2 = fastq_dir / f"{srr}_2.fastq.gz"
            if not r1.exists() or not r2.exists():
                logger.warning(f"FASTQ files not found for {srr}")
                continue
            samples.append({
                'srr': srr,
                'gsm': run.get('gsm', ''),
                'fastq_1': str(r1.absolute()),
                'fastq_2': str(r2.absolute()),
                'layout': 'PAIRED',
            })
        else:
            r1 = fastq_dir / f"{srr}.fastq.gz"
            if not r1.exists():
                r1 = fastq_dir / f"{srr}_1.fastq.gz"
            if not r1.exists():
                logger.warning(f"FASTQ file not found for {srr}")
                continue
            samples.append({
                'srr': srr,
                'gsm': run.get('gsm', ''),
                'fastq_1': str(r1.absolute()),
                'fastq_2': '',
                'layout': 'SINGLE',
            })

    if not samples:
        print(f"❌ No FASTQ files found in {fastq_dir}")
        return 1

    # Generate sample names
    # Try to infer meaningful names from GSM IDs or use SRR
    sample_names = {}
    for sample in samples:
        # Default to SRR accession
        sample_names[sample['srr']] = sample['srr']

    # Write samplesheet
    with open(output_path, 'w') as f:
        if pipeline == 'rnaseq':
            f.write("sample,fastq_1,fastq_2,strandedness\n")
            for sample in samples:
                name = sample_names[sample['srr']]
                f.write(f"{name},{sample['fastq_1']},{sample['fastq_2']},auto\n")
        elif pipeline == 'atacseq':
            f.write("sample,fastq_1,fastq_2,replicate\n")
            for i, sample in enumerate(samples, 1):
                name = sample_names[sample['srr']]
                f.write(f"{name},{sample['fastq_1']},{sample['fastq_2']},1\n")
        else:
            # Generic format
            f.write("sample,fastq_1,fastq_2\n")
            for sample in samples:
                name = sample_names[sample['srr']]
                f.write(f"{name},{sample['fastq_1']},{sample['fastq_2']}\n")

    print(f"\n✅ Generated samplesheet: {output_path}")
    print(f"   Samples: {len(samples)}")
    print(f"   Pipeline: nf-core/{pipeline}")
    if genome:
        print(f"   Genome: {genome}")

    print(f"\n💡 Suggested command:")
    print(f"   nextflow run nf-core/{pipeline} \\")
    print(f"       --input {output_path} \\")
    print(f"       --outdir results \\")
    if genome:
        print(f"       --genome {genome} \\")
    print(f"       -profile docker")

    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Download GEO/SRA data and prepare for nf-core pipelines",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s info GSE110004                    # Get study info with sample groups
  %(prog)s groups GSE110004                  # Show sample groups for selection
  %(prog)s list GSE110004 --filter RNA-Seq   # List RNA-seq runs
  %(prog)s download GSE110004 -o ./fastq -i  # Download with interactive selection
  %(prog)s download GSE110004 -o ./fastq --subset "RNA-Seq:PAIRED"
  %(prog)s samplesheet GSE110004 \\
      --fastq-dir ./fastq -o samplesheet.csv # Generate samplesheet
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # info command
    info_parser = subparsers.add_parser('info', help='Display study information with sample groups')
    info_parser.add_argument('geo_id', help='GEO accession (e.g., GSE110004)')
    info_parser.add_argument('--output-json', '-o', help='Save info to JSON file')

    # groups command
    groups_parser = subparsers.add_parser('groups', help='Show sample groups for interactive selection')
    groups_parser.add_argument('geo_id', help='GEO accession')
    groups_parser.add_argument('--output', '-o', help='Save groups to JSON file')

    # list command
    list_parser = subparsers.add_parser('list', help='List samples and runs')
    list_parser.add_argument('geo_id', help='GEO accession')
    list_parser.add_argument('--filter', '-f', help='Filter by strategy:layout (e.g., RNA-Seq:PAIRED)')
    list_parser.add_argument('--output', '-o', help='Save to TSV file')

    # download command
    dl_parser = subparsers.add_parser('download', help='Download FASTQ files')
    dl_parser.add_argument('geo_id', help='GEO accession')
    dl_parser.add_argument('--output', '-o', required=True, help='Output directory')
    dl_parser.add_argument('--subset', '-s', help='Filter subset (e.g., RNA-Seq:PAIRED)')
    dl_parser.add_argument('--interactive', '-i', action='store_true',
                           help='Interactively select sample group to download')
    dl_parser.add_argument('--parallel', '-p', type=int, default=4, help='Parallel downloads')
    dl_parser.add_argument('--timeout', '-t', type=int, default=600, help='Download timeout (sec)')

    # samplesheet command
    ss_parser = subparsers.add_parser('samplesheet', help='Generate samplesheet')
    ss_parser.add_argument('geo_id', help='GEO accession')
    ss_parser.add_argument('--fastq-dir', '-f', required=True, help='Directory with FASTQ files')
    ss_parser.add_argument('--output', '-o', default='samplesheet.csv', help='Output samplesheet')
    ss_parser.add_argument('--pipeline', '-p', help='Target pipeline (auto-detected if not specified)')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    commands = {
        'info': cmd_info,
        'groups': cmd_groups,
        'list': cmd_list,
        'download': cmd_download,
        'samplesheet': cmd_samplesheet,
    }

    return commands[args.command](args)


if __name__ == '__main__':
    sys.exit(main())
````
