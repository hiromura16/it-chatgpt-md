"""「不明」を実在する権限・根拠・判断として採用しないことを点検する。"""
import unittest

from engine.core import execute
from engine.notion import TOOLS


def sample(name, field):
    return TOOLS['notion-' + name][1][field][0]


def run(name, **changes):
    key = 'notion-' + name
    return execute(key, {**TOOLS[key][1], **changes})


class NotionReviewTests(unittest.TestCase):
    def test_unconfirmed_operator_cannot_operate(self):
        step = dict(sample('manual', '操作'), 担当='不明', 手順='登録する')
        result = run('manual', 読者='不明', 操作=[step])
        self.assertEqual(result['state'], 'HOLD')
        self.assertNotIn('登録する', result['result']['操作手順'])

    def test_stop_before_step_without_confirmation(self):
        step = sample('manual', '操作')
        next_step = dict(step, 期待表示='未確認', 手順='登録する')
        result = run('manual', 操作=[step, next_step])
        self.assertEqual(result['state'], 'HOLD')
        self.assertIn(step['手順'], result['result']['操作手順'])
        self.assertNotIn('登録する', result['result']['操作手順'])

    def test_unknown_user_is_not_a_matching_account(self):
        self.assertEqual(run('permissions', 想定=['不明'], 継承=['不明'], 個別=[])['state'], 'HOLD')

    def test_unknown_release_evidence_cannot_resolve_question(self):
        row = sample('research', '資料')
        for field in ('版', '回答', '箇所', 'ID'):
            with self.subTest(field=field):
                doc = dict(row, **{field: '不明'})
                result = run('research', 対象版=doc['版'], 資料=[doc])
                self.assertEqual(result['state'], 'HOLD')
                self.assertIn(row['問い'], result['result']['未解決'])
                self.assertFalse(result['result']['根拠表'][row['問い']])

    def test_migration_without_known_destination_or_rollback(self):
        mapped = dict(sample('migration', '対応'), 版履歴=True)
        self.assertEqual(run('migration', 旧ID=['A'], 対応=[mapped], 戻し方='未定')['state'], 'HOLD')
        result = run('migration', 旧ID=['A'], 対応=[dict(mapped, 新='不明')])
        self.assertEqual(result['state'], 'HOLD')
        self.assertEqual(result['result']['未移行'], ['A'])

    def test_conflicting_release_status(self):
        row = sample('release-notes', '変更')
        result = run('release-notes', 変更=[row, dict(row, 状態='反映済み')])
        self.assertEqual(result['state'], 'HOLD')
        self.assertNotIn(row['対象'], result['result']['下書き'])
        self.assertIn(row['対象'], result['result']['要確認'])

    def test_unknown_acceptance_target(self):
        row = dict(sample('spec', '要求'), 期待結果='未定')
        result = run('spec', 要求=[row])
        self.assertEqual(result['state'], 'HOLD')
        self.assertEqual(result['result']['受入例'], [])

    def test_missing_review_owner_and_response(self):
        scenarios = [('handover', '定例', {'確認者':'未定', '引継済':True}),
                     ('risks', '案件', {'対応':'不明'}),
                     ('catalog', '連携', {'期限後':'削除', '重複防止':'不明'})]
        for skill, key, changes in scenarios:
            with self.subTest(skill=skill):
                result = run(skill, **{key:[dict(sample(skill, key), **changes)]})
                self.assertEqual(result['state'], 'HOLD')

    def test_known_empty_scope_and_scheduled_change(self):
        self.assertEqual(run('permissions', 想定=[], 継承=[], 個別=[])['state'], 'REVIEW')
        first = sample('release-notes', '変更')
        next_change = dict(first, 状態='反映済み', 日付='2026-03-01', 変更前='未入力', 変更後='自由入力')
        self.assertEqual(run('release-notes', 変更=[first, next_change])['state'], 'REVIEW')

    def test_knowledge_unknown_version_requires_review(self):
        self.assertEqual(run('knowledge', 対象版='不明')['state'], 'HOLD')

    def test_pending_task_is_not_assigned_to_unknown_user(self):
        row = dict(sample('meeting', '記録'), 区分='宿題', 担当='未定', 期限='2026-05-01')
        result = run('meeting', 記録=[row])
        self.assertEqual(result['state'], 'HOLD')
        self.assertEqual(result['result']['宿題の不足行'], [1])

    def test_wiki_unknown_is_not_a_link(self):
        row = dict(sample('wiki', '項目'), 正本ID='不明')
        result = run('wiki', 項目=[row])
        self.assertEqual(result['state'], 'HOLD')
        self.assertFalse(result['result']['ホーム案'])

    def test_unknown_parent_cannot_accumulate_children(self):
        result = run('relations', 親ID=['不明'], 子=[{'ID':'C1', '親':'不明'}])
        self.assertEqual(result['state'], 'HOLD')
        self.assertEqual(result['result']['未設定'], ['C1'])
        self.assertNotIn('不明', result['result']['件数'])

    def test_missing_action_for_procedural_change(self):
        row = dict(sample('digest', '更新'), 操作='未確認')
        self.assertEqual(run('digest', 更新=[row])['state'], 'HOLD')

    def test_unsupported_rollback_method(self):
        mapped = dict(sample('migration', '対応'), 版履歴=True)
        self.assertEqual(run('migration', 旧ID=['A'], 対応=[mapped], 戻し方='なし')['state'], 'HOLD')
