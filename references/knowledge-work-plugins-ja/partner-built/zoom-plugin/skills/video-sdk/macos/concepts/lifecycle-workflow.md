# macOS のライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/concepts/lifecycle-workflow.md`

# macOS のライフサイクルワークフロー

``````text
flowchart TD
  A[Fetch token] --> B[Initialize SDK]
  B --> C[Attach delegates]
  C --> D[Join session]
  D --> E[Start camera/mic/share]
  E --> F[Process participant and media events]
  F --> G[Leave session]
  G --> H[Cleanup windows and SDK resources]
``````

## 操作シーケンス

1. バックエンドからトークンをリクエストする。
2. SDK の初期化と、デレゲート/エベントブリッジの廃止
3. ユーザ ID でセッションに参加してください。
4. 参加確認後、メディアをスタート。
5. リモート参加者/メディアの更新とライフサイクルの表示を処理します。
6. 退去時にメディアやリソースのリリースを中止します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Lifecycle Workflow

```mermaid
flowchart TD
  A[Fetch token] --> B[Initialize SDK]
  B --> C[Attach delegates]
  C --> D[Join session]
  D --> E[Start camera/mic/share]
  E --> F[Process participant and media events]
  F --> G[Leave session]
  G --> H[Cleanup windows and SDK resources]
```

## Operational sequence

1. Request token from backend.
2. Initialize SDK and delegate/event bridge.
3. Join session with user identity.
4. Start media after join confirmation.
5. Handle remote participant/media updates and view lifecycle.
6. Stop media and release resources on leave.
````

</details>
