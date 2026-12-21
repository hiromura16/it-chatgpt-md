# コンタクトセンターアプリのライフサイクルとコンテキスト切り替え

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/contact-center-app-lifecycle-and-context-switching.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/contact-center-app-lifecycle-and-context-switching.md`

# コンタクトセンターアプリのライフサイクルとコンテキスト切り替え

進行中の作業を失わずにエンゲージメントの切り替えを生き残るコンタクトセンターアプリを構築します。

## 必要なスキル

- `contact-center`
- `zoom-apps-sdk`
- `zoom-oauth` (バックエンドのIDマッピングが必要な場合)

## 問題

エージェントは、アクティブなエンゲージメント間で切り替えることができます。 表示されるコンテキストの変更中にアプリインスタンスが生き残ることがあります。 ステートがエンゲージメントスコープではなくグローバルの場合、データ破損とエージェントの不満フォロー。

## 推奨パターン

1. SDK をエンゲージメント機能で構成します。
2. 初期コンテキストとステータスをクエリします。
3. エンゲージメントコンテキストとステータス変更イベントを購読します。
4. ドラフトとワークフローの状態を`engagementId`で保存します。
5. コンテキストスイッチで、ターゲットエンゲージメント状態をロードします。
6. エンド状態では、エンゲージメントデータを確定またはクリアします。

## 避ける失敗モード

- すべてのエンゲージメントのための単一の共有ドラフトオブジェクト。
- ユーザインタラクションが始まるとイベントのサブスクリプションを送信します。
- エンゲージメントの終了ではなくタブスイッチのハードクリーンアップ。
- 可視性を想定してプロセス寿命を同等にします。

## 実装の参照

- `../../contact-center/web/examples/app-context-and-state.md`
- `../../contact-center/concepts/architecture-and-lifecycle.md`
- `../../contact-center/RUNBOOK.md`

---

<details>
<summary>原文を開く</summary>

````text
# Contact Center App Lifecycle and Context Switching

Build a Contact Center app that survives engagement switching without losing in-progress work.

## Skills Needed

- `contact-center`
- `zoom-apps-sdk`
- `zoom-oauth` (if backend identity mapping is required)

## Problem

Agents can switch between active engagements. Your app instance may remain alive while visible context changes. If state is global rather than engagement-scoped, data corruption and agent frustration follow.

## Recommended Pattern

1. Configure SDK with engagement capabilities.
2. Query initial context and status.
3. Subscribe to engagement context and status change events.
4. Store drafts and workflow state by `engagementId`.
5. On context switch, load the target engagement state.
6. On end state, finalize or clear that engagement data.

## Failure Modes To Avoid

- Single shared draft object for all engagements.
- Late event subscription after user interaction starts.
- Hard cleanup on tab switch instead of engagement end.
- Assuming visibility equals process lifetime.

## Implementation References

- `../../contact-center/web/examples/app-context-and-state.md`
- `../../contact-center/concepts/architecture-and-lifecycle.md`
- `../../contact-center/RUNBOOK.md`

````

</details>
