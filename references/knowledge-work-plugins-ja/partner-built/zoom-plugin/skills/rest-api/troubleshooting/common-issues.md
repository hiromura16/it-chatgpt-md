# 共通課題(REST API)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/troubleshooting/common-issues.md`

# 共通課題(REST API)

これは`common-errors.md`(HTTPコードとZoomエラーコード)を補完します。

## パージネーション

- エンドポイントは `next_page_token` を使用します。
- その他用途 `page_number` + `page_size` .
- 大規模なアカウントでは、常に部分的な結果に対しては、常にコードを守っています。

## トークン有効期限/スコープ

- `Access token is expired` : 新規S2Sトークンをリフレッシュまたはリクエストする。
- `does not contain scopes` : マーケットプレイス内のスコープを追加し、ユーザ(ユーザー OAuth)を再認証します。

## ウェビオック

- Webhooksは、リアルタイムで納品:デザイン用インプラントハンドラーです。
- 署名とハンドルを検証します。 `endpoint.url_validation` .

## もつ

- `common-errors.md`
- `token-scope-playbook.md`

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues (REST API)

This complements `common-errors.md` (HTTP codes and Zoom error codes).

## Pagination

- Some endpoints use `next_page_token`.
- Others use `page_number` + `page_size`.
- For large accounts, always code defensively for partial results.

## Token Expiry / Scopes

- `Access token is expired`: refresh or request a new S2S token.
- `does not contain scopes`: add scopes in Marketplace and re-authorize users (User OAuth).

## Webhooks

- Webhooks are at-least-once delivery: design idempotent handlers.
- Verify signatures and handle `endpoint.url_validation`.

## Also See

- `common-errors.md`
- `token-scope-playbook.md`

````

</details>
