# API パターンの処理を呼び出します

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/call-handling-patterns.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/call-handling-patterns.md`

# API パターンの処理を呼び出します

## エンドポイントファミリー

- `POST /phone/extension/{extensionId}/call_handling/settings/{settingType}`
- `PATCH /phone/extension/{extensionId}/call_handling/settings/{settingType}`
- `GET /phone/extension/{extensionId}/call_handling/settings`

## 拡張対象の対応

- ユーザー
- オート受付
- コールキュー

## 一般的なサブセット

- `custom_hours`
- `holiday`
- `call_handling`
- `call_forwarding` (ユーザー重視)

## 実用的な実装パターン

1. 現在の設定を`GET`でスナップショット読みます。
2. サブセットで小さめの型パッチペイロードをビルドします。
3. 更新 business/closed/holiday 時間独立して.
4. 外部電話番号のE.164フォーマットを有効にします。
5. ロールバックの以前の設定を保存します。

## ドリフトウォッチポイント

- アクション値が進化する可能性があります。
- フィールド名をルーティングするのは、docsセクションと古い実装と異なる。
- サーバ側バリデータで、API呼び出し前のマルフォームドコールハンドリングペイロードを拒否します。

---

<details>
<summary>原文を開く</summary>

````text
# Call Handling API Patterns

## Endpoint family

- `POST /phone/extension/{extensionId}/call_handling/settings/{settingType}`
- `PATCH /phone/extension/{extensionId}/call_handling/settings/{settingType}`
- `GET /phone/extension/{extensionId}/call_handling/settings`

## Supported extension targets

- Users
- Auto receptionists
- Call queues

## Common subsettings

- `custom_hours`
- `holiday`
- `call_handling`
- `call_forwarding` (user-focused)

## Practical implementation pattern

1. Read current settings snapshot with `GET`.
2. Build small, typed patch payloads by subsetting.
3. Update business/closed/holiday hours independently.
4. Validate E.164 formatting for external phone numbers.
5. Store previous settings for rollback.

## Drift watchpoints

- Enum/action values may evolve.
- Routing field names differ between docs sections and old implementations.
- Keep a server-side validator to reject malformed call-handling payloads before API call.
````

</details>
