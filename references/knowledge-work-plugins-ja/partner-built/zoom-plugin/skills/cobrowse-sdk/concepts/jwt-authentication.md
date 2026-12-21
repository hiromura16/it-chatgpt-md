# JWT認証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/jwt-authentication.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/jwt-authentication.md`

# JWT認証

SDK キーとSDKシークレットを使用して、Cobrowse JWTsサーバーサイドを生成します。

ガイドライン:

- SDK の秘密クライアント側を決して露出しません。
- ショート・ライブトークンを発行します。
- 顧客やエージェントの役割の異なるトークンを生成します。

参照:
- [認可(公式)](../references/authorization-official.md)
- [スタート](../references/get-started-official.md)

---

<details>
<summary>原文を開く</summary>

````text
# JWT Authentication

Generate Cobrowse JWTs server-side using your SDK key and SDK secret.

Guidelines:

- Never expose SDK secret client-side.
- Issue short-lived tokens.
- Generate different tokens for customer and agent roles.

See:
- [Authorization (official)](../references/authorization-official.md)
- [Get Started](../references/get-started-official.md)
````

</details>
