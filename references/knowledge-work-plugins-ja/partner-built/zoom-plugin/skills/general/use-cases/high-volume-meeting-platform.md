# 大規模会議プラットフォーム

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/high-volume-meeting-platform.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/high-volume-meeting-platform.md`

# 大規模会議プラットフォーム

会議の多数の数を生成し、会議の状態を、網膜遅延、部分的な発生下で正確に保つ分散システムの設計。

## 必要なスキル

- プライマリ: [../../rest-api/SKILL.md](../../rest-api/SKILL.ja.md)
- イベント: [../../webhooks/SKILL.md](../../webhooks/SKILL.ja.md)
- Auth/token ブローカー: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md)
- 深い実装の参照: [../references/distributed-meeting-fallback-architecture.md](../references/distributed-meeting-fallback-architecture.md)

## 建築概要

``````text
APIゲートウェイ
  -> コマンドサービス
      -> 店舗情報
      -> トークンブローカー
      -> ZoomREST API
      -> アウトボックス/キュー

Webhookイングレッシブ
  -> 署名検証
  -> 耐久性のあるキュー
  -> 投影労働者
  -> 会議の州立店

回復
  -> 退職者
  -> 汚染の汚染
  -> DLQリプレイ
``````

## コアルール

1. コマンドとイベントの平面を分離しておきます。
2. ミーティング・クリエーションのリクエストに応じて、出典キーが必要です。
3. 背圧制御が必要なときにZoomに触れるすべてのものをキューイングします。
4. 耐久性のある書き込みの前に webhook の署名を確認します。
5. イベント配信が遅れたり、不完全になったりするとRESTから状態を調節します。

## コンクリートフォールバック

- `429` / `5xx` ZoomREST APIから → ジッタで再試行、遅延再試行のキュー。
- トークンリフレッシュコンテント - 分散ロックの下で単一のトークンブローカーがリフレッシュ。
- Webhook プロセッサの停電 -> キュー書き込み後のみ受け付けます。DLQ 再生を使用します。
- ライフサイクルイベントを欠損する→計画の調整を予定していた分担が修復します。
- ダウンストリームZoomアウト率 → 遮断器が開き、コマンドの滞在キューを作成します。

## 利用する際

パターンを次の時に使う:
- 複数の労働者やサービスが同時会議を生成
- 耐久のでき事の処理を必要として下さい
- 見逃せないwebhookイベントは、
- Zoomやネットワークの不安定性の間に劣化した機能が安全モードが必要です

---

<details>
<summary>原文を開く</summary>

````text
# High-Volume Meeting Platform

Design a distributed system that creates large numbers of meetings and keeps meeting state accurate under retries, webhook delay, and partial outages.

## Skills Needed

- Primary: [../../rest-api/SKILL.md](../../rest-api/SKILL.md)
- Events: [../../webhooks/SKILL.md](../../webhooks/SKILL.md)
- Auth/token broker: [../../oauth/SKILL.md](../../oauth/SKILL.md)
- Deep implementation reference: [../references/distributed-meeting-fallback-architecture.md](../references/distributed-meeting-fallback-architecture.md)

## Architecture Summary

```text
API Gateway
  -> Command Service
      -> Idempotency Store
      -> Token Broker
      -> Zoom REST API
      -> Outbox / Queue

Webhook Ingress
  -> Signature Verification
  -> Durable Queue
  -> Projection Workers
  -> Meeting State Store

Recovery
  -> Retry Workers
  -> Reconciliation Poller
  -> DLQ Replay
```

## Core Rules

1. Keep command and event planes separate.
2. Require idempotency keys on all meeting-creation requests.
3. Queue everything that touches Zoom when you need backpressure control.
4. Verify webhook signatures before durable write.
5. Reconcile state from REST when event delivery is delayed or incomplete.

## Concrete Fallbacks

- `429` / `5xx` from Zoom REST API -> retry with jitter, then queue for delayed retry.
- Token refresh contention -> single token broker refresh under distributed lock.
- Webhook processor outage -> accept only after queue write, use DLQ replay.
- Missing lifecycle events -> scheduled reconciliation poller repairs the projection.
- Downstream Zoom outage -> circuit breaker opens and create commands stay queued.

## When to Use This

Use this pattern when:
- multiple workers or services create meetings concurrently
- you need durable event processing
- missed webhook events are unacceptable
- you need a degraded-but-safe mode during Zoom or network instability
````

</details>
