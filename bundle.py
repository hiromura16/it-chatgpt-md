"""Python 3.10 以上で配布用のローカルマーケットプレイスを作成する。"""
import json
from pathlib import Path
import stat
import sys

ROOT = Path(__file__).absolute().parent
MODULES = (
    "__init__ analysis business cases core desk development factory flow notion pipeline work"
).split()
EXAMPLES = "Import.cs L1.md author.json case.md catalog.csv erp.csv flow.json mes.csv transfer.md".split()

# ローカルの実装を import せず、レビュー済みの配布対象だけを読む。
SKILLS = """
admin-access admin-effective admin-import admin-workflow airflow-backfill airflow-dag
airflow-interval airflow-retry analytics-cohort analytics-outliers analytics-profile
analytics-trend analytics-weighted asana-dependencies asana-intake asana-progress asana-project
asana-risk asana-task asana-weekly asana-workload bigquery-cost bigquery-jobs
bigquery-partition bigquery-unnest brief budget capacity case-find case-repair case-trace
case-version change-review collaboration-incident-to-notion collaboration-meeting-to-asana
collaboration-spec-to-asana collaboration-weekly-to-notion cost-scenario dashboard data-check
debezium-delete debezium-events debezium-latency debezium-snapshot debug design desk-author
dx-trial erp-cutoff erp-reconcile erp-reversal erp-unit extract-rules factory-capa
factory-daily factory-downtime factory-handoff factory-lot factory-oee factory-pareto
factory-plan-actual factory-shift factory-yield incident kafka-lag kafka-ordering
kafka-rebalance kafka-replay kb-article lakehouse-layers lakehouse-retention lakehouse-schema
lakehouse-snapshot legacy-map mes-lot-history mes-master mes-posting mes-wip migration-check
notion-adr notion-catalog notion-cleanup notion-database notion-digest notion-formula
notion-glossary notion-handover notion-knowledge notion-license notion-manual notion-meeting
notion-migration notion-onboarding notion-permissions notion-relations notion-release-notes
notion-research notion-review-cycle notion-risks notion-spec notion-template notion-views
notion-wiki ops-plan release requirements research-compare research-eol research-evidence
research-interview research-plan research-poc reverse-batch reverse-cpp reverse-csharp
reverse-java reverse-js reverse-python reverse-sql-flow reverse-vba rpa-restart runbook
sharepoint-access skill-eval spark-files spark-shuffle spark-skew spark-stream sprint-plan
sql-joins sql-latest sql-nulls sql-plan sql-review test-design ticket-triage vendor-review
""".split()

PLUGIN = {
    "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
    "name": "work-kit",
    "version": "1.0.0",
    "description": "業務資料の照合、予算検算、製造実績・データ分析、開発・運用の調査をローカルで支援します。",
}
MARKET = {
    "name": "work-tools",
    "interface": {"displayName": "業務支援ツール"},
    "plugins": [{
        "name": PLUGIN["name"],
        "source": {"source": "local", "path": "./plugins/work-kit"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "category": "Productivity",
    }],
}


def check(path, *, directory):
    info = path.lstat()
    reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    expected = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode) and info.st_nlink == 1
    if not expected or reparse:
        raise ValueError("リンクや通常のファイル・フォルダー以外は配布に使えません。")


def read(relative):
    path = ROOT
    for name in relative.parts[:-1]:
        path /= name
        check(path, directory=True)
    source = path / relative.name
    check(source, directory=False)
    return source.read_bytes()


def manifest(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def contents():
    files = {Path("run.py"): read(Path("run.py"))}
    for name in MODULES:
        path = Path("engine") / f"{name}.py"
        files[path] = read(path)
    for name in EXAMPLES:
        path = Path("examples") / name
        files[path] = read(path)
    for key in SKILLS:
        path = Path("skills") / key / "SKILL.md"
        text = read(Path(".agents") / path).decode("utf-8")
        if text.splitlines()[:2] != ["---", f"name: {key}"]:
            raise ValueError("スキル名とフォルダー名が一致しません。")
        files[path] = text.replace("../../../run.py", "../../run.py").encode("utf-8")
    files[Path("plugin.json")] = manifest(PLUGIN)
    return files


def build():
    check(ROOT, directory=True)
    work = ROOT / ".work"
    work.mkdir(mode=0o700, exist_ok=True)
    check(work, directory=True)
    market = work / "marketplace"
    if market.exists() or market.is_symlink():
        raise FileExistsError
    files = {Path("plugins/work-kit") / path: data for path, data in contents().items()}
    # 入力を全件検証してから新しいフォルダーに書き、最後に一覧を公開する。
    files[Path(".agents/plugins/marketplace.json")] = manifest(MARKET)
    market.mkdir(mode=0o700)
    created = {market}
    for relative, data in files.items():
        folder = market
        for name in relative.parts[:-1]:
            folder /= name
            if folder not in created:
                folder.mkdir(mode=0o700)
                created.add(folder)
            check(folder, directory=True)
        with (folder / relative.name).open("xb") as out:
            out.write(data)
    print(f".work/marketplace に {len(SKILLS)} 件のスキルを収録しました。")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv) != 1:
            raise ValueError("引数は不要です。python -B bundle.py を実行してください。")
        build()
    except FileExistsError:
        print("同名の配布先があります。上書きしません。", file=sys.stderr)
        sys.exit(2)
    except (OSError, ValueError):
        print("配布を中止しました。対象ファイル、リンクの有無、スキル名、保存先を確認してください。", file=sys.stderr)
        sys.exit(2)
