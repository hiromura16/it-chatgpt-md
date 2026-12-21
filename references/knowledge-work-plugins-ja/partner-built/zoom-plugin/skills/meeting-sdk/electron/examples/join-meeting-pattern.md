# 会議パターンに参加する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/join-meeting-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/join-meeting-pattern.md`

# 会議パターンに参加する

## フローリング

1. 会議番号、表示名、パスコード/認証戦略を収集します。
2. SDK の認証が完了しました。
3. ミーティングサービスで参加/スタートAPIを呼び出す
4. ミーティングコールバックを待ちます。
5. 必要なコントローラーを初期化します( audio/video/chat/share/participants )。

## 操作チェック

- SDK 呼び出し前のミーティング番号の形式を検証します。
- 出席者対ホスト開始フローのロール固有のフィールドを正規化します。
- 設定のデフォルトを適用します。 ( audio/video/share ) サポートされているときに参加する前に.

---

<details>
<summary>原文を開く</summary>

````text
# Join Meeting Pattern

## Flow

1. Collect meeting number, display name, passcode/credential strategy.
2. Ensure SDK auth completed.
3. Call join/start meeting API via meeting service.
4. Wait for in-meeting callbacks.
5. Initialize required controllers (audio/video/chat/share/participants).

## Operational checks

- Validate meeting number format before SDK call.
- Normalize role-specific fields for attendee vs host start flows.
- Apply settings defaults (audio/video/share) before join when supported.
````

</details>
