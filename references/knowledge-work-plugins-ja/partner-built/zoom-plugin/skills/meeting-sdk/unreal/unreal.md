# SDK非現実ガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/unreal/unreal.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/unreal/unreal.md`

# SDK非現実ガイド

## 範囲

C++とBlueprintの露出を併用したUnreal Engine Meeting SDK wrapperの統合。

## 検証スナップショット

- Docs のカバレッジには、 get-started,integr, PKCE auth, error code, and reference Landing が含まれます。
- APIリファレンスキャプチャは、単体ラッパー参照ページです。
- ローカルパッケージチェック: `zoom-meeting-sdk-unreal-engine-6.1.5-full` ( `UE v5.4.3` ) サンプルプロジェクトで。

## 実践的な指導

1. コーディング前のラッパーバージョンアライメントを検証します。
2. C++ のラッパーメソッドの可用性とBlueprint wrapperの可用性を確認します。
3. ラップパーのドキュメントをマッピングするドキュメントとして扱い、ベースセマティクス用のSDK Windows/nativeリファレンスとのミーティングに対する動作をクロスチェックします。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK Unreal Guide

## Scope

Unreal Engine Meeting SDK wrapper integration with C++ and Blueprint exposure.

## Validation Snapshot

- Docs coverage includes: get-started, integrate, PKCE auth, error codes, and reference landing.
- API reference capture is a single consolidated wrapper reference page.
- Local package checked: `zoom-meeting-sdk-unreal-engine-6.1.5-full` (`UE v5.4.3`) with sample project.

## Practical Guidance

1. Validate wrapper version alignment before coding.
2. Confirm C++ wrapper method availability vs Blueprint wrapper availability.
3. Treat wrapper docs as mapping docs, then cross-check behavior against Meeting SDK Windows/native references for base semantics.
````

</details>
