# 予期しないと矛盾

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/deprecated-and-contradictions.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/deprecated-and-contradictions.md`

# 予期しないと矛盾

新しくクロールされたドキュメント/環境とローカルパッケージのアーカイブから観察:

## 1. プロンプト参照は欠落/無効化されました

- 入力プロンプトが`reference: o`でした。
- 効果的なFlutterリファレンスソースは、docsリンクから発見され、 `sdk/custom/flutter/index.html`からクロールしました。

## 2. パッケージアーカイブのメタデータミスマッチ

- ファイル名のアーカイブは `2.4.0` を表します。
- `pubspec.yaml` および変更ログの内容は `2.3.10` 参照を表示します。

アクション: アーカイブのネーミングとパッケージメタデータを独立して処理する。ロールアウト前の実際のパッケージバージョンフィールドを確認します。

## 3. 文書/パッケージの年齢の漂流の表示器

- 一部のドキュメントでは、パッケージのバージョンとセットアップパターンを記述して、現在のラッパーを遅延させる場合があります。
- API リファレンスは非常に大きく、非常にバージョン感度が高い(ヘルパー、列挙、エラー)です。

アクション: ピンテストされたバージョンと内部の互換性行列を維持します。

## 4. クロールの完全性ノート

- 参照は、非常に大きなセットの中で1つのページレベルのエラーで完了しました。
- 特定のシンボルが見つからない場合は、対象のリクルールを欠落ページに使用する。

---

<details>
<summary>原文を開く</summary>

````text
# Deprecated and Contradictions

Observed from freshly crawled docs/reference plus local package archive:

## 1. Prompt reference was missing/invalid

- Input prompt had `reference: o`.
- Effective Flutter reference source was discovered from docs links and crawled from `sdk/custom/flutter/index.html`.

## 2. Version metadata mismatch in package archive

- Archive filename indicates `2.4.0`.
- `pubspec.yaml` and changelog content show `2.3.10` references.

Action: treat archive naming and package metadata independently; verify actual package version fields before rollout.

## 3. Docs/package age drift indicators

- Some docs mention package versions and setup patterns that may lag current wrappers.
- API reference is very large and highly version-sensitive (helpers, enums, errors).

Action: pin tested versions and maintain an internal compatibility matrix.

## 4. Crawl completeness note

- Reference crawl completed with one page-level error among a very large set.
- Use targeted recrawl for missing pages if a specific symbol cannot be found.
````

</details>
