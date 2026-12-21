"""Manufacturing and back-office acceptance tests with artificial records."""
import copy
import json
import unittest
from engine.factory import TOOLS


def run(skill, **overrides):
    _, sample, function = TOOLS[skill]
    return function({**copy.deepcopy(sample), **overrides})


class FactoryTest(unittest.TestCase):
    def test_registry(self):
        self.assertEqual(len(TOOLS), 22)
        for name, (_, sample, function) in TOOLS.items():
            with self.subTest(name=name):
                saved = copy.deepcopy(sample)
                result = function(sample)
                self.assertEqual(saved, sample)
                self.assertTrue(result)
                json.dumps(result, allow_nan=False)

    def test_oee(self):
        self.assertEqual(run('factory-oee')['OEE％'], 72)
        self.assertIn('_hold', run('factory-oee', 理想秒=90))
        self.assertIsNone(run('factory-oee', 稼働分=0, 総数=0, 良品=0)['OEE％'])
        with self.assertRaises(ValueError):
            run('factory-oee', 稼働分=True)

    def test_count_unique_pieces(self):
        result = run('factory-yield')
        self.assertEqual(result['初回合格率％'], 50)
        self.assertEqual(result['最終良品率％'], 100)
        self.assertIn('_hold', run('factory-yield', 検査=[['A', 1, '合格'], ['A', 1, '不合格']]))

    def test_shift_boundary(self):
        self.assertEqual(run('factory-shift')['業務日'], ['2026-02-28', '2026-03-01'])
        with self.assertRaises(ValueError):
            run('factory-shift', 発生時刻=['2026-03-01T00:00'])

    def test_downtime_overlap(self):
        self.assertEqual(run('factory-downtime')['設備別停止分'], {'A': 30, 'B': 10})
        self.assertEqual(run('factory-downtime')['重複控除分'], 10)

    def test_no_netting(self):
        result = run('factory-plan-actual')
        self.assertEqual(result['不足計'], 10)
        self.assertEqual(result['超過計'], 10)
        self.assertIn('_hold', result)

    def test_pareto_keeps_rare_hazards(self):
        self.assertEqual(run('factory-pareto')['重大分類'], ['破損'])
        self.assertIn('_hold', run('factory-pareto'))

    def test_daily_ranking(self):
        result = run('factory-daily')
        self.assertEqual(result['停止分最大'], ['A'])
        self.assertEqual(result['停止回数最大'], ['B'])

    def test_capa(self):
        self.assertIn('_hold', run('factory-capa'))
        self.assertEqual(len(run('factory-capa', 記録=[['T1','R1',100,4],['T2','R1',100,8]])['比較']), 1)

    def test_handoff(self):
        self.assertEqual(run('factory-handoff')['最新状態'], '再発')

    def test_split_merge_cycle(self):
        self.assertEqual(run('factory-lot')['下流'], ['B', 'C', 'D'])
        self.assertIn('_hold', run('factory-lot', 辺=[['A','B'], ['B','A']]))
        self.assertEqual(run('mes-lot-history')['終端未確認'], ['C'])

    def test_wip(self):
        self.assertEqual(run('mes-wip')['記録差'], -2)

    def test_boundary_and_fixed_version(self):
        self.assertEqual(run('mes-master')['候補版'], ['v2'])
        self.assertIn('_hold', run('mes-master'))

    def test_receipt_is_not_posting(self):
        r = run('mes-posting')
        self.assertIn('_hold', r)
        self.assertEqual(r['確認済み末尾'], '受領')

    def test_reconcile_decimal_and_duplicates(self):
        r = run('erp-reconcile')
        self.assertEqual(r['分類数'], {k:1 for k in ['重複', '左のみ', '右のみ', '一致', '値差']})
        self.assertEqual(r['比較可能な差の計'], '-2')
        r = run('erp-reconcile', MES=[['01','1',0.3]], ERP=[['01','1',0.1]])
        self.assertEqual(r['比較可能な差の計'], '-0.2')
        with self.assertRaises(ValueError):
            run('erp-reconcile', MES=[[1,'1',1]])

    def test_reversals(self):
        self.assertEqual(run('erp-reversal')['純額'], 90)
        self.assertIn('_hold', run('erp-reversal', 履歴=[['X','取消','Y',-5,True]]))

    def test_unit_and_cutoff(self):
        self.assertEqual(run('erp-unit')['請求差'], 2)
        self.assertEqual(run('erp-cutoff')['月ずれ'], ['A'])

    def test_admin(self):
        self.assertIn('_hold', run('admin-access', 表示=['X']))
        self.assertEqual(run('admin-effective')['対象日の主所属'], ['B'])
        self.assertEqual(run('admin-workflow')['必要残数'], 1)
        self.assertEqual(run('admin-import')['結果なし'], ['02'])

    def test_invalid_input(self):
        for name, (_, sample, fn) in TOOLS.items():
            for k in sample:
                with self.subTest(name=name, key=k):
                    with self.assertRaises(ValueError):
                        fn({**sample, k: {}})

    def test_duplicate_lines_and_unmatched_keys(self):
        r = run('erp-reconcile', MES=[['01','1',1],['01','1',2]], ERP=[['01','1',3]])
        self.assertEqual(r['要確認'][0]['MES行'], [1, 2])
        self.assertIsNone(r['要確認'][0]['差'])
        self.assertEqual(r['比較可能キー数'], 0)
        self.assertIn('_hold', r)
        r = run('erp-reconcile', MES=[['01','1',2]], ERP=[['01','1',3]])
        self.assertEqual(r['要確認'][0]['差'], '1')
        self.assertEqual(r['比較可能キー数'], 1)
        self.assertEqual(run('erp-reconcile', MES=[['01','1',1]], ERP=[['1','1',1]])['分類数']['左のみ'], 1)

    def test_repeated_reposting(self):
        r = run('erp-reversal', 履歴=[['A','原伝票','-',10,True],['B','取消','A',-10,True],
                                   ['C','再計上','B',10,True],['D','再計上','B',10,True]])
        self.assertIn('_hold', r)
        self.assertEqual(r['複数の再計上参照'], ['B'])

    def test_admin_extra_cases(self):
        self.assertNotIn('LEAK',str(run('admin-access', 表示=['LEAK'])))
        conflict = run('admin-effective', 所属=[
            ['A',True,'2026-01-01','2026-02-01'],
            ['B',True,'2026-01-31','2026-03-01'],
            ['C',True,'2026-04-01','2026-07-01']])
        self.assertEqual(conflict['重複'], [['2026-01-31','2026-02-01']])
        self.assertEqual(conflict['空白'], [['2026-03-01','2026-04-01']])
        self.assertIn('_hold', run('admin-workflow',承認=[['v2','A'],['v2','A']]))
        self.assertIn('_hold', run('admin-import',入力=['1','1'],結果=[['1','更新'],['1','追加']]))

    def test_stage_and_inspection_gaps(self):
        self.assertIn('_hold',run('factory-yield',検査=[['A',2,'合格']]))
        self.assertEqual(run('mes-posting',証跡=[['送信済','a']])['確認済み末尾'],'なし')
        self.assertIn('_hold', run('mes-posting',証跡=[]))

    def test_yield_gap_is_actionable(self):
        report = run('factory-yield', 検査=[['A',1,'合格'],['B',3,'不合格']])
        self.assertEqual(report['欠番個体'], ['B'])

    def test_posting_requires_order_and_known_ids(self):
        records = [['確定','A'],['送信対象','B'],['送信済','C'],['受領','D'],['業務処理','E'],['伝票反映','F']]
        complete = run('mes-posting', 証跡=records)
        self.assertNotIn('_hold', complete)
        self.assertEqual(complete['確認済み末尾'], '伝票反映')
        for example, last in [
            (records[::-1], 'なし'),
            (records[:2]+[records[3],records[2]]+records[4:], '送信対象'),
            (records + [records[3]], '送信済'),
            (records[:3]+[['受領','不明']]+records[4:], '送信済'),
            (records[:-1]+[['伝票反映','unknown']], '業務処理'),
        ]:
            with self.subTest(records=example):
                report = run('mes-posting', 証跡=example)
                self.assertIn('_hold', report)
                self.assertEqual(report['確認済み末尾'], last)
        self.assertIn('_hold', run('mes-posting', 取引='不明', 証跡=records))

    def test_strict_timestamp_for_shift(self):
        for value in ("2026-03-01T00:00+09:60", "2026-03-01T06:00:00.0000009Z",
                      "2026-03-01T00:00.5Z", "2026-03-01T00:00-24:00"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                run("factory-shift", 発生時刻=[value])
        answer = run("factory-shift", 発生時刻=["2026-03-01T05:59:59.999999+09:00"])
        self.assertEqual(answer["業務日"], ["2026-02-28"])
