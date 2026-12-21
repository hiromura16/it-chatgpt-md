# セッションライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/session-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/session-lifecycle.md`

# セッションライフサイクル

典型的な流れ:

1. 顧客やエージェントページでSDKを初期化
2. 役割固有のJWTトークンを生成します。
3. お客様がセッションを開始し、PINを受信します。
4. PIN でエージェントが参加
5. セッションイベントトラックconnected/disconnected/end状態。

参照:
- [スタート](../get-started.md)
- [特長(公式)](../references/features-official.md)

---

<details>
<summary>原文を開く</summary>

````text
# Session Lifecycle

Typical flow:

1. Initialize SDK on customer and agent pages.
2. Generate role-specific JWT tokens.
3. Customer starts a session and receives a PIN.
4. Agent joins using the PIN.
5. Session events track connected/disconnected/end states.

See:
- [Get Started](../get-started.md)
- [Features (official)](../references/features-official.md)
````

</details>
