# 高レベルシナリオ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/high-level-scenarios.md`

# 高レベルシナリオ

## 1. デスクトップの内部会議の顧客

- ユーザーのアプリにサインインします。
- バックエンドのミントSDK JWT
- 電子アプリは、スケジュールされたミーティングの参加/開始を埋め込む。
- コントローラーハンドル mute/video/chat/share.

## 2. コンプライアンス重視のレコーダーアシスタント

- オペレータアカウントの参加フローを管理しました。
- 記録と生のデータモジュールは、会議のアーティファクトをキャプチャします。
- データを内部のコンプライアンスパイプラインに移動します。

## 3. 業務ダッシュボードのサポート

- デスクトップアプリからサポートセッションに参加
- 支援ワークフローのparticipants/chat/shareモジュールを使用します。
- キュー処理のための部屋とホスト制御自動化を待っています。

## 4. AI 支援デスクトップ会議コピロ

- エレクトロンSDKによる会議参加
- ローカル/リモートAIサービスに、生データやAI関連モジュールが供給されます。
- サイドパネルのライブサマリー/アクション抽出。

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios

## 1. Desktop internal meeting client

- User signs in to your app.
- Backend mints SDK JWT.
- Electron app embeds join/start for scheduled meetings.
- Controllers handle mute/video/chat/share.

## 2. Compliance-focused recorder assistant

- Controlled join flow for operator accounts.
- Recording and raw data modules capture meeting artifacts.
- Data moves to internal compliance pipeline.

## 3. Support operations dashboard

- Agents join support sessions from desktop app.
- Use participants/chat/share modules for assistance workflows.
- Waiting room and host control automation for queue handling.

## 4. AI-assisted desktop meeting copilot

- Meeting join via Electron SDK.
- Raw data or AI-related modules feed local/remote AI services.
- Live summary/action extraction in side panel.
````

</details>
