# macOSアーキテクチャコンセプト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/concepts/architecture.md`

# macOSアーキテクチャコンセプト

``````text
flowchart LR
  UI[AppKit/SwiftUI Views] --> Coord[Session Coordinator]
  Coord --> SDK[Zoom Video SDK macOS]
  Coord --> TokenAPI[Token API]
  SDK --> Events[Delegate/Event Stream]
  Events --> Coord
  Coord --> Render[View/Window Render State]
``````

## 設計指導

- コーディネーター/サービス境界でSDKアクセスを一元化します。
- トランスポート/セッション状態から独立したレンダー状態。
- 参加、シェアを扱い、明示的な移行として残します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Architecture Concept

```mermaid
flowchart LR
  UI[AppKit/SwiftUI Views] --> Coord[Session Coordinator]
  Coord --> SDK[Zoom Video SDK macOS]
  Coord --> TokenAPI[Token API]
  SDK --> Events[Delegate/Event Stream]
  Events --> Coord
  Coord --> Render[View/Window Render State]
```

## Design guidance

- Centralize SDK access in a coordinator/service boundary.
- Separate render state from transport/session state.
- Treat join, share, and leave as explicit transitions.
````

</details>
