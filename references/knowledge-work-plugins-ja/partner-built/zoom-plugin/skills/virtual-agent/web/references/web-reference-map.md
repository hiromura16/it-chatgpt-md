# Web リファレンスマップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/web/references/web-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/web/references/web-reference-map.md`

# Web リファレンスマップ

## コアドキュメント

- スタート: https://developers.zoom.us/docs/virtual-agent/web/get-started/
- 埋め込まれるチャット: https://developers.zoom.us/docs/virtual-agent/web/chat/
- キャンペーンコントロール: https://developers.zoom.us/docs/virtual-agent/web/campaigns/
- SDKリファレンス: https://developers.zoom.us/docs/virtual-agent/web/reference/

## 運用上の注意

- キャンペーンモードは、中央管理者ルーティングとアプリコードの中央下処理をサポートしています。
- エントリーIDモードは、摩擦を増加させ、選択的である必要があります。
- スクリプトホスト、CSP、環境アライメント()キープ `us01` / `eu01` ) preflight の点検。

---

<details>
<summary>原文を開く</summary>

````text
# Web Reference Map

## Core Docs

- Get started: https://developers.zoom.us/docs/virtual-agent/web/get-started/
- Chat embed: https://developers.zoom.us/docs/virtual-agent/web/chat/
- Campaign controls: https://developers.zoom.us/docs/virtual-agent/web/campaigns/
- SDK reference: https://developers.zoom.us/docs/virtual-agent/web/reference/

## Operational Notes

- Campaign mode supports central admin routing and lower app-code churn.
- Entry ID mode can increase friction and should be selective.
- Keep script host, CSP, and environment alignment (`us01`/`eu01`) in preflight checks.
````

</details>
