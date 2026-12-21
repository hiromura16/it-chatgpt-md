# iOSアーキテクチャの概念

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/concepts/architecture.md`

# iOSアーキテクチャの概念

``````text
flowchart LR
  UI[SwiftUI/UIKit] --> Store[Session Store / Coordinator]
  Store --> SDK[Zoom Video SDK iOS]
  Store --> TokenAPI[Token API]
  TokenAPI --> Signer[Server JWT Signer]
  SDK --> Delegates[SDK Delegate Callbacks]
  Delegates --> Store
``````

## 設計指導

- コーディネーター/ストアレイヤーを使用してSDK固有のロジックを分離します。
- 保存する join/start/leave アクション明示的かつシリアル。
- デリゲート主導の国家のみからレンダー参加者タイル。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Architecture Concept

```mermaid
flowchart LR
  UI[SwiftUI/UIKit] --> Store[Session Store / Coordinator]
  Store --> SDK[Zoom Video SDK iOS]
  Store --> TokenAPI[Token API]
  TokenAPI --> Signer[Server JWT Signer]
  SDK --> Delegates[SDK Delegate Callbacks]
  Delegates --> Store
```

## Design guidance

- Use a coordinator/store layer to isolate SDK-specific logic.
- Keep join/start/leave actions explicit and serial.
- Render participant tiles from delegate-driven state only.
````

</details>
