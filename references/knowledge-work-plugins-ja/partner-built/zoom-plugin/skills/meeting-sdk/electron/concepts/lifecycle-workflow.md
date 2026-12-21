# ライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/lifecycle-workflow.md`

# ライフサイクルワークフロー

推奨ランタイムシーケンス(Electron Meeting SDK)の統合:

1. SDK のラッパーを初期化 ( `zoom_sdk` レベル init)。
2. auth サービスでSDK JWT を認証します。
3. ミーティングパラメータと設定コントローラーの設定を行います。
4. ミーティングサービスを通じて会議に参加または開始する。
5. バイナリーミーティングコントローラー/イベント(オーディオ、ビデオ、参加者、チャット、共有)。
6. 任意未加工データおよび高度モジュール。
7. 会議を離れ、SDKリソースをクリーンにリリースします。

## シーケンス図

``````text
電子アプリ
  -> initSDK(インシットSDK)
  -> authWithJwt(ユス)
  -> ミーティングサービスの作成・更新
  -> JoinMeeting/startMeeting に参加
  -> コールバックの購読
  -> コントローラのアクションを適用
  -> 退去メット
  -> クリーンアップ
``````

## 注文が重要である理由

- 成功するauthまたは参加前のコントローラー操作は通常失敗するか、またはノーオプトしません。
- 参加可能場所に参加する前に設定を適用する必要があります。
- クリーンアップは、アプリの再起動時にストール状態とコールバック漏れを防ぎます。

---

<details>
<summary>原文を開く</summary>

````text
# Lifecycle Workflow

Recommended runtime sequence for Electron Meeting SDK integrations:

1. Initialize SDK wrapper (`zoom_sdk` level init).
2. Authenticate with SDK JWT through auth service.
3. Configure meeting parameters and settings controllers.
4. Join or start meeting through meeting service.
5. Bind meeting controllers/events (audio, video, participants, chat, share).
6. Optional raw data and advanced modules.
7. Leave meeting and release SDK resources cleanly.

## Sequence Diagram

```text
Electron App
  -> initSDK
  -> authWithJwt
  -> create/get meeting service
  -> joinMeeting/startMeeting
  -> subscribe callbacks
  -> apply controller actions
  -> leaveMeeting
  -> cleanup
```

## Why this order matters

- Controller operations before successful auth or join usually fail or no-op.
- Settings should be applied before meeting join where possible.
- Cleanup prevents stale state and callback leaks on app relaunch.
````

</details>
