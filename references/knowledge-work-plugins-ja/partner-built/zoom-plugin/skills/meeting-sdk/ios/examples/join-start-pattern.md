# iOS の結合/開始パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/examples/join-start-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/examples/join-start-pattern.md`

# iOS の結合/開始パターン

## 参加する(アテンディー)

1. バックエンドからショートライブ署名をリクエストします。
2. SDKの初期化/認証とコールバックの成功を確認します。
3. 会議への参加 number/passcode/display お名前.
4. ミーティングステータスとユーザー/ビデオのデリゲートイベントを観察します。

## スタート(ホスト)

1. バックエンドはホストを提供します `ZAK` + ロールアウェアシグネチャ。
2. ホストトークンでスタートパスを呼び出します。
3. ホストのみの機能権限を検証して、コントロールを表示する前に有効にします。

## ガードレール

- iOSアプリバンドルにSDKシークレットを装着しないでください。
- 会議の移行を開始する前に委任状を登録します。
- 背景回復に必要な最小限の状態を持続します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Join/Start Pattern

## Join (attendee)

1. Request short-lived signature from backend.
2. Initialize/auth SDK and verify callback success.
3. Call join with meeting number/passcode/display name.
4. Observe meeting status and user/video delegate events.

## Start (host)

1. Backend provides host `ZAK` + role-aware signature.
2. Call start path with host token.
3. Validate host-only feature permissions before showing controls.

## Guardrails

- Do not put SDK secret in iOS app bundle.
- Register delegates before initiating meeting transitions.
- Persist minimal state needed for background recovery.
````

</details>
