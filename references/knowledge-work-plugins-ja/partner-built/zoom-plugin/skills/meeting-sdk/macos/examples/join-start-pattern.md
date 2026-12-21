# macOS の結合/開始パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/examples/join-start-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/examples/join-start-pattern.md`

# macOS の結合/開始パターン

## 参加する(アテンディー)

1. バックエンドからショート・ライブのシグネチャを取得します。
2. SDKの初期化/認証とコールバック結果の確認
3. 会議番号+パスコードで参加してください。
4. ユーザインタラクションの前に必要なミーティングデリゲートを登録します。

## スタート(ホスト)

1. バックエンドはホストを提供します `ZAK` + ロールアウェアシグネチャ。
2. 起動フローはホストトークンで実行します。
3. 特権検証後にホストのみの制御が有効になっています。

## ガードレール

- SDK の秘密をクライアントから守ってください。
- デフォルトとカスタムUIの両方でコールバックをデリゲートする有効な認証。
- 清掃のための残留/終了トランジションを明示的に処理します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Join/Start Pattern

## Join (attendee)

1. Get short-lived signature from backend.
2. Initialize/auth SDK and verify callback result.
3. Join with meeting number + passcode.
4. Register required meeting delegates before user interaction.

## Start (host)

1. Backend provides host `ZAK` + role-aware signature.
2. Start flow executes with host token.
3. Host-only controls enabled after privilege verification.

## Guardrails

- Keep SDK secret off client.
- Validate delegate callbacks under both default and custom UI.
- Explicitly handle leave/end transitions for cleanup.
````

</details>
