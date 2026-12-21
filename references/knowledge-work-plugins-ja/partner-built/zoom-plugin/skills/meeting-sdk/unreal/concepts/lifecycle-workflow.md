# 未実のライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/unreal/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/unreal/concepts/lifecycle-workflow.md`

# 未実のライフサイクルワークフロー

## コアシーケンス

1. Unrealプロジェクト起動時にプラグイン/wrapper 初期化
2. SDK init + auth シーケンス(JWT/signature path)
3. フローの開始/起動
4. ラップパーイベントインターフェイスによるイベントの処理
5. クリーンアップとセッション/リソースリリース。

## Wrapper 特異リスク

- C++ラッパーとBlueprintラッパーの異なる方法の可用性。
- 一部のラッパーメソッドは、Vsnative SDK メソッドの動作を変更または新しく導入されます。

---

<details>
<summary>原文を開く</summary>

````text
# Unreal Lifecycle Workflow

## Core Sequence

1. Plugin/wrapper initialization in Unreal project startup.
2. SDK init + auth sequence (JWT/signature path).
3. Join/start flow.
4. In-meeting event handling through wrapper event interfaces.
5. Cleanup and session/resource release.

## Wrapper-Specific Risk

- Method availability differs between C++ wrapper and Blueprint wrapper.
- Some wrapper methods are modified or newly introduced vs native SDK method behavior.
````

</details>
