# iOSの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/troubleshooting/common-issues.md`

# iOSの一般的な問題

## トークン/認証エラーで失敗する

- トークン発行者、有効期限、ビデオSDKキーペアリングを検証します。
- バックエンドとアプリが同じ環境/プロジェクト認証情報を使用することを確認します。

## 媒体制御は立ち往生します

- コールバックシーケンシングとアプリの状態遷移を宣言します。
- カメラ/マイク許可のプロンプトが受け入れられていることを確認します。

## 参加リスト/ビデオタイル非同期

- キャッシュされた配列のみではなく、イベントをデリゲートからUIを再構築します。
- 再接続とアプリのフォアグラウンド/背景遷移を処理します。

## ビルド/ランタイムバイナリの問題

- フレームワークの埋め込み/署名の設定を確認します。
- 建築のスライスと展開目標要件を調整します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Common Issues

## Join fails with token/auth error

- Validate token issuer, expiry, and Video SDK key pairing.
- Ensure backend and app use the same environment/project credentials.

## Media controls appear stuck

- Verify delegate callback sequencing and app state transitions.
- Confirm camera/mic permission prompts were accepted.

## Participant list/video tiles desync

- Rebuild UI from delegate events, not cached arrays only.
- Handle reconnect and app foreground/background transitions.

## Build/runtime binary issues

- Confirm framework embedding/signing setup.
- Reconcile architecture slices and deployment target requirements.
````

</details>
