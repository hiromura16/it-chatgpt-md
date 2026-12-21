# コールスとCSP

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/troubleshooting/cors-csp.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/troubleshooting/cors-csp.md`

# コールスとCSP

ブラウザの統合の場合:

- CSP で必要なZoomドメインを許可します。
- SDK/script の起源を妨げることを避けて下さい、
- iframe の埋め込みとクロスオリジン制約を検証します。

参照:
- [スタート](../get-started.md)
- [スタート(公式)](../references/get-started-official.md)

---

<details>
<summary>原文を開く</summary>

````text
# CORS and CSP

For browser integrations:

- allow required Zoom domains in CSP,
- avoid blocking SDK/script origins,
- validate iframe embedding and cross-origin constraints.

See:
- [Get Started](../get-started.md)
- [Get Started (official)](../references/get-started-official.md)
````

</details>
