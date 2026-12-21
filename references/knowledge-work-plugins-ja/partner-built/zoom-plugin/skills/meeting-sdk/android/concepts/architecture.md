# アンドロイドアーキテクチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/concepts/architecture.md`

# アンドロイドアーキテクチャ

## 層モデル

- アプリUIレイヤー(Activity/Fragment/Composeラッパー)。
- 会議オーケストレーションレイヤー( init/auth/join/start ステートマシン)
- SDKファサードレイヤー( `mobilertc.aar` インターフェイスとコントローラー)
- バックエンド署名サービス(ショートライブシグネチャ/JWT発行)

## 参照の流れ

``````text
アンドロイドUI -> アプリミーティングサービス → バックエンドシグネチャAPI → Zoom会議SDK
      ^                    |                    |                   |
      |                    v                    v                   v
  ユーザーアクションセッション ステートストア トークン/ロール ポリシー ミーティングコールバック
``````

## なぜこの分割

- SDK の秘密サーバー側をキープします。
- UI が、auth/security ロジックを所有しないようにします。
- 決定的な再試行ポリシーを結合/スタート失敗に有効にします。

---

<details>
<summary>原文を開く</summary>

````text
# Android Architecture

## Layer Model

- App UI layer (Activity/Fragment/Compose wrapper).
- Meeting orchestration layer (init/auth/join/start state machine).
- SDK facade layer (`mobilertc.aar` interfaces and controllers).
- Backend signing service (short-lived signature/JWT issuance).

## Reference Flow

```text
Android UI -> App Meeting Service -> Backend Signature API -> Zoom Meeting SDK
      ^                    |                    |                   |
      |                    v                    v                   v
  User actions       Session state store   Token/role policy   Meeting callbacks
```

## Why this split

- Keeps SDK secret server-side.
- Prevents UI from owning auth/security logic.
- Enables deterministic retry policy on join/start failures.
````

</details>
