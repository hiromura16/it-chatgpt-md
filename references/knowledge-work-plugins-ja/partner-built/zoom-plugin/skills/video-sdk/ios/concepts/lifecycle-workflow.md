# iOS のライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/concepts/lifecycle-workflow.md`

# iOS のライフサイクルワークフロー

``````text
flowchart TD
  A[Request token] --> B[SDK init]
  B --> C[Register delegates]
  C --> D[Join session]
  D --> E[Start/stop local media]
  E --> F[Render remote state from events]
  F --> G[Leave and cleanup]
``````

## 操作シーケンス

1. バックエンドからトークンをリクエストする。
2. ビデオSDKを初期化し、委任状を添付します。
3. セッション名/トピックとセッションに参加し、名前を表示してください。
4. 成功コールバックに参加した後、ローカルメディアを起動します。
5. 参加者とメディアコールバックを真理の源泉として扱います。
6. 終了時にデリゲートとセッションリソースをクリーンアップします。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Lifecycle Workflow

```mermaid
flowchart TD
  A[Request token] --> B[SDK init]
  B --> C[Register delegates]
  C --> D[Join session]
  D --> E[Start/stop local media]
  E --> F[Render remote state from events]
  F --> G[Leave and cleanup]
```

## Operational sequence

1. Request token from backend.
2. Initialize Video SDK and attach delegates.
3. Join session with session name/topic and display name.
4. Start local media after join success callback.
5. Handle participant and media callbacks as the source of truth.
6. Cleanup delegates and session resources on exit.
````

</details>
