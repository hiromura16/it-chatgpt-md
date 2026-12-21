"""一部の記録だけで分かることと、後続の判断に必要な事実を切り分ける。"""
import unittest

from engine.core import execute, TOOLS
from engine.cases import new_plan, advance


class PartialEvidence(unittest.TestCase):
    def held(self, key, inputs):
        row = execute(key, inputs)
        self.assertEqual(row["state"], "HOLD", row)
        self.assertTrue(row["reason"])
        return row["result"]

    def test_posting_gap_keeps_observed_receipt(self):
        row = self.held("mes-posting", {"取引":"T1","証跡":[["確定","M"],["送信済","S"],["受領","R"]]})
        self.assertEqual(row["確認済み末尾"], "確定")
        self.assertEqual(row["記録なし"], ["送信対象","業務処理","伝票反映"])
        self.assertEqual(row["連続性未確認の記録"], [["送信済","S"],["受領","R"]])
        self.assertNotIn("受領",row["未確認"])

    def test_import_logical_duplicate_without_physical_counts(self):
        data = {"入力":["1","2","3"], "結果":[["1","追加"],["2","更新"],["2","失敗"]]}
        row = self.held("admin-import",data)
        self.assertEqual(row["結果なし"], ["3"])
        self.assertEqual(row["重複キー"], ["2"])
        self.assertIsNone(row["物理行余り"])
        self.assertEqual(execute("admin-import",dict(data,物理行数=1))["state"],"INVALID")

    def test_import_totals_without_identifiers(self):
        d = {"論理件数":100, "新規":80, "更新":15, "失敗":5, "排他確認":True}
        row = self.held("admin-import",d)
        self.assertEqual(row["処理済み件数"],95)
        self.assertEqual(row["区分計と論理件数の差"],0)
        self.assertNotIn("重複キー",row)
        self.assertNotIn("処理済み件数",self.held("admin-import",dict(d,排他確認=False)))
        self.assertEqual(execute("admin-import",dict(d,新規=True))["state"],"INVALID")

    def test_airflow_trigger_without_pool(self):
        d = {"上流":TOOLS["airflow-dag"][1]["上流"], "規則":"all_success"}
        row = self.held("airflow-dag",d)
        self.assertIs(row["上流条件"],False)
        self.assertIsNone(row["不足枠"])
        self.assertTrue(self.held("airflow-dag",dict(d,規則="all_done",必要枠=1))["上流条件"])
        self.assertEqual(execute("airflow-dag",dict(d,必要枠=0))["state"],"INVALID")

    def test_capacity_without_speedup(self):
        data = {"使用GB":600,"警戒GB":800,"日増GB":10,"調達日数":14}
        row = self.held("capacity",data)
        self.assertEqual(row["標準到達日数"],20)
        self.assertEqual(row["標準調達余裕日数"],6)
        self.assertNotIn("加速時到達日数",row)
        self.assertEqual(execute("capacity",dict(data,日増GB=True))["state"],"INVALID")

    def test_peak_before_deletion(self):
        data = {"朝使用GB":700,"日中増GB":120,"夜間削除GB":120,"警戒GB":800}
        row = self.held("capacity",data)
        self.assertEqual((row["削除前GB"],row["翌朝GB"],row["警戒超過GB"]),(820,700,20))
        self.assertEqual(execute("capacity",dict(data,夜間削除GB=1000))["state"],"INVALID")

    def test_cost_without_unit_price(self):
        data = {"課金バイト":2**39,"月回数":30}
        for entry in [data, dict(data,方式="従量"),dict(data,TiB単価=6)]:
            row = self.held("bigquery-cost",entry)
            self.assertEqual(row["月間課金TiB"],15)
            self.assertNotIn("月額概算",row)
        self.assertEqual(execute("bigquery-cost",dict(data,TiB単価=-1))["state"],"INVALID")

    def test_unverified_candidate_not_excluded(self):
        d = {"稼働ビルド":"B","配布改訂":"A","候補":[{"ID":"S1","ビルド":"B","改訂":"A"},
             {"ID":"S2","改訂":"A"},{"ID":"S3","改訂":"別版"}]}
        row = self.held("case-version",d)
        self.assertEqual(row["一致"],["S1"])
        self.assertEqual([r["ID"] for r in row["対象外"]],["S3"])
        self.assertEqual(row["照合待ち"],["S2"])

    def test_partial_result_never_unlocks_next_step(self):
        p = new_plan("estimate")
        p[0].update(skill="bigquery-cost", input={"課金バイト":2**40,"月回数":1})
        rows = advance(p,[])
        self.assertEqual([r["state"] for r in rows],["HOLD","WAIT"])
        with self.assertRaises(ValueError):
            advance(p,rows,accept="estimate")

    def test_unknown_fields_not_echoed(self):
        res = execute("budget",{"予算円":100,"誤記欄":21})
        self.assertEqual(res["state"],"INVALID")
        self.assertIn("月数",res["reason"])
        self.assertNotIn("予算円",res["reason"])
        self.assertNotIn("誤記欄",res["reason"])
        self.assertIn("未定義",res["reason"])

    def test_scheduled_reinspection_not_counted(self):
        d = {"検査":[["甲",1,"合格"],["乙",1,"合格"],["丙",1,"不合格"],["丙",2,"再検予定"]]}
        row = self.held("factory-yield",d)
        self.assertEqual(row["検査件数"],3)
        self.assertEqual(row["初回合格率％"],66.6667)
        self.assertEqual(row["最終良品率の未判定数"],1)
        self.assertIsNone(row["最終良品率％"])
        for bad in [[["甲",1,"再検予定"]], d["検査"]+[["丙",3,"合格"]]]:
            self.assertEqual(execute("factory-yield",{"検査":bad})["state"],"INVALID")

    def test_unknown_severity_is_not_a_negative(self):
        row = self.held("factory-pareto", {"不良":[["傷",2,None],["変色",1,False]]})
        self.assertEqual(row["集計"][0]["累積％"],66.6667)
        self.assertEqual(row["重大度未確認"],["傷"])
        self.assertEqual(row["重大分類"],[])

    def test_ordering_single_partition_reports_actual_risk(self):
        d = {"記録":[{"キー":"A","区画":0,"位置":20,"版":5},{"キー":"A","区画":0,"位置":21,"版":4}]}
        row = execute("kafka-ordering",d)
        self.assertEqual(row["state"],"HOLD")
        self.assertIn("逆転",row["reason"])
        self.assertNotIn("区画間",row["reason"])

    def test_active_quorum_counts_effective_approvals(self):
        row = self.held('admin-workflow',{'対象者':['A','B'],'必須数':2,'現行版':'2','承認':[['2','A'],['2','A']]})
        self.assertTrue(row['定足数不足'])
        self.assertFalse(row['対象者数不足'])

    def test_cost_fixed_minutes(self):
        d = {"支払額円":10000,"月数":1,"人数":1,"一人月削減分":360,"一人月確認分":60,
             "時間単価円":2500,"利用率％":100}
        fixed = execute("cost-scenario",dict(d,確認工数固定=True))
        self.assertEqual(fixed["result"]["半分の利用"]["時間価値と支払の差円"],-5000)
        self.assertEqual(execute("cost-scenario",d)["result"]["半分の利用"]["時間価値と支払の差円"],-3750)

    def test_keys_and_rows_are_different_units(self):
        row=self.held("data-check",{"キーと値と対象":[["A",1,True],["A",1,True],["B",1,True]],"報告値":3})
        self.assertEqual(row["対象キー数"],2)
        self.assertEqual(row["対象行数"],3)

    def test_threshold_before_rounding(self):
        row=self.held("dashboard",{"指標と内数と総数と上限％":[["A",499,10000,5,"以上"],
                      ["B",500,10000,5,"以上"],["C",500,10000,5],["D",5,100],["E",0,0]]})
        cards=row["上段の指標"]
        self.assertEqual([c["判定"] for c in cards],["上限内","警戒","上限内","基準未設定","未算出"])

    def test_unique_children_and_link_count(self):
        d={"親ID":["A","B"],"子":[{"ID":"X","親":"A"},{"ID":"X","親":"B"},{"ID":"Y","親":"B"}]}
        r=execute("notion-relations",d)["result"]
        self.assertEqual((r["子の総数"],r["関連延べ件数"]),(2,3))
        self.assertEqual(r["件数"],{"A":1,"B":2})
        d["子"].append(d["子"][0])
        self.assertEqual(execute("notion-relations",d)["state"],"INVALID")

    def test_no_invented_blank_rule(self):
        data={"要件":"R2","最小":1,"最大":99}
        row=self.held("test-design",data)
        self.assertIn("未定",row["試験案"][-1]["期待"])
        known = execute("test-design",dict(data,空欄の扱い="必須"))
        self.assertEqual(known["result"]["試験案"][-1]["期待"],"必須違反で拒否")

    def test_remote_completion_excludes_resend(self):
        row=self.held("rpa-restart",{"記録":[["X","不明","完了"],["Y","不明","不明"]]})
        self.assertEqual(row["照合"]["処理済み"],["X"])
        self.assertEqual(row["照合"]["結果不明"],["Y"])
        self.assertEqual(row["再送対象外"],["X"])

    def test_relative_interval_without_calendar_date(self):
        d = {"開始UTC差分":-300,"終了UTC差分":-240,"終了から起動までの分":None}
        row=self.held("airflow-interval",d)
        self.assertEqual(row["区間時間"],23)
        self.assertEqual(row["24時間固定時"],"重複")
        self.assertNotIn("開始UTC",row)
        d.update(開始UTC差分=540,終了UTC差分=540,終了から起動までの分=60)
        self.assertEqual(self.held("airflow-interval",d)["終了から起動までの秒"],3600)
        self.assertEqual(execute("airflow-interval",dict(d,開始UTC差分=True))["state"],"INVALID")

    def test_placeholder_identifiers_are_not_verified(self):
        for key, data in [
            ("case-version", {"稼働ビルド":"未取得","配布改訂":"A","候補":[{"ID":"S","ビルド":"未取得","改訂":"A"}]}),
            ("admin-import", {"物理行数":2,"ヘッダー行数":1,"入力":["不明"],"結果":[["不明","更新"]]}),
            ("admin-workflow", {"対象者":["A","不明"],"必須数":2,"現行版":"v","承認":[["v","A"],["v","不明"]]}),
            ("rpa-restart", {"記録":[["不明","未処理","未処理"]]})
        ]:
            with self.subTest(key=key):
                self.assertIn(execute(key,data)["state"],("INVALID","HOLD"))

    def test_batch_preserves_dependency_without_time(self):
        r = self.held("reverse-batch",{"ジョブ":[["A",None,[]],["B",None,["A"]]]})
        self.assertEqual(r["依存順の一例"],["A","B"])
        self.assertEqual(r["時刻不明"],["A","B"])

    def test_aggregate_by_unique_keys(self):
        r = self.held("data-check",{"キーと値と対象":[["A",1,True],["A",1,True],["B",1,True]],
                                   "報告値":3,"集計単位":"キー数"})
        self.assertEqual(r["計算値"],2)
        self.assertEqual(r["報告との差"],-1)

    def test_missing_growth_labels_sensitivity(self):
        r = self.held("capacity",{"使用GB":600,"警戒GB":800,"調達日数":14,"日増GB":10})
        self.assertEqual(r["仮に日増が2倍の場合"],{"到達日数":10,"調達余裕日数":-4})
        self.assertNotIn("仮に日増が2倍の場合",self.held("capacity",{"使用GB":600,"警戒GB":800,"日増GB":0}))

    def test_competing_rules(self):
        d={"規則":[["規則A","会員","無料"],["規則B","冷蔵","有料"]],"優先規則":None}
        r=self.held("test-design",d)
        self.assertEqual(len(r["組合せ"]),4)
        self.assertIn("未定",r["組合せ"][-1]["期待"])
        self.assertEqual(execute("test-design",dict(d,優先規則="規則C"))["state"],"INVALID")
