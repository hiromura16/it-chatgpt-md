# リベットイベント駆動APIオーケスト

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/rivet-event-driven-api-orchestrator.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/rivet-event-driven-api-orchestrator.md`

# リベットイベント駆動APIオーケスト

Rivet を使用して、タイプされたモジュールクライアントを使用して、Webhook イベント処理とZoom REST API アクションを組み合わせたNode.js バックエンドを構築します。

## 使用する場面

- 複数のサービスでイベント主導のワークフローとAPI呼び出しの両方が必要です。
- カスタマイズした OAuth/webhook ボイラープレートを削減したい。
- 複数のZoom面(チームチャット、ミーティング、ユーザー、電話、ビデオSDK API)を構成しています。

## スキルチェーン

- [rivet-sdk](../../rivet-sdk/SKILL.ja.md)
- [oauth(オウス)](../../oauth/SKILL.ja.md)
- [rest-api](../../rest-api/SKILL.ja.md)
- [team-chat](../../team-chat/SKILL.ja.md)

## 建築設計

``````text
Zoomイベント -> リベットウェブイベントConsumer -> 業務ロジック → リベットエンドポイント* -> ZoomAPI
``````

## 高レベルフロー

1. 複数のリベットモジュールクライアントを即座に提供します。
2. Webhookイベントハンドラを登録します。
3. 受信者を始動させ、 `/zoom/events` エンドポイントを調べます。
4. イベントハンドラから型エンドポイントラッパーを呼び出します。
5. 永続状態/トークンを持続し、ユーザー可視結果を返します。

## 主なリスク

- パーモジュールのエンドポイントポートマッピングが適切でない。
- OAuth リダイレクト/ステートの不一致。
- エンドポイント呼び出しのスコープミスマッチ。
- ゲームのペイロードがバージョンを横断する。

## 関連資料

- [rivet-sdk の例](../../rivet-sdk/examples/getting-started-pattern.md)
- [rivet-sdk マルチクライアントパターン](../../rivet-sdk/examples/multi-client-pattern.md)
- [rivet-sdk ランブック](../../rivet-sdk/RUNBOOK.md)

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Event-Driven API Orchestrator

Use Rivet to build a Node.js backend that combines webhook event handling with Zoom REST API actions using typed module clients.

## When to Use

- You need both event-driven workflows and API calls in one service.
- You want to reduce custom OAuth/webhook boilerplate.
- You are composing multiple Zoom surfaces (Team Chat, Meetings, Users, Phone, Video SDK API).

## Skill Chain

- [rivet-sdk](../../rivet-sdk/SKILL.md)
- [oauth](../../oauth/SKILL.md)
- [rest-api](../../rest-api/SKILL.md)
- [team-chat](../../team-chat/SKILL.md)

## Architecture

```text
Zoom Events -> Rivet webEventConsumer -> business logic -> Rivet endpoints.* -> Zoom APIs
```

## High-Level Flow

1. Instantiate one or more Rivet module clients.
2. Register webhook event handlers.
3. Start receiver(s) and expose `/zoom/events` endpoint(s).
4. Call typed endpoint wrappers from event handlers.
5. Persist state/tokens and return user-visible results.

## Key Risks

- Incorrect per-module endpoint port mapping.
- OAuth redirect/state mismatch.
- Scope mismatch for endpoint calls.
- Event payload drift across versions.

## See Also

- [rivet-sdk examples](../../rivet-sdk/examples/getting-started-pattern.md)
- [rivet-sdk multi-client pattern](../../rivet-sdk/examples/multi-client-pattern.md)
- [rivet-sdk runbook](../../rivet-sdk/RUNBOOK.md)
````

</details>
