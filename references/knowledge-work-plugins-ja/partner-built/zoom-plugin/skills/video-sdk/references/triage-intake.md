# ビデオSDKのトリエージの取入口(最初に尋ねるもの)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/triage-intake.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/triage-intake.md`

## 定義情報

タイトル:「ビデオSDKトライエイジインテーク(最初に尋ねるもの)」


# ビデオSDKのトリエージの取入口(最初に尋ねるもの)

十分なコンテキストなしで「ビデオSDKが機能しない」と尋ねるときにこれを使用します。

## 1) プラットフォーム + UI の選択

- プラットホーム: `web` | `react-native` | `flutter` | `ios` | `android` | `windows` | `linux`
- UI のアプローチ:
  - **UIツールキット** (`@zoom/videosdk-zoom-ui-toolkit`)
  - **カスタムUI**(SDK API の直接)

## 2)セッション基本(コピー/ペースト)

- `topic` / `sessionName` (参加者全員に正確にマッチする)
- `userName`
- `password` / `sessionPasscode` (使用した場合)
- SDK バージョン + UI Toolkit のバージョン (該当する場合)

## 3) Auth(Signature/JWT)

- 署名/JWT が生成されることを確認します。 **server-side**
- 参加が失敗した場合、有効期限/クロックスキューを確認します

## 4) 症状のバケツ

- 参加失敗
- 動画をレンダリングしない/セルフビューブラック(多くの場合、ブラウザ/デバイス権限またはライフサイクルの注文)
- 音声が起動しない/オーディオのルートの変更
- 画面共有の問題
- performance/latency/freezing (ブラウザの違い等)

## 5) ログ+最小限のRepro

- 最小限の再生ステップ
- SDK ログ (参照) `general/references/sdk-logs-troubleshooting.md` )
- ウェブ:ブラウザ + OS + コンソールエラー + SAB/crossOriginIsolated が構成されているかどうか (関連の場合)

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Video SDK Triage Intake (What to Ask First)"
---

# Video SDK Triage Intake (What to Ask First)

Use this when someone asks “Video SDK isn’t working” without enough context.

## 1) Platform + UI Choice

- Platform: `web` | `react-native` | `flutter` | `ios` | `android` | `windows` | `linux`
- UI approach:
  - **UI Toolkit** (`@zoom/videosdk-zoom-ui-toolkit`)
  - **Custom UI** (direct SDK APIs)

## 2) Session Basics (Copy/Paste)

- `topic` / `sessionName` (must match exactly across joiners)
- `userName`
- `password` / `sessionPasscode` (if used)
- SDK version + UI Toolkit version (if applicable)

## 3) Auth (Signature/JWT)

- Confirm signature/JWT is generated **server-side**
- Confirm expiry/clock skew if joins fail

## 4) Symptom Bucket

- join fails
- video not rendering / self-view black (often browser/device permissions or lifecycle ordering)
- audio not starting / audio route changes
- screen share issues
- performance/latency/freezing (browser differences matter)

## 5) Logs + Minimal Repro

- Minimal reproduction steps
- SDK logs (see `general/references/sdk-logs-troubleshooting.md`)
- Web: browser + OS + console errors + whether SAB/crossOriginIsolated is configured (if relevant)

````

</details>
