# macOSアーキテクチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/concepts/architecture.md`

# macOSアーキテクチャ

## 層モデル

- App シェル(AppKit/Swift UI 統合レイヤー)
- 会議コーディネーター(共同/スタートステートマシン)
- SDKサービス/コントローラレイヤー(ZoomSDKクラス+サービスデリゲート)
- バックエンドの署名/トークンサービス。

## 参照の流れ

``````text
macOSアプリ -> 会議コーディネーター → バックエンドシグネチャーサービス → ミーティングSDK
   ^               |                         |                    |
   |               v                         v                    v
ユーザーアクション ステート+リトライポリシー ロール/トークンポリシー サービス委任
``````

## なぜこの分割

- デスクトップクライアントからセキュリティロジックを分離します。
- コントローラー/デリゲートの発注を明示します。
- アップグレード回帰爆半径を削減します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Architecture

## Layer Model

- App shell (AppKit/Swift UI integration layer).
- Meeting coordinator (join/start state machine).
- SDK service/controller layer (ZoomSDK class + service delegates).
- Backend signing/token service.

## Reference Flow

```text
macOS App -> Meeting Coordinator -> Backend Signature Service -> Meeting SDK
   ^               |                         |                    |
   |               v                         v                    v
User actions   State + retry policy      Role/token policy   Service delegates
```

## Why this split

- Isolates security logic from desktop client.
- Makes controller/delegate ordering explicit.
- Reduces upgrade regression blast radius.
````

</details>
