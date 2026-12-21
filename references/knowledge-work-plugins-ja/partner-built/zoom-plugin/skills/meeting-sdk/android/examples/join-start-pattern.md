# Android の結合/開始パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/examples/join-start-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/examples/join-start-pattern.md`

# Android の結合/開始パターン

## 参加する(アテンディー)

1. バックエンドは、SDK の短命署名/JWT を作成しました。
2. SDK を初期化し、 init コールバックの成功を検証します。
3. 正規のミーティング番号+パスコードでアプリが参加できます。
4. コールバックに参加する前に、アプリはステータスコールバックをミーティングする購読します。

## スタート(ホスト)

1. Backend はホストトークンを解決します( `ZAK` ) + ロールアウェアシグネチャ。
2. App は起動フローを実行し、ホストの特権エラーを明示的に検証します。
3. ホストのみの機能が条件付き(録画、管理)に適用されます。

## ガードレール

- アプリのシークレットをハードコードしないでください。
- ミーティング識別子を数字の文字列として正規化します。
- SDK のコールバックスレッドの動作を非同期として扱います。UI ブロックを避けてください。

---

<details>
<summary>原文を開く</summary>

````text
# Android Join/Start Pattern

## Join (attendee)

1. Backend creates short-lived SDK signature/JWT.
2. App initializes SDK and verifies init callback success.
3. App executes join with normalized meeting number + passcode.
4. App subscribes to meeting status callbacks before join call returns.

## Start (host)

1. Backend resolves host token (`ZAK`) + role-aware signature.
2. App executes start flow and validates host privilege errors explicitly.
3. App applies host-only features conditionally (recording, management controls).

## Guardrails

- Do not hardcode secret in app.
- Normalize meeting identifiers as strings of digits.
- Treat SDK callback thread behavior as asynchronous; avoid UI blocking.
````

</details>
