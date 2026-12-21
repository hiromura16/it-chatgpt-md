# SDK の Android ガイドを会議

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/android.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/android.md`

# SDK の Android ガイドを会議

## 範囲

デフォルトUI、カスタムUI、auth、start/join、およびin-meeting機能モジュール用のAndroid Meeting SDK統合。

## 検証スナップショット

- 引っ越しのdocsパスには、: `get-started` , `integrate` , `start-join-mtg-webinar` , `default-ui` , `custom-ui` , `resource/error-codes` .
- API リファレンススナップショットには、`index.html`、`annotated.html`、`classes.html`、`files.html`、`functions*`ページからclass/interface/functionマップが含まれています。
- ローカルパッケージチェック: `zoom-sdk-android-6.7.5.37500` (`mobilertc.aar`を含む), サンプルアプリ, 動的サンプルモジュール).

## 実践的な指導

1. SDKの初期化と認証
2. デフォルトUIで最初に成功する参加を取得します。
3. 機能フラグ/設定とエラー処理を追加します。
4. 必要なUX制御だけにカスタムUIに移動します。
5. 会議の状態とSDKコールバックの不具合の保守性を追加

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK Android Guide

## Scope

Android Meeting SDK integration for default UI, custom UI, auth, start/join, and in-meeting feature modules.

## Validation Snapshot

- Crawled docs path includes: `get-started`, `integrate`, `start-join-mtg-webinar`, `default-ui`, `custom-ui`, `resource/error-codes`.
- API reference snapshot includes class/interface/function maps from `index.html`, `annotated.html`, `classes.html`, `files.html`, and `functions*` pages.
- Local package checked: `zoom-sdk-android-6.7.5.37500` (contains `mobilertc.aar`, sample apps, dynamic sample modules).

## Practical Guidance

1. Initialize and authenticate SDK.
2. Get first successful join in default UI.
3. Add feature flags/settings and error handling.
4. Move to custom UI only for required UX control.
5. Add observability for meeting status and SDK callback failures.
````

</details>
