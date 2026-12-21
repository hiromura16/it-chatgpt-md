# 複数の会議と複数のインスタンス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/multiple-meetings.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/multiple-meetings.md`

## 定義情報

タイトル:「複数の会議と複数のインスタンス」


# 複数の会議と複数のインスタンス

一般的なフォーラム質問:「私は同時に2つの会議室に出席する方法は?」

## コア制約

ほとんどの SDK/client 統合では、単一の Meeting SDK クライアントインスタンスが設計されている **一度に1つのアクティブなミーティングセッション** .

「2回会議」が必要な場合は、通常必要 **2つの別々のインスタンス** (プロセス/ブラウザのコンテキスト/デバイスを分離することが多い)。

## 実用的なオプション(通常はどのような機能)

- **2つのデバイス**(運用上が簡単)
- **二つの別々のプロセス**(デスクトップアプリ)
- **2つの別々のブラウザプロファイル/コンテナ**(web)、環境でサポートする場合

## 明確にするもの

- プラットフォーム(Web対Windows / MacOSとAndroid / iOS対Linux)
- 必要なかどうか:
  - 同時開催のミーティングで音声/ビデオ
  - または別の接続中に監視/ビューを1つだけ
- コンプライアンス制約(記録、転写等)

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Multiple Meetings and Multiple Instances"
---

# Multiple Meetings and Multiple Instances

Common forum question: “How do I attend two meeting rooms at the same time?”

## Core Constraint

In most SDK/client integrations, a single Meeting SDK client instance is designed around **one active meeting session at a time**.

If you need “two meetings at once”, you typically need **two separate instances** (and often separate process/browser contexts/devices).

## Practical Options (What Usually Works)

- **Two devices** (simplest operationally)
- **Two separate processes** (desktop apps)
- **Two separate browser profiles/containers** (web), if supported by the environment

## What to Clarify

- Platform (Web vs Windows/macOS vs Android/iOS vs Linux)
- Whether you need:
  - audio/video in both meetings concurrently
  - or just monitoring/viewing one while connected to another
- Any compliance constraints (recording, transcription, etc.)

````

</details>
