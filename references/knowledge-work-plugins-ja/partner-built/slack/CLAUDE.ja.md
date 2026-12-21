# Slackプラグイン

[総合目次](../../README.md) ｜ [Slackでの連絡と検索](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/slack/CLAUDE.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/slack/CLAUDE.md`

# Slackプラグイン

このプラグインは、Slack でメッセージを検索、読み、送信するツールを Claude コードで Slack を統合します。

## コマンド

- `/slack:summarize-channel &lt;channel-name>` — Slack チャンネルで最近のアクティビティをまとめる
- `/slack:find-discussions &lt;topic>` — Slack チャンネルで特定のトピックに関する議論を見つける
- `/slack:draft-announcement &lt;topic>` — よくフォーマットされたSlackの通知をドラフトして、それをドラフトとして保存します
- `/slack:standup` — 最近のSlackアクティビティに基づいてスタンドアップ更新を生成します
- `/slack:channel-digest &lt;channel1, channel2, ...>` — 複数のSlackチャンネルで最近のアクティビティの消化をゲット

## スキル

- **slack-messaging** — よくフォーマットされた Slack メッセージのコンパイルを mrkdwn 構文で行うためのガイダンス
- **slack-search** — Slack の検索を効果的に行うためのガイドで、メッセージ、ファイル、チャンネル、人々 を検索

---

<details>
<summary>原文を開く</summary>

````text
# Slack Plugin

This plugin integrates Slack with Claude Code, providing tools to search, read, and send messages in Slack.

## Commands

- `/slack:summarize-channel <channel-name>` — Summarize recent activity in a Slack channel
- `/slack:find-discussions <topic>` — Find discussions about a specific topic across Slack channels
- `/slack:draft-announcement <topic>` — Draft a well-formatted Slack announcement and save it as a draft
- `/slack:standup` — Generate a standup update based on your recent Slack activity
- `/slack:channel-digest <channel1, channel2, ...>` — Get a digest of recent activity across multiple Slack channels

## Skills

- **slack-messaging** — Guidance for composing well-formatted Slack messages using mrkdwn syntax
- **slack-search** — Guidance for effectively searching Slack to find messages, files, channels, and people
````

</details>
