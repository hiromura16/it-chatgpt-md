"""製造実績と業務記録の検算。すべて単一の集計範囲に限定したメモリ内処理。"""
from collections import Counter, defaultdict
from datetime import date, timedelta, timezone
from decimal import Decimal
from functools import wraps
from graphlib import CycleError, TopologicalSorter

from .analysis import timestamp
from . import known_id

TOOLS = {}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def label(value):
    require(isinstance(value, str) and 0 < len(value) <= 100
            and value == value.strip() and value.isprintable(), '識別子・区分は前後に空白のない短い文字列で指定してください')
    return value


def integer(n):
    require(type(n) is int and 0 <= n <= 10**15, '数量と時間には0以上の整数を指定してください')
    return n


def positive(n):
    require(integer(n) > 0, '正の整数が必要です')
    return n


def signed(n):
    require(type(n) is int and abs(n) <= 10**15, '金額は最小通貨単位の符号付き整数で指定してください')
    return n


def quantity(n):
    require(type(n) in (int, float) and abs(n) <= 10**15, '数量は有限の数値で指定してください')
    d = Decimal(str(n))
    require(d.as_tuple().exponent >= -8, '数量は小数点以下8桁までです')
    return d


def flag(x):
    require(type(x) is bool, '確認済みならtrue、未確認ならfalseを指定してください')
    return x


def choice(*options):
    def check(x):
        require(x in options, '選択肢は「' + '・'.join(options) + '」です')
        return x
    return check


def day(x):
    try:
        d = date.fromisoformat(label(x))
        require(d.isoformat() == x, '日付形式')
        return d
    except ValueError:
        raise ValueError('日付はYYYY-MM-DD形式で指定してください') from None


def instant(x):
    try:
        dt = timestamp(label(x))
        require(dt.tzinfo is not None and 2 <= dt.year <= 9998, '時差が必要です')
        return dt
    except ValueError:
        raise ValueError('日時はUTCオフセット付きISO 8601形式で指定してください') from None


def rows(*types, empty=False):
    def parse(data):
        require(isinstance(data, list) and (empty or data), '一覧を配列で指定してください')
        result = []
        for row in data:
            if len(types) == 1:
                result.append(types[0](row))
            else:
                require(isinstance(row, list) and len(row) == len(types), '明細の列数と並びを確認してください')
                result.append(tuple(f(x) for f, x in zip(types, row)))
        return result
    return parse


def register(name, summary, sample, **schema):
    def decorate(fn):
        @wraps(fn)
        def dispatch(data):
            require(type(data) is dict and data.keys() == schema.keys(), '入力項目を見本と照合してください')
            return fn(**{k: convert(data[k]) for k, convert in schema.items()})
        TOOLS[name] = (summary, sample, dispatch)
        return fn
    return decorate


def pct(a, b):
    return round(100 * a / b, 4) if b else None


def result(fields, condition, note):
    if condition:
        fields['_hold'] = note
    return fields


@register('factory-oee', '単品・計画停止控除済みの負荷時間で設備総合効率を検算',
          dict(負荷分=100, 稼働分=90, 理想秒=60, 総数=80, 良品=72),
          負荷分=integer, 稼働分=integer, 理想秒=positive, 総数=integer, 良品=integer)
def oee(負荷分, 稼働分, 理想秒, 総数, 良品):
    require(稼働分 <= 負荷分 and 良品 <= 総数, '稼働分は負荷分以下、良品は総数以下にしてください')
    undefined = not (負荷分 and 稼働分 and 総数)
    return result({'時間稼働率％':pct(稼働分,負荷分), '性能稼働率％':pct(理想秒*総数,稼働分*60),
                   '良品率％':pct(良品,総数), 'OEE％':None if undefined else pct(理想秒*良品,負荷分*60)},
                  undefined or 理想秒*総数 > 稼働分*60, '分母ゼロまたは性能超過。計画停止、理想周期と個取り数を確認')


@register('factory-yield', '個体・試行番号・判定（合格／不合格／未判定／再検予定）で初回と最終を比較',
          dict(検査=[['A',1,'合格'],['B',2,'合格'],['B',1,'不合格']]),
          検査=rows(label,positive,choice('合格','不合格','未判定','再検予定')))
def yields(検査):
    history = defaultdict(dict)
    for key, seq, state in 検査:
        if seq in history[key]:
            return {'_hold':'同一個体・試行の重複を確認', '重複個体':key}
        history[key][seq] = state
    gaps = [k for k, s in history.items() if max(s) != len(s)]
    if gaps:
        return {'欠番個体':gaps, '_hold':'初回からの試行履歴に欠番があります'}
    planned = [(k,n) for k,s in history.items() for n,state in s.items() if state == '再検予定']
    require(all(n > 1 and n == max(history[k]) for k,n in planned),
            '再検予定は検査済みの個体に対し、次の試行番号で一度だけ指定してください')
    report = {'個体数':len(history), '検査件数':len(検査)-len(planned)}
    if planned:
        report['再検予定個体'] = [k for k,_ in planned]
    pending = 0
    for key, first in (('初回合格率',True), ('最終良品率',False)):
        counts = Counter(s[1 if first else max(s)] for s in history.values())
        waiting = counts['未判定'] + counts['再検予定']
        report[key+'の未判定数'] = waiting
        report[key+'％'] = None if waiting else pct(counts['合格'],len(history))
        pending += waiting
    return result(report,pending,'未判定または再検予定を含む率は未確定。検査済みの結果を確認してください')


@register('factory-shift', '固定UTCオフセット（分）で始業時刻を含む業務日へ変換。夏時間は対象外',
          dict(発生時刻=['2026-02-28T20:59:59Z','2026-02-28T21:00:00Z'], 現地時差分=540, 始業時=6),
          発生時刻=rows(instant), 現地時差分=signed, 始業時=integer)
def shift(発生時刻, 現地時差分, 始業時):
    require(abs(現地時差分) <= 840 and 始業時 < 24, '時差は±840分以内、始業は0〜23時です')
    zone = timezone(timedelta(minutes=現地時差分))
    local = [t.astimezone(zone) for t in 発生時刻]
    return {'現地日時':[t.isoformat() for t in local],
            '業務日':[(t-timedelta(hours=始業時)).date().isoformat() for t in local]}


@register('factory-downtime', '集計開始からの分数で設備・開始・終了・理由を指定。設備別に区間を併合',
          dict(枠分=60, 停止=[['A',0,20,'点検'],['A',10,30,'待ち'],['B',50,70,'待ち']]),
          枠分=positive, 停止=rows(label,signed,signed,label))
def downtime(枠分, 停止):
    intervals = defaultdict(list)
    raw = 0
    for machine, start, end, reason in sorted(停止):
        require(start < end, '停止開始が終了より前であることを確認')
        start, end = max(start,0), min(end,枠分)
        if start >= end:
            continue
        raw += end-start
        runs = intervals[machine]
        if runs and start < runs[-1][1]:
            runs[-1][1] = max(end,runs[-1][1])
            runs[-1][2].append(reason)
        else:
            runs.append([start,end,[reason]])
    totals = {m:sum(b-a for a,b,_ in seg) for m,seg in intervals.items()}
    return {'設備別停止分':totals, '併合区間と理由':dict(intervals), '重複控除分':raw-sum(totals.values())}


@register('factory-pareto', '分類・件数・重大フラグで累積比率と重大事象を別集計',
          dict(不良=[['色むら',9,False],['破損',1,True]]), 不良=rows(label,integer,lambda x: None if x is None else flag(x)))
def pareto(不良):
    counts = Counter()
    severe, unknown = set(), set()
    for kind, count, critical in 不良:
        counts[kind] += count
        if critical and count:
            severe.add(kind)
        elif critical is None and count:
            unknown.add(kind)
    total, acc, report = sum(counts.values()), 0, []
    for kind,count in counts.most_common():
        acc += count
        report.append({'分類':kind,'件数':count,'累積％':pct(acc,total)})
    return result({'集計':report,'重大分類':sorted(severe),'重大度未確認':sorted(unknown)},
                  severe or unknown or not total,
                  '重大事象と重大度未確認の分類は件数順位と別に品質担当へ確認' if total else '合計ゼロで累積比率は未定義')


@register('factory-plan-actual','同一期間・単位で品番別の計画数と実績数を比較',
          dict(品番別=[['A',100,90],['B',50,60]]), 品番別=rows(label,integer,integer))
def production_plan(品番別):
    gap = {k:b-a for k,a,b in 品番別}
    require(len(gap)==len(品番別),'品番の重複を先に解消してください')
    return result({'実績差':gap,'不足計':sum(-x for x in gap.values() if x<0),
                   '超過計':sum(x for x in gap.values() if x>0)}, any(gap.values()), '品番ごとに未達と前倒しを照合')


@register('factory-daily','ライン・良品計画・総数・良品・停止分・停止回数で日報を計算',
          dict(実績=[['A',100,100,95,30,1],['B',60,62,60,15,3]]),
          実績=rows(label,integer,integer,integer,integer,integer))
def daily(実績):
    metrics = {}
    for line,plan,total,good,_,_ in 実績:
        require(line not in metrics and good<=total,'ライン重複または良品数超過を確認')
        metrics[line] = {'計画差':good-plan,'達成率％':pct(good,plan),'良品率％':pct(good,total)}
    def largest(column):
        peak = max(r[column] for r in 実績)
        return [r[0] for r in 実績 if peak and r[column]==peak]
    return result({'ライン別':metrics,'停止分最大':largest(4),'停止回数最大':largest(5)},
                  any(not plan or not total or good<plan for _,plan,total,good,*_ in 実績),
                  '分母ゼロ・未達ラインの原票と関連停止を確認')


@register('factory-capa','工具・原料・初回検査数・初回不良数を同一条件別に集約して比較',
          dict(記録=[['T1','R1',100,2],['T2','R2',100,6]]), 記録=rows(label,label,positive,integer))
def capa(記録):
    groups = defaultdict(lambda: [0,0])
    for tool,material,total,bad in 記録:
        require(bad<=total,'不良数が検査数を超えています')
        g = groups[tool,material]
        g[0] += total
        g[1] += bad
    contrasts = []
    for fixed,name in enumerate(['工具','原料']):
        by_fixed = defaultdict(dict)
        for pair,(total,bad) in groups.items():
            by_fixed[pair[fixed]][pair[1-fixed]] = pct(bad,total)
        for level,rates in by_fixed.items():
            if len(rates)>1:
                contrasts.append({'固定要因':name,'固定値':level,'他方の水準別初回不良率％':rates})
    return {'比較':contrasts, '是正検討案':['工具差なら初品確認の見直し','原料差なら受入検査の見直し'],
            '_hold':'因果は未確定。ロット・時期・検査条件を照合' if contrasts else '他の条件を固定した記録がなく、要因を分離できません'}


@register('factory-handoff','一事象の時差付き日時・状態・記録IDを整列。復旧確認とは区別',
          dict(経過=[['2026-03-01T13:15+09:00','再発','E2'],['2026-03-01T13:00+09:00','正常表示','E1']], 確認先='現場担当', 手順書='M1'),
          経過=rows(instant,label,label), 確認先=label, 手順書=label)
def handoff(経過, 確認先, 手順書):
    events = sorted(経過,key=lambda r:r[0])
    statuses = sorted({s for t,s,_ in events if t==events[-1][0]})
    return {'時系列':[[t.isoformat(),state,ref] for t,state,ref in events],
            '最新状態':statuses[0] if len(statuses)==1 else '同時刻で相違',
            '確認先':確認先,'参照':手順書,'_hold':'復旧可否と未完作業を現場の記録で確認'}


def reachable(start, graph):
    seen, todo = {start}, [start]
    while todo:
        for successor in graph.get(todo.pop(), ()):
            if successor not in seen:
                todo.append(successor)
                seen.add(successor)
    return seen


lot_sample = dict(起点='A', 辺=[['A','B'],['A','C'],['B','D']], 終端確認=['D'])
lot_schema = dict(起点=label, 辺=rows(label,label), 終端確認=rows(label,empty=True))


@register('factory-lot','親子ロットの辺を上下にたどり、分岐・合流・終端未確認を抽出',
          lot_sample, **lot_schema)
@register('mes-lot-history','親から子への移動をたどり、起点の上流・下流と循環を検出',
          lot_sample, **lot_schema)
def lots(起点, 辺, 終端確認):
    upstream, downstream = defaultdict(set), defaultdict(set)
    for parent, child in 辺:
        upstream[child].add(parent)
        downstream[parent].add(child)
    before, after = reachable(起点,upstream), reachable(起点,downstream)
    scope = before | after
    try:
        TopologicalSorter({k: sorted(upstream.get(k,set()) & scope) for k in sorted(scope)}).prepare()
        cycle = []
    except CycleError as exc:
        cycle = exc.args[1]
    unknown = sorted(after - downstream.keys() - set(終端確認))
    conflicts = sorted(after & downstream.keys() & set(終端確認))
    return result({'上流':sorted(before-{起点}), '下流':sorted(after-{起点}),
                   '分岐':sorted(k for k in scope if len(downstream.get(k,()))>1),
                   '合流':sorted(k for k in scope if len(upstream.get(k,()))>1),
                   '循環例':cycle, '終端未確認':unknown, '終端矛盾':conflicts},
                  unknown or conflicts or cycle or len(scope)==1,
                  '起点、循環と追跡切れを移動原票で照合。出荷可否は品質担当に確認')


@register('mes-wip','同じ工程・単位・締め時刻で仕掛品数を検算。記録差は期末記録から理論値を引く',
          dict(期首=5,投入=100,戻り=0,移出=90,廃棄=3,期末記録=10),
          期首=integer,投入=integer,戻り=integer,移出=integer,廃棄=integer,期末記録=integer)
def wip(期首, 投入, 戻り, 移出, 廃棄, 期末記録):
    expected = 期首+投入+戻り-移出-廃棄
    return result({'理論期末':expected,'記録差':期末記録-expected}, expected!=期末記録,
                  '締め前後の移動・戻り・廃棄伝票と二重取込を照合')


@register('mes-master','対象日の有効版と指図固定版を比較。版・開始日・終了日（当日を除く）',
          dict(対象日='2026-03-01',固定版='v1',履歴=[['v1','2026-01-01','2026-03-01'],['v2','2026-03-01','2027-01-01']]),
          対象日=day,固定版=label,履歴=rows(label,day,day))
def master(対象日, 固定版, 履歴):
    require(all(a<b for _,a,b in 履歴),'有効期間が空または逆転しています')
    versions = [v for v,a,b in 履歴 if a<=対象日<b]
    return result({'候補版':versions,'固定版':固定版}, versions!=[固定版],
                  '対象日の有効期間と指図発行時の固定規則を確認')


stages = ('確定','送信対象','送信済','受領','業務処理','伝票反映')


@register('mes-posting','同一取引の段階・証跡IDを記録時刻の古い順で入力。確定→送信対象→送信済→受領→業務処理→伝票反映の順で照合',
          dict(取引='X1',証跡=[['確定','A'],['送信対象','B'],['送信済','C'],['受領','D']]),
          取引=label,証跡=rows(choice(*stages),label,empty=True))
def posting(取引, 証跡):
    placeholders = {'不明', '未確認', '未取得', '未記録', 'なし', '不詳', '-', '?', '？',
                    'unknown', 'n/a', 'none', 'null', 'tbd'}
    sequence = [stage for stage, _ in 証跡]
    counted = Counter(sequence)
    unknown = {stage for stage, ref in 証跡 if ref.casefold() in placeholders}
    transaction_known = 取引.casefold() not in placeholders
    verified = 0
    for expected, recorded in zip(stages, sequence):
        if (not transaction_known or expected != recorded
                or counted[expected] != 1 or expected in unknown):
            break
        verified += 1
    return result({'取引': 取引, '取引ID不明': not transaction_known,
                   '確認済み末尾': stages[verified-1] if verified else 'なし',
                   '未確認': [s for s in stages if not counted[s] or s in unknown],
                   '記録なし': [s for s in stages if not counted[s]],
                   '連続性未確認の記録': [[s, ref] for s, ref in 証跡[verified:]],
                   '記録順': sequence,
                   '証跡ID不明': [s for s in stages if s in unknown],
                   '複数記録': [s for s in stages if counted[s] > 1]},
                  verified < len(stages),
                  '取引IDと各段階の証跡ID、時系列、欠落・重複を照合するまで再送を保留')


def indexed(data):
    group = defaultdict(list)
    for row_number, (order,line,amount) in enumerate(data,1):
        group[order,line].append((row_number,amount))
    return group


@register('erp-reconcile','同一期間・単位のMES（左）とERP（右）を照合。注文ID・行IDは文字列、数量は小数8桁まで',
          dict(MES=[['01','1',1],['02','1',2],['02','1',2],['03','1',4],['04','1',9]],
               ERP=[['01','1',1],['02','1',2],['04','1',7],['05','1',2]]),
          MES=rows(label,label,quantity,empty=True), ERP=rows(label,label,quantity,empty=True))
def reconcile(MES, ERP):
    left, right = indexed(MES), indexed(ERP)
    counts = dict.fromkeys(['重複','左のみ','右のみ','一致','値差'],0)
    mismatches, total = [], Decimal(0)
    for order,line in sorted(left.keys() | right.keys()):
        a,b = left[order,line],right[order,line]
        difference = None
        if max(len(a),len(b))>1:
            status = '重複'
        elif not a:
            status = '右のみ'
        elif not b:
            status = '左のみ'
        else:
            difference = b[0][1]-a[0][1]
            status = '値差' if difference else '一致'
            total += difference
        counts[status] += 1
        if status!='一致':
            mismatches.append({'注文':order,'行':line,'分類':status,
                               'MES行':[i for i,_ in a], 'ERP行':[i for i,_ in b],
                               'MES':[format(x,'f') for _,x in a],'ERP':[format(x,'f') for _,x in b],
                               '差':format(difference,'f') if difference is not None else None})
    return result({'分類数':counts,'比較可能キー数':counts['一致']+counts['値差'],
                   '算式':'ERP－MES。各配列の先頭を1行目とする',
                   '比較可能な差の計':format(total,'f'),'要確認':mismatches},
                  mismatches or not MES,'重複・片側のみは差の計から除外。抽出範囲と明細を照合（差はERP－MES）')


@register('erp-reversal','同一取引の明細ID・種別（原伝票／取消／再計上）・直前参照・符号付き金額・承認有無を記帳順で検算',
          dict(履歴=[['T1','原伝票','-',100,True],['T2','取消','T1',-100,True],['T3','再計上','T2',90,True]]),
          履歴=rows(label,choice('原伝票','取消','再計上'),label,signed,flag))
def reversal(履歴):
    previous, balances, unlinked, pending, issues = {}, {}, [], [], []
    for key,kind,ref,amount,approved in 履歴:
        require(key!='-' and key not in previous,'明細IDの欠落または重複を確認')
        if not approved:
            pending.append(key)
        if kind=='原伝票':
            if ref!='-':
                issues.append(key)
            balances[key] = amount
        elif kind=='取消':
            if ref not in balances:
                unlinked.append(key)
            else:
                if amount*balances[ref]>=0 or abs(amount)>abs(balances[ref]):
                    issues.append(key)
                balances[ref] += amount
        else:
            if previous.get(ref)!='取消':
                unlinked.append(key)
            balances[key] = amount
        previous[key] = kind
    reposted = Counter(ref for _,kind,ref,_,_ in 履歴 if kind=='再計上')
    repeated = sorted(ref for ref,n in reposted.items() if n>1)
    return result({'履歴件数':len(履歴),'純額':sum(row[3] for row in 履歴),'取消控除後':balances,
                   '複数の再計上参照':repeated, '履歴と承認状態':[list(row) for row in 履歴],
                   '参照不明':unlinked,'承認未確認':pending,'参照・符号・金額要確認':issues},
                  pending or issues or unlinked or repeated,'純額は未承認を含む算術合計。伝票担当に明細の参照と承認を照会')


@register('erp-unit','単一品目の箱を個に換算。請求差は請求個数から返品控除後の受入個数を引く',
          dict(発注箱=10,箱入数=12,受入個=108,返品個=2,請求個=108,返品伝票確認=False),
          発注箱=integer,箱入数=positive,受入個=integer,返品個=integer,請求個=integer,返品伝票確認=flag)
def units(発注箱, 箱入数, 受入個, 返品個, 請求個, 返品伝票確認):
    ordered, received = 発注箱*箱入数, 受入個-返品個
    return result({'発注個':ordered,'正味受入個':received,'発注残個':ordered-received,'請求差':請求個-received},
                  not 0<=received<=ordered or 請求個!=received or (返品個 and not 返品伝票確認),
                  '換算の適用日、返品相殺伝票と分納を確認するまで精算判断を保留')


@register('erp-cutoff','明細ID・出荷日・到着日・計上日・金額を同じ暦月基準で集計',
          dict(明細=[['A','2026-02-28','2026-03-01','2026-03-01',30],['B','2026-02-27','2026-02-27','2026-02-28',40]]),
          明細=rows(label,day,day,day,signed))
def cutoff(明細):
    require(len({r[0] for r in 明細})==len(明細),'明細IDを一意にしてください')
    monthly = defaultdict(lambda: [0,0,0])
    shifted = []
    for key,ship,arrive,post,amount in 明細:
        months = [d.isoformat()[:7] for d in [ship,arrive,post]]
        if len(set(months))>1:
            shifted.append(key)
        for i,m in enumerate(months):
            monthly[m][i] += amount
    return result({'月ずれ':shifted,'月別':{m:{'出荷':a,'到着':b,'計上':c,'計上差対出荷':c-a}
                                        for m,(a,b,c) in sorted(monthly.items())}},
                  shifted,'翌月計上を欠落とせず、会計担当に締めと売上認識日の定義を照会')


@register('admin-effective','一人の所属・主所属フラグ・開始日・終了日（当日を除く）で主所属の空白・重複を検出',
          dict(対象日='2026-04-01',所属=[['A',True,'2026-01-01','2026-04-01'],['B',True,'2026-04-01','2026-07-01'],
                                      ['C',False,'2026-03-01','2026-06-01']]),
          対象日=day,所属=rows(label,flag,day,day))
def effective(対象日, 所属):
    changes = Counter()
    primary, secondary = [], []
    for team,main,a,b in 所属:
        require(a<b,'所属期間が空または逆転しています')
        if a<=対象日<b:
            (primary if main else secondary).append(team)
        if main:
            changes[a] += 1
            changes[b] -= 1
    dates = sorted(changes)
    count, gaps, overlaps = 0, [], []
    for start,end in zip(dates,dates[1:]):
        count += changes[start]
        if count!=1:
            (gaps if not count else overlaps).append([start.isoformat(),end.isoformat()])
    return result({'対象日の主所属':primary,'対象日の兼務':secondary,'空白':gaps,'重複':overlaps},
                  len(primary)!=1 or gaps or overlaps,'主所属の有効期間を正本と取込時刻で照合')


@register('admin-access','匿名行IDで許可範囲・検索対象・実際の表示を比較。範囲外の表示は件数のみ',
          dict(許可範囲=['A','B','C'],検索対象=['A','B'],表示=['A']),
          許可範囲=rows(label,empty=True),検索対象=rows(label,empty=True),表示=rows(label,empty=True))
def access(許可範囲, 検索対象, 表示):
    actual, allowed, query = set(表示),set(許可範囲),set(検索対象)
    if actual-allowed:
        return {'範囲外件数':len(actual-allowed),'_hold':'調査を停止し、対象データを転記せず権限管理窓口に報告'}
    expected = allowed & query
    return result({'期待表示':sorted(expected),'不足':sorted(expected-actual),'検索外':sorted(actual-query),
                   '絞込除外':sorted(allowed-query)}, expected!=actual,'検索条件と権限設定の反映時刻を確認')


@register('admin-workflow','同一承認段階の申請版・承認者の組を現行版の対象者と照合。代理は本人に名寄せして入力',
          dict(現行版='v2',対象者=['A','B'],必須数=2,承認=[['v1','B'],['v2','A']]),
          現行版=label,対象者=rows(label,empty=True),必須数=positive,承認=rows(label,label,empty=True))
def workflow(現行版, 対象者, 必須数, 承認):
    require(known_id(現行版) and all(map(known_id,対象者)) and
            all(known_id(v) and known_id(w) for v,w in 承認), '承認者と申請版の識別子を確認してください')
    counted = Counter(who for version,who in 承認 if version==現行版)
    eligible = set(対象者)
    done = counted.keys() & eligible
    missing = max(必須数-len(done),0)
    unknown = counted.keys()-eligible
    duplicate = [who for who,n in counted.items() if n>1]
    return result({'有効承認者':sorted(done),'必要残数':missing,'他版除外件数':len(承認)-sum(counted.values()),
                   '対象外':sorted(unknown),'重複':duplicate,'定足数不足':missing > 0,
                   '対象者数不足':len(eligible)<必須数},
                  missing or unknown or duplicate,'現行版の経路生成・対象者・代理期間を確認')


def import_totals(d):
    total, added, updated, failed = (integer(d[k]) for k in ('論理件数','新規','更新','失敗'))
    if not flag(d['排他確認']):
        return {'_hold':'区分の重なりを確認するまで件数を合算できません', '論理件数':total}
    return {'論理件数':total, '処理済み件数':added + updated, '失敗件数':failed,
            '区分計と論理件数の差':added + updated + failed - total,
            '_hold':'件数集計のみ。実際の反映、重複、欠落は入力と処理結果のキーを照合するまで未確認'}


def optional_count(value):
    return None if value is None else integer(value)


@register('admin-import','ヘッダー込みの行数と論理レコードのキー、結果のキー・区分（追加／更新／失敗／保留／除外）を照合',
          dict(物理行数=5,ヘッダー行数=1,入力=['01','02','03'],結果=[['01','追加'],['03','更新']]),
          物理行数=optional_count,ヘッダー行数=optional_count,入力=rows(label),結果=rows(label,choice('追加','更新','失敗','保留','除外'),empty=True))
def imports(物理行数, ヘッダー行数, 入力, 結果):
    if 物理行数 is not None:
        require(物理行数 >= (ヘッダー行数 or 0) + len(入力), '物理行数がヘッダーと論理件数の合計を下回っています')
    余り = None if None in (物理行数,ヘッダー行数) else 物理行数-ヘッダー行数-len(入力)
    require(all(map(known_id,入力)) and all(known_id(k) for k,_ in 結果), '入力・結果のキーに不明値があります')
    source = Counter(入力)
    output = Counter(k for k,_ in 結果)
    statuses = Counter(s for _,s in 結果)
    duplicates = sorted(k for k,n in (source|output).items() if n>1)
    return result({'物理行余り':余り,'論理件数':len(入力),'結果内訳':dict(statuses),
                   '重複キー':duplicates,'結果なし':sorted((source-output).elements()),'結果過剰':sorted((output-source).elements())},
                  余り is None or source!=output or duplicates or statuses['失敗'] or statuses['保留'],
                  ('物理行数とヘッダー行数は未照合。' if 余り is None else '') +
                  'キー単位で部分反映を照合し、一括再投入を保留')
