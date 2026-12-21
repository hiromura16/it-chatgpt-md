"""業務スキルをローカルで実行。Python 3.10 以上、標準ライブラリのみ。"""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import sys
import tempfile

from engine.core import LIMIT, SKILLS, TOOLS, dump, execute, load, lookup
from engine.cases import advance, new_plan, report, valid_id


def guard(path):
    if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
        raise ValueError("リンクは作業用に使えません")
    return path


def workdir():
    folder = guard(Path(".work"))
    folder.mkdir(mode=0o700, exist_ok=True)
    return folder


def read(path):
    if path == "-":
        return load(sys.stdin.buffer.read(LIMIT+1))
    file = guard(Path(path))
    if not file.is_file() or file.suffix.lower() != ".json":
        raise ValueError("指定したJSONファイルが見つかりません")
    with file.open("rb") as stream:
        return load(stream.read(LIMIT+1))


def save(path, text):
    guard(path)
    with tempfile.NamedTemporaryFile(dir=path.parent, encoding="utf-8", mode="w",
                                     delete=False) as out:
        out.write(text + "\n")
    try:
        os.replace(out.name, path)
    finally:
        Path(out.name).unlink(missing_ok=True)


def workflow(args):
    if not valid_id(args.case):
        raise ValueError("案件名は小文字英字で始まる半角英数字と - _ の63文字以内です")
    folder = guard(workdir()/args.case)
    if args.command == "init":
        plan = new_plan(args.skill)
        folder.mkdir(mode=0o700)
        save(folder/"plan.json", dump(plan, 2))
    elif not folder.is_dir():
        raise ValueError("案件がありません。init で作成してください")
    # 同時更新を防ぎ、途中終了したときはロックを検出して停止する。
    lock = folder/".lock"
    with lock.open("x"):
        pass
    try:
        state = folder/"state.json"
        if args.command == "init":
            prev, history = [], []
        else:
            plan = read(folder/"plan.json")
            if not state.exists():
                raise ValueError("state.json がなく、試行履歴を確認できません。記録を確認してください")
            last = read(state)
            prev, history = last["rows"], last["events"]
            if not isinstance(prev,list) or not isinstance(history,list):
                raise ValueError("作業記録の形式を確認してください")
        try:
            rows = advance(plan, prev, accept=args.step if args.command == "accept" else None,
                           reopen=args.step if args.command == "reopen" else None)
        except ValueError as exc:
            raise ValueError(f"{exc}。前の報告書は未更新です。入力確認後に resume してください") from None
        output = report(rows)
        # 結果本文は報告書だけに保存。再開時に再計算する。
        records = [{k:v for k,v in r.items() if k not in ("result","source","reason")} for r in rows]
        event = {"time":datetime.now(timezone.utc).isoformat(), "action":args.command,
                 "step":getattr(args,"step",None), "states":{r["id"]:r["state"] for r in rows}}
        log = dump({"rows":records,"events":history[-99:] + [event]})
        load(log)
        target = guard(folder/"report.md")
        save(target, output)
        try:
            save(state, log)
        except OSError:
            # 状態が確定しなかった報告を次の利用者に見せない。
            target.unlink(missing_ok=True)
            raise
        print(output)
        print(f"保存先　{folder}/report.md")
        return 2 if any(r["state"] == "INVALID" for r in rows) else 0
    finally:
        lock.unlink()


def search(term):
    hits = []
    for key,(title,_,_) in sorted(TOOLS.items()):
        doc = (SKILLS/key/"SKILL.md").read_text(encoding="utf-8")
        label = next(line[2:] for line in doc.splitlines() if line.startswith("# "))
        if term.casefold() in f"{key} {label} {title} {doc.splitlines()[2]}".casefold():
            hits.append(key)
            print(f"{key:<32} {label}")
    if not hits:
        print("該当なし。短い単語で試してください。")
    return hits


def choose():
    print("架空データで試します。業務データは入力しないでください。")
    term = input("どんな仕事ですか？　例　予算、Notion、ERP（空欄で予算の練習）　").strip()
    if not term:
        return "budget"
    if term in TOOLS:
        return term
    hits = search(term)
    if not hits:
        return None
    if len(hits) == 1:
        return hits[0]
    selected = input("左側のIDを入力してください（空欄で先頭）　").strip()
    return selected or hits[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("list", help="スキル検索").add_argument("query", nargs="?", default="")
    for name, helptext in [("demo","架空例を実行"),("sample","入力見本を表示"),("run","指定データを処理")]:
        cmd = sub.add_parser(name, help=helptext)
        cmd.add_argument("skill")
        if name == "sample":
            cmd.add_argument("--out", help=".work/ 内の新しいJSONファイル")
        else:
            cmd.add_argument("--json", action="store_true")
        if name == "run":
            cmd.add_argument("path", help="JSONファイル名。標準入力は -")
    for name, helptext in [("init","見本の工程表を作成"), ("resume","工程を再評価"),
                           ("accept","人が照合した工程を記録"), ("reopen","人の方針見直し後に再開")]:
        cmd = sub.add_parser(name, help=helptext)
        cmd.add_argument("case")
        if name == "init":
            cmd.add_argument("skill", help="スキルID または estimate")
        elif name != "resume":
            cmd.add_argument("step")
    args = parser.parse_args()
    if not args.command:
        args.skill, args.command, args.json = choose(), "demo", False
        if not args.skill:
            return 1
    if args.command == "list":
        search(args.query)
        return 0
    if args.command in ("init","resume","accept","reopen"):
        return workflow(args)
    _, sample, _ = lookup(args.skill)
    if args.command == "sample":
        if args.out:
            dest = Path(args.out)
            if dest.parent != workdir() or dest.suffix != ".json":
                raise ValueError("出力先は .work/input.json のように指定します")
            with guard(dest).open("x",encoding="utf-8") as stream:
                print(dump(sample,2),file=stream)
            print(f"入力見本を保存しました　{dest}")
        else:
            print(dump(sample,2))
        return 0
    demo = args.command == "demo"
    try:
        result = execute(args.skill, sample if demo else read(args.path))
    except ValueError as exc:
        result = {"state":"INVALID","reason":str(exc)}
    row = dict(id=args.skill, skill=args.skill, source="練習用の架空資料" if demo else "指定された入力", **result)
    print(dump(row,2) if args.json else report([row]))
    return 2 if result["state"] == "INVALID" else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except FileExistsError:
        print("同名のファイル・案件またはロックがあります。上書きしません。",file=sys.stderr)
    except (OSError, KeyError, TypeError, AttributeError, EOFError, UnicodeError):
        print("入力、保存先、作業記録の形式を確認してください。",file=sys.stderr)
    except ValueError as error:
        print(str(error),file=sys.stderr)
    sys.exit(2)
