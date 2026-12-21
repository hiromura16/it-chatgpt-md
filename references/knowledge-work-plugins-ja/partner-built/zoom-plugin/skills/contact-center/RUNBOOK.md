# コンタクトセンター5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/RUNBOOK.md`

# コンタクトセンター5分プレライトランブック

ディープデバッグの前にこれを使用してください。最も一般的なZoomコンタクトセンターの統合障害をすばやくキャッチします。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキル・ドキュメントのナビゲーション・コンベンションです。

## 1) 統合パスの確認

- Zoomクライアント内のコンタクトセンターアプリ:Zoom Apps SDK API/events() `getEngagementContext` , `onEngagementStatusChange` 等)。
- 埋め込まれるウェブサイト:コンタクトセンターのWeb SDK/campaignスクリプトパスを使用します。
- ネイティブモバイルアプリ: Android/iOSコンタクトセンターSDKバイナリとサービスライフサイクルを使用します。

間違ったパスは混乱のトップソースです。

## 2) 必須資格情報の確認

- `entryId` チャンネル chat/video/ZVA
- `apiKey` スケジュールされたコールバックとキャンペーン/ウェブタグのシナリオで。
- Zoom クライアントでコンタクト センター アプリを作成する場合、アプリの認証情報とマーケットプレイスでの OAuth 設定を検証します。

## 3) ライフサイクルの順序を確認して下さい

一般的なネイティブ/モバイル注文:
1. SDK のコンテキストを初期化します。
2. サービスインスタンスを取得します。
3. サービスの初期化 `ZoomCCItem` .
4. リスナー/デレゲートを登録します。
5. `login()` 必要な場所(通常チャット/ZVA)
6. `fetchUI()` チャンネルビューを表示する

Web アプリパス:
1. `zoomSdk.config(...)`
2. `getEngagementContext()` と `getEngagementStatus()`
3. 購読する `onEngagementContextChange` とりあえず `onEngagementStatusChange`
4. パーシスト状態がキーに `engagementId`

## 4) コンテキストスイッチの行動を確認する

- 単一のアプリインスタンスは複数のエンゲージメントコンテキストを受信できます。
- パーシストドラフト/ワークフロー状態 `engagementId` .
- アクティブなエンゲージメントを1つだけ想定するだけでなく、 chat/SMS/email ワークフロー。

## 5) クリーンアップのセマティクスを確認して下さい

- エンドアクション(`endChat`、`endVideo`、`endScheduledCallback`)はサービスリリースと同じではありません。
- プラットフォーム固有のクリーンアップを適用します。 ( `logout` / `logoff` , APIのリリース/初期化).
- iOS では、アプリのライフサイクルコールバック ( `appDidBecomeActive` , `appWillTerminate` など) を `ZoomCCInterface` に転送します。

## 6)版+漂流の点検

- Zoomレンズは、四半期ごとに最低限のSDKバージョンを実装します(ただし、2月、5月、8月、11月の初週末)。
- リリース前にドキュメントと変更ログを再チェックします。ネーミングとシグネチャはドリフトできます。
- 推奨事項を見る:
  - iOS `onService:error:detail:` 好意で非推奨 `onService:error:detail:description:` .

## 7) 速い調査

- App コンテキスト/ステータス API は、有効な値を返します。
- エージェントがエンゲージメントを切り替えるときにイベントの始動を消火します。
- Chat/video/scheduled コールバックは、各々がスタレ状態なしで開始し終了することができます。
- CSP やドメインの許可リストブロックは Web 統合に使用できません。

## 8)速い決定の木

- コンタクトセンターアプリのエンゲージメントデータはありません。SDK `config`の機能が不足しているか、ランタイムのエラーが発生したりします。
- チャンネルUIは、開かずいません。 → 無効 `entryId` / `apiKey` , 欠落の init, または間違ったサービス/チャネルマッピング.
- スイッチ/エンド -> リスナーに装着されていないイベントは、早期に十分なものや誤って削除されません。
- 再結合は、モバイル→ディープリンク/スキーム設定の不一致に失敗します。

---

<details>
<summary>原文を開く</summary>

````text
# Contact Center 5-Minute Preflight Runbook

Use this before deep debugging. It catches the most common Zoom Contact Center integration failures quickly.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is a navigation convention for larger skill docs.

## 1) Confirm Integration Path

- Contact Center app inside Zoom client: use Zoom Apps SDK APIs/events (`getEngagementContext`, `onEngagementStatusChange`, etc.).
- Website embed: use Contact Center web SDK/campaign script path.
- Native mobile app: use Android/iOS Contact Center SDK binaries and service lifecycle.

Wrong path is the top source of confusion.

## 2) Confirm Required Credentials

- `entryId` for chat/video/ZVA channels.
- `apiKey` for scheduled callback and campaign/web-tag scenarios.
- If building a Contact Center app in Zoom client, validate app credentials and OAuth setup in Marketplace.

## 3) Confirm Lifecycle Order

Common native/mobile order:
1. Initialize SDK context early.
2. Get service instance.
3. Initialize service with `ZoomCCItem`.
4. Register listener/delegate.
5. `login()` where required (typically chat/ZVA).
6. `fetchUI()` to present the channel view.

Web app path:
1. `zoomSdk.config(...)`
2. `getEngagementContext()` and `getEngagementStatus()`
3. subscribe to `onEngagementContextChange` and `onEngagementStatusChange`
4. persist state keyed by `engagementId`

## 4) Confirm Context Switching Behavior

- A single app instance can receive multiple engagement contexts.
- Persist draft/workflow state by `engagementId`.
- Do not assume only one active engagement for chat/SMS/email workflows.

## 5) Confirm Cleanup Semantics

- End action (`endChat`, `endVideo`, `endScheduledCallback`) is not the same as service release.
- Apply platform-specific cleanup (`logout`/`logoff`, release/uninitialize APIs).
- On iOS, forward app lifecycle callbacks (`appDidBecomeActive`, `appWillTerminate`, etc.) to `ZoomCCInterface`.

## 6) Version + Drift Checks

- Zoom enforces minimum SDK versions quarterly (first weekend of February, May, August, November).
- Re-check docs and changelog before release; naming and signatures can drift.
- Watch deprecations:
  - iOS `onService:error:detail:` is deprecated in favor of `onService:error:detail:description:`.

## 7) Quick Probes

- App context/status APIs return valid values.
- Engagement events fire when agent switches engagements.
- Chat/video/scheduled callback can be started and ended once each without stale state.
- No CSP or domain allow-list blocks for web integrations.

## 8) Fast Decision Tree

- No engagement data in Contact Center app -> missing SDK `config` capabilities or wrong runtime context.
- Channel UI does not open -> invalid `entryId`/`apiKey`, missing init, or wrong service/channel mapping.
- Events not firing on switch/end -> listeners not attached early enough or removed incorrectly.
- Rejoin fails on mobile -> deep-link/scheme configuration mismatch.

````

</details>
