# コンタクトセンター Android 5分プリライトランブック

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/android/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/android/RUNBOOK.md`

# コンタクトセンター Android 5分プリライトランブック

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- SDK/API 名は、バージョンでドリフトできます。リリース前に、docs/raw-docs に対して現在の名前を検証します。

## 1) 統合の表面を確認して下さい

- Android 用のチャンネルターゲットと統合モードを確認します。
- コンタクトセンターアプリパスとWeb埋め込みパスには、異なるライフサイクルルールがあります。
- モバイルSDKの場合、ネイティブサービスライフサイクルとリスナー登録注文を確認します。

## 2) 必須資格情報の確認

- `entryId` のための chat/video/ZVA エントリーポイント
- `apiKey` スケジュールされたコールバックおよびキャンペーン/タグの使用例の1.
- クライアントアプリの動作が必要な場合は、Zoom App の認証情報と必要なスコープを確認します。

## 3) ライフサイクルの順序を確認して下さい

1. SDK のコンテキストを初期化します。
2. チャンネルサービスを取得し、アクションの前にリスナー/委任者を登録します。
3. 必要な場所を認証/ログイン
4. チャンネルUIの起動/フェッチとエンゲージメントステータス遷移処理

## 4)イベント・ステータス処理の確認

- ステートを`engagementId`で追跡します。単一のエンゲージメントを想定しません。
- ドラフト/チャットワークフローの状態を失うことなく、コンテキストスイッチイベントを処理します。
- アクティブエンゲージメントごとにサービス/チャネル状態を分離します。

## 5) クリーンアップの確認+アップグレードの姿勢

- エンドチャネルセッションとリリースサービスリソースをクリーンに。
- iOS の統合のためのアプリのライフサイクルコールバックを転送します。
- アップグレード前に名前変更/廃止されたメソッドのリリースノートを再チェックします。

## 6) 速い調査

- エンゲージメントコンテキスト/ステータス API は、有効な値を返します。
- スタート/エンドフローは、ターゲットチャネルのエンドツーエンドで動作します。
- ストール状態のないスイッチ/エンドイベントでリスナーコールバックス火を消します。

## 7) 速い決定の木

- UI は、未開かず、`entryId`/`apiKey` または欠落しない init/listener のシーケンスを解除しません。
- 未登録のイベント→リスナーが遅すぎるか、予期しないで退会した。
- 再結合/再開は、コールバックやディープリンク/スキームの設定ミスマッチをライフサイクルに失敗します。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/contact-center/android/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

### リポジトリの未加工ドキュメント

- `raw-docs/developers.zoom.us/docs/contact-center/android/`
- `raw-docs/marketplacefront.zoom.us/sdk/contact/android/`

---

<details>
<summary>原文を開く</summary>

````text
# Contact Center Android 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- SDK/API names can drift by version; validate current names against docs/raw-docs before release.

## 1) Confirm Integration Surface

- Confirm channel target and integration mode for Android.
- Contact Center app path and web embed path have different lifecycle rules.
- For mobile SDKs, verify native service lifecycle and listener registration order.

## 2) Confirm Required Credentials

- `entryId` for chat/video/ZVA entry points.
- `apiKey` for scheduled callback and campaign/tag use cases.
- If in-client app behavior is needed, verify Zoom App credentials and required scopes.

## 3) Confirm Lifecycle Order

1. Initialize SDK context early.
2. Get channel service and register listeners/delegates before actions.
3. Authenticate/login where required.
4. Start/fetch channel UI and handle engagement status transitions.

## 4) Confirm Event/State Handling

- Track state by `engagementId`; do not assume single engagement forever.
- Handle context-switch events without losing draft/chat workflow state.
- Keep service/channel state isolated per active engagement.

## 5) Confirm Cleanup + Upgrade Posture

- End channel session and release service resources cleanly.
- Forward app lifecycle callbacks for iOS integrations.
- Re-check release notes for renamed/deprecated methods before upgrades.

## 6) Quick Probes

- Engagement context/status APIs return valid values.
- Start/end flow works once end-to-end for target channel.
- Listener callbacks fire on switch/end events without stale state.

## 7) Fast Decision Tree

- UI does not open -> invalid `entryId`/`apiKey` or missing init/listener sequence.
- Events missing -> listener registered too late or detached unexpectedly.
- Rejoin/resume fails -> lifecycle callbacks or deep-link/scheme config mismatch.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/contact-center/android/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html

### Raw docs in repo

- `raw-docs/developers.zoom.us/docs/contact-center/android/`
- `raw-docs/marketplacefront.zoom.us/sdk/contact/android/`
````

</details>
