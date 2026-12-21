# スマートエンベッドイベント契約

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/smart-embed-event-contract.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/smart-embed-event-contract.md`

# スマートエンベッドイベント契約

## 初期化とコマンドメッセージのコア

- `zp-init-config`
- `zp-make-call`
- `zp-input-sms`
- `zp-contact-search-response`
- `zp-contact-match-response`

## コアエミネーションイベントタイプ

- `zp-call-ringing-event`
- `zp-call-connected-event`
- `zp-call-ended-event`
- `zp-call-log-completed-event`
- `zp-call-recording-completed-event`
- `zp-call-voicemail-received-event`
- `zp-ai-call-summary-event`
- `zp-sms-log-event`
- `zp-save-log-event`
- `zp-contact-search-event`
- `zp-contact-match-event`
- `zp-notes-save-event`

## フィールドレベルの信頼性のノート

- `callId` ライフサイクル初期表示
- `callLogId` 完成型イベントに出現する。
- `event.id` は、重複排除/出欠性に使用できます。
- 追加フラグが表示される (例) `enableAutoLog` 行動フィールド)。

## セキュリティとレジリエンス

- 検証する `event.origin === https://applications.zoom.us` .
- パーサを新しいオプションフィールドに保ちます。
- 未知のイベントタイプを構造化されたログにルートし、失敗しない。

---

<details>
<summary>原文を開く</summary>

````text
# Smart Embed Event Contract

## Core initialization and command messages

- `zp-init-config`
- `zp-make-call`
- `zp-input-sms`
- `zp-contact-search-response`
- `zp-contact-match-response`

## Core emitted event types

- `zp-call-ringing-event`
- `zp-call-connected-event`
- `zp-call-ended-event`
- `zp-call-log-completed-event`
- `zp-call-recording-completed-event`
- `zp-call-voicemail-received-event`
- `zp-ai-call-summary-event`
- `zp-sms-log-event`
- `zp-save-log-event`
- `zp-contact-search-event`
- `zp-contact-match-event`
- `zp-notes-save-event`

## Field-level reliability notes

- `callId` appears early in lifecycle.
- `callLogId` appears in completion-oriented events.
- `event.id` can be used for deduplication/idempotency.
- Additional flags can appear (for example `enableAutoLog` behavior fields).

## Security and resilience

- Validate `event.origin === https://applications.zoom.us`.
- Keep a permissive parser for new optional fields.
- Route unknown event types into structured logs, not hard failures.
````

</details>
