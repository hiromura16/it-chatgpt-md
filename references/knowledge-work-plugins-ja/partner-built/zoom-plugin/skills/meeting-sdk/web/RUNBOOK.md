# 会議SDK Web 5分プリフライトのランブック

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/RUNBOOK.md`

# 会議SDK Web 5分プリフライトのランブック

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- SDK/API 名は、バージョンでドリフトできます。リリース前に、docs/raw-docs に対して現在の名前を検証します。

## 1) 統合の表面を確認して下さい

- これをWeb用の会議SDK埋め込まれたパス(REST `join_url`のみ)で確認します。
- デフォルト/フルUIを最初に選択し、安定したjoin/startの後で習慣UIに動かして下さい。
- Wrapper プラットフォーム(Web/React Native/Electron)では、追加のランタイムとブリッジチェックが必要です。

## 2) 必須資格情報の確認

- SDKアプリの認証情報(クライアントID/Secret)をミーティングします。
- バックエンド生成されたミーティングSDKの署名/JWT。
- ミーティング識別子(`meetingNumber`、パスワード)とZAK(ZAK)は、必要に応じてホストの開始フローをフローします。

## 3) ライフサイクルの順序を確認して下さい

1. SDK の初期化とイベントハンドラの登録
2. SDKセッション/トークン認証
3. 参加または開始する ミーティング/ウェビナー ロール適切な資格情報.
4. ミーティングイベントやネットワーク/メディアの状態の更新を処理します。

## 4)イベント・ステータス処理の確認

- 会議/セッション状態の変更を参加者のアイデンティティと役割に関連付けます。
- ハンドルは、明示的に再接続/待たせ室遷移を処理します。
- 重複操作を避けるために callback/promise/event ハンドラを意図的に保持します。

## 5) クリーンアップの確認+アップグレードの姿勢

- 会議を離れ、SDKリソースをクリーンにリリースします。
- コンポーネント/アプリの涙時にリスナー/サブスクリプションを削除します。
- リリース更新前に四半期バージョンの強制ウィンドウを再確認してください。

## 6) 速い調査

- 参加/スタートの試みの前に、Init/auth が成功しました。
- スタンドル状態なしでターゲットプラットフォームで一度にフローを結合/起動します。
- コアメディアコントロール( audio/video/share)は、期待するイベントに応答します。

## 7) 速い決定の木

- 401/signature エラー → 署名クレーム/タイムスキュー/アプリの認証ミスマッチを返し。
- UI の読み込みができませんが、-> 間違った role/ZAK/password フィールドまたは無効なミーティングデータに参加することはできません。
- ランダムイベントの動作→リスナーは複数の回を取り付けたり、初期に離脱したりします。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/meeting-sdk/web/
- https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html

### リポジトリの未加工ドキュメント

- `raw-docs/developers.zoom.us/docs/meeting-sdk/web/`
- `raw-docs/marketplacefront.zoom.us/sdk/meeting-sdk/web/client-view/`
- `raw-docs/marketplacefront.zoom.us/sdk/meeting-sdk/web/component-view/`

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK Web 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- SDK/API names can drift by version; validate current names against docs/raw-docs before release.

## 1) Confirm Integration Surface

- Confirm this is a Meeting SDK embed path for Web (not REST `join_url` only).
- Choose default/full UI first, then move to custom UI after stable join/start.
- Wrapper platforms (Web/React Native/Electron) require extra runtime and bridge checks.

## 2) Confirm Required Credentials

- Meeting SDK app credentials (Client ID/Secret).
- Backend-generated Meeting SDK signature/JWT.
- Meeting identifiers (`meetingNumber`, password) and ZAK for host start flows when needed.

## 3) Confirm Lifecycle Order

1. Initialize SDK and register event handlers.
2. Authenticate SDK session/token.
3. Join or start meeting/webinar with role-appropriate credentials.
4. Handle in-meeting events and network/media state updates.

## 4) Confirm Event/State Handling

- Correlate meeting/session state changes with participant identity and role.
- Handle reconnect/waiting-room transitions explicitly.
- Keep callback/promise/event handlers idempotent to avoid duplicate actions.

## 5) Confirm Cleanup + Upgrade Posture

- Leave meeting and release SDK resources cleanly.
- Remove listeners/subscriptions during component/app teardown.
- Re-check quarterly version enforcement windows before release updates.

## 6) Quick Probes

- Init/auth succeeds before join/start attempt.
- Join/start flow completes once on target platform without stale state.
- Core media controls (audio/video/share) respond to expected events.

## 7) Fast Decision Tree

- 401/signature errors -> backend signature claims/time skew/app credentials mismatch.
- UI loads but cannot join -> wrong role/ZAK/password field or invalid meeting data.
- Random event behavior -> listeners attached multiple times or detached too early.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/meeting-sdk/web/
- https://marketplacefront.zoom.us/sdk/meeting/web/index.html
- https://marketplacefront.zoom.us/sdk/meeting/web/components/index.html

### Raw docs in repo

- `raw-docs/developers.zoom.us/docs/meeting-sdk/web/`
- `raw-docs/marketplacefront.zoom.us/sdk/meeting-sdk/web/client-view/`
- `raw-docs/marketplacefront.zoom.us/sdk/meeting-sdk/web/component-view/`
````

</details>
