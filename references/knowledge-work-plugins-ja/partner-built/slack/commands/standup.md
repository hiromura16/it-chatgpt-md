# 参考資料　standup.md

[総合目次](../../../README.md) ｜ [Slackでの連絡と検索](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/commands/standup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/commands/standup.md`

## 定義情報

- 用途　最近のSlackアクティビティに基づいてスタンドアップ更新を生成します


1. ユーザーのIDや表示名を含む現在のユーザープロフィール情報を取得するには、`slack_read_user_profile`(user_idなし)を使用します。

2. `slack_search_public` を使用してユーザーの最近のメッセージを検索します。 フィルター `from:&lt;@USER_ID>` と `after:` 昨日の日付に設定します。 これは、最後の営業日からメッセージをキャプチャします。

3. 見つけたメッセージを確認し、それらをスタンドアップテーマに分類します。
   - **何がうまくいくのか** — トピック、プロジェクト、またはユーザーに対して議論したり、貢献したタスク
   - **次回の作業は?** — 今後の作業、計画、フォローアップのあらゆる言及
   - **ブロック** — 不満、問題が発生したか、または立ち往生しているという明示的な言及に陥った質問

4. スレッドのメッセージの場合、 `slack_read_thread` ユーザーが貢献したことを正確に記述できるように、完全なコンテキストを取得する。

5. スタンドアップを以下のようにフォーマットします。
``````text
   *スタンドアップ( `<display name>` — `<today's date>`)

   *完了:*
   - アイテム 1
   - アイテム2

   * お申し込み:*
   - アイテム 1

   *ブロッカー:*
   - なし / アイテム 1
``````

6. ユーザーの目立たせをレビューします。編集、調整、または特定のチャンネルに投稿するように依頼することができます。

---

<details>
<summary>原文を開く</summary>

````text
---
description: Generate a standup update based on your recent Slack activity
---

1. Use `slack_read_user_profile` (with no user_id) to get the current user's profile information, including their user ID and display name.

2. Search for the user's recent messages using `slack_search_public` with the filter `from:<@USER_ID>` and `after:` set to yesterday's date. This captures messages from the last working day.

3. Review the messages found and categorize them into standup themes:
   - **What I worked on** — Topics, projects, or tasks the user discussed or contributed to
   - **What I'm working on next** — Any mentions of upcoming work, plans, or follow-ups
   - **Blockers** — Any questions asked that went unanswered, issues raised, or explicit mentions of being stuck

4. For messages in threads, use `slack_read_thread` to get the full context so you can accurately describe what the user contributed.

5. Format the standup as:
   ```
   *Standup for <display name> — <today's date>*

   *Done:*
   - Item 1
   - Item 2

   *Doing:*
   - Item 1

   *Blockers:*
   - None / Item 1
   ```

6. Present the standup to the user for review. They can edit, adjust, or ask you to post it to a specific channel.
````

</details>
