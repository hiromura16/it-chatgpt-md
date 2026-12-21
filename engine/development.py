"""開発・保守のローカル照合。入力のソースは文字列として扱い、実行しない。"""
import ast
from . import known_id
import operator
import re
from collections import Counter
from graphlib import CycleError, TopologicalSorter

TOOLS = {}


def check(ok, message='入力の形式と必須項目を確認してください'):
    if not ok:
        raise ValueError(message)


def tool(name, title, sample):
    def register(fn):
        def invoke(data):
            check(type(data) is dict and data.keys() == sample.keys())
            return fn(data)
        TOOLS[name] = title, sample, invoke
        return fn
    return register


def text(s, limit=128):
    check(isinstance(s, str) and 0 < len(s) <= limit and s == s.strip()
          and s.isprintable(), '空欄・制御文字・長過ぎる項目を確認してください')
    return s


def integer(n):
    check(type(n) is int and abs(n) < 10**15, '15桁以内の整数が必要です')
    return n


def rows(values, width):
    check(isinstance(values, list) and 1 <= len(values) <= 300)
    for row in values:
        check(isinstance(row, list) and len(row) == width, '表の列数を確認してください')
        yield row


def names(values):
    check(isinstance(values, list) and len(values) <= 300)
    return [text(x) for x in values]


def source(s):
    check(isinstance(s, str) and s.strip() and len(s) <= 30000 and '\x00' not in s,
          '空でない30,000文字以内のコード抜粋を指定してください')
    return s


def masked(s, lang):
    # Preserve line numbers, suppress simple comments and string literals.
    if lang == 'vba':
        pattern = r'''(?im)"(?:""|[^"\n])*"?|'[^\n]*|^[ \t]*Rem\b[^\n]*'''
    elif lang == 'sql':
        pattern = r"""--[^\n]*|/\*[\s\S]*?(?:\*/|$)|'(?:''|[^'])*'?"""
    else:
        pattern = r'''//[^\n]*|/\*[\s\S]*?(?:\*/|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?|`[^`]*`?'''
    return re.sub(pattern, lambda m: re.sub(r'[^\n]', ' ', m[0]), source(s))


ID = r'[A-Za-z_]\w{0,63}'
LANG = {
    'csharp': ('C#のDI登録とインターフェース利用候補', 'services.AddScoped<IBill, Bill>();\npublic Order(IBill bill) {}',
               '登録順、起動環境、利用側の寿命を照合。生成ファクトリの実体は未確認。',
               {'登録・寿命': rf'\b(AddScoped|AddSingleton|AddTransient)\s*<\s*({ID})(?:\s*,\s*({ID}))?\s*>',
                '利用候補': r'\b(I[A-Z]\w{0,62})\s+(\w+)', '条件': r'\bif\s*\('}),
    'cpp': ('C++の確保・移動・破棄の候補行', 'auto obj = std::make_unique<Bill>();\nauto owned = std::move(obj);',
            'moveは移動候補。呼出先の引数型とスコープ終了を照合し、所有権の移動を断定しない。',
            {'確保': rf'\b(new|make_unique|make_shared)\b[\s<]+({ID})',
             '移動候補': rf'\bmove\s*\(\s*({ID})', '参照候補': rf'\b({ID})\s*&\s*({ID})',
             '解放': rf'\bdelete\s*(?:\[\])?\s+({ID})', '所有候補': rf'\b(unique_ptr|shared_ptr)\s*<({ID})'}),
    'java': ('Javaの境界注釈と例外経路の候補行', '@Transactional\npublic void pay() {\n this.save();\n}',
             'プロキシ経由か自己呼出しか、例外種別と伝播・ロールバック設定を確認。',
             {'境界注釈': r'@Transactional\b', '例外処理': r'\b(catch|throw|throws|finally)\b',
              '呼出候補': rf'\b({ID})\.({ID})\s*\(', '明示境界': r'\b(commit|rollback|setAutoCommit)\s*\('}),
    'js': ('JavaScriptの非同期開始・待機・後続処理の出現順', 'const a = fetch(path);\nawait a;\nrender();',
           '出現順と完了順は別。条件分岐、例外、並列の終了順は実行記録で照合。',
           {'待機': r'\bawait\b', '非同期候補': r'\b(fetch|setTimeout|setInterval|async|queueMicrotask|addEventListener)\b',
            '合流': r'\bPromise\.(all|race|any|allSettled)\b', '後続': r'\.(then|catch|finally)\s*\(',
            '呼出候補': rf'\b({ID})\s*\('}),
    'vba': ('VBAのイベントとセル操作・出力の候補行', 'Private Sub Workbook_Open()\n Range("A1").Value = 1\n Call RefreshTotal\nEnd Sub',
            'イベント有効状態、起動手段、動的なシートとセルの参照先を確認。',
            {'起動候補': rf'\bSub\s+({ID})', '呼出': rf'\bCall\s+({ID})',
             'セル参照': r'\b(Range|Cells)\s*\(', '代入候補': r'\.(Value2?|Formula)\s*=',
             '出力候補': r'\b(SaveAs|PrintOut|ExportAsFixedFormat)\b'}),
    'sql': ('SQLの表参照・列別名・更新先の候補行', 'INSERT INTO daily\nSELECT p.qty AS total FROM prod p JOIN lots l ON l.id=p.id;',
            'JOINの多重度・集約前後の件数を確認。CTE、引用識別子、動的SQLは手動で照合。',
            {'読取候補': rf'\b(FROM|JOIN)\s+({ID}(?:\.{ID}){{0,2}})',
             '書込候補': rf'\b(INSERT\s+INTO|UPDATE|MERGE\s+INTO|DELETE\s+FROM)\s+({ID}(?:\.{ID}){{0,2}})',
             '列別名候補': rf'\b({ID}(?:\.{ID})?)\s+AS\s+({ID})',
             '変換・動的処理': r'\b(SUM|AVG|CAST|COUNT|CASE|EXECUTE|EXEC)\b'}),
}


def scanner(lang):
    label, sample, caveat, patterns = LANG[lang]
    flags = re.I if lang in ('sql', 'vba') else 0

    @tool('reverse-' + ('sql-flow' if lang == 'sql' else lang), label, {'ソース': sample})
    def scan(d):
        code = masked(d["ソース"], lang)
        hits = []
        for kind, pattern in patterns.items():
            for match in re.finditer(pattern, code, flags):
                check(len(hits) < 400, '候補が多いため範囲を絞ってください')
                hits.append({'行': code.count('\n', 0, match.start())+1,
                             '区分': kind, '識別子': [v for v in match.groups() if v]})
        result = {'行別候補': sorted(hits, key=lambda h: h['行']),
                  '確認事項': caveat, '範囲': '簡易字句照合。実行経路や権限は未確認'}
        if not hits:
            result['_hold'] = '該当行を抽出できません。記法や抜粋範囲を確認してください'
        return result


for language in LANG:
    scanner(language)


def open_kind(call):
    """open(file, mode) and path.open(mode) have different positional signatures."""
    unknown = '入出力不明'
    if any(isinstance(a, ast.Starred) for a in call.args) or any(k.arg is None for k in call.keywords):
        return unknown
    index = 1
    if isinstance(call.func, ast.Attribute):
        receiver = call.func.value
        owner = getattr(receiver, 'id', getattr(receiver, 'attr', None))
        if owner == 'os':  # os.open takes integer flags.
            return unknown
        if owner not in ('io', 'builtins', 'gzip', 'bz2', 'lzma', 'codecs', 'Path'):
            index = 0
    modes = [k.value for k in call.keywords if k.arg == 'mode']
    if len(call.args) > index:
        modes.append(call.args[index])
    if not modes:
        if index and not call.args and not any(k.arg in ('file', 'filename') for k in call.keywords):
            return unknown
        return '入力候補'
    if len(modes) != 1 or not isinstance(modes[0], ast.Constant):
        return unknown
    mode = modes[0].value
    if not isinstance(mode, str) or len(mode) > 3:
        return unknown
    flags = set(mode)
    if (len(flags) != len(mode) or flags - set('rwax+bt')
            or len(flags & set('rwax')) != 1 or {'b', 't'} <= flags):
        return unknown
    if '+' in mode:
        return '入出力候補'
    return '入力候補' if 'r' in mode else '出力候補'


def python_calls(d):
    try:
        tree = ast.parse(source(d['ソース']))
    except (SyntaxError, RecursionError, OverflowError, UnicodeError) as exc:
        raise ValueError('Pythonの構文と抜粋範囲を確認してください') from exc
    evidence = []
    scopes = {tree: 'モジュール'}
    parents = {}
    for obj in ast.walk(tree):
        if isinstance(obj, (ast.FunctionDef, ast.AsyncFunctionDef)):
            scopes[obj] = obj.name
        for child in ast.iter_child_nodes(obj):
            parents[child] = obj
    for obj in ast.walk(tree):
        if not isinstance(obj, ast.Call):
            continue
        check(len(evidence) < 400, '呼出箇所を絞ってください')
        cur = obj
        while cur not in scopes:
            cur = parents[cur]
        target = getattr(obj.func, 'attr', getattr(obj.func, 'id', '動的呼出'))
        kind = '呼出'
        if target == 'open':
            kind = open_kind(obj)
        elif target in ('read', 'read_text', 'read_csv', 'read_bytes', 'input', 'load'):
            kind = '入力候補'
        elif target in ('write', 'write_text', 'write_bytes', 'to_csv', 'print', 'dump'):
            kind = '出力候補'
        elif target in ('getenv', 'add_argument', 'parse_args'):
            kind = '設定・引数'
        evidence.append({'行': obj.lineno, '記述範囲': scopes[cur], '呼出名': target, '区分': kind})
    return sorted(evidence, key=lambda item: item['行']), tree


@tool('reverse-python', 'Pythonの構文木から起動引数・入出力・例外の行を抽出', {
    'ソース': 'p.add_argument("--day")\nopts = p.parse_args()\nwith open(output, "w") as f:\n    f.write(data)'})
def python_scan(d):
    hits, tree = python_calls(d)
    return {'呼出候補': hits, '例外関連行': sorted(n.lineno for n in ast.walk(tree)
                                         if isinstance(n, (ast.Raise, ast.ExceptHandler))),
            '確認事項': '起動引数の実値、設定の優先順、関数の実装は別途確認'}


@tool('legacy-map', '旧Pythonの構文木から静的な呼出候補・入出力・外部境界を抽出', {
    'ソース': 'def daily():\n    data = read_csv(path)\n    persist(data)\n\ndaily()'})
def legacy(d):
    hits, tree = python_calls(d)
    defined = {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
    return {'呼出候補': hits, '入出力': [h for h in hits if h['区分'] != '呼出'],
            '定義未確認': sorted({h['呼出名'] for h in hits} - defined),
            '注意': '同名関数、動的束縛、分岐の実行有無は未確認。識別子だけで副作用を断定しない。'}


@tool('reverse-batch', 'ジョブ名・予定時刻・先行名一覧から依存順と日跨ぎ候補を検出', {
    'ジョブ': [['抽出', '23:00', []], ['集計', '01:00', ['抽出']]]})
def batch(d):
    graph, times = {}, {}
    for job, start, deps in rows(d['ジョブ'], 3):
        check(text(job) not in graph, 'ジョブ名が重複しています')
        if start is not None:
            check(re.fullmatch(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]', text(start)), '時刻は HH:MM です')
        graph[job] = names(deps)
        times[job] = start
    missing = sorted({p for deps in graph.values() for p in deps} - graph.keys())
    if missing:
        return {'定義不足': missing, '_hold': '先行ジョブの定義が不足しています'}
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as e:
        return {'循環': e.args[1], '_hold': '依存が循環しています。業務日の関連を確認してください'}
    missing_times = [k for k, value in times.items() if value is None]
    output = {'依存順の一例': order,
              '日跨ぎ・同時刻候補': [[p, job] for job, deps in graph.items() for p in deps
                                  if times[job] and times[p] and times[job] <= times[p]],
              '未確認': '業務日、終了時刻、失敗時の再開点。予定だけで先行完了を保証できない。'}
    if missing_times:
        output.update(時刻不明=missing_times, _hold='時刻不明の依存先との時系列比較は保留。待機条件を照合してください')
    return output


OPS = {'>': operator.gt, '>=': operator.ge, '<': operator.lt,
       '<=': operator.le, '==': operator.eq, '!=': operator.ne}
COND = re.compile(rf'\b({ID})\s*(>=|<=|==|!=|>|<)\s*(-?(?:0|[1-9][0-9]{{0,14}}))(?=\s*(?:$|[);:]|&&|\|\|))', re.M)


def conditions(s, *, standalone=False):
    code = masked(s, 'c')
    if standalone and not COND.fullmatch(code.strip()):
        return []
    rules = []
    for m in COND.finditer(code):
        check(len(rules) < 100, '比較式は100件以下に絞ってください')
        name, op, n = m.groups()
        rules.append((code.count('\n', 0, m.start())+1, name, op, int(n)))
    return rules


@tool('extract-rules', 'C系の単純な変数と整数リテラルの比較候補を境界前後で検算', {
    'ソース': 'if (qty >= 10) applyDiscount();'})
def rules(d):
    items = []
    for line, name, op, n in conditions(d['ソース']):
        probes = [n-1, n, n+1]
        items.append({'行': line, '変数': name, '演算子': op, '閾値': n,
                      '入力': probes, '真偽': [OPS[op](v, n) for v in probes]})
    result = {'比較候補': items, '前提': '整数の単独比較。周囲の式、型変換、分岐の優先順位と業務上の意味は手動確認。'}
    if not items:
        result['_hold'] = '比較を抽出できません。対象の記法を確認してください'
    return result


@tool('change-review', '新旧のC系単純整数比較を各1式だけ抜粋し、境界での真偽差を検出', {
    '変更前': 'qty > 10', '変更後': 'qty >= 10'})
def review(d):
    a = conditions(d['変更前'], standalone=True)
    b = conditions(d['変更後'], standalone=True)
    if len(a) != 1 or len(b) != 1 or a[0][1] != b[0][1]:
        return {'抽出件数': [len(a), len(b)], '_hold': '同じ変数の比較を各1件に絞ってください'}
    _, name, old, x = a[0]
    _, _, new, y = b[0]
    probes = sorted({n+k for n in (x, y) for k in (-1, 0, 1)})
    diffs = [{'値': i, '旧': OPS[old](i, x), '新': OPS[new](i, y)}
             for i in probes if OPS[old](i, x) != OPS[new](i, y)]
    result = {'変数': name, '根拠行（旧・新）': [a[0][0], b[0][0]], '試算値': probes, '真偽差': diffs,
              '対象外': '型変換、複合条件、権限、副作用、依存先、実行経路'}
    if diffs:
        result['_hold'] = '該当する入力の期待値と変更根拠を照合してください'
    return result


@tool('migration-check', '新旧の行ID・整数円の対を照合。差額は新−旧', {
    '旧': [['01', 200], ['02', 350]], '新': [['01', 201], ['02', 349]]})
def migration(d):
    def index(data):
        values = [(text(k), integer(v)) for k, v in rows(data, 2)]
        counts = Counter(k for k, _ in values)
        return dict(values), sorted(k for k in counts if counts[k] > 1)
    old, dup1 = index(d['旧'])
    new, dup2 = index(d['新'])
    if dup1 or dup2:
        return {'旧重複': dup1, '新重複': dup2, '_hold': '重複行の扱いが未確定のため比較を中止'}
    diff = {k: new[k]-v for k, v in old.items() if k in new and new[k] != v}
    result = {'欠落': sorted(old.keys()-new.keys()), '余剰': sorted(new.keys()-old.keys()),
              '差額': diff, '総額差円': sum(new.values())-sum(old.values()),
              '確認': '同じ時点・粒度で税区分、丸め単位、丸め順序と復旧条件を確認'}
    if new != old:
        result['_hold'] = '行の不一致があります。総額だけで判断できません'
    return result


@tool('design', '構成名・受付ms・完了ms・月額円の順で上限超過と余裕を試算', {
    '受付上限ms': 100, '完了上限ms': 500, '月額上限円': 50000,
    '候補': [['同期', 160, 160, 30000], ['キュー', 35, 620, 41000]]})
def design(d):
    fields = ['受付上限ms', '完了上限ms', '月額上限円']
    caps = [integer(d[k]) for k in fields]
    check(min(caps) >= 0)
    margins = {}
    for name, ack, end, cost in rows(d['候補'], 4):
        check(text(name) not in margins and 0 <= integer(ack) <= integer(end) and integer(cost) >= 0,
              '重複名と負の値を避け、同一起点で受付から完了までの時間を指定してください')
        margins[name] = {k: limit-v for k, limit, v in zip(fields, caps, [ack, end, cost])}
    within = [name for name, values in margins.items() if min(values.values()) >= 0]
    result = {'候補別': margins, '算式': '上限−見積値。負なら超過', '数値条件内': within,
              '別途確認': '同一負荷・同じ統計量か。障害時の再送、データ境界、運用負担は未評価'}
    if not within:
        result['_hold'] = 'すべての制約を満たす候補がありません'
    return result


@tool('debug', '成功時と失敗時の条件名・観測値の組を比較し、一つずつ反証する案を作成', {
    '成功時': [['版', 'v1'], ['入力件数', '10']], '失敗時': [['版', 'v2'], ['入力件数', '20']]})
def debug(d):
    def observe(data):
        values = {}
        for name, value in rows(data, 2):
            check(text(name) not in values, '条件名が重複しています')
            values[name] = text(value)
        return values
    ok, ng = observe(d['成功時']), observe(d['失敗時'])
    changes = {k: [v, ng[k]] for k, v in ok.items() if k in ng and v != ng[k]}
    return {'観測差分（成功・失敗順）': changes, '片側未観測': sorted(ok.keys() ^ ng.keys()),
            '反証案': [f'他条件を失敗時に固定し、{k}だけを成功時に戻しても失敗するか' for k in changes],
            '_hold': '差は原因の証明になりません。未観測項目を補い、隔離環境での再現証拠を確認してください'}


@tool('test-design', '整数の両端を含む範囲から境界と未入力の試験案を生成', {
    '要件': 'R-12', '最小': 1, '最大': 100, '空欄の扱い': '必須'})
def test_design(d):
    low, high = integer(d['最小']), integer(d['最大'])
    check(low <= high, '範囲の上下が逆です')
    values = {n+k for n in (low, high) for k in (-1, 0, 1)}
    values.add((low+high)//2)
    cases = [{'入力': v, '期待': '受入' if low <= v <= high else '範囲外で拒否'} for v in sorted(values)]
    blank = d['空欄の扱い']
    check(blank in (None, '未定', '必須', '任意'), '空欄の扱いは必須・任意・未定です')
    expectation = {'必須':'必須違反で拒否', '任意':'空欄を許容'}.get(blank, '未定。要件の確認待ち')
    cases.append({'入力': None, '期待': expectation})
    result = {'要件': text(d['要件']), '試験案': cases, '実施状況': '未実施。エラー表示や副作用は仕様と照合'}
    if blank in (None,'未定'):
        result['_hold'] = '空欄の期待値は仕様担当に確認するまで保留'
    return result


def rule_matrix(d):
    rules = list(rows(d['規則'], 3))
    check(len(rules) == 2, '比較する規則を2つ指定してください')
    outcomes = {text(k):text(v) for k, condition, v in rules}
    check(len(outcomes) == 2 and all(text(c) for _, c, _ in rules), '異なる規則IDが必要です')
    priority = d['優先規則']
    check(priority is None or priority in outcomes, '優先規則は対象IDか null にしてください')
    both = outcomes[priority] if priority else '未定。競合時の優先規則を確認'
    if len(set(outcomes.values())) == 1:
        both = rules[0][2]
    a,b = outcomes
    return {'組合せ': [{'該当ID':ids, '期待':expected} for ids,expected in (
        ([], '通常時の規則を確認'), ([a], outcomes[a]), ([b], outcomes[b]), ([a,b], both))],
        '_hold': '未確定の期待値を要件担当に確認。試験は未実施'}


@tool('release', '項目・対象版・結果・証跡IDを照合。結果は合格、失敗、未実施、適用外', {
    '対象版': 'v2', '証跡': [['主要操作', 'v2', '合格', 'E1'], ['復旧試験', 'v1', '合格', 'E2'],
                          ['SAST', 'v2', '失敗', 'E3']]})
def release(d):
    version = text(d['対象版'])
    required = ['復旧試験', '主要操作', '依存先', '変更承認', 'SAST', '独立レビュー', '運用記録',
                '認証', '認可', '利用者間分離', '公開経路']
    seen, issues = set(), {}
    for item, rev, status, evidence in rows(d['証跡'], 4):
        check(text(item) not in seen, '同じ項目は最新の証跡1件に絞ってください')
        seen.add(item)
        check(status in ('合格', '失敗', '未実施', '適用外'), '証跡の結果区分を確認してください')
        problems = []
        if text(rev) != version:
            problems.append('版違い')
        if status != '合格':
            problems.append(status)
        if evidence in (None, '', '不明', 'なし'):
            problems.append('証跡なし')
        else:
            text(evidence)
        if problems:
            issues[item] = problems
    missing = [k for k in required if k not in seen]
    result = {'証跡不足': missing, '要確認': issues, '未確認': '証跡の実体・適用外の妥当性・復旧可否。公開の判断は権限者が行う'}
    if missing or issues:
        result['_hold'] = '証跡不足または要確認の項目があります'
    return result


@tool('requirements', '要件ID・事前状態・操作・期待結果・例外時の動作から受入条件案と不足を整理', {
    '条件': [['R1', '下書きあり', '確定', '受付番号を表示', None], ['R2', '確定済み', '再送', '番号は不変', 'タイムアウト時も再発行なし']]})
def requirements(d):
    statements, questions = {}, {}
    fields = ['事前状態', '操作', '期待結果', '例外時の動作']
    for key, *parts in rows(d['条件'], 5):
        check(text(key) not in statements, '要件IDに重複があります')
        statements[key] = {k: text(v) for k, v in zip(fields, parts) if v not in (None, '', '未定', '不明')}
        missing = [k for k in fields if k not in statements[key]]
        if missing:
            questions[key] = [f'{k}は何ですか' for k in missing]
    result = {'受入条件案': statements, '確認項目': questions}
    if questions:
        result['_hold'] = '未定事項を依頼元に確認してください'
    return result


@tool('rpa-restart', '処理キー・手元・相手側の記録を照合。各状態は完了、未処理、不明', {
    '記録': [['A', '完了', '完了'], ['B', '未処理', '不明'], ['C', '未処理', '未処理']]})
def restart(d):
    records = list(rows(d['記録'], 3))
    count = Counter(text(key) for key, *_ in records)
    check(all(map(known_id,count)), '処理キーが不明な明細は再開判断できません')
    groups = {'処理済み': [], '未処理候補': [], '結果不明': []}
    for key, local, remote in records:
        states = ('完了', '未処理', '不明')
        check(local in states and remote in states, '記録は完了、未処理、不明のいずれかです')
        if count[key] == 1 and remote == '完了':
            groups['処理済み'].append(key)
        elif count[key] > 1 or local != remote or remote == '不明':
            if key not in groups['結果不明']:
                groups['結果不明'].append(key)
        else:
            groups['未処理候補'].append(key)
    excluded = sorted({k for k,_,remote in records if remote == '完了'})
    conflicts = sorted({k for k,local,remote in records if local != remote})
    result = {'照合': groups, '再送対象外': excluded, '手元と相違': conflicts, 'キー重複': [k for k, n in count.items() if n > 1],
              '再開前確認': '相手側の確定記録と処理中の有無をキー別に確認。重複防止と人の承認が必要'}
    if groups['結果不明'] or conflicts:
        result['_hold'] = '重複・不明・不一致のキーがあります。再送を保留してください'
    return result


@tool('sharepoint-access', 'サイト→ライブラリ→項目の継承と直接付与を閲覧グループ単位で比較。リンクは別確認', {
    'サイト': ['A', 'B'], 'ライブラリ継承': True, 'ライブラリ付与': [],
    '項目継承': False, '項目付与': ['A', 'C'], '共有リンク': ['組織内'], '期待閲覧': ['A']})
def sharepoint(d):
    viewers = set(names(d['サイト']))
    levels = {'サイト': sorted(viewers)}
    for level in ('ライブラリ', '項目'):
        inherit = d[level+'継承']
        check(type(inherit) is bool, '継承は真偽値を指定してください')
        if not inherit:
            viewers.clear()
        viewers.update(names(d[level+'付与']))
        levels[level] = sorted(viewers)
    expected = set(names(d['期待閲覧']))
    links = names(d['共有リンク'])
    result = {'経路': levels, '過剰候補': sorted(viewers-expected), '不足候補': sorted(expected-viewers),
              'リンク別確認': links, '前提': '継承停止時の付与欄はコピー分を含む全グループ。入れ子、個人付与、リンクの実効範囲は未確認'}
    if links or expected != viewers:
        result['_hold'] = '差分と共有リンクの範囲を確認してください'
    return result
