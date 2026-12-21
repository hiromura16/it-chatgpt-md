# SDK(Android)のポイント

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/android.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/android.md`

# SDK(Android)のポイント

このページでは、Android Meeting SDK のよくある質問と回答をまとめたリンクを安定的に管理しています。

詳細はこちら:
- [../android/SKILL.md](../android/SKILL.ja.md)

## 共通のフォーラムの質問

- SDKをGradleと統合し、依存関係の競合を解決する方法は?
- カスタムUI(vsデフォルトUI)を実装するにはどうすればよいですか?
- audio/video/raw のデータアクセスを取得するにはどうすればよいですか?

## 実践的な指導

- ミーティングに参加できるかどうかをデフォルトUIで確認します。
- ログと特定のエラーコードを収集します(問題はバージョンまたはパラメータの不一致です)。
- 「無効なシグネチャ」の質問は、`signature-playbook.md` を使用します。
- 利用条件 [../android/references/android-reference-map.md](../android/references/android-reference-map.md) インターフェイスの発見および版の漂流の点検のため。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK (Android) Pointers

This file provides a stable link target for Android Meeting SDK questions.

Start here:
- [../android/SKILL.md](../android/SKILL.md)

## Common Forum Questions

- How do I integrate the SDK with Gradle and resolve dependency conflicts?
- How do I implement custom UI (vs default UI)?
- How do I get audio/video/raw data access?

## Practical Guidance

- Verify you can join a meeting with default UI first.
- Collect logs and the specific error code (many issues are version or parameter mismatches).
- For "Invalid signature" questions: use `signature-playbook.md`.
- Use [../android/references/android-reference-map.md](../android/references/android-reference-map.md) for interface discovery and version drift checks.
````

</details>
