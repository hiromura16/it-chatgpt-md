# iOS ハイレベルシナリオ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/scenarios/high-level-scenarios.md`

# iOS ハイレベルシナリオ

## シナリオ1:Telehealthクライアントアプリ

- 出席者は、厳格な許可プロンプトで参加します。
- ガイド付きUXの待ち室とステータスコールバックを使用します。
- サポート トライアジのための記録のappレベルの診断でき事。

## シナリオ2:内部ホストアプリ

- ホストの開始フローを`ZAK`で使用します。
- ホスト権限の確認後のみモデレータツールを有効にします。
- 録画および参加者管理のポリシーチェックを適用します。

## シナリオ3:カスタム商談体験

- デフォルトUIパーティーベースラインから起動します。
- 選択された制御/ビューにカスタムUIモジュールを追加します。
- SDK の更新後に機能が再帰したときにフォールバックパスを維持します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS High-Level Scenarios

## Scenario 1: Telehealth client app

- Attendee join with strict permission prompts.
- Uses waiting-room and status callbacks for guided UX.
- Records app-level diagnostic events for support triage.

## Scenario 2: Internal host app

- Uses host start flow with `ZAK`.
- Enables moderator tools only after host privilege confirmation.
- Applies policy checks for recording and participant management.

## Scenario 3: Branded custom in-meeting experience

- Starts from default UI parity baseline.
- Adds custom UI modules for selected controls/views.
- Maintains fallback path when advanced features regress after SDK update.
````

</details>
