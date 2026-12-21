# ビデオSDKのアンドロイド5分のPrepelight Runbook

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/RUNBOOK.md`

# ビデオSDKのアンドロイド5分のPrepelight Runbook

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- SDK/API 名は、バージョンでドリフトできます。リリース前に、docs/raw-docs に対して現在の名前を検証します。

## 1) 統合の表面を確認して下さい

- これをAndroid用のVideo SDKカスタムセッションフロー(SDKミーティングではなく)で確認します。
- UI/state はセッションイベントによって、セマンティックスとミーティングしない。
- Wrapper プラットフォームでは、JS/native ブリッジの同期チェックが必要です。

## 2) 必須資格情報の確認

- ビデオSDKアプリの認証情報(SDK Key/Secret)は、サーバー側に保存されます。
- バックエンド生成されたセッション JWT トークン。
- セッションフィールド( `sessionName` , `userName` , ロールタイプ)は、参加前に解決しました。

## 3) ライフサイクルの順序を確認して下さい

1. SDKクライアント/コンテキストを初期化し、イベントリスナーを登録します。
2. バックエンドからセッショントークンを生成/取得します。
3. セッションに参加して、メディアストリームを立ち上げましょう。
4. ハンドル participant/media/control アクティブなセッション中のイベント。

## 4)イベント・ステータス処理の確認

- ユーザ/セッションIDでキーをつけて、参加者の状態を保持します。
- 映像、音声、共有ストリームの購読開始と解除に伴う状態遷移を照合する。
- 一流の状態遷移として再接続およびデバイス変更イベントを処理します。

## 5) クリーンアップの確認+アップグレードの姿勢

- セッションを離れ、ヘルパー/クライアントリソースを解放します。
- リスナーを削除して、再結合時にコールバックを重複しないようにします。
- デプロイ更新前にSDKバージョンの互換性を再確認します。

## 6) 速い調査

- トークン発行とフローの結合は、エンドツーエンドで成功します。
- 音声/ビデオの公開サブスクリプションは、予想されるコールバックで完了します。
- リーク/リエントは、漏れたリスナーやストリーム状態なしで動作します。

## 7) 速い決定の木

- すぐに失敗する → 無効/有効期限切れのトークンまたはセッションフィールドの不一致。
- 媒体の状態は- > リスナー結合/順序問題か許可/デバイス問題に立ち往生させます。
- アップデート→ラッパー/ネイティブSDKバージョンの誤ったマッチ後の動作が不在です。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/video-sdk/android/
- https://marketplacefront.zoom.us/sdk/custom/android/index.html

### リポジトリの未加工ドキュメント

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/video-sdk/android/`
- `tools/zoom-crawler/raw-docs/marketplacefront.zoom.us/sdk/video-sdk/android/`

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK Android 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- SDK/API names can drift by version; validate current names against docs/raw-docs before release.

## 1) Confirm Integration Surface

- Confirm this is a Video SDK custom session flow for Android (not Meeting SDK).
- Verify UI/state are driven by session events, not meeting semantics.
- Wrapper platforms require JS/native bridge synchronization checks.

## 2) Confirm Required Credentials

- Video SDK app credentials (SDK Key/Secret) stored server-side.
- Backend-generated session JWT token.
- Session fields (`sessionName`, `userName`, role type) resolved before join.

## 3) Confirm Lifecycle Order

1. Initialize SDK client/context and register event listeners.
2. Generate/fetch session token from backend.
3. Join session and establish media streams.
4. Handle participant/media/control events during active session.

## 4) Confirm Event/State Handling

- Keep participant state keyed by user/session IDs.
- Reconcile subscribe/unsubscribe transitions for video/audio/share streams.
- Treat reconnect and device-change events as first-class state transitions.

## 5) Confirm Cleanup + Upgrade Posture

- Leave/end session and release helper/client resources.
- Remove listeners to avoid duplicate callbacks on rejoin.
- Re-check SDK version compatibility before deployment updates.

## 6) Quick Probes

- Token issuance and join flow succeed once end-to-end.
- Audio/video publish-subscribe operations complete with expected callbacks.
- Leave/rejoin works without leaked listener or stream state.

## 7) Fast Decision Tree

- Join fails immediately -> invalid/expired token or session field mismatch.
- Media state stuck -> listener binding/order issue or permission/device problem.
- Inconsistent behavior after update -> wrapper/native SDK version mismatch.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/video-sdk/android/
- https://marketplacefront.zoom.us/sdk/custom/android/index.html

### Raw docs in repo

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/video-sdk/android/`
- `tools/zoom-crawler/raw-docs/marketplacefront.zoom.us/sdk/video-sdk/android/`
````

</details>
