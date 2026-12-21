# 認証パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/authentication-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/authentication-pattern.md`

# 認証パターン

## バックエンド

- 会議のコンテキスト入力を受け入れる。
- 短命ミーティングSDK JWTを生成します。
- トークンを返して、電子クライアントセッションを認証しました。

## 電子アプリ

1. SDK の初期化
2. SDK JWT を auth モジュールに送信します。
3. ユースコールバックの成功を待ってください。
4. 参加・スタートを引き続き開催

## ガードレール

- 有効期限のウィンドウでトークンをリフレッシュします。
- authコールバックエラーで失敗し、実行可能なログを表示します。
- ElectronバンドルでSDKの秘密や署名ロジックを主張しないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Authentication Pattern

## Backend

- Accept meeting context inputs.
- Generate short-lived Meeting SDK JWT.
- Return token to authenticated Electron client session.

## Electron app

1. Initialize SDK.
2. Send SDK JWT to auth module.
3. Wait for auth callback success.
4. Continue to meeting join/start.

## Guardrails

- Refresh token on expiry windows.
- Fail fast on auth callback errors and show actionable logs.
- Do not persist SDK secret or signing logic in Electron bundle.
````

</details>
