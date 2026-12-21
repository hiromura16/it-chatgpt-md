# アーキテクチャ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/unreal/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/unreal/concepts/architecture.md`

# アーキテクチャ

## 層モデル

- Unrealのゲーム/アプリレイヤー(C++とBlueprintのグラフ)。
- Unrealのラッパー層(Blueprint/C++のための方法適応)。
- コアミーティングSDKレイヤー(ネイティブ行動ベースライン)
- バックエンドのシグネチャ/トークンサービス。

## 参照の流れ

``````text
Unreal Gameplay/UI -> Unreal Wrapper -> ミーティングSDKコア → Zoomサービス
       ^                 |                 |                  |
       |                 v                 v                  v
   プレイヤーアクション Wrapper イベント ネイティブコールバックミーティング状態
``````

## コンセプト

常に別々に:
- ラップパーの動作(非現実的)、および
- コアSDK動作(ネイティブリファレンスのセマティクス)

---

<details>
<summary>原文を開く</summary>

````text
# Unreal Architecture

## Layer Model

- Unreal game/app layer (C++ and Blueprint graphs).
- Unreal wrapper layer (method adaptation for Blueprint/C++).
- Core Meeting SDK layer (native behavior baseline).
- Backend signature/token service.

## Reference Flow

```text
Unreal Gameplay/UI -> Unreal Wrapper -> Meeting SDK Core -> Zoom services
       ^                 |                 |                  |
       |                 v                 v                  v
   Player actions    Wrapper events    Native callbacks   Meeting state
```

## Key Concept

Always separate:
- wrapper behavior (Unreal-specific), and
- core SDK behavior (native reference semantics).
````

</details>
