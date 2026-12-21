# ユニティ・ライフサイクル・ワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/concepts/lifecycle-workflow.md`

# ユニティ・ライフサイクル・ワークフロー

``````text
flowchart TD
  A[Get token from backend] --> B[Initialize Unity wrapper]
  B --> C[Bind SDK events]
  C --> D[Join session]
  D --> E[Map state to Unity scene/UI]
  E --> F[Handle media and participant updates]
  F --> G[Leave session]
  G --> H[Dispose wrapper/resources]
``````

## 操作シーケンス

1. バックエンドからトークンをリクエストする。
2. SDK のラッパーおよびイベントハンドラーを初期化します。
3. トピック/セッション名と表示IDでセッションに参加してください。
4. ローカルメディアの起動/停止は、wrapper API 経由で行います。
5. Unityシーンオブジェクトへの参加/メディアの更新を適用します。
6. 残留やシーンの切り替えにリソースをクリーンに処分します。

---

<details>
<summary>原文を開く</summary>

````text
# Unity Lifecycle Workflow

```mermaid
flowchart TD
  A[Get token from backend] --> B[Initialize Unity wrapper]
  B --> C[Bind SDK events]
  C --> D[Join session]
  D --> E[Map state to Unity scene/UI]
  E --> F[Handle media and participant updates]
  F --> G[Leave session]
  G --> H[Dispose wrapper/resources]
```

## Operational sequence

1. Request token from backend.
2. Initialize SDK wrapper and event handlers.
3. Join session with topic/session name and display identity.
4. Start/stop local media via wrapper APIs.
5. Apply participant/media updates to Unity scene objects.
6. Cleanly dispose resources on leave or scene switch.
````

</details>
