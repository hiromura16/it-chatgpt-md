# 予期しないと矛盾

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/deprecated-and-contradictions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/deprecated-and-contradictions.md`

# 予期しないと矛盾

乱雑な文書/参照およびローカルパッケージの分析から観察される:

## 1. 事例に不整合性を浪費する

- 一部のサンプル/ドキュメントは `username` を使用します。現在の型ラップパーは頻繁に使用します。 `userName` .
- アクション: インストールされたラッパーバージョンの正確なタイプ定義に正規化します。

## 2. READMEの重複/品質の問題

- パッケージ README には、重複した `videoOptions` ブロックを結合例に含める。
- アクション: 組み込み時に README のスニペットを上回る、型付き API 参照を信頼します。

## 3. 参照の非推奨のアノテーションのヘルパーの表面

- 注釈ヘルパー型/クラスページ上の参照マーク非推奨信号をクロール。
- アクション: 注釈ヘルパー API をバージョンに敏感に扱い、新しい機能導入前の現在のサポートを検証します。

## 4. \「サポートされていない\」のメモは共有ドキュメントで

- クロイルされた React ネイティブ共有のドキュメントには、共有パス/フィーチャ用の明示的なサポートされていない洞窟が含まれます。
- アクション: 実行時機能チェックとフォールバックUIによるゲート共有機能。

## 5. 大きいAPIの表面の漂流の危険

- React Native リファレンスには、リリースを上回る多くの helpers/enums/types が含まれています。
- アクション: ピンバージョンとアプリレベルのアダプター境界をヘルパー/event API の周りに保持します。

## 6. 外的なクイックスタートの検証の制約

- リモートクイックスタート認証を直接受け止めることで、DNS/network環境の制限が失敗します。
- アクション:ローカルパッケージを優先+クロールしたドキュメント/環境をベースラインとして優先し、ネットワークが利用可能なときにクイックスタートを検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Deprecated and Contradictions

Observed from crawled docs/reference and local package analysis:

## 1. Naming inconsistency in examples

- Some samples/docs use `username`; current typed wrappers often use `userName`.
- Action: normalize to the exact type definitions of the installed wrapper version.

## 2. README duplication/quality issues

- Package README includes duplicated `videoOptions` block in join example.
- Action: trust typed API references over README snippets when inconsistent.

## 3. Deprecated annotation helper surface in reference

- Crawled reference marks deprecation signals on annotation helper type/class pages.
- Action: treat annotation helper APIs as version-sensitive and verify current support before new feature adoption.

## 4. \"Not supported\" notes in share docs

- Crawled React Native share docs include explicit not-supported caveats for some share paths/features.
- Action: gate share features by runtime capability checks and fallback UI.

## 5. Large API surface drift risk

- React Native reference includes many helpers/enums/types that evolve over releases.
- Action: pin versions and keep app-level adapter boundaries around helper/event APIs.

## 6. External quickstart verification constraint

- Direct remote quickstart verification can fail in restricted DNS/network environments.
- Action: prioritize local package + crawled docs/reference as baseline and verify quickstart when network is available.
````

</details>
