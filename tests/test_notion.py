import json
import unittest
from copy import deepcopy
from pathlib import Path

from engine.notion import TOOLS


def run(name, **changes):
    _, sample, execute = TOOLS["notion-" + name]
    return execute({**sample, **changes})


class NotionTests(unittest.TestCase):
    def test_coverage_and_determinism(self):
        folder = Path(__file__).resolve().parents[1] / ".agents/skills"
        self.assertEqual(set(TOOLS), {p.name for p in folder.glob("notion-*")})
        for key, (desc, example, op) in TOOLS.items():
            with self.subTest(key=key):
                copy = deepcopy(example)
                self.assertTrue(desc)
                r = op(example)
                self.assertEqual(example, copy)
                self.assertTrue(r)
                self.assertEqual(json.loads(json.dumps(r)), op(copy))
                with self.assertRaises(ValueError):
                    op({})
                with self.assertRaises(ValueError):
                    op(dict(example, extra_key=1))

    def test_schema(self):
        with self.assertRaises(ValueError):
            run("license", 契約=[{"ID": "x"}])
        with self.assertRaises(ValueError):
            run("formula", 基準日="2025-02-29")

    def test_formula(self):
        r = run("formula", 基準日="2026-04-02")
        self.assertEqual([x["判定"] for x in r["検算"]], ["完了", "未設定", "超過", "本日", "予定"])

    def test_relations(self):
        r = run("relations")
        self.assertEqual(r["件数"], {"P1": 2, "P2": 0})
        self.assertEqual(r["未設定"], ["C3"])
        self.assertIn("_hold", r)
        with self.assertRaises(ValueError):
            run("relations", 親ID=["P1", "P1"])

    def test_database(self):
        r = run("database")
        self.assertEqual(r["重複行"], {"001": [1, 3]})
        self.assertIn("_hold", r)

    def test_rights(self):
        r = run("permissions")
        self.assertIn("外部", r["範囲外"])
        self.assertIn("_hold", r)
        self.assertNotIn("_hold", run("permissions", 継承=["業務担当"], 個別=[], 共有リンク=False))

    def test_notice(self):
        row = {"ID": "A", "更新日": "2024-03-01", "通知前暦日": 1, "契約席": 18, "利用席": 11, "最低席": 15}
        r = run("license", 契約=[row])["更新表"][0]
        self.assertEqual(r["通知期限"], "2024-02-29")
        self.assertEqual(r["未使用"], 7)
        self.assertEqual(r["削減候補上限"], 3)
        with self.assertRaises(ValueError):
            run("license", 契約=[dict(row, 最低席=True)])

    def test_manual_avoids_hidden_controls(self):
        r = run("manual")
        self.assertNotIn("承認依頼", r["操作手順"])
        self.assertIn("編集者", r["引継ぎ"])
        self.assertIn("_hold", r)

    def test_migration(self):
        self.assertEqual(run("migration")["未移行"], ["B"])
        self.assertIn("_hold", run("migration"))

    def test_research_conflict(self):
        r = run("research")
        self.assertIn("旧版", r["対象外"])
        self.assertNotIn("旧版", str(r["根拠表"]))

    def test_template_no_markdown_injection(self):
        with self.assertRaises(ValueError):
            run("meeting", 件名="記録\n# 偽見出し")
        self.assertNotIn("[x](http", run("meeting", 件名="[x](http://invalid)")["下書き"])

    def test_disagreement(self):
        self.assertIn("_hold", run("cleanup"))
        self.assertIn("_hold", run("glossary"))
        self.assertIn("_hold", run("catalog"))
        self.assertIn("_hold", run("review-cycle"))

    def test_japanese_title(self):
        self.assertIn("月次　確認", run("meeting", 件名="月次　確認")["下書き"])

    def test_views_omit_completed(self):
        rows = [{"ID": "A", "期限": "", "完了": True}, {"ID": "B", "期限": "2026-02-01", "完了": False}]
        r = run("views", 明細=rows)
        self.assertEqual(r["期限未設定"], [])
        self.assertEqual(r["期限順"][0]["ID"], "B")
        self.assertEqual(r["完了除外件数"], 1)

    def test_wiki_conflict(self):
        rows = [{"分類": "申請", "問い": "宛先は", "正本ID": p} for p in ("A", "B")]
        self.assertEqual(run("wiki", 項目=rows)["複数正本"], [["申請", "宛先は"]])

    def test_adr_unknown_choice(self):
        with self.assertRaises(ValueError):
            run("adr", 採択ID="C")

    def test_catalog(self):
        self.assertEqual(run("catalog")["確認待ち"], {"F1": ["期限後"]})

    def test_digest_missing_action(self):
        self.assertNotIn("_hold", run("digest"))
        row = {"ページ": "A", "区分": "手順変更", "変更点": "締切変更", "発効日": "", "操作": ""}
        self.assertEqual(run("digest", 更新=[row])["要確認"], ["A"])

    def test_handover(self):
        r = run("handover")
        self.assertEqual(r["引継ぎ確認"], ["印刷"])
        self.assertIn("_hold", r)

    def test_knowledge_inconsistent_actions(self):
        row = TOOLS["notion-knowledge"][1]["分岐"][0]
        r = run("knowledge", 分岐=[row, dict(row, 暫定策="対象月以外を確認")])
        self.assertEqual(r["対処不一致"], [row["確認"]])
        self.assertIn("_hold", r)

    def test_migration_split_and_merge(self):
        row = dict(TOOLS["notion-migration"][1]["対応"][0], 版履歴=True)
        r = run("migration", 対応=[row, dict(row, 新="Y", 単位="添付"), dict(row, 旧="B")])
        self.assertEqual(r["分割"], {"A": ["X", "Y"]})
        self.assertEqual(r["統合"], {"X": ["A", "B"]})
        self.assertNotIn("_hold", r)

    def test_onboarding_access(self):
        r = run("onboarding")
        self.assertEqual(r["申請待ち"], ["登録"])
        self.assertEqual(r["初週"], [])
        self.assertEqual(r["代替演習"], [["登録", "記入例を読む"]])

    def test_release_notes(self):
        self.assertIn("反映済み\n記載なし", run("release-notes")["下書き"])

    def test_differing_sources(self):
        row = TOOLS["notion-research"][1]["資料"][1]
        r = run("research", 資料=[row, dict(row, ID="B", 回答="11日")])
        self.assertEqual(r["未解決"], {"保存期間": "回答不一致"})
        self.assertIn("_hold", r)

    def test_issue(self):
        row = dict(TOOLS["notion-risks"][1]["案件"][0], 発生済=True)
        r = run("risks", 案件=[row])
        self.assertEqual(r["問題"], [row])
        self.assertEqual(r["リスク"], [])
        self.assertEqual(r["本日までに確認"], ["R1"])

    def test_risks_without_base_date(self):
        rows = [{"ID": "R", "発生済": False, "兆候": "納品遅延の恐れ"},
                {"ID": "I", "発生済": True, "兆候": "検証機故障"}]
        r = run("risks", 基準日=None, 案件=deepcopy(rows))
        self.assertEqual(r["リスク"][0]["兆候"], rows[0]["兆候"])
        self.assertEqual(r["問題"][0]["ID"], "I")
        self.assertEqual(r["問題"][0]["影響"], "")
        self.assertEqual(r["不足欄"], {"R": ["影響", "対応", "次回確認", "予防", "発動条件"],
                                    "I": ["影響", "対応", "次回確認"]})
        self.assertIn("基準日", r["_hold"])
        self.assertIn("保留", r["_hold"])
        complete = run("risks", 基準日=None)
        self.assertEqual(complete["本日までに確認"], [])
        self.assertIn("_hold", complete)

    def test_risk_trigger_and_missing_fields(self):
        row = {"ID": "S", "発生済": False, "兆候": "現在3個",
               "発動条件": "予備品が3個未満", "対応": "追加手配を検討"}
        r = run("risks", 基準日=None, 案件=[row])
        self.assertEqual(r["リスク"][0]["発動条件"], "予備品が3個未満")
        self.assertEqual(r["不足欄"]["S"], ["影響", "次回確認", "予防"])
        r = run("risks", 案件=[{"ID": "S", "発生済": False, "次回確認": "2026-04-01"}])
        self.assertEqual(r["本日までに確認"], ["S"])

    def test_partial_risk_validation(self):
        row = {"ID": "R", "発生済": False}
        for bad in ({"ID": "R"}, {"発生済": True}, dict(row, ID=1), dict(row, ID=""),
                    dict(row, 発生済=0), dict(row, 兆候=1), dict(row, 未定義=""),
                    dict(row, 次回確認="2026-02-29")):
            with self.subTest(row=bad), self.assertRaises(ValueError):
                run("risks", 基準日=None, 案件=[bad])
        with self.assertRaises(ValueError):
            run("risks", 基準日=None, 案件=[row, row])

    def test_spec(self):
        row = dict(TOOLS["notion-spec"][1]["要求"][0], 合意済=False)
        r = run("spec", 要求=[row])
        self.assertEqual(r["受入例"], [])
        self.assertEqual(r["未合意案"], [row])

    def test_template_separation(self):
        r = run("template")
        self.assertNotIn("前月と合計が一致", r["雛形"]["本文"])
        self.assertEqual(r["記入例"]["記入必須"], [])
