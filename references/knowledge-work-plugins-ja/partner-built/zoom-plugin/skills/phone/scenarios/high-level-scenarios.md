# Zoom電話 高レベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/scenarios/high-level-scenarios.md`

# Zoom電話 高レベルシナリオ

## 1) スマートエンベッドCRMソフトフォン

コールを置き、受け取るためにCRMサイドバーにスマートエンベッドを使用して、その後、CRMレコードに戻った結果を記録します。

## 2) リードテーブルからコールする

コンタクト行から`zp-make-call`または「URIスキーム」を起動し、UIの更新のためのステータスイベントを呼び出します。

## 3) SMSフォローアップ自動化

`zoomphonesms://` および Smart Embed SMS イベントを使用して、フォローアップタスクと SLA タイマーをトリガーします。

## 4) 呼出しの処分+ノートのパイプライン

特定のディスポジションをキャプチャし、サードパーティのシステムに同期するためには、`zp-save-log-event`と`zp-notes-save-event`を使用します。

## 5) リアルタイムのスーパーバイザーのダッシュボード

アクティブなコール、ミス、拒否、キュー圧力を追跡するために`phone.*` Webhooksと呼び出しイベントを使用します。

## 6) コール履歴のモダニゼーション

従来のコールログフィールドから、古いレコードのバックワード互換性を維持しながら、履歴/コール要素IDを呼び出します。

## 7) コール処理の管理者オートメーション

通話処理APIを使用し、利用者・自動受付・着信待ちキューについて、営業時間内・時間外・休日の着信振り分けを統一します。

## 8) ブレンドされた電話+コンタクトセンターの旅

共有CRMコンテキストを使用して、コンタクトセンターフォローアップまたはエスカレーションワークフローに電話の相互作用をルートします。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Phone High-Level Scenarios

## 1) Smart Embed CRM Softphone

Use Smart Embed in a CRM sidebar to place and receive calls, then log outcomes back into CRM records.

## 2) Click-to-Call from Lead Table

Use `zp-make-call` or URI scheme launch from contact rows; subscribe to call status events for UI updates.

## 3) SMS Follow-Up Automation

Use `zoomphonesms://` and Smart Embed SMS events to trigger follow-up tasks and SLA timers.

## 4) Call Disposition + Notes Pipeline

Use `zp-save-log-event` and `zp-notes-save-event` to capture custom dispositions and sync to third-party systems.

## 5) Real-Time Supervisor Dashboard

Use `phone.*` webhooks and call events to track active calls, misses, rejects, and queue pressure.

## 6) Call History Modernization

Migrate from legacy call log fields to call history/call element IDs while maintaining backward compatibility for old records.

## 7) Call Handling Admin Automation

Use call handling APIs to standardize business/closed/holiday routing for users, auto receptionists, and call queues.

## 8) Blended Phone + Contact Center Journey

Route phone interactions into Contact Center follow-up or escalation workflows using shared CRM context.
````

</details>
