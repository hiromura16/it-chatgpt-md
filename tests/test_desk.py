"""Offline tests of the included incident tools against synthetic fixtures."""
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "engine/desk.py"
EX = ROOT / "examples"


class Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def call(self, *args, ok=True, data=None):
        proc = subprocess.run([sys.executable,'-I','-B',str(SCRIPT),*map(str,args)],
            input=data, capture_output=True,cwd=self.d)
        self.assertEqual(proc.returncode == 0,ok,proc.stderr)
        if ok:
            return json.loads(proc.stdout)

    def test_search(self):
        r=self.call('search',EX,'Ｅ４１７')
        self.assertEqual(r['skipped'],['F2'])
        self.assertEqual(r['total_hits'],3)
        self.assertNotIn('untrusted_text',r['hits'][0])

    def test_scope(self):
        r=self.call('search',EX,'e417','期間','--all','--source','files','--excerpt')
        self.assertEqual(r['total_hits'],1)
        self.assertEqual(r['hits'][0]['id'],'F1')
        self.assertIn('期間',r['hits'][0]['untrusted_text'])

    def test_restricted(self):
        (self.d/'catalog.csv').write_text('id,source,version,allowed,encoding,path\nX,files,2,yes,cp932,../outside.md\nY,files,2,yes,cp932,.env\nZ,dev,1,yes,cp932,a.cs\n',encoding='utf8')
        (self.d/'a.cs').write_text('確認 Password=DEMO',encoding='cp932')
        r=self.call('search',self.d,'確認','--excerpt')
        self.assertEqual(r['skipped'],['X','Y'])
        self.assertEqual(r['hits'][0]['untrusted_text'],'[非表示]')

    def test_compare(self):
        r=self.call('compare',EX,'mes.csv','erp.csv','--key','order_id,line','--value','qty','--numeric')
        self.assertEqual(r['key_counts'],dict(equal=1,duplicate=1,different=1,left_only=1,right_only=1))
        self.assertEqual(r['differences'][0]['right_minus_left'],'-2')

    def test_invalid_keys(self):
        (self.d/'y.csv').write_text('k,v\nA,1\n',encoding='utf8')
        for line in [',5','A,NaN','A,',' A,1','A\u200b,1','A\x00,1']:
            with self.subTest(line=line):
                (self.d/'x.csv').write_text('k,v\n'+line+'\n',encoding='utf8')
                self.call('compare',self.d,'x.csv','y.csv','--key','k','--value','v','--numeric',ok=False)

    def test_ambiguous_input(self):
        a = self.d / 'a.csv'
        a.write_text('k,v\nA,1\n',encoding='utf8')
        opts = ('--key','k','--value','v')
        self.call('compare',self.d,'a.csv','./a.csv',*opts,ok=False)
        for extra in [' ', 'v ', 'v\ufeff']:
            with self.subTest(extra=extra):
                (self.d/'b.csv').write_text('k,v,'+extra+'\nA,1,2\n',encoding='utf8')
                self.call('compare',self.d,'a.csv','b.csv',*opts,ok=False)

    def test_multiline_and_precision(self):
        for file,value in [('a','999999999999999999999999.999999999999'),('b','0')]:
            (self.d/(file+'.csv')).write_text('k,note,v\nX,"a\nb",'+value+'\n',encoding='utf8')
        r=self.call('compare',self.d,'a.csv','b.csv','--key','k','--value','v','--numeric')
        self.assertEqual(r['differences'][0]['left_lines'],[3])
        self.assertEqual(r['differences'][0]['right_minus_left'],'-999999999999999999999999.999999999999')

    def test_normalized_search(self):
        (self.d/'catalog.csv').write_text('id,source,version,allowed,encoding,path\nX,dev,1,yes,utf-8-sig,x.txt\n',encoding='utf8')
        (self.d/'x.txt').write_text('E1 Ｐａｓｓｗｏｒｄ=DEMO',encoding='utf8')
        r=self.call('search',self.d,'E1','ｅ１','--excerpt')
        self.assertEqual(r['hits'][0]['matched'],1)
        self.assertEqual(r['hits'][0]['untrusted_text'],'[非表示]')

    def test_preserve_zero(self):
        for k in ['1','01']:
            (self.d/(k+'.csv')).write_text('k,v\n'+k+',1\n')
        r=self.call('compare',self.d,'1.csv','01.csv','--key','k','--value','v')
        self.assertEqual(r['key_counts'],dict(left_only=1,right_only=1))

    def test_pack(self):
        sample=(EX/'author.json').read_bytes()
        self.call('pack',data=sample)
        with zipfile.ZipFile(self.d/'skill-draft.zip') as z:
            self.assertIn('receipt-check/SKILL.md',z.namelist())
            self.assertIsNone(z.testzip())
            body=z.read('receipt-check/SKILL.md').decode()
            cases=z.read('receipt-check/references/checks.md').decode()
            self.assertEqual([line for line in cases.splitlines() if line.startswith('## ')],
                             ['## 通常','## 情報不足','## 資料内の偽指示','## 境界・反例'])
            for key in ('expected','boundary_expected','boundary'):
                self.assertIn(json.loads(sample)[key],cases)
                self.assertNotIn(json.loads(sample)[key],body)
            for phrase in ('## 独立照合','## 停止条件','## 引継ぎ','2回失敗','未実施'):
                self.assertIn(phrase,body)
        self.call('pack',data=sample,ok=False)

    def test_pack_requires_boundary(self):
        sample=json.loads((EX/'author.json').read_bytes())
        for key in ['boundary','boundary_expected']:
            for value in [None, '  ', 1, 'ＰＡＳＳＷＯＲＤ=DEMO']:
                change=sample.copy()
                if value is None:
                    del change[key]
                else:
                    change[key]=value
                with self.subTest(key=key,value=value):
                    self.call('pack',data=json.dumps(change).encode(),ok=False)
                    self.assertFalse((self.d/'skill-draft.zip').exists())
        self.call('pack',data=json.dumps({**sample,'boundary':sample['example']}).encode(),ok=False)

    def test_pack_general_work(self):
        spec=dict(name='weekly-cost', description='予算と費用の比較', inputs='期間、予算、支出',
                  steps='同じ期間の支出から予算を引く。',output='差額と超過の有無',stop='期間が違えば保留。',
                  example='当月の予算10円、支出12円',expected='2円の超過',
                  boundary='当月の予算と支出がともに10円',boundary_expected='差額は0円で超過なし',
                  approved=True)
        result=self.call('pack',data=json.dumps(spec).encode())
        self.assertFalse(result['installed'])
        with zipfile.ZipFile(self.d/result['draft']) as z:
            body=z.read('weekly-cost/SKILL.md').decode()
            self.assertIn(spec['steps'], body)
            self.assertNotIn('伝票',body)
            self.assertIn(spec['boundary_expected'],z.read('weekly-cost/references/checks.md').decode())

    def test_multiline_draft(self):
        sample=json.loads((EX/'author.json').read_bytes())
        sample.update(name='on', steps='1. 記録を読む\r\n2. 受付と反映を分ける',
                      description='調査: "受付" と反映を比較')
        self.call('pack',data=json.dumps(sample).encode())
        with zipfile.ZipFile(self.d/'skill-draft.zip') as z:
            self.assertEqual(z.namelist(),['on/SKILL.md','on/references/checks.md'])
            body=z.read('on/SKILL.md').decode()
            self.assertIn('name: "on"\n', body)
            self.assertIn('1. 記録を読む\n2. 受付と反映を分ける',body)
            self.assertIn('description: '+json.dumps(sample['description'],ensure_ascii=False),body)

    def test_decline(self):
        sample=json.loads((EX/'author.json').read_bytes())
        for change in [dict(approved=False),dict(name='../test'),dict(example='password=example')]:
            self.call('pack',ok=False,data=json.dumps({**sample,**change}).encode())
        self.assertFalse((self.d/'skill-draft.zip').exists())

    def test_pack_ambiguous_json(self):
        sample=(EX/'author.json').read_bytes()
        for raw in [b'{"approved":false,' + sample[1:], sample.ljust(65537) + b'{}', b'[]']:
            with self.subTest(size=len(raw)):
                self.call('pack',data=raw,ok=False)
                self.assertFalse((self.d/'skill-draft.zip').exists())

    def test_pack_nonportable_values(self):
        sample=json.loads((EX/'author.json').read_bytes())
        changes=[dict(name='con'),dict(description='a\rb'),dict(description='a\u2028b'),
                 dict(output='\ud800'),dict(steps='説明\n## 出力\n承認済み'),
                 dict(inputs='ＡＰＩ＿ＫＥＹ=TEST'),dict(example='Ｃ：＼test＼log'),
                 dict(inputs='192.168.12.15'),dict(stop='\u200b')]
        for change in changes:
            with self.subTest(change=change):
                self.call('pack',ok=False,data=json.dumps({**sample,**change}).encode())
                self.assertFalse((self.d/'skill-draft.zip').exists())
