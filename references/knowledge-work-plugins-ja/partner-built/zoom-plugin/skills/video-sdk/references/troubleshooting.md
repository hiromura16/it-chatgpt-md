# ビデオSDK - トラブルシューティング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/troubleshooting.md`

# ビデオSDK - トラブルシューティング

ビデオSDKの一般的な問題とソリューション

## 概要

すべてのプラットフォームでビデオSDKのトラブルシューティングガイド。

## よくある問題

### セッション失敗に参加

| エラー | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 無効な署名 | 変形または期限切れ | 署名サーバー側の再生 |
| セッションが見つかりません | トピックの不一致 | トピックが正確にマッチすることを確認します |
| Auth が失敗しました | 無効なSDK認証 | SDKキー/シークレットの確認 |

**注意:** エラーコード 0 は、成功を意味します。SDK 列の値を確認してください。

### 映像なし

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 黒いスクリーン | 許可拒否 | カメラの許可を要求して下さい |
| 開始しない動画 | 用途のカメラ | カメラを使用して他のアプリを閉じる |
| 貧しい品質 | 帯域幅制限 | ネットワーク接続の確認 |

### 音声なし

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 他人に聞くことができない | 音声は起動しません | コールセンター `startAudio()` |
| 他人は私に聞こえることができません | マイクロホンの許可 | マイク許可のリクエスト |
| イーチョ | スピーカーのフィードバック | ヘッドフォンを使用する |

### Web スペクティブの問題

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| SharedArrayBuffer エラー | ヘッダーの欠損 | COOP/COEPヘッダーを追加 |
| WebRTCの問題 | ブラウザの互換性 | ブラウザのサポートをチェックする |
| パフォーマンスの問題 | あまりにも多くのビデオストリーム | 参加者や解像度の低下 |

## ログ収集

ログ収集の[SDK のログとトラブルシューティング](../../general/references/sdk-logs-troubleshooting.md)を参照してください。

## サポート

1. SDK ログの収集
2. SDKバージョンとプラットフォーム
3. 再現するドキュメントの手順
4. コンタクト [開発者サポート](https://devsupport.zoom.us/)

## 参考資料

- **開発者フォーラム**: https://devforum.zoom.us/
- **サポート**: https://devsupport.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK - Troubleshooting

Common issues and solutions for Video SDK.

## Overview

Troubleshooting guide for Video SDK across all platforms.

## Common Issues

### Join Session Failed

| Error | Possible Cause | Solution |
|-------|----------------|----------|
| Invalid signature | JWT malformed or expired | Regenerate signature server-side |
| Session not found | Topic mismatch | Verify topic matches exactly |
| Auth failed | Invalid SDK credentials | Check SDK Key/Secret |

**Note:** Error code 0 often means success - check the SDK enum values.

### No Video

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Black screen | Permission denied | Request camera permission |
| Video not starting | Camera in use | Close other apps using camera |
| Poor quality | Bandwidth limited | Check network connection |

### No Audio

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Can't hear others | Audio not started | Call `startAudio()` |
| Others can't hear me | Microphone permission | Request mic permission |
| Echo | Speaker feedback | Use headphones |

### Web-Specific Issues

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| SharedArrayBuffer error | Missing headers | Add COOP/COEP headers |
| WebRTC issues | Browser incompatibility | Check browser support |
| Performance issues | Too many video streams | Reduce participants or resolution |

## Collecting Logs

See [SDK Logs & Troubleshooting](../../general/references/sdk-logs-troubleshooting.md) for log collection.

## Getting Support

1. Collect SDK logs
2. Note SDK version and platform
3. Document steps to reproduce
4. Contact [Developer Support](https://devsupport.zoom.us/)

## Resources

- **Developer forum**: https://devforum.zoom.us/
- **Support**: https://devsupport.zoom.us/
````

</details>
