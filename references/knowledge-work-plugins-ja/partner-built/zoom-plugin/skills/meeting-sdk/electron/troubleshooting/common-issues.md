# よくある問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/troubleshooting/common-issues.md`

# よくある問題

## SDK の初期化が失敗する

- 参加前に、オースコールバックの成功を確認します。
- 会議番号/パスコード形式を検証します。
- 起動フローのロールとホスト固有のフィールドを確認します。

## ネイティブアドオンのロード失敗

- エレクトロン/ノード ABI の互換性を確認してください。
- 電子版のネイティブモジュールを再構築します。
- プラットフォームのバイナリがパッケージ/ランタイムパスに存在することを確認します。

## コールバックのサイレンスや部分的な機能の動作

- 呼び出し前のコントロールコールバックが登録されていることを確認してください。
- 複数のプロセスで単調の初期化を複製しないでください。
- 口座タイプ/ミーティングタイプの空き状況を確認します。

## 生データ不安定性

- 境界線のキューとワーカーの分離を適用します。
- レンダラー/メインプロセスの飽和時にフレームのサンプリング速度を削減します。
- 残/清掃に優雅な不服を必ず確保してください。

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

## SDK initializes but join fails

- Verify auth callback success before join.
- Validate meeting number/passcode format.
- Confirm role and host-specific fields for start flow.

## Native addon load failures

- Check Electron/Node ABI compatibility.
- Rebuild native modules for your Electron version.
- Confirm platform binaries are present in package/runtime paths.

## Callback silence or partial feature behavior

- Ensure controller callbacks are registered before invoking actions.
- Avoid duplicate singleton initialization in multiple processes.
- Confirm feature availability for account type/meeting type.

## Raw data instability

- Apply bounded queues and worker separation.
- Reduce frame sampling rates if renderer/main process saturates.
- Ensure graceful unsubscription on leave/cleanup.
````

</details>
