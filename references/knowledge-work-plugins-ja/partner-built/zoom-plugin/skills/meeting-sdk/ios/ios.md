# SDK iOSガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/ios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/ios.md`

# SDK iOSガイド

## 範囲

iOS ミーティング SDK の init/auth、デフォルト/カスタム UI、ミーティングの参加/スタート、およびミーティング機能の統合

## 検証スナップショット

- Docs のカバレッジには、設定/get-started、デフォルト UI およびカスタム UI 機能トラック、 PKCE/start/join/auth、FAQ/error-code ページが含まれます。
- API リファレンススナップショットには、クラス/プロトコルのマップ、ファイル参照、メンバーリストが含まれます。
- ローカルパッケージチェック: `zoom-sdk-ios-6.7.5.33005` with `MobileRTCSample` と Objective-C サンプルプレゼンター。

## 実践的な指導

1. デフォルトUIが最初にパスを結合する安定したデフォルトを達成します。
2. ベースラインが安定した後、ホストスタートと高度な機能を追加します。
3. UXが要求するところだけ、カスタムUIに移動します。
4. 明示的な許可および可聴周波ルートの診断を加えて下さい。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK iOS Guide

## Scope

iOS Meeting SDK integration for init/auth, default/custom UI, meeting join/start, and in-meeting features.

## Validation Snapshot

- Docs coverage includes: setup/get-started, default UI and custom UI feature tracks, PKCE/start/join/auth, FAQ/error-code pages.
- API reference snapshot includes class/protocol maps, file references, and member lists.
- Local package checked: `zoom-sdk-ios-6.7.5.33005` with `MobileRTCSample` and Objective-C sample presenters.

## Practical Guidance

1. Achieve stable default UI join path first.
2. Add host-start and advanced features after baseline is stable.
3. Move to custom UI only where UX requires it.
4. Add explicit permission and audio route diagnostics.
````

</details>
