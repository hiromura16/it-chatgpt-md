# 会議リンクとエミディング(REST join_url対会議SDK)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/meeting-links-vs-embedding.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/meeting-links-vs-embedding.md`

# 会議リンクとエミディング(REST `join_url`対会議SDK)

これは高周波混乱クラスターです。

- 「Zoom会議URLサーバサイドを生成」
- 「APIによる会議の共同」
- 「利用する」 `join_url` ミーティングSDK内

## 決定書

### 利用する `join_url`(ミーティングリンク)

- ユーザーがZoomクライアントやZoom Webクライアントに送信しています。
- アプリケーション内で埋め込まれたUIを必要としません。

### ミーティングSDKを使用する際の

- ミーティングをアプリ内で埋め込む必要があります。
- 体験を上回るSDKレベルの制御が必要です。

## よくある間違い

- REST `join_url`をSDKで参加する方法として扱う。
- API エンドポイントを「ミーティングにユーザーを結合」する。

## 必要なスキル

| 注文注文 | スキル | 目的 |
|------:|------|---------|
| 1 | **zoom-rest-api** | 会議を作成し、理解する `join_url` は |
| 2 | **zoom-meeting-sdk** | 会議を正しく埋め込む |

## リンク集

- `../../rest-api/concepts/meeting-urls-and-sdk-joining.md`
- `../../meeting-sdk/SKILL.md`
- `embed-meetings.md`

---

<details>
<summary>原文を開く</summary>

````text
# Meeting Links vs Embedding (REST `join_url` vs Meeting SDK)

This is a high-frequency confusion cluster:

- "Generate Zoom Meeting URLs server-side"
- "Join meeting via API"
- "Can I use the `join_url` inside Meeting SDK?"

## The Decision

### Use `join_url` (Meeting Link) When

- You are sending a user to the Zoom client or Zoom web client.
- You do not need embedded UI inside your application.

### Use Meeting SDK When

- You must embed a meeting inside your app.
- You need SDK-level control over the experience.

## Common Mistakes

- Treating REST `join_url` as a way to join via SDK.
- Expecting an API endpoint to "join a user to a meeting".

## Skills Needed

| Order | Skill | Purpose |
|------:|------|---------|
| 1 | **zoom-rest-api** | Create meetings and understand what `join_url` is |
| 2 | **zoom-meeting-sdk** | Embed meetings correctly |

## Links

- `../../rest-api/concepts/meeting-urls-and-sdk-joining.md`
- `../../meeting-sdk/SKILL.md`
- `embed-meetings.md`

````

</details>
