# Zoom電話アーキテクチャとライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/concepts/architecture-and-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/concepts/architecture-and-lifecycle.md`

# Zoom電話アーキテクチャとライフサイクル

## 建築設計

``````text
ユーザー/エージェントUI
  |
  | (A) スマートエンベッドポストメッセージイベント
  v
スマートエンベッドIframe(applications.zoom.us)
  |
  | イベントストリーム+コールコントロール
  v
CRM Webアプリ(event bridge + UI state)
  |
  | サーバーのみのOAuthトークン
  v
バックエンド API レイヤー
  |\
  | \--- Zoom電話REST API(通話履歴、コール処理、連絡先)
  |
  \---- ウェビホックエンドポイント(電話*イベント)
``````

## ライフサイクルワークフロー

1. 提供:
- 口座には、Zoom電話とオプションのSMSの有効化があります。

2. 認証:
- OAuth アプリをインストールし、必要な電話操作にスコープ付けします。

3. UI の初期化:
- スマートな埋め込みiframe/scriptを荷を積んで下さい。
- 待望の待ち合わせ `onZoomPhoneIframeApiReady` .
- 送信 `zp-init-config` とイベントハンドラを登録します。

4. 参加条件:
- 通話/SMSを`zp-make-call`または`zp-input-sms`で開始します。
- 受信イベント(`zp-call-*`、`zp-sms-log-event`、オプションAI/contact/notesイベント)。

5. パーシスト:
- イベントのスナップショットキーをキー化 `callId` .
- 完了後、履歴/コール要素レコードを呼び出します。

6. ポストコール:
- コールノート/ディスポジションとオプションの録音/ボイスメールリンクを保存します。

7. 作動させて下さい:
- 廃止を追跡し、エンドポイント/イベントマッピングの更新を適用します。

## バージョンドリフト戦略

- アダプターレイヤー1個にインバウンドペイロードを正規化します。
- バージョンターゲットを一元化した定数をエンドポイントに保ちます。
- 機能フラグオプションのペイロードフィールド。
- webhook + Smart Embed イベントハンドラは、フィールドとエンウムの拡張機能を追加するための耐性を保持します。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone Architecture and Lifecycle

## Architecture

```text
User/Agent UI
  |
  | (A) Smart Embed postMessage events
  v
Smart Embed Iframe (applications.zoom.us)
  |
  | event stream + call controls
  v
CRM Web App (event bridge + UI state)
  |
  | OAuth token on server only
  v
Backend API Layer
  |\
  | \-- Zoom Phone REST APIs (call history, call handling, contacts)
  |
  \---- Webhook endpoint (phone.* events)
```

## Lifecycle Workflow

1. Provision:
- Account has Zoom Phone and optional SMS enablement.

2. Authorize:
- OAuth app installed and scoped for required Phone operations.

3. Initialize UI:
- Load Smart Embed iframe/script.
- Wait for `onZoomPhoneIframeApiReady`.
- Send `zp-init-config` and register event handlers.

4. Engage:
- Start calls/SMS via `zp-make-call` or `zp-input-sms`.
- Receive events (`zp-call-*`, `zp-sms-log-event`, optional AI/contact/notes events).

5. Persist:
- Save event snapshots keyed by `callId`.
- Reconcile to call history/call element records after completion.

6. Post-call:
- Save call notes/disposition and optional recording/voicemail links.

7. Operate:
- Track deprecations and apply endpoint/event mapping updates.

## Version Drift Strategy

- Normalize inbound payloads in one adapter layer.
- Keep endpoint constants centralized by version target.
- Feature-flag optional payload fields.
- Keep webhook + Smart Embed event handlers tolerant to added fields and enum expansion.
````

</details>
