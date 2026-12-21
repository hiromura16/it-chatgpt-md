# Androidの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/android/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/android/troubleshooting/common-issues.md`

# Androidの一般的な問題

## SDK は、画面全体で一貫して動作する

原因:
- 初期化も遅れずSDKを初期化

修正:
- 初期化 `Application.onCreate`

## `NoClassDefFoundError` / viewBinding エラー

原因:
- 想定される依存関係やバインディング構成の見方を見逃す。

修正:
- SDKパッケージモジュールの要件を一致させます。
- 設定を現在の SDK リリースノートと整列することを確認します。

## ビデオ/チャット UI は開かず

原因:
- 間違った識別子タイプ `ZoomCCItem` .

修正:
- `entryId` のため chat/video/ZVA.
- `apiKey` スケジュールされたコールバック/キャンペーンの対象。

## イベント 未発表

原因:
- サービスの起動後にリスナーを取り付け、または早期に削除します。

修正:
- リスナーを追加 `fetchUI` .

## リンクを再度結合すると、ブラウザーが開きますが、アプリが表示されない

原因:
- ディープリンクホスト/スキームの不一致。

修正:
- 生成された再結合URL形式でAndroidマニフェストインテントフィルタをアライグします。

---

<details>
<summary>原文を開く</summary>

````text
# Android Common Issues

## SDK Works Inconsistently Across Screens

Cause:
- SDK initialized too late.

Fix:
- Initialize in `Application.onCreate`.

## `NoClassDefFoundError` / viewBinding Errors

Cause:
- Missing expected dependencies or view binding configuration.

Fix:
- Match SDK package module requirements.
- Ensure build config aligns with current SDK release notes.

## Video/Chat UI Does Not Open

Cause:
- Wrong identifier type in `ZoomCCItem`.

Fix:
- `entryId` for chat/video/ZVA.
- `apiKey` for scheduled callback/campaign.

## Events Not Firing

Cause:
- Listener attached after service launch or removed early.

Fix:
- Add listeners before `fetchUI`.

## Rejoin Link Opens Browser But Not App

Cause:
- Deep-link host/scheme mismatch.

Fix:
- Align Android manifest intent filters with generated rejoin URL format.

````

</details>
