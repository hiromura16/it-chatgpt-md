# インタビュー回答:Zoomジェラルとルーティング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/interview-answer-routing.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/interview-answer-routing.md`

# インタビュー回答:Zoomジェラルとルーティング

トリエイジレイヤーとして `zoom-general` を使用して、実装を専門技術にルーティングします。

## 短い回答

1. 製品の意図、プラットフォーム、統合パターンで`zoom-general`のクエリを分類します。
2. 最低限の専門技術への道:
- Auth/scopes -> `zoom-oauth` ディレクティブ
- API 操作 -> `zoom-rest-api`
- 組込み会議 -> `zoom-meeting-sdk`
- カスタムビデオ体験 → `zoom-video-sdk`
- イベント情報 -> `zoom-webhooks` or `zoom-websockets`
- ライブメディア/トランスクリプト-> `zoom-rtms`
3. 順序で実行します。: `zoom-general` -> auth -> コア製品 → イベント/メディア.
4. あいまいな場合は、チェーンをロックする前に、解禁質問を1つ聞いてください。

キヤノンの指導と手渡構造:
- [クエリルーティング Playbook](query-routing-playbook.md)

---

<details>
<summary>原文を開く</summary>

````text
# Interview Answer: Routing with zoom-general

Use `zoom-general` as the triage layer, then route implementation to specialized skills.

## Short answer

1. Classify the query in `zoom-general` by product intent, platform, and integration pattern.
2. Route to the minimum specialized skills:
- Auth/scopes -> `zoom-oauth`
- API operations -> `zoom-rest-api`
- Embedded meetings -> `zoom-meeting-sdk`
- Custom video experiences -> `zoom-video-sdk`
- Event delivery -> `zoom-webhooks` or `zoom-websockets`
- Live media/transcripts -> `zoom-rtms`
3. Execute in sequence: `zoom-general` -> auth -> core product -> events/media.
4. If ambiguous, ask one disambiguation question before locking the chain.

Canonical guidance and handoff structure:
- [Query Routing Playbook](query-routing-playbook.md)

````

</details>
