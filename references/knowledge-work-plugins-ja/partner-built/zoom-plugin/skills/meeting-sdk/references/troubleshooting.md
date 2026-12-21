# 会議SDK - トラブルシューティング

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/troubleshooting.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/troubleshooting.md`

# 会議SDK - トラブルシューティング

会議SDKの一般的な問題とソリューション

## 概要

ミーティングSDKのトラブルシューティングガイドをプラットフォーム全体で実施

## よくある問題

### ミーティング失敗に参加

| エラー | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 無効な署名 | 変形または期限切れ | 署名サーバー側の再生 |
| 見つかりませんでした会議 | 無効なミーティング番号 | 会議の検証 |
| パスワードが間違っている | パスワードの不一致 | ミーティングのパスワードを確認する |
| 会議ロック | ホストロック会議 | コンタクトホスト |

**注意:** エラーコード 0 は、成功を意味します。SDK 列の値 (例: `SDKERR_SUCCESS = 0` ) を確認してください。

### 認証の問題

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| Auth が失敗しました | 無効な資格情報 | SDKキー/シークレットの確認 |
| トークンが期限切れ | あまりにも古いJWT | 新鮮なシグネチャを生成 |
| 署名無効 | 間違った秘密が使用しました | SDKシークレットの検証 |

### 映像なし

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 黒いスクリーン | 許可拒否 | カメラの許可を要求して下さい |
| 開始しない動画 | 用途のカメラ | 他のカメラアプリを閉じる |
| 貧しい品質 | 帯域幅が低い | ネットワークをチェック |

### 音声なし

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| 聞こえない | 接続されていないオーディオ | オーディオに参加する |
| ミューテッド | ユーザはミュートされます | ミュート状態をチェック |
| イーチョ | キャンセルの禁止 | ヘッドフォンを使用する |

### Web スペクティブの問題

| 問題 | 考えられる原因 | 解決方法 |
|-------|----------------|----------|
| SharedArrayBuffer エラー | ヘッダーの欠損 | COOP/COEPヘッダーを追加 |
| コンポーネントがレンダリングされない | 間違った容器 | チェック `zoomAppRoot` 要素 |
| ツールバー/コントロール不足 | グローバルCSSがリセットされる | ご使用のアプリに`* { margin: 0; }` - スコープスタイルを使用しないでください |
| ツールバーのクロップ/オフスクリーン | ZoomUIはビューポートを上回ります | 利用条件 `transform: scale(0.95)` にほんご `#zmmtg-root` |
| `ZoomMtgEmbedded is undefined` | CDN を使うと、コンポーネントビュー API | CDN は提供します `ZoomMtg` , npm を使う `ZoomMtgEmbedded` |

### Web:「黒い画面」の参加後(UIはアプリの後ろに隠しました)

ミーティング "joins" が、アプリシェルや空白/黒の領域のみが表示された場合、Zoom UI はレンダリングされる可能性がありますが、 **お使いのスパレイアウトで覆われた** 、 modals または固定ヘッダー。

**クライアントビューにほとんど適用** 、および場合によっては、コンテナが誤りの大きさ/過度な場合はコンポーネントビューに。

修正(クライアントビュー):

``````text
/* ルートコンテナがビューポートを占有し、アプリシェルの上に座っていることを確認してください。 */
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 9999 !important;
}
``````

重要: もしまだ「黒い画面」が見つからない場合は、次のことができます。

- カメラ許可拒否/ビデオなし
- コンテナは `display:none` または `height: 0` (コンポーネントビュー) です。
- グローバルなCSSは、Zoomのレイアウトを破棄

### UIのカスタマイズの混乱(Web)

問題がパスコード/インビットURLを非表示にするか、または内蔵のコントロールを削除している場合:

- 確認する **クライアントビューとコンポーネントビュー**
- プリファーはカスタマイズのノブを(例えば、支えました `customize.meetingInfo` コンポーネントビュー
- 脆弱なCSSは、サポートされていない代替手段がなければハッキングを避けます

参照:
- `web/references/component-view-ui-customization.md`

### クライアントビューCSSの修正

**ツールバーが画面を落ちる:**
``````text
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  transform: scale(0.95) !important;
  transform-origin: top center !important;
}
``````

**ミーティングが始まるときにアプリを非表示にします。**
``````text
body.meeting-active .your-app { display: none !important; }
body.meeting-active { background: #000 !important; }
``````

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
# Meeting SDK - Troubleshooting

Common issues and solutions for Meeting SDK.

## Overview

Troubleshooting guide for Meeting SDK across all platforms.

## Common Issues

### Join Meeting Failed

| Error | Possible Cause | Solution |
|-------|----------------|----------|
| Invalid signature | JWT malformed or expired | Regenerate signature server-side |
| Meeting not found | Invalid meeting number | Verify meeting exists |
| Wrong password | Password mismatch | Check meeting password |
| Meeting locked | Host locked meeting | Contact host |

**Note:** Error code 0 often means success - check the SDK enum values (e.g., `SDKERR_SUCCESS = 0`).

### Authentication Issues

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Auth failed | Invalid credentials | Check SDK Key/Secret |
| Token expired | JWT too old | Generate fresh signature |
| Signature invalid | Wrong secret used | Verify SDK Secret |

### No Video

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Black screen | Permission denied | Request camera permission |
| Video not starting | Camera in use | Close other camera apps |
| Poor quality | Low bandwidth | Check network |

### No Audio

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| Can't hear | Audio not connected | Join audio |
| Muted | User is muted | Check mute state |
| Echo | No echo cancellation | Use headphones |

### Web-Specific Issues

| Issue | Possible Cause | Solution |
|-------|----------------|----------|
| SharedArrayBuffer error | Missing headers | Add COOP/COEP headers |
| Component not rendering | Wrong container | Check `zoomAppRoot` element |
| Toolbar/controls missing | Global CSS resets | Don't use `* { margin: 0; }` - scope styles to your app |
| Toolbar cropped/off-screen | Zoom UI exceeds viewport | Use `transform: scale(0.95)` on `#zmmtg-root` |
| `ZoomMtgEmbedded is undefined` | Using CDN but Component View API | CDN provides `ZoomMtg`, use npm for `ZoomMtgEmbedded` |

### Web: "Black Screen" After Join (UI Hidden Behind App)

If the meeting "joins" but you only see your app shell or a blank/black area, the Zoom UI may be rendered but **covered by your SPA layout**, modals, or fixed headers.

**Applies mostly to Client View**, and occasionally to Component View if your container is mis-sized/overlaid.

Fix (Client View):

```css
/* Ensure the root container occupies the viewport and sits above your app shell. */
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  z-index: 9999 !important;
}
```

Be critical: if you still see a "black screen", it can also be:

- camera permission denied / no video started
- your container is `display:none` or has `height: 0` (Component View)
- global CSS resets breaking Zoom's layout

### UI Customization Confusion (Web)

If the question is about hiding passcode/invite URL or removing built-in controls:

- Confirm **Client View vs Component View**
- Prefer supported customization knobs (e.g., `customize.meetingInfo` in Component View)
- Avoid brittle CSS hacks unless there's no supported alternative

See:
- `web/references/component-view-ui-customization.md`

### Client View CSS Fixes

**Toolbar falling off screen:**
```css
#zmmtg-root {
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  bottom: 0 !important;
  width: 100vw !important;
  height: 100vh !important;
  transform: scale(0.95) !important;
  transform-origin: top center !important;
}
```

**Hide your app when meeting starts:**
```css
body.meeting-active .your-app { display: none !important; }
body.meeting-active { background: #000 !important; }
```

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
