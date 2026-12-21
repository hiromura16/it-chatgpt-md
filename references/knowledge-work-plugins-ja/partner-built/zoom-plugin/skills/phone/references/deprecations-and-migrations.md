# 予期しないと移行ノート(Zoom電話)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/deprecations-and-migrations.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/deprecations-and-migrations.md`

# 予期しないと移行ノート(Zoom電話)

## docsから抽出されたタイムライン

- レガシーコールログ API (v1) 完全非推奨: **2018年4月20日** .
- レガシーコールログwebhooks(v1)フルデプレッション: **2026年5月** .
- レガシー配列フィールドの非推奨:
- `call_log` 配列の非推奨: **2026年11月**
- `call_path` 配列の非推奨: **2026年11月**

## APIマイグレーションマップ

- `GET /phone/call_logs` -> `GET /phone/call_history`
- `GET /phone/call_logs/{callLogId}` -> `GET /phone/call_history/{call_history_uuid}`
- `GET /phone/call_history_detail/{callHistoryId}` -> `GET /phone/call_element/{call_element_id}`

## Webhookマイグレーションマップ

- `phone.call_log_deleted` -> `phone.call_history_deleted` -> `phone.call_element_deleted`
- `phone.callee_call_log_completed` -> `phone.callee_call_history_completed` -> `phone.callee_call_element_completed`
- `phone.caller_call_log_completed` -> `phone.caller_call_history_completed` -> `phone.caller_call_element_completed`

## 互換性戦略

- 記憶分野を標準化して下さい:
- `call_id`
- `call_history_uuid`
- `call_element_id`
- 移行ウィンドウに古い/新しいフィールド名用のアダプターを追加します。
- プリファーv3は、すべての新機能とスキーマの名前を変更します。

---

<details>
<summary>原文を開く</summary>

````text
# Deprecations and Migration Notes (Zoom Phone)

## Timeline extracted from docs

- Legacy Call Logs API (v1) full deprecation: **April 2026**.
- Legacy Call Log webhooks (v1) full deprecation: **May 2026**.
- Legacy array fields deprecation:
- `call_log` array deprecation: **November 2026**.
- `call_path` array deprecation: **November 2026**.

## API migration map

- `GET /phone/call_logs` -> `GET /phone/call_history`
- `GET /phone/call_logs/{callLogId}` -> `GET /phone/call_history/{call_history_uuid}`
- `GET /phone/call_history_detail/{callHistoryId}` -> `GET /phone/call_element/{call_element_id}`

## Webhook migration map

- `phone.call_log_deleted` -> `phone.call_history_deleted` -> `phone.call_element_deleted`
- `phone.callee_call_log_completed` -> `phone.callee_call_history_completed` -> `phone.callee_call_element_completed`
- `phone.caller_call_log_completed` -> `phone.caller_call_history_completed` -> `phone.caller_call_element_completed`

## Compatibility strategy

- Standardize storage fields:
- `call_id`
- `call_history_uuid`
- `call_element_id`
- Add adapters for old/new field names during transition windows.
- Prefer v3 naming for all new features and schemas.
````

</details>
