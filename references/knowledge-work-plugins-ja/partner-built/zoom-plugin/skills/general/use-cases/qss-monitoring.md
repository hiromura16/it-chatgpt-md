# QSSモニタリング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/qss-monitoring.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/qss-monitoring.md`

# QSSモニタリング

リアルタイムミーティングの品質監視のためのサービスサブスクリプションの品質。

## 概要

QSS(サービスサブスクリプションの品質)は、Zoom会議、ウェビナー、電話のリアルタイムQoSテレメトリーを提供します。 ITチームは、ネットワークの品質を監視し、問題を診断し、パフォーマンスをスケールで追跡することができます。

## 必要なスキル

- **ウェビオク** - QSSイベントを受け取る
- **zoom-rest-api** - QSS API エンドポイント

## QSS が提供するもの

### 品質メトリック

| メトリック | 説明 |
|--------|-------------|
| ビットレート | データの転送速度 |
| レイテンシー | ネットワーク遅延 |
| ジッタ | 潜在能力の変動 |
| パケット損失 | 失われたデータパケット |
| ソリューション | ビデオ解像度 |
| フレーム率 | ビデオFPS |
| CPU の使用 | クライアントCPU負荷 |

### 使用法 メートル

| メトリック | 説明 |
|--------|-------------|
| デバイス | デバイスの種類とモデル |
| 通信ネットワーク | ネットワークの種類と品質 |
| 信号領域 | 接続地域 |
| クライアントバージョン | Zoomクライアントバージョン |
| オーディオI/O | オーディオデバイス情報 |
| 映像I/O | カメラ情報 |

## データ配信

| ビジョン | 詳細 |
|--------|---------|
| **頻度:** | 1回1回につき1分間 |
| **配送について** | Webhookイベント |
| **注意点** | Webhook ログ API 経由で 7 日間 |
| **取扱製品** | Meetings, Webinars, Phone |

## 前提条件

- ビジネスまたはエンタープライズZoomアカウント
- QSSアドオンサブスクリプション
- Webhookエンドポイントの設定
- 内部ダッシュボードシステム(推奨)

## 設定

### 1. QSSを有効にします

Zoom販売に連絡して、QSSをアカウントに追加します。

### 2. Webhooks の設定

会員は、アプリのイベントサブスクリプションでQSSイベントを購読します。

### 3. ハンドルのでき事

``````text
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event.startsWith('qss.')) {
    // QSSデータ処理
    const { meeting_id, participant_id, metrics } = payload;
    
    // 監視ダッシュボードに送信
    dashboard.ingest({
      meetingId: meeting_id,
      participantId: participant_id,
      bitrate: metrics.bitrate,
      latency: metrics.latency,
      jitter: metrics.jitter,
      packetLoss: metrics.packet_loss
    });
  }
  
  res.status(200).send();
});
``````

## 利用例

| ユースケース | 説明 |
|----------|-------------|
| **ネットワーク監視** | 組織全体でネットワークの品質を追跡 |
| **問題への対処** | リアルタイムで品質問題を診断 |
| **能力計画** | 帯域幅使用パターンの把握 |
| **SLA のコンプライアンス** | SLAレポートのミーティング品質を監視 |
| **積極的なアラート** | 品質が劣化したときにITを警告する |

## 統合統合

QSS データは、以下のと統合できます。
- スプラウン
- データドッグ
- グラファナ
- カスタムダッシュボード
- ITSMツール

## 参考資料

- **QSS ドキュメント**: https://developers.zoom.us/docs/api/rest/qss-api/
- **QSS API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/qss/methods/

---

<details>
<summary>原文を開く</summary>

````text
# QSS Monitoring

Quality of Service Subscription for real-time meeting quality monitoring.

## Overview

QSS (Quality of Service Subscription) provides near real-time QoS telemetry for Zoom Meetings, Webinars, and Phone. IT teams can monitor network quality, diagnose issues, and track performance at scale.

## Skills Needed

- **webhooks** - Receive QSS events
- **zoom-rest-api** - QSS API endpoints

## What QSS Provides

### Quality Metrics

| Metric | Description |
|--------|-------------|
| Bitrate | Data transfer rate |
| Latency | Network delay |
| Jitter | Latency variation |
| Packet Loss | Lost data packets |
| Resolution | Video resolution |
| Frame Rate | Video FPS |
| CPU Usage | Client CPU load |

### Usage Metrics

| Metric | Description |
|--------|-------------|
| Device | Device type and model |
| Network | Network type and quality |
| Signaling Region | Connection region |
| Client Version | Zoom client version |
| Audio I/O | Audio device info |
| Video I/O | Camera info |

## Data Delivery

| Aspect | Details |
|--------|---------|
| **Frequency** | ~1 event per minute per participant |
| **Delivery** | Webhook events |
| **Retention** | 7 days via Webhook Logs API |
| **Products** | Meetings, Webinars, Phone |

## Prerequisites

- Business or Enterprise Zoom account
- QSS add-on subscription
- Webhook endpoint configured
- Internal dashboard system (recommended)

## Setup

### 1. Enable QSS

Contact Zoom sales to add QSS to your account.

### 2. Configure Webhooks

Subscribe to QSS events in your app's Event Subscriptions.

### 3. Handle Events

```javascript
app.post('/webhook', (req, res) => {
  const { event, payload } = req.body;
  
  if (event.startsWith('qss.')) {
    // Process QSS data
    const { meeting_id, participant_id, metrics } = payload;
    
    // Send to your monitoring dashboard
    dashboard.ingest({
      meetingId: meeting_id,
      participantId: participant_id,
      bitrate: metrics.bitrate,
      latency: metrics.latency,
      jitter: metrics.jitter,
      packetLoss: metrics.packet_loss
    });
  }
  
  res.status(200).send();
});
```

## Use Cases

| Use Case | Description |
|----------|-------------|
| **Network monitoring** | Track network quality across organization |
| **Troubleshooting** | Diagnose call quality issues in real-time |
| **Capacity planning** | Understand bandwidth usage patterns |
| **SLA compliance** | Monitor meeting quality for SLA reporting |
| **Proactive alerts** | Alert IT when quality degrades |

## Integration

QSS data can be integrated with:
- Splunk
- Datadog
- Grafana
- Custom dashboards
- ITSM tools

## Resources

- **QSS docs**: https://developers.zoom.us/docs/api/rest/qss-api/
- **QSS API reference**: https://developers.zoom.us/docs/api/rest/reference/qss/methods/
````

</details>
