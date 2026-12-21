# ユニティ建築コンセプト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/concepts/architecture.md`

# ユニティ建築コンセプト

``````text
flowchart LR
  Scene[Unity Scene + UI] --> SessionMgr[Session Manager Script]
  SessionMgr --> Wrapper[Zoom Video SDK Unity Wrapper]
  SessionMgr --> TokenAPI[Token API]
  TokenAPI --> Signer[Server JWT Signer]
  Wrapper --> Events[SDK Event Callbacks]
  Events --> SessionMgr
  SessionMgr --> Scene
``````

## 設計指導

- セッションマネージャーの抽象化を後押しして、ラップパーの呼び出しを続けます。
- SDK コールバックを明示的な Unity ステートの更新に変換します。
- Unityクライアントの直接認証ロジックを避けます。

---

<details>
<summary>原文を開く</summary>

````text
# Unity Architecture Concept

```mermaid
flowchart LR
  Scene[Unity Scene + UI] --> SessionMgr[Session Manager Script]
  SessionMgr --> Wrapper[Zoom Video SDK Unity Wrapper]
  SessionMgr --> TokenAPI[Token API]
  TokenAPI --> Signer[Server JWT Signer]
  Wrapper --> Events[SDK Event Callbacks]
  Events --> SessionMgr
  SessionMgr --> Scene
```

## Design guidance

- Keep wrapper calls behind one Session Manager abstraction.
- Convert SDK callbacks into explicit Unity state updates.
- Avoid direct credential logic in Unity client.
````

</details>
