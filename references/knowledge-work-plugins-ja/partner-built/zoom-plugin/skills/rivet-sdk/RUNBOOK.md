# リベットSDK 5分プリライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/RUNBOOK.md`

# リベットSDK 5分プリライトランブック

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- SDK/API 名はバージョンでドリフトできます。リリース前に、変更ログや TypeDoc に対して名前を検証します。

## 1) 統合の表面を確認して下さい

- サーバ側Node.jsの統合パスである`@zoom/rivet` で確認します。
- モジュールの境界(チャットボット、チームチャット、ミーティング、電話、アカウント、ユーザー、ビデオSDK)を確認します。
- 受信モード、API専用モード、または両方が必要なかどうかを確認します。

## 2) 必須資格情報の確認

- `clientId` , `clientSecret` 各モジュールの出力フローの
- `webhooksSecretToken` Webhook 検証(受信機フローの必須)
- `accountId` S2Sモジュール用
- `redirectUri` とりあえず `stateStore` ユーザー OAuth モジュールの

## 3) ライフサイクルの順序を確認して下さい

1. auth/receiverオプションでモジュールクライアントをインスタンス化します。
2. トラフィックの前にWebhookリスナーを登録します。
3. クライアントサーバを起動し、各モジュールポートをノートします。
4. 各アクティブ受信機エンドポイントの`/zoom/events`を露光します。
5. API 呼び出しを実行 `client.endpoints.*` .

## 4)イベント・ステータス処理の確認

- マッチイベント名を正確に(`bot_notification`、`interactive_message_fields_editable`など)。
- モジュール固有の webhook エンドポイントを Marketplace サブスクリプション設定と整列します。
- 永続的統合のための持続的な OAuth トークン/状態。
- イベントハンドラで、レトリー/重複の欠損を保ちましょう。

## 5) クリーンアップの確認+アップグレードの姿勢

- 各アップグレードですべてのモジュールコンストラクタとオプションを無効化します。
- モジュール/タイプの名前が変更されるとき、互換性のシムを保って下さい。
- 変更ログ バージョンごとのバージョンを現在の展開からターゲットへ見直します。

## 6) 速い調査

- クライアントが起動し、期待するポートにバインドします。
- Webhook は、購読されたイベントの検証に成功しました。
- アクティブモジュールごとに1つのAPIコールと1つのイベントコールバックが正常に完了します。
- ユーザ OAuth インストール/コールバックフローは、該当する場合のエンドツーエンドで動作します。

## 7) 速い決定の木

- API は機能しますが、イベントが失敗する → 間違ったエンドポイント URL/port/path ( `/zoom/events` ) または悪い webhook トークン。
- OAuth インストールが失敗→ URI/state ストアの不一致または未サポートの受信機モードをリダイレクトします。
- 複数のモジュールの衝突→ポートを複製したり、エンブキーを正しくマッピングしたりします。
- ラムダフローの問題→受信機の型ミスマッチや欠落 `webhooksSecretToken` .

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/rivet/
- https://developers.zoom.us/docs/rivet/javascript/
- https://zoom.github.io/rivet-javascript/

### リポジトリの未加工ドキュメント

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/rivet/`
- `tools/zoom-crawler/raw-docs/zoom.github.io/rivet-javascript/`

---

<details>
<summary>原文を開く</summary>

````text
# Rivet SDK 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- SDK/API names can drift by version; validate names against changelog and TypeDoc before release.

## 1) Confirm Integration Surface

- Confirm this is a server-side Node.js integration path using `@zoom/rivet`.
- Confirm module boundaries (Chatbot, Team Chat, Meetings, Phone, Accounts, Users, Video SDK).
- Confirm whether the app needs event receiver mode, API-only mode, or both.

## 2) Confirm Required Credentials

- `clientId`, `clientSecret` for each module auth flow.
- `webhooksSecretToken` for webhook verification (required for receiver flows).
- `accountId` for S2S modules.
- `redirectUri` and `stateStore` for User OAuth modules.

## 3) Confirm Lifecycle Order

1. Instantiate module client(s) with auth/receiver options.
2. Register webhook listeners before traffic.
3. Start client server(s) and note per-module port(s).
4. Expose `/zoom/events` for each active receiver endpoint.
5. Execute API calls through `client.endpoints.*`.

## 4) Confirm Event/State Handling

- Match event names exactly (`bot_notification`, `interactive_message_fields_editable`, etc.).
- Keep module-specific webhook endpoints aligned with Marketplace subscription settings.
- Persist OAuth tokens/state for long-lived integrations.
- Keep idempotency in event handlers for retries/duplicates.

## 5) Confirm Cleanup + Upgrade Posture

- Revalidate all module constructors and options on each upgrade.
- Keep compatibility shims when module/type names change.
- Review changelog version-by-version from current deployment to target.

## 6) Quick Probes

- Client starts and binds to expected port(s).
- Webhook verification succeeds for subscribed events.
- One API call and one event callback complete successfully for each active module.
- User OAuth install/callback flow works end-to-end when applicable.

## 7) Fast Decision Tree

- API works but events fail -> wrong endpoint URL/port/path (`/zoom/events`) or bad webhook token.
- OAuth install fails -> redirect URI/state store mismatch or unsupported receiver mode.
- Multi-module collisions -> duplicate ports or shared env keys incorrectly mapped.
- Lambda flow issues -> receiver type mismatch or missing `webhooksSecretToken`.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/rivet/
- https://developers.zoom.us/docs/rivet/javascript/
- https://zoom.github.io/rivet-javascript/

### Raw docs in repo

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/rivet/`
- `tools/zoom-crawler/raw-docs/zoom.github.io/rivet-javascript/`
````

</details>
