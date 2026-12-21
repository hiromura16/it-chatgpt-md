# macOSの共通問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/troubleshooting/common-issues.md`

# macOSの共通問題

## セッション参加が失敗する

- トークンの有効性と有効期限を検証します。
- マッチングビデオSDK認証情報の確認・バックエンド使用

## Camera/mic/share 利用不可

- macOSのプライバシー権限プロンプトとアプリのタイトルを確認してください。
- デバイス選択とアクティブセッション状態を確認します。

## レンダリングまたは参加者のステートの不一致

- イベントの注文を委任してUIの更新を調整します。
- ハンドルは、再接続し、窓のライフサイクルを明示的に移行します。

## フレームワーク/読み込みの問題

- Xcode ターゲットの設定を埋め込む/署名する。
- アーキテクチャと最小のmacOSバージョンの互換性をチェックします。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Common Issues

## Session join fails

- Verify token validity and expiration.
- Confirm app/backend use matching Video SDK credentials.

## Camera/mic/share unavailable

- Check macOS privacy permission prompts and app entitlements.
- Confirm device selection and active session state.

## Render or participant state mismatch

- Reconcile UI updates with delegate event order.
- Handle reconnect and window lifecycle transitions explicitly.

## Framework/load issues

- Validate embed/sign settings in Xcode target.
- Check architecture and minimum macOS version compatibility.
````

</details>
