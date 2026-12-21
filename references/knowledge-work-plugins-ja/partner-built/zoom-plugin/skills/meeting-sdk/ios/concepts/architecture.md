# iOS アーキテクチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/concepts/architecture.md`

# iOS アーキテクチャ

## 層モデル

- UIKit/SwiftUIアプリレイヤー
- 会議オーケストレーションレイヤー(ステートマシン+ファンアウトの委任)
- SDK アダプターレイヤー(MobileRTC サービスラッパー)
- バックエンドのシグネチャ/トークンサービス。

## 参照の流れ

``````text
iOS UI -> 会議コーディネーター → バックエンドサインサービス → ミーティングSDK
   ^            |                        |                  |
   |            v                        v                  v
ユーザーインテント ローカルステートストア ロール/トークンポリシー SDK デリゲート/events
``````

## なぜこの分割

- セキュリティに重大なロジックサーバ側をキープします。
- デリゲート/エベントオーダーを安定させます。
- ドリフトをアップすることで、イソレートが容易になります。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Architecture

## Layer Model

- UIKit/SwiftUI app layer.
- Meeting orchestration layer (state machine + delegate fan-out).
- SDK adapter layer (MobileRTC service wrappers).
- Backend signature/token service.

## Reference Flow

```text
iOS UI -> Meeting Coordinator -> Backend Sign Service -> Meeting SDK
   ^            |                        |                  |
   |            v                        v                  v
User intents  Local state store     Role/token policy   SDK delegates/events
```

## Why this split

- Keeps security-critical logic server-side.
- Stabilizes delegate/event ordering.
- Makes upgrade drift easier to isolate.
````

</details>
