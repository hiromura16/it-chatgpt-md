# クエリルーティング Playbook(Zoomジェネラル)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/query-routing-playbook.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/query-routing-playbook.md`

# クエリルーティング Playbook(Zoomジェネラル)

ルーティング/オーケストレーションレイヤーとして `zoom-general` を使用します。 
専門技術が存在する場合、製品固有のロジックを `zoom-general` で実装しないでください。

## ゴール

複雑な開発者のクエリを以下のように変換します。
- `selected_skills`
- `execution_order`
- `assumptions`
- `next_actions`

## ルールのルーティング

| クエリ信号 | スキルアップのルート | おすすめの理由 |
|---|---|---|
| OAuth、スコープ、S2S、トークン戦略 | `zoom-oauth` | 認証と認可設計 |
| Meetings/users/recordings/reports API 操作 | `zoom-rest-api` | サーバー側Zoomリソース管理 |
| 完全なZoom会議/ウェビナーを埋め込む | `zoom-meeting-sdk` | ミーティングランタイムの統合 |
| カスタムビデオセッション体験をビルドする | `zoom-video-sdk` | カスタムメディアUXランタイム |
| HTTP によるイベントコールバックを受け取る | `zoom-webhooks` | イベントのライフサイクル通知 |
| レイテンシーイベントストリームを下げる | `zoom-websockets` | 持続的なリアルタイムイベント輸送 |
| ライブ audio/video/transcript ストリームの摂取 | `zoom-rtms` | リアルタイムメディアとトランスクリプトパイプライン |
| アプリはZoomクライアント内で実行されます | `zoom-apps-sdk` | クライアントアプリモデルとAPI |

## シーケンス

1. まずは `zoom-general` (建築・建築)
2. 保護されたリソースアクセスが必要な場合は、`zoom-oauth` を追加します。
3. 第一次実行時間/ API スキル ( `zoom-meeting-sdk` , `zoom-video-sdk` , `zoom-rest-api` ) を選択します。
4. 要件に基づいてイベント/メディアスキル( `zoom-webhooks`、 `zoom-websockets`、 `zoom-rtms`)を追加します。
5. チェーンを最小限に保ち、エクスプリシット不要で余分なスキルは追加しません。

## ハンドオフ契約

``````text
{
  "selected_skills": [
    "zoom-general",
    "zoom-oauth",
    "zoom-meeting-sdk",
    "zoom-webhooks"
  ],
  "execution_order": [
    "zoom-general",
    "zoom-oauth",
    "zoom-meeting-sdk",
    "zoom-webhooks"
  ],
  "assumptions": [
    "embedded meeting experience required",
    "server-side event endpoint available"
  ],
  "next_actions": [
    "confirm OAuth scopes",
    "implement auth/token flow",
    "implement runtime integration",
    "implement event consumer and verification"
  ]
}
``````

## アムビギティの取り扱い

自信が低い場合は、最終ルーティングの前に1つの集中した質問をしてください。
- 「埋め込まれたZoom会議や、フルカスタムビデオセッションUIが必要ですか?
- 「Webhookレイテンシーは可視性で、または持続的な低レイテンシイベントが必要ですか?」

## ルート例

クエリ: 「会議に参加し、ミーティングを自動作成し、トランスクリプトをストリームし、ライフサイクルイベントを追跡するLinuxボットを構築」

推奨チェーン:
- `zoom-general`
- `zoom-oauth`
- `zoom-rest-api`
- `zoom-meeting-sdk`
- `zoom-rtms`
- `zoom-webhooks`

理由:
- `zoom-rest-api` 会議の規定のため
- `zoom-meeting-sdk` 実行時間 参加/コントロール
- `zoom-rtms` ライブ成績書/メディアストリーム
- `zoom-webhooks` ライフサイクル通知の対象

---

<details>
<summary>原文を開く</summary>

````text
# Query Routing Playbook (zoom-general)

Use `zoom-general` as the routing/orchestration layer.  
Do not implement product-specific logic in `zoom-general` if a specialized skill exists.

## Goal

Convert a complex developer query into:
- `selected_skills`
- `execution_order`
- `assumptions`
- `next_actions`

## Routing rules

| Query signal | Route to skill | Why |
|---|---|---|
| OAuth, scopes, S2S, token strategy | `zoom-oauth` | Authentication and authorization design |
| Meetings/users/recordings/reports API operations | `zoom-rest-api` | Server-side Zoom resource management |
| Embed full Zoom meetings/webinars | `zoom-meeting-sdk` | Meeting runtime integration |
| Build custom video session experience | `zoom-video-sdk` | Custom media UX runtime |
| Receive event callbacks via HTTP | `zoom-webhooks` | Event lifecycle notifications |
| Need lower-latency event stream | `zoom-websockets` | Persistent real-time event transport |
| Live audio/video/transcript stream ingestion | `zoom-rtms` | Real-time media and transcript pipeline |
| App runs inside Zoom client | `zoom-apps-sdk` | In-client app model and APIs |

## Sequencing

1. Start with `zoom-general` (triage and architecture).
2. Add `zoom-oauth` if any protected resource access is required.
3. Select one primary runtime/API skill (`zoom-meeting-sdk`, `zoom-video-sdk`, or `zoom-rest-api`).
4. Add event/media skills (`zoom-webhooks`, `zoom-websockets`, `zoom-rtms`) based on requirements.
5. Keep the chain minimal; do not add extra skills without explicit need.

## Handoff contract

```json
{
  "selected_skills": [
    "zoom-general",
    "zoom-oauth",
    "zoom-meeting-sdk",
    "zoom-webhooks"
  ],
  "execution_order": [
    "zoom-general",
    "zoom-oauth",
    "zoom-meeting-sdk",
    "zoom-webhooks"
  ],
  "assumptions": [
    "embedded meeting experience required",
    "server-side event endpoint available"
  ],
  "next_actions": [
    "confirm OAuth scopes",
    "implement auth/token flow",
    "implement runtime integration",
    "implement event consumer and verification"
  ]
}
```

## Ambiguity handling

If confidence is low, ask one focused question before final routing:
- “Do you need embedded Zoom meetings, or a fully custom video session UI?”
- “Is webhook latency acceptable, or do you require persistent low-latency events?”

## Example route

Query: “Build a Linux bot that joins meetings, auto-creates meetings, streams transcript, and tracks lifecycle events.”

Recommended chain:
- `zoom-general`
- `zoom-oauth`
- `zoom-rest-api`
- `zoom-meeting-sdk`
- `zoom-rtms`
- `zoom-webhooks`

Why:
- `zoom-rest-api` for meeting provisioning
- `zoom-meeting-sdk` for runtime join/control
- `zoom-rtms` for live transcript/media stream
- `zoom-webhooks` for lifecycle notifications

````

</details>
