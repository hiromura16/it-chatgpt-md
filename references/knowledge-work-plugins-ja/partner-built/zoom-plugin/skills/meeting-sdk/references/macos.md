# SDK(macOS)のミーティングポイント

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/macos.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/macos.md`

# SDK(macOS)のミーティングポイント

macOS Meeting SDK の質問に対する安定したポインタ。

詳細はこちら:
- [../macos/SKILL.md](../macos/SKILL.ja.md)

一般的な質問パターン:
- デフォルトのUIとカスタムUIを選択するにはどうすればよいですか?
- ホスト権限で起動/joinフローを処理する方法は?
- どのサービス/コントローラの委任者は最初に登録されなければなりませんか。

実用的な指導:
- デフォルト UI のデフォルトは、カスタム UI の前にパスを結合します。
- ホストアクションの前に、auth/signatureとロールアライメントを確認します。
- API の検出とアップグレードのドリフトチェックには [../macos/references/macos-reference-map.md](../macos/references/macos-reference-map.md) を使用します。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK (macOS) Pointers

Stable pointer for macOS Meeting SDK questions.

Start here:
- [../macos/SKILL.md](../macos/SKILL.md)

Common question patterns:
- How do I choose default UI vs custom UI?
- How do I handle start/join flows with host privileges?
- Which service/controller delegates must be registered first?

Practical guidance:
- Validate default UI join path before custom UI.
- Confirm auth/signature and role alignment before host actions.
- Use [../macos/references/macos-reference-map.md](../macos/references/macos-reference-map.md) for API discovery and upgrade drift checks.
````

</details>
