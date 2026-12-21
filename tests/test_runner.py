import json
import tempfile
import unittest
from pathlib import Path

from engine.core import TOOLS, ROOT, process, load, execute
from engine.cases import advance, new_plan, report


class Harness(unittest.TestCase):
    def test_catalog(self):
        paths = list((ROOT/'.agents/skills').glob('*/SKILL.md'))
        self.assertEqual(len(paths),137)
        self.assertEqual(set(TOOLS),{p.parent.name for p in paths})
        for p in paths:
            key=p.parent.name
            with self.subTest(key=key):
                sample = TOOLS[key][1]
                before = json.dumps(sample)
                result = process(key,load(before))
                self.assertIn(result['state'],('REVIEW','HOLD'))
                self.assertTrue(result['result'])
                self.assertEqual(before,json.dumps(sample))
                self.assertIn('run.py demo '+key,p.read_text())
                self.assertIn('run.py demo '+key,(ROOT/'manuals'/(key+'.md')).read_text())
                self.assertEqual(execute(key,{} )['state'],'INVALID')
                self.assertEqual(execute(key,{**sample,'_unknown':42})['state'],'INVALID')

    def test_invalid(self):
        for arg in ['{"A":1,"A":2}','NaN','{"wrong":Infinity}','{"a":1e309}']:
            with self.assertRaises(ValueError):load(arg)
        with self.assertRaises(ValueError):process('../budget',{})
        for n in [True,-40,0,1.2]:
            self.assertEqual(execute('budget',{**TOOLS['budget'][1],'月数':n})['state'],'INVALID')

    def test_domain_results(self):
        for key,value,expected in [('budget','差額円',24000), ('budget','見込額円',324000),
                                   ('case-find','該当数',2),('case-version','一致',['S2'])]:
            self.assertEqual(process(key,TOOLS[key][1])['result'][value],expected)
        self.assertEqual(process('case-repair',TOOLS['case-repair'][1])['state'],'HOLD')
        self.assertIn('SKILL.md',process('desk-author',TOOLS['desk-author'][1])['result'])

    def test_pipeline(self):
        plan = new_plan('estimate')
        a=advance(plan,[])
        self.assertEqual([i['state'] for i in a],['REVIEW','WAIT'])
        with self.assertRaises(ValueError):advance(plan,a,accept='benefit')
        b=advance(plan,a,accept='estimate')
        self.assertEqual([i['state'] for i in b],['REVIEWED','REVIEW'])
        self.assertEqual(b[1]['result']['支払額円'],324000)
        c=advance(plan,b,accept='benefit')
        self.assertEqual([i['state'] for i in c],['REVIEWED','REVIEWED'])
        self.assertIn('324000',report(c))
        plan[0]['input']['月数']=6
        with self.assertRaises(ValueError):advance(plan,c,accept='estimate')
        d=advance(plan,c)
        self.assertEqual([i['state'] for i in d],['REVIEW','WAIT'])
        self.assertNotIn('324000',report(d))

    def test_holds_and_attempts(self):
        p=new_plan('estimate')
        p[0]['input']['月数']=0
        a=advance(p,[])
        self.assertEqual(a[0]['state'],'INVALID')
        self.assertEqual(advance(p,a)[0]['attempts'],1)
        p[0]['input']['月数']=-1
        b=advance(p,a)
        self.assertEqual(b[0]['state'],'STOP')
        p[0]['input']['月数']=1
        self.assertEqual(advance(p,b)[0]['state'],'STOP')
        self.assertEqual(advance(p,b,reopen='estimate')[0]['state'],'REVIEW')
        p[0]['after']=['benefit']
        with self.assertRaises(ValueError):advance(p,[])

    def test_missing_scope(self):
        p=new_plan('budget')
        p[0]['source']=''
        self.assertEqual(advance(p,[])[0]['state'],'NEED_SOURCE')
        p[0]['source']='table-1'
        p[0]['allowed']=False
        self.assertEqual(advance(p,[])[0]['state'],'STOP_SCOPE')


    def test_full_term_transfer(self):
        plan = new_plan("estimate")
        plan[0]["input"]["月数"] = 1
        end = advance(plan, advance(plan, []), accept="estimate")
        self.assertEqual(end[1]["result"]["標準"]["時間価値と支払の差円"], -46000)
        plan[0]["source"] = "不明"
        self.assertEqual(advance(plan, end)[0]["state"], "NEED_SOURCE")
        plan[0]["source"] = "パスワード=TEST-GUARD-ONLY"
        with self.assertRaises(ValueError):
            advance(plan, end)

    def test_every_workflow_stops_before_using_unverified_inputs(self):
        for key in TOOLS:
            with self.subTest(skill=key):
                plan = new_plan(key)
                first = advance(plan, [])
                self.assertEqual(first[0]["result"], execute(key, TOOLS[key][1])["result"])
                plan[0]["source"] = "未確認"
                row = advance(plan, first)[0]
                self.assertEqual(row["state"], "NEED_SOURCE")
                self.assertNotIn("result", row)
                plan[0]["allowed"] = False
                self.assertEqual(advance(plan, first)[0]["state"], "STOP_SCOPE")
                plan[0].update(allowed=True, source="資料A@2", input={})
                self.assertEqual(advance(plan, [])[0]["state"], "INVALID")
                expected = "STOP" if first[0]["state"] == "HOLD" else "INVALID"
                self.assertEqual(advance(plan, first)[0]["state"], expected)
