# 高レベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/scenarios/high-level-scenarios.md`

# 高レベルシナリオ

## 1. キャンペーンエントリー

- キャンペーンはコードの赤字なしで初期ボットルーティングを制御するためにスニペットを埋め込む。
- ページ固有の動作のために `show()/hide()/open()/close()` を使用します。

## 2. ネイティブモバイル Wrapper (Android/iOS)

- WebView/WKWebView でホストキャンペーン URL をホストします。
- 顧客コンテキスト( `language`、名前、プロファイルフィールド)を注入します。
- ルートの終了とメッセージの渡番をネイティブアプリの状態に。

## 3. ボット・ツー・エージェントのエスカレーション

- 聴くために `support_handoff` ペイロード。
- パーシストペイロードCRM/チケットの充実のためにバックエンドへ.
- 顧客をライブサポートワークフローに導く

## 4. URLナビゲーション・ガバナンス

- アプリ内で信頼できるリンクを開く。
- 外部リンクをシステムブラウザに送信して、ポリシーが要求されると送信します。
- ハンドル `target="_blank"` と `window.open` 明示的に.

## 5. ナレッジベース同期パイプライン

- 翻訳可能なドキュメントのWeb同期を使用します。
- 外部CMSプル/プッシュ同期用のカスタムAPIコネクタを使用します。
- コンテンツリリースの10年を同期させる。

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios

## 1. Website Campaign Entry

- Use campaign embed snippet to control initial bot routing without code redeploys.
- Use `show()/hide()/open()/close()` for page-specific behavior.

## 2. Native Mobile Wrapper (Android/iOS)

- Host campaign URL in WebView/WKWebView.
- Inject customer context (`language`, name, profile fields).
- Route exit and handoff messages into native app state.

## 3. Bot-to-Agent Escalation

- Listen for `support_handoff` payload.
- Persist payload to backend for CRM/ticket enrichment.
- Route customer into live support workflow.

## 4. URL Navigation Governance

- Open trusted links inside app.
- Send external links to system browser when policy requires.
- Handle `target="_blank"` and `window.open` explicitly.

## 5. Knowledge-Base Sync Pipeline

- Use web sync for crawlable documentation.
- Use custom API connector for external CMS pull/push synchronization.
- Re-run sync on content release cadence.
````

</details>
