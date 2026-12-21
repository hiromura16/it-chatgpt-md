# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/business-pulse/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/business-pulse/reference/gotchas.md`

# ゴッチャ

業務のスキルを身につける失敗モード。良い/悪いペア。

---

## Gotcha:QuickBooksは予期しない状態を返します

**重要な理由** QuickBooksは、空の結果、同期進行状態、または困難な例外を投げずにauthエラーを返すことができます。 「データなし」としてのサイレンスを扱うと、所有者に言うことなく現金を完全にスキップするパルスが原因になります。彼らは、彼らのビジネスにはQuickBooksのデータはありません。

### ✗ Bad

``````text
Claude: [QuickBooks は空の応答を返します]
        → キャッシュセクションを静かにスキップ
        → パルスはキャッシュデータがない; 所有者は QB が接続されていないと仮定します
``````

所有者は、それが常に接続されたことを実現する前に、クイックブックを再接続する10分を費やしています。

### ✓ グッド

``````text
Claude: [QuickBooks は空の応答やエラーを返します]
        → キャッシュセクションヘッダーに「n/a — QuickBooks が利用できない(エラーやauth の同期が必要)」と表示されます。
        →「利用不能なソース:QuickBooks — 空の応答を返した」と付録
``````

所有者は、ギャップを明示的に確認し、部分的なパルスを再接続するか、または続行するかを決定することができます。

---

## Gotcha: Gmailのauthの失敗の中間脈拍

**重要な理由** Gmail auth は断続的に不満です。パルスの中央に生のauth エラーをサーフィンすると、所有者の信頼が壊れて、スキルで破壊されます。

### ✗ Bad

``````text
クラウド: [Gmailのauthエラーミッドコンポジション]
        →「エラー:Gmail認証が失敗しました。再認証してください」
        → パルス出力は、ウォッチリストセクションの未加工エラーを止めたり表示したりします
``````

所有者は、壊れたツールを、有用なブリーフィングではなく見ます。

### ✓ グッド

``````text
クラウド: [Gmailのauthエラー]
        → 腕時計リストセクションなしで脈拍を続けて下さい
        → appendix: "Gmail — auth エラー; この実行を利用できなくなったリストを見る"
        → 他のセクションが不満
``````

脈拍は価値を提供します。所有者は警報されなかった知らせられます。

---

## Gotcha:データの引き出す前に許可を求める

**重要な理由** スキルのコアバリューは、プロンプトなしで作業をしています。 すでにパルスを呼び出された所有者は、データプルを承認しました。 「QuickBooksをチェックするかどうか?」または「メールを読むことができますか」と尋ねると、目的を破り、自律アシスタントとしてスキルに信頼を侵食します。

### ✗ Bad

``````text
オーナー:「ビジネスを追いかける」
Claude:「現金残高のQuickBooksを調べるの? そして、あなたのHubSpotパイプラインを見ても大丈夫ですか?」
``````

何か役に立つ前に、さらに3回以上のラウンドトリップが届けられます。

### ✓ グッド

``````text
オーナー:「ビジネスを追いかける」
クラウド: [すべての並列ツール呼び出しを即時にディスパッチ]
        → 1つの応答でパルスを提示
``````

---

## Gotcha: Slack の書き込みには、明示的な確認が必要です

**重要な理由** Slackは他の人々に投稿を伝えます。確認なしで自動投稿すると、所有者やスパムをチームに恥ずかしがらせることができます。

### ✗ Bad

``````text
クラウデ: [パルスの終了時]
        「#generalに投稿しました。」
``````

所有者は、Slack投稿を要求しないようにしました。チーム全体が財務データを持っています。

### ✓ グッド

``````text
クラウデ: [パルスの終了時]
        「Slackに投稿したいですか? もしそうなら、どのチャンネルなのか?」
``````

Slack は、所有者から特定の "yes + channel name" でのみ書き込みます。想定しないで下さい。

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Known failure modes for the business-pulse skill. Good / Bad pairs.

---

## Gotcha: QuickBooks returns unexpected state

**Why it matters:** QuickBooks can return empty results, a sync-in-progress state, or an auth error without throwing a hard exception. Treating silence as "no data" causes the pulse to skip Cash entirely without telling the owner — they assume their business has no QuickBooks data.

### ✗ Bad

```
Claude: [QuickBooks returns empty response]
        → skips Cash section silently
        → pulse presents no cash data; owner assumes QB isn't connected
```

The owner spends 10 minutes reconnecting QuickBooks before realizing it was always connected — just in a transient state.

### ✓ Good

```
Claude: [QuickBooks returns empty response or error]
        → Cash section header present with: "n/a — QuickBooks unavailable (sync error or auth required)"
        → "Sources unavailable: QuickBooks — returned empty response" in appendix
```

The owner sees the gap explicitly and can decide whether to reconnect or proceed with a partial pulse.

---

## Gotcha: Gmail auth failure mid-pulse

**Why it matters:** Gmail auth is intermittently flaky. Surfacing a raw auth error in the middle of the pulse looks broken and breaks the owner's trust in the skill.

### ✗ Bad

```
Claude: [Gmail auth error mid-composition]
        → "Error: Gmail authentication failed. Please re-authenticate."
        → pulse output stops or shows raw error in Watch List section
```

The owner sees a broken tool, not a useful briefing.

### ✓ Good

```
Claude: [Gmail auth error]
        → continues pulse without Watch List section
        → appendix: "Gmail — auth error; Watch List unavailable this run"
        → all other sections unaffected
```

The pulse still delivers value. The owner is informed, not alarmed.

---

## Gotcha: Asking permission before pulling data

**Why it matters:** The skill's core value is doing the work without prompting. An owner who invoked the pulse already implicitly approved the data pull. Asking "should I check QuickBooks?" or "can I read your emails?" defeats the purpose and erodes trust in the skill as an autonomous assistant.

### ✗ Bad

```
Owner: "catch me up on the business"
Claude: "Should I check QuickBooks for your cash balance? And is it okay to look at your HubSpot pipeline?"
```

Three more round trips before anything useful is delivered.

### ✓ Good

```
Owner: "catch me up on the business"
Claude: [immediately dispatches all parallel tool calls]
        → presents pulse in one response
```

---

## Gotcha: Slack write requires explicit confirmation

**Why it matters:** Slack write posts to channels other people can see. Auto-posting without confirmation could embarrass the owner or spam a team.

### ✗ Bad

```
Claude: [at end of pulse]
        "I've posted this to #general."
```

Owner never asked for a Slack post; now the whole team has the financial data.

### ✓ Good

```
Claude: [at end of pulse]
        "Want me to post this to Slack? If so, which channel?"
```

Slack write only happens with a specific "yes + channel name" from the owner. Never assume.
````

</details>
