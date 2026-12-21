# iOSの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/troubleshooting/common-issues.md`

# iOSの一般的な問題

## 1. 汎用エラーで結合/起動が失敗

- 署名の有効期限とロールを検証します。
- 会議番号/パスコードマッピングの確認
- ホストフローが有効であることを確認します。 `ZAK`

## 2. コールバックの欠落または遅れを解除

- 参加/スタートを呼び出す前に委任状を登録します。
- ライフサイクルの推移を検証すると、コーディネーター/サービスオブジェクトが割り当てられません。

## 3. 音声のルートまたは中断の問題

- ハンドルの経路は明示的に変更されます。
- 中断/背景の戻り後にミーティングメディアの状態を再同期します。

## 4. アップグレードの回帰

- プロトコル/カテゴリの署名を以前のバージョンと比較します。
- 最初にカスタムUI拡張を再テストします。通常、ほとんどのドリフト傾向です。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Common Issues

## 1. Join/start fails with generic error

- Validate signature expiry and role.
- Confirm meeting number/passcode mapping.
- Confirm host flow has valid `ZAK`.

## 2. Delegate callbacks missing or late

- Register delegates before invoking join/start.
- Verify lifecycle transitions do not deallocate coordinator/service objects.

## 3. Audio route or interruption issues

- Handle route changes explicitly.
- Re-sync meeting media state after interruption/background return.

## 4. Upgrade regressions

- Compare protocol/category signatures against prior version.
- Re-test custom UI extensions first; they are usually most drift-prone.
````

</details>
