# レート制限

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/rate-limits.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/rate-limits.md`

# レート制限

レート制限はエンドポイントとアカウントによって異なります。スロットルをつけた場合:

- 指数関数的なバックオフでレトリーを追加
- 可能なバッチワーク
- リストエンドポイントを繰り返し呼び出しないようにします(キャッシュ結果)

---

<details>
<summary>原文を開く</summary>

````text
# Rate Limits

Rate limits vary by endpoint and account. If you get throttled:

- add retries with exponential backoff
- batch work where possible
- avoid calling list endpoints repeatedly (cache results)

````

</details>
