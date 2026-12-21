# よくあるエラー

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/troubleshooting/common-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/troubleshooting/common-errors.md`

# よくあるエラー

完全なエラー参照については、 [../references/oauth-errors.md](../references/oauth-errors.md) を参照してください。

一般的な OAuth エラーコード: 4700-4741

特定のエラーの詳細については、エラー参照のドキュメントを参照してください。

## 高頻度エンドポイントの間違い

- ユーザーの同意のために`https://zoom.us/oauth/authorize`を使用します。
- トークン交換には、 `https://zoom.us/oauth/token` を使用します。
- トークンが HTML または 404 を返す場合、呼び出していないことを確認してください。 `/oauth/token` .

---

<details>
<summary>原文を開く</summary>

````text
# Common Errors

See [../references/oauth-errors.md](../references/oauth-errors.md) for complete error reference.

Common OAuth error codes: 4700-4741

For specific error details, consult the error reference documentation.

## High-Frequency Endpoint Mistake

- Use `https://zoom.us/oauth/authorize` for user consent.
- Use `https://zoom.us/oauth/token` for token exchange.
- If token calls return HTML or 404, check that you are not calling `/oauth/token`.
````

</details>
