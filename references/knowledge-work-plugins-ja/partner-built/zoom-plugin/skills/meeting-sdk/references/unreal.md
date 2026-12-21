# ミーティングSDK(非現実)ポインター

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/unreal.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/unreal.md`

# ミーティングSDK(非現実)ポインター

非現実的な会議SDKのラッパーの質問のための安定したポインター。

詳細はこちら:
- [../unreal/SKILL.md](../unreal/SKILL.ja.md)

一般的な質問パターン:
- C++ラッパーとBlueprintラッパーで使用できる方法は?
- なぜ、ラッパーの動作はネイティブプラットフォームSDKドキュメントとは異なるのですか?
- Unreal Engineバージョンとラッパーバージョンの互換性を検証するにはどうすればよいですか?

実用的な指導:
- 最初に、ラッパーのドキュメントをラッパーの動作ソースとして扱います。
- それから、wrapperのノートのパーティーを示すネイティブミーティングSDK参照に対するベースセマティクスをクロスチェックします。
- 既知の矛盾とリスクを遅らせるために [../unreal/references/versioning-and-compatibility.md](../unreal/references/versioning-and-compatibility.md) を使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK (Unreal) Pointers

Stable pointer for Unreal Meeting SDK wrapper questions.

Start here:
- [../unreal/SKILL.md](../unreal/SKILL.md)

Common question patterns:
- Which methods are available in C++ wrapper vs Blueprint wrapper?
- Why does wrapper behavior differ from native platform SDK docs?
- How do I validate wrapper version compatibility with Unreal Engine version?

Practical guidance:
- Treat wrapper docs as wrapper behavior source of truth first.
- Then cross-check base semantics against native Meeting SDK reference where wrapper notes indicate parity.
- Use [../unreal/references/versioning-and-compatibility.md](../unreal/references/versioning-and-compatibility.md) for known contradictions and lag risks.
````

</details>
