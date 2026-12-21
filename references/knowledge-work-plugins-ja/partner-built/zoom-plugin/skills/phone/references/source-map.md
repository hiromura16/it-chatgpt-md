# Zoom電話のソースマップ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/source-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/source-map.md`

# Zoom電話のソースマップ

クローンしたドキュメントソース:
- `https://developers.zoom.us/docs/phone/`
- 使用されるCrawlコンフィグ:深さ `10` 、通貨 `10` 、人間の特徴をもつは除外しました。

## 加工ページ

- `call-data.md`
- `call-handling.md`
- `create-app.md`
- `first-app.md`
- `integrate-with-zoom-phone.md`
- `migrate.md`
- `outbound-call.md`
- `outbound-sms.md`
- `smart-embed-guide.md`
- `smart-embed.md`
- `start.md`
- `webhook-migrate.md`

## スキルのドキュメントへのマッピング

- アプリのセットアップ + OAuth -> [../SKILL.md](../SKILL.ja.md) , [環境変数.md](environment-variables.md)
- スマートエンベッドのライフサイクル/イベント-> `examples/smart-embed-postmessage-bridge.md` , `references/smart-embed-event-contract.md`
- コール処理管理者 API → `references/call-handling-patterns.md`
- API/webhook 移行タイムライン → `references/deprecations-and-migrations.md`
- CRMサンプル検証 -> `references/crm-sample-validation.md`

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone Source Map

Crawled docs source:
- `https://developers.zoom.us/docs/phone/`
- Crawl config used: depth `10`, concurrency `10`, Android excluded.

## Processed pages

- `call-data.md`
- `call-handling.md`
- `create-app.md`
- `first-app.md`
- `integrate-with-zoom-phone.md`
- `migrate.md`
- `outbound-call.md`
- `outbound-sms.md`
- `smart-embed-guide.md`
- `smart-embed.md`
- `start.md`
- `webhook-migrate.md`

## Mapping to skill docs

- App setup + OAuth -> [../SKILL.md](../SKILL.md), [environment-variables.md](environment-variables.md)
- Smart Embed lifecycle/events -> `examples/smart-embed-postmessage-bridge.md`, `references/smart-embed-event-contract.md`
- Call handling admin API -> `references/call-handling-patterns.md`
- API/webhook migration timeline -> `references/deprecations-and-migrations.md`
- CRM sample validation -> `references/crm-sample-validation.md`
````

</details>
