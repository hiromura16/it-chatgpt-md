# ライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/concepts/lifecycle-workflow.md`

# ライフサイクルワークフロー

React ネイティブ ビデオ SDK の統合に推奨されるフロー:

1. プロバイダー/SDK 設定を初期化します。
2. SDKイベントリスナーを登録する
3. バックエンド署名されたJWTトークンを使用してセッションに参加します。
4. ヘルパーによるメディア/フィードを駆動
5. UI/session の状態のイベントコールバックに反応します。
6. セッションを離れ、SDKリソースのクリーンアップ

## 配列

``````text
React ネイティブアプリ
  -> initSdk(インシットスドク)
  -> addListener(EventType...) を追加
  -> JoinSession(joinConfig) に参加
  -> ヘルパー操作
  -> 休暇
  -> クリーンアップ
``````

---

<details>
<summary>原文を開く</summary>

````text
# Lifecycle Workflow

Recommended flow for React Native Video SDK integrations:

1. Initialize provider/SDK config.
2. Register SDK event listeners.
3. Join session using backend-signed JWT token.
4. Drive media/features via helpers.
5. React to event callbacks for UI/session state.
6. Leave session and cleanup SDK resources.

## Sequence

```text
React Native app
  -> initSdk
  -> addListener(EventType...)
  -> joinSession(joinConfig)
  -> helper operations
  -> leaveSession
  -> cleanup
```
````

</details>
