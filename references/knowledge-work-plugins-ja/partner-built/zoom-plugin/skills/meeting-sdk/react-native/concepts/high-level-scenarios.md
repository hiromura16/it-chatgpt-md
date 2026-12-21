# 高レベルシナリオ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/high-level-scenarios.md`

# 高レベルシナリオ

## 1. 移動式出席者アプリ(顧客向き)

- iOS/Androidアプリを開き、アプリ内スケジュールからミーティングに参加します。
- バックエンドは、SDK JWT の短時間ミーティングを提供します。
- アプリの呼び出し `joinMeeting` 必要に応じて、会議番号とパスコードで。

## 2. モバイルホスト操作アプリ

- 認証事業者は、モバイルからスケジュールされたセッションを開始します。
- バックエンドは、Zoom API 経由でホスト ZAK を取得します。
- アプリは`startMeeting`と`zoomAccessToken`を使用します。

## 3. キオスク様式は流れに加わります

- 制約されたデバイスモードでアプリが実行されます。
- 会議の旗/設定によって会議の制御は減ります。
- アプリは、決定的な init -> 参加 → クリーンアップの各セッションでシーケンスを強化します。

## 4. サポート/フィールドの労働力アプリ

- エージェントはサポートコールに参加し、必要に応じて共有/チャットコントロールを使用します。
- プラットフォーム設定は独立して調整されます(Android/iOSのパーティーは保証されません)。
- 未サポート機能フラグのランタイムフォールバックハンドリングが追加されました。

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios

## 1. Mobile attendee app (customer-facing)

- User opens iOS/Android app and joins meetings from in-app schedule.
- Backend provides short-lived Meeting SDK JWT.
- App calls `joinMeeting` with meeting number and passcode when required.

## 2. Mobile host operations app

- Authenticated operator starts scheduled sessions from mobile.
- Backend retrieves host ZAK via Zoom APIs.
- App uses `startMeeting` with `zoomAccessToken`.

## 3. Kiosk-style controlled join flow

- App runs in constrained device mode.
- Meeting controls are reduced via meeting flags/settings.
- App enforces deterministic init -> join -> cleanup sequence on each session.

## 4. Support/field workforce app

- Agents join support calls and optionally use share/chat controls.
- Per-platform settings are tuned independently (Android/iOS parity is not guaranteed).
- Runtime fallback handling is added for unsupported feature flags.
````

</details>
