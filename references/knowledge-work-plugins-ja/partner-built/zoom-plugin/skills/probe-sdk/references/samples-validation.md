# プローブSDKサンプル検証とドリフトノート

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/references/samples-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/references/samples-validation.md`

# プローブSDKサンプル検証とドリフトノート

検証済みサンプル:
- `zoom/probesdk-web`

## ライフサイクルと建築パターンの確認

- `Prober` 段階的な診断によって続く初期化。
- ターゲットチェック(`diagnoseAudio`、`diagnoseVideo`)と包括的なネットワークプローブ( `startToDiagnose`)間の明示的な分離。
- ライフサイクルのクリーンアップとストリームは、ページ動作を安定させるために不可欠です。

## 矛盾と漂流インジケータ

- Docスニペットドリフト:
- 一部のドキュメントでは、参照/サンプルが `rendererType` を好むときにビデオオプションキー `type` を使用します。
- レポートの形の漂流:
- Docs show `basicInfo` / `supportedFeatures` READMEのサンプルも参照として、 `basicInfoEntries` / `featureEntries` .
- タイムアウト例の分散:
- Docs と サンプルはコードスニペットのデフォルトでは異なる `connectTimeout` を表示します。

## おすすめ商品

- 診断レポート分野にアダプターレイヤーを使用します。
- 共有ユーティリティをアプリ内で使用することでレンダーオプションを正規化します。
- ブラウザの行列を独自のQA文書に保管し、四半期ごとに更新してください。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Sample Validation and Drift Notes

Validated sample:
- `zoom/probesdk-web`

## Lifecycle and Architecture Patterns Confirmed

- `Prober` initialization followed by staged diagnostics.
- Explicit separation between targeted checks (`diagnoseAudio`, `diagnoseVideo`) and comprehensive network probe (`startToDiagnose`).
- Cleanup and stream lifecycle methods are critical for stable page behavior.

## Contradictions and Drift Indicators

- Doc snippet drift:
- Some docs use video options key `type` while reference/sample prefer `rendererType`.
- Report shape drift:
- Docs show `basicInfo`/`supportedFeatures` whereas sample README also references `basicInfoEntries`/`featureEntries`.
- Timeout example variance:
- Docs and sample show different `connectTimeout` defaults in code snippets.

## Recommendations

- Use adapter layer for diagnostic report fields.
- Normalize renderer options through a shared utility in your app.
- Keep browser matrix in your own QA docs and update quarterly.
````

</details>
