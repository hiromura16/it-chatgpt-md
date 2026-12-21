import copy
import json
import unittest
from engine.development import TOOLS


def run(skill, **changes):
    _, sample, func = TOOLS[skill]
    return func(dict(sample, **changes))


class DevelopmentTests(unittest.TestCase):
    def test_contracts(self):
        self.assertEqual(19, len(TOOLS))
        for key, (title, example, func) in TOOLS.items():
            with self.subTest(skill=key):
                orig = copy.deepcopy(example)
                result = func(example)
                self.assertIsInstance(result, dict)
                self.assertTrue(result)
                json.dumps(result, allow_nan=False)
                self.assertEqual(orig, example)
                with self.assertRaises(ValueError):
                    func({})

    def test_languages(self):
        for name in ('cpp', 'js', 'csharp', 'java', 'vba', 'sql-flow'):
            self.assertTrue(run('reverse-' + name)['行別候補'])
            with self.subTest(name=name):
                marker = {'vba': "'", 'sql-flow': '--'}.get(name, '//')
                rows = run('reverse-' + name, ソース=marker+' AddScoped<IA,X>(); delete p; await a(); Call Book; @Transactional SELECT * FROM Source')
                self.assertEqual([], rows['行別候補'])
                self.assertIn('_hold', rows)

    def test_source_lines(self):
        out = run('reverse-csharp', ソース='/*\n AddScoped<Unavailable, X>();\n*/\nservices.AddScoped<IBill, Bill>();')
        self.assertEqual(out['行別候補'][0]['行'], 4)
        self.assertIn('IBill', str(out))
        self.assertNotIn('Unavailable', str(out))

    def test_python(self):
        out = run('reverse-python', ソース='def run():\n    open("masked-value", "w")')
        self.assertIn('出力', str(out))
        self.assertNotIn('masked-value', str(out))
        with self.assertRaises(ValueError):
            run('legacy-map', ソース='if')
        self.assertIn('入出力', run('legacy-map'))

    def test_batch(self):
        self.assertIn('_hold', run('reverse-batch', ジョブ=[['A','01:00',['B']],['B','02:00',['A']]]))
        self.assertIn('_hold', run('reverse-batch', ジョブ=[['A','01:00',['X']]]))
        with self.assertRaises(ValueError):
            run('reverse-batch', ジョブ=[['A','24:00',[]]])

    def test_threshold(self):
        rules = run('extract-rules', ソース='if (qty >= 3) return 1;')['比較候補']
        self.assertEqual([False,True,True], rules[0]['真偽'])
        self.assertIn('_hold', run('change-review'))
        self.assertIn('_hold', run('extract-rules', ソース='if (i > 1.2) return 3;'))

    def test_comparison(self):
        out = run('migration-check', 旧=[['A',10],['B',20]], 新=[['A',8],['C',9]])
        self.assertEqual(-2, out['差額']['A'])
        self.assertEqual(['B'], out['欠落'])
        self.assertEqual(['C'], out['余剰'])
        self.assertIn('_hold',run('migration-check', 新=[['A',5],['A',5]]))

    def test_controls(self):
        for key in ('sharepoint-access','rpa-restart','release','debug'):
            self.assertIn('_hold',run(key))
        self.assertIn('確認項目', run('requirements'))
        self.assertIn('候補別', run('design'))
        tests = run('test-design', 最小=2, 最大=2)['試験案']
        self.assertEqual([1,2,3,None],[x['入力'] for x in tests])
        with self.assertRaises(ValueError):
            run('test-design', 最小=True)

    def test_single_comparison(self):
        for expression in ('a + qty > 10', '!(qty > 10)', 'valid && qty > 10'):
            with self.subTest(expression=expression):
                self.assertIn('_hold', run('change-review', 変更後=expression))
        self.assertNotIn('_hold', run('change-review', 変更後='qty >= 11'))
        self.assertEqual([{'値': 10, '旧': False, '新': True}], run('change-review')['真偽差'])

    def test_equal_sum_differs(self):
        self.assertEqual(0, run('migration-check')['総額差円'])
        self.assertIn('_hold', run('migration-check'))
        self.assertNotIn('_hold', run('migration-check', 新=[['02',350],['01',200]]))
        self.assertIn('_hold', run('migration-check', 新=[['2',350],['1',200]]))

    def test_restart_settled(self):
        result = run('rpa-restart', 記録=[['01','未処理','未処理'],['01','未処理','未処理']])
        self.assertEqual(['01'], result['照合']['結果不明'])
        self.assertEqual([], result['照合']['未処理候補'])
        self.assertNotIn('_hold', run('rpa-restart', 記録=[['02','完了','完了']]))

    def test_sharepoint_inherit(self):
        self.assertEqual(['C'], run('sharepoint-access')['過剰候補'])
        self.assertEqual(['B','C'], run('sharepoint-access', 項目継承=True)['過剰候補'])
        self.assertNotIn('_hold', run('sharepoint-access', 期待閲覧=['C','A'], 共有リンク=[]))

    def test_version_evidence(self):
        result = run('release')
        self.assertIn('版違い', result['要確認']['復旧試験'])
        self.assertIn('失敗', result['要確認']['SAST'])
        self.assertIn('運用記録', result['証跡不足'])

    def test_design(self):
        self.assertEqual(-60, run('design')['候補別']['同期']['受付上限ms'])
        self.assertEqual(['同期'], run('design', 受付上限ms=160)['数値条件内'])

    def test_reproduction(self):
        result = run('debug', 失敗時=[['版','v1'],['OS','v2']])
        self.assertEqual({}, result['観測差分（成功・失敗順）'])
        self.assertEqual(['OS','入力件数'], result['片側未観測'])

    def test_requirements(self):
        self.assertEqual(['R1'], list(run('requirements')['確認項目']))
        self.assertNotIn('_hold', run('requirements', 条件=[['R2','X','Y','Z','W']]))

    def test_open_modes(self):
        cases = {
            "Path('x').open('w')": '出力候補',
            "pathlib.Path('x').open('w', 1)": '出力候補',
            "p.open('ab')": '出力候補',
            "p.open(mode='r+')": '入出力候補',
            "Path('x').open()": '入力候補',
            "io.open(path, 'r')": '入力候補',
            "builtins.open(path, 'x')": '出力候補',
            "open('w')": '入力候補',
            "open(path, 'w+b')": '入出力候補',
            "p.open(mode)": '入出力不明',
            "os.open(path, os.O_CREAT)": '入出力不明',
            "open(path, **opts)": '入出力不明',
            "open(*args)": '入出力不明',
            "open(path, 'raw')": '入出力不明',
        }
        for snippet, expected in cases.items():
            with self.subTest(snippet=snippet):
                for skill in ('reverse-python', 'legacy-map'):
                    result = run(skill, ソース=snippet)['呼出候補']
                    self.assertEqual([expected], [x['区分'] for x in result if x['呼出名']=='open'])
