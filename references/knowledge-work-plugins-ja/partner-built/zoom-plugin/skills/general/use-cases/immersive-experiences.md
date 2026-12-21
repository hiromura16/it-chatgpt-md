# 没入型体験

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/immersive-experiences.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/immersive-experiences.md`

# 没入型体験

レイヤー API を使用して、標準Zoomギャラリービューを置き換えるカスタムビデオレイアウト。

## 概要

レイヤー API はミーティングのビデオ表示を繰り返して、カスタムレイアウトを作成できます。Podcast 形式、トークショー、教室、ゲームショー、およびブランディングされたミーティング体験。

## 必要なスキル

- **zoom-apps-sdk** (レイヤ API) - プライマリ
- **oauth(オウス)** - 認証

## ケースパターンを使用する

| パターン | 説明 | キー API |
|---------|-------------|----------|
| Podcastレイアウト | 2-3 ホストはカスタム背景 | ドローパーティト、ドローイメージ |
| トークショー | 大型ホスト+ゲストの列 | ドローパーティト、ドローイメージ |
| 教室 | 教師著名な+学生のサムネイル | ドローパーティト、ドローイメージ |
| ゲームショー | アニメーションオーバーレイでカスタムポジション | drawParticipant, drawImage, drawWebView |
| ブランディング会議 | 会社の経歴 + 参加者のポジション | ドローパーティト、ドローイメージ |
| インタラクティブダッシュボード | 参加者+ライブデータパネル | ドローパーティト、ドローウェブビュー |

## 建築設計

``````text
主催者参加者
────                              ────────────
レイアウト(UIパネル)を制御 --> Sockets.io/backend によるレイアウトを受け取る
runRenderingContext() --> runRenderingContext() の実行
ドローパーティト() x N --> ドローパチガン() x N (同じ位置)
背景を描画する() --> ドローイメージ() (same 背景)
``````

参加者全員が没入モードで、同じレイアウトをレンダリングする必要があります。 ホストは通常、レイアウトの変更を制御し、バックエンド(Socket.io、WebSocket)を介してそれらを放送します。

## 最初の手順

``````text
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'runRenderingContext', 'closeRenderingContext',
    'drawParticipant', 'clearParticipant',
    'drawImage', 'clearImage',
    'getMeetingParticipants', 'onParticipantChange'
  ],
  version: '0.16'
});

// 没入モードを開始する
await zoomSdk.runRenderingContext({ view: 'immersive' });

// 参加者を探し、それらをレイアウトする
const { participants } = await zoomSdk.getMeetingParticipants();
// ... ドローパーティト()で参加者を配置する
``````

## パフォーマンスの考慮事項

- 単一キャンバスイメージへのプレレンダリングの背景
- アニメーション中のドローイメージの呼び出しを最小限に抑える
- スムーズな移行のためにリクエスト枠を使う
- ハードウェアのダウンエンドテスト(誰もが高速なマシンを持っているわけではありません)
- 0-10 範囲で zIndex 値を保持する

## ガイド

- [層没入型例](../../zoom-apps-sdk/examples/layers-immersive.md) - Podcastのレイアウトコードを完成
- [レイヤー API リファレンス](../../zoom-apps-sdk/references/layers-api.md) - すべての描画方法
- [カメラモード例](../../zoom-apps-sdk/examples/layers-camera.md) - バーチャルカメラオーバーレイ
- **サンプルアプリ**: https://github.com/zoom/zoomapps-customlayout-js

## スキルチェーン

``````text
zoom-apps-sdk (Layers API) --> oauth (authorization) の
     |
     v
zoom-rest-api (オプション:会議管理)
``````

---

<details>
<summary>原文を開く</summary>

````text
# Immersive Experiences

Custom video layouts replacing the standard Zoom gallery view using the Layers API.

## Overview

The Layers API lets you take over the meeting's video display to create custom layouts - podcast formats, talk shows, classrooms, game shows, and branded meeting experiences.

## Skills Needed

- **zoom-apps-sdk** (Layers API) - Primary
- **oauth** - Authentication

## Use Case Patterns

| Pattern | Description | Key APIs |
|---------|-------------|----------|
| Podcast layout | 2-3 hosts with custom background | drawParticipant, drawImage |
| Talk show | Large host + row of guests | drawParticipant, drawImage |
| Classroom | Teacher prominent + student thumbnails | drawParticipant, drawImage |
| Game show | Custom positions with animated overlays | drawParticipant, drawImage, drawWebView |
| Branded meeting | Company background + participant positions | drawParticipant, drawImage |
| Interactive dashboard | Participants + live data panels | drawParticipant, drawWebView |

## Architecture

```
Host                              Participants
────                              ────────────
Controls layout (UI panel)  -->   Receive layout via Socket.io/backend
runRenderingContext()        -->   runRenderingContext()
drawParticipant() x N        -->   drawParticipant() x N (same positions)
drawImage() (background)     -->   drawImage() (same background)
```

All participants must be in immersive mode and rendering the same layout. The host typically controls layout changes and broadcasts them via your backend (Socket.io, WebSocket).

## Quick Start

```javascript
import zoomSdk from '@zoom/appssdk';

await zoomSdk.config({
  capabilities: [
    'runRenderingContext', 'closeRenderingContext',
    'drawParticipant', 'clearParticipant',
    'drawImage', 'clearImage',
    'getMeetingParticipants', 'onParticipantChange'
  ],
  version: '0.16'
});

// Start immersive mode
await zoomSdk.runRenderingContext({ view: 'immersive' });

// Get participants and layout them
const { participants } = await zoomSdk.getMeetingParticipants();
// ... position participants with drawParticipant()
```

## Performance Considerations

- Pre-render backgrounds to a single canvas image
- Minimize drawImage calls during animations
- Use requestAnimationFrame for smooth transitions
- Test on lower-end hardware (not everyone has a fast machine)
- Keep zIndex values in 0-10 range

## Detailed Guides

- **[Layers Immersive Example](../../zoom-apps-sdk/examples/layers-immersive.md)** - Complete podcast layout code
- **[Layers API Reference](../../zoom-apps-sdk/references/layers-api.md)** - All drawing methods
- **[Camera Mode Example](../../zoom-apps-sdk/examples/layers-camera.md)** - Virtual camera overlays
- **Sample app**: https://github.com/zoom/zoomapps-customlayout-js

## Skill Chain

```
zoom-apps-sdk (Layers API)  -->  oauth (authorization)
     |
     v
zoom-rest-api (optional: meeting management)
```
````

</details>
