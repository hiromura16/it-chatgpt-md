# Zoomボットを作る

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/build-zoom-bot/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/build-zoom-bot/SKILL.md`

## 定義情報

- 登録名　`build-zoom-bot`
- 用途　Zoom会議ボット、レコーダー、またはリアルタイムメディアワークフローを構築します。ミーティングをプログラム的に結合したり、ライブメディアやトランスクリプトの処理、ミーティングSDK、RTMS、バックエンドサービスの組み合わせで利用したりできます。


# /build-zoom-bot

ミーティングに参加したり、メディアをキャプチャしたり、ライブセッションデータに反応したりする自動化のためにこのスキルを使用します。

## カバー

- ボットアーキテクチャ
- 会議参加戦略
- リアルタイムメディアとトランスクリプトの取り扱い
- バックエンドのオーケストレーション
- 貯蔵、後処理およびでき事の流れの設計

## 作業の流れ

1. ボットが参加、観察、トランジク、要約、または行動する必要があるかどうかを明確化します。
2. コア実装パスとしてSDKとRTMSを会議へ。
3. 必要に応じて、会議/リソース管理とWebhooks用のREST APIを追加して非同期イベントに追加します。
4. 環境とライフサイクルの制約を早期に呼び出します。

## 第一次参照

- [meeting-sdk](../meeting-sdk/SKILL.ja.md)
- [トムス](../rtms/SKILL.ja.md)
- [ニュースレター](../scribe/SKILL.ja.md)
- [rest-api](../rest-api/SKILL.ja.md)
- [ウェビオク](../webhooks/SKILL.ja.md)

## よくある間違い

- バッチの転写やライブメディアを同じワークフローとして扱う
- 参加権とauthモデルを定義する前にボットの設計
- 記憶と再試行の動作を後押しする

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-bot
description: Build a Zoom meeting bot, recorder, or real-time media workflow. Use when joining meetings programmatically, processing live media or transcripts, or combining Meeting SDK, RTMS, and backend services.
---

# /build-zoom-bot

Use this skill for automation that joins meetings, captures media, or reacts to live session data.

## Covers

- Bot architecture
- Meeting join strategy
- Real-time media and transcript handling
- Backend orchestration
- Storage, post-processing, and event flow design

## Workflow

1. Clarify whether the bot needs to join, observe, transcribe, summarize, or act.
2. Route to Meeting SDK and RTMS as the core implementation path.
3. Add REST API for meeting/resource management and Webhooks for asynchronous events when needed.
4. Call out environment and lifecycle constraints early.

## Primary References

- [meeting-sdk](../meeting-sdk/SKILL.md)
- [rtms](../rtms/SKILL.md)
- [scribe](../scribe/SKILL.md)
- [rest-api](../rest-api/SKILL.md)
- [webhooks](../webhooks/SKILL.md)

## Common Mistakes

- Treating batch transcription and live media as the same workflow
- Designing the bot before defining join authority and auth model
- Forgetting post-meeting storage and retry behavior
````

</details>
