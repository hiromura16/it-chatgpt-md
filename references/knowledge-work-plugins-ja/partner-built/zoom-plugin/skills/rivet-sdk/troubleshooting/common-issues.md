# リベット共通の問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/troubleshooting/common-issues.md`

# リベット共通の問題

## Webhooksは、ハンドラに到達しません

症状:
- `client.start()` 成功するが、イベントコールバックは火を発せません。

チェック:
- マーケットプレースエンドポイント URL ポイントを正しいモジュールポートに表示します。
- エンドポイントには `/zoom/events` のサフィックスが含まれています。
- `webhooksSecretToken` アプリの設定にマッチします。
- Ngrok フォワードはアクティブで、受信機のポートにマッピングされます。

## OAuth インストール/コールバックが失敗します

症状:
- ページをリダイレクトする 失敗またはコールバックエラー。

チェック:
- `installerOptions.redirectUri` 正確に Marketplace OAuth リダイレクトにマッチします。
- `stateStore` 値の設定と安定化
- 受信機モードは、ユーザ OAuth (ランバダ受信機の洞窟) に対応しています。

## マルチモジュールのランタイムコンフリクト

症状:
- 1つのモジュールは、別のサイレントに失敗します。

チェック:
- あらゆるモジュールは、ユニークなポートを使用します。
- イベントサブスクリプションは、正しいモジュールエンドポイントをターゲットにします。
- 変数を Env に誤って共有されていないモジュール。

## API 専用モードの混乱

症状:
- 受信機が無効になった場合、OAuth の期待は失敗します。

チェック:
- `disableReceiver: true` OAuth フローの動作を無効にします。
- OAuth + API のみの動作については、受信機互換の設定を使用し、Webhook の検証を文書化としてリラックスしてください。

## パーティーミスマッチのサンプル

症状:
- 続いて、サンプルは環境に問題が起きています。

チェック:
- プロジェクトの標準に env キー名を正規化します。
- 現在のTypeDoc署名でサンプルREADMEの仮定を調整します。
- モジュールのauth 型アライメント (クエント・クレデンシャルとユーザー OAuth 対 S2S) を確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Common Issues

## Webhooks never reach handlers

Symptoms:
- `client.start()` succeeds, but no event callbacks fire.

Checks:
- Marketplace endpoint URL points to correct module port.
- Endpoint includes `/zoom/events` suffix.
- `webhooksSecretToken` matches app configuration.
- Ngrok forward is active and mapped to the receiver port.

## OAuth install/callback fails

Symptoms:
- Install page redirects fail or callback errors.

Checks:
- `installerOptions.redirectUri` exactly matches Marketplace OAuth redirect.
- `stateStore` value is configured and stable.
- Receiver mode supports User OAuth (Lambda receiver caveat).

## Multi-module runtime conflicts

Symptoms:
- One module works, another silently fails.

Checks:
- Every module uses a unique port.
- Event subscriptions target the correct module endpoint.
- Env variables are not accidentally shared with wrong module.

## API-only mode confusion

Symptoms:
- OAuth expectations fail when receiver disabled.

Checks:
- `disableReceiver: true` disables OAuth flow behavior.
- For OAuth + API-only behavior, use receiver-compatible configuration and relax webhook verification as documented.

## Sample parity mismatches

Symptoms:
- Following sample exactly still fails in your environment.

Checks:
- Normalize env key names to your project standard.
- Reconcile sample README assumptions with current TypeDoc signatures.
- Verify module auth type alignment (Client Credentials vs User OAuth vs S2S).
````

</details>
