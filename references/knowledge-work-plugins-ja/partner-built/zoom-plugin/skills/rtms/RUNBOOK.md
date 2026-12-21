# RTMS 5 分プリペイライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/RUNBOOK.md`

# RTMS 5 分プリペイライトランブック

ディープデバッグの前にこれを使用してください。最も高周波RTMSの問題が迅速に発生します。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1)建築の前提を確認して下さい

- RTMS は、バックエンドファーストのメディアの摂取です。
- フロントエンドはオプションで、バックエンド出力( WebSocket/SSE/etc )を消費する必要があります。

実装がフロントエンドのみのRTMS動作を想定した場合、まず最初に再設計します。

## 2) イベントトリガーキックオフの確認

- RTMS のライフサイクル開始イベントの後に処理が開始されます。
  - `meeting.rtms_started`
  - `webinar.rtms_started`
  - `session.rtms_started`
- イベントを中止するとパイプラインが無効化されるはずです。

ライフサイクル開始前にメディア処理が始まると、セッションのゲートは間違っています。

## 3) 商品固有のIDを確認します

- 会議/ウェビナー:使用 `meeting_uuid`
- ビデオSDK:使用 `session_id`
- ストリームコンテキストのペイロードから`rtms_stream_id`を使用する

間違ったIDフィールドを使用して、一般的には、手掛り/署名を破ります。

## 4) 確認して下さい Webhook の処理パターンを扱います

- 対応する `200` すぐに。
- 重力作業を非同期的に行う。
- 秘密トークンが構成されている場合、webhook 署名を検証します。

スローウェブホーク応答は、レトリーをトリガーし、ストリームの試みを複製することができます。

## 5) 接続とハートビートの確認

- ストリーム/セッション参照ごとに1つのアクティブな接続を追跡します。
- プロトコルごとのハートビートのping/pongを扱います。
- 再接続戦略を明示的に実施する。

心拍の扱いが予想外の切断を意味しない。

## 6)媒体の登録/ゲートを確認して下さい

- 要求されたメディアタイプが処理パスにマッチするようにします。
- 反応セッションのメディアパケットを注入/無視します。
- 観察性のためのパイプラインの状態のエンドポイントを公開します。

ライフサイクルがアクティブでないと、サイレントパケット処理を回避します。

## 7) 速い調査のチェックリスト

- `GET /api/health` サービスを返し、
- `GET /api/pipeline/status` 想定されるアクティブセッション数を示します。
- 模擬/メディアプローブショー:
  - 開始前の媒体 -> 拒否
  - 開始イベント -> パイプラインのアクティブ
  - 開始の後で媒体は- >受け入れられます

### コピー/ペースト検証コマンド

``````text
curl -sS "$RTMS_BASE_URL/api/health"
curl -sS "$RTMS_BASE_URL/api/pipeline/status"
``````

期待: 健康サービス JSON と正しいアクティブなパイプラインの可視性。

## 8)速い決定の木

- **媒体無し** -> ライフサイクルイベントが届かない、または間違ったwebhookルートでない場合。
- **重複ストリーム** → 遅延したWebhook応答またはアクティブセッションガードなし。
- **ハンドシェイク/ユースエラー** → 間違ったクレデンシャルペアまたは間違ったセッション ID フィールド。
- **フロントエンドはアイドル状態** -> RTMS のソースの問題ではなく、バックエンドブリッジが接続されていない。

---

<details>
<summary>原文を開く</summary>

````text
# RTMS 5-Minute Preflight Runbook

Use this before deep debugging. It catches the highest-frequency RTMS issues fast.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Architecture Assumption

- RTMS is backend-first media ingestion.
- Frontend is optional and should consume backend outputs (WebSocket/SSE/etc).

If implementation assumes frontend-only RTMS behavior, redesign first.

## 2) Confirm Event-Triggered Kickoff

- Processing starts only after RTMS lifecycle start events:
  - `meeting.rtms_started`
  - `webinar.rtms_started`
  - `session.rtms_started`
- Stop events should deactivate pipeline.

If media handling starts before lifecycle start, session gating is wrong.

## 3) Confirm Product-Specific IDs

- Meetings/Webinars: use `meeting_uuid`
- Video SDK: use `session_id`
- Use `rtms_stream_id` from payload for stream context

Using wrong ID field commonly breaks handshake/signature.

## 4) Confirm Webhook Handling Pattern

- Respond `200` immediately.
- Do heavy work asynchronously.
- Verify webhook signature if secret token is configured.

Slow webhook responses can trigger retries and duplicate stream attempts.

## 5) Confirm Connection and Heartbeat

- Track one active connection per stream/session reference.
- Handle heartbeat ping/pong per protocol.
- Implement reconnection strategy explicitly.

No heartbeat handling means unexpected disconnects.

## 6) Confirm Media Subscription/Gating

- Ensure requested media types match your processing path.
- Reject/ignore media packets for inactive sessions.
- Expose pipeline status endpoint for observability.

This avoids silent packet handling when lifecycle is not active.

## 7) Quick Probe Checklist

- `GET /api/health` returns service alive.
- `GET /api/pipeline/status` shows expected active session count.
- Mock/media probes show:
  - media before start -> rejected
  - start event -> pipeline active
  - media after start -> accepted

### Copy/Paste Validation Commands

```bash
curl -sS "$RTMS_BASE_URL/api/health"
curl -sS "$RTMS_BASE_URL/api/pipeline/status"
```

Expected: healthy service JSON and correct active pipeline visibility.

## 8) Fast Decision Tree

- **No media at all** -> lifecycle event not received or wrong webhook route.
- **Duplicate streams** -> delayed webhook response or no active-session guard.
- **Handshake/auth errors** -> wrong credential pair or wrong session ID field.
- **Frontend appears idle** -> backend bridge not connected, not an RTMS source issue.
````

</details>
