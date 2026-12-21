# Androidの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/troubleshooting/common-issues.md`

# Androidの一般的な問題

## トークン無効/参加失敗

- バックエンドで発行されたトークンを正しいビデオSDKキー/シークレットで確認します。
- セッション名、ロールクレーム、および有効期限ウィンドウを確認します。

## ローカルビデオ/オーディオは起動しません

- 実行時間権限とOSレベルのプライバシー制御を確認します。
- 成功を収めた後にメディアコールを開始してください。

## 遠隔タイルの更新しない

- イベントリスナー登録順を検証します。
- 参加者/メディアイベントからタイルの更新をドライブし、静的なスナップショットではなく。

## SDKアップグレード後の問題のビルド

- 依存関係の競合やパッケージオプションをリセットします。
- ルールとABIパッケージの設定を常に見直します。

---

<details>
<summary>原文を開く</summary>

````text
# Android Common Issues

## Token invalid / join fails

- Verify token issued by backend with correct Video SDK key/secret.
- Confirm session name, role claims, and expiration window.

## Local video/audio not starting

- Check runtime permissions and OS-level privacy controls.
- Ensure start media calls happen after join success.

## Remote tiles not updating

- Validate event listener registration order.
- Drive tile updates from participant/media events, not static snapshots.

## Build problems after SDK upgrade

- Recheck dependency conflicts and packaging options.
- Revisit keep rules and ABI packaging configuration.
````

</details>
