# Androidのライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/concepts/lifecycle-workflow.md`

# Androidのライフサイクルワークフロー

``````text
flowchart TD
  A[Fetch token from backend] --> B[Initialize Video SDK]
  B --> C[Join session]
  C --> D[Bind event listeners]
  D --> E[Start local media]
  E --> F[Handle remote user/media events]
  F --> G[Leave session]
  G --> H[Cleanup listeners and media]
``````

## 操作シーケンス

1. アプリのauthコンテキストを使用してバックエンドからトークンをリクエストします。
2. SDK の初期化とコアリスナーの登録
3. セッション名/トピック、表示名、トークンでセッションに参加してください。
4. ローカルカメラ/マイクを成功させた後だけ起動します。
5. でき事が媒体の状態の変更を示すとき遠隔ユーザーをレンダリングして下さい。
6. 退去・切断、リスナーの退会、リソースの解放

---

<details>
<summary>原文を開く</summary>

````text
# Android Lifecycle Workflow

```mermaid
flowchart TD
  A[Fetch token from backend] --> B[Initialize Video SDK]
  B --> C[Join session]
  C --> D[Bind event listeners]
  D --> E[Start local media]
  E --> F[Handle remote user/media events]
  F --> G[Leave session]
  G --> H[Cleanup listeners and media]
```

## Operational sequence

1. Request token from backend using app auth context.
2. Initialize SDK and register core listeners.
3. Join session with session name/topic, display name, and token.
4. Start local camera/mic only after successful join.
5. Render remote users when events indicate media state changes.
6. On leave/disconnect, unsubscribe listeners and release resources.
````

</details>
