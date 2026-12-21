# ライフサイクル・イベント(Web)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/web/concepts/lifecycle-and-events.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/web/concepts/lifecycle-and-events.md`

# ライフサイクル・イベント(Web)

## ライフサイクル

1. API キーと env でスクリプトを注入します。
2. 待ち時間 `zoomCampaignSdk:ready` or `waitForReady()`
3. イベントリスナーを登録する。
4. 制御呼び出しを実行します。 ( `open` , `close` , `show` , `hide` , `endChat` ).
5. 任意に`updateUserContext()`を介してユーザー変数を更新します。
6. ページの涙を抜いたときにリスナーを削除します。

## イベント 表面

- `open`
- `close`
- `show`
- `hide`
- `engagement_started`
- `engagement_ended`

## 方法 表面

- `close()`
- `endChat()`
- `hide()`
- `show()`
- `ChangeCampaign(id, channel?)`
- `updateUserContext()`
- `waitForInit()`
- `waitForReady()`

---

<details>
<summary>原文を開く</summary>

````text
# Lifecycle and Events (Web)

## Lifecycle

1. Inject script with API key and env.
2. Wait for `zoomCampaignSdk:ready` or `waitForReady()`.
3. Register event listeners.
4. Execute control calls (`open`, `close`, `show`, `hide`, `endChat`).
5. Optionally refresh user variables via `updateUserContext()`.
6. Remove listeners during page teardown.

## Event Surface

- `open`
- `close`
- `show`
- `hide`
- `engagement_started`
- `engagement_ended`

## Method Surface

- `close()`
- `endChat()`
- `hide()`
- `show()`
- `ChangeCampaign(id, channel?)`
- `updateUserContext()`
- `waitForInit()`
- `waitForReady()`
````

</details>
