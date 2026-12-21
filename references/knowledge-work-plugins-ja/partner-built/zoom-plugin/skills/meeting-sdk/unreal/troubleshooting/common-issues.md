# 未実の共通問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/unreal/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/unreal/troubleshooting/common-issues.md`

# 未実の共通問題

## 1. Wrapper メソッドの不一致

- C++ラッパー、Blueprintラッパー、または両方でメソッドが使用可能かどうかを確認してください。
- 変更/変更されたブループリントノードの署名を検証します。

## 2. 期待に合わない行動を結合/開始する

- ラップパーのドキュメントとベースSDKのセマティクスを比較します。
- トークン/署名の有効性およびロールアライメントを検証します。

## 3. 版の不一致問題

- パッケージでUnrealエンジンバージョンの互換性を確認してください。
- ラップパーパッケージバージョンとドキュメントを同じリリースファミリーから確認します。

## 4. 包装の矛盾

- changelog/reference が矛盾していると、ランタイムの動作を信頼し、ラッパー ドキュメント + 制御されたテスト行列を検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Unreal Common Issues

## 1. Wrapper method mismatch

- Check whether method is available in C++ wrapper, Blueprint wrapper, or both.
- Validate renamed/modified Blueprint node signatures.

## 2. Join/start behavior not matching expectations

- Compare wrapper docs and base SDK semantics.
- Verify token/signature validity and role alignment.

## 3. Version mismatch issues

- Confirm Unreal engine version compatibility with package.
- Verify wrapper package version and docs are from same release family.

## 4. Packaging contradictions

- If changelog/reference links look inconsistent, trust runtime behavior + validated wrapper docs + controlled test matrix.
````

</details>
