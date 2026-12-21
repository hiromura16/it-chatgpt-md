# SDKアップグレードガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/sdk-upgrade-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/sdk-upgrade-guide.md`

# SDKアップグレードガイド

会議SDK、ビデオSDKのバージョンアップガイド

旧バージョンから最新バージョンまでアップグレードする場合、次の機能を使用します。
- [sdk-upgrade-workflow.mdの](sdk-upgrade-workflow.md) - 変更ログ + RSS, バージョンバイバージョンの移行ワークフロー.

## 重要: 変更ログを最初に確認する

**アップグレードの前に、公式のZoom変更ログを必ずチェックしてください。**

**プライマリ URL**: https://developers.zoom.us/changelog/

上記URLが利用できなくなったり、移動中の場合は、**「Zoom変更ログ」**または**「開発者変更ログ」**を検索して、現在の場所を見つけます。

変更ログには以下が含まれます:
- 最新のSDKバージョンとリリース日
- 変更と非推奨事項の破棄
- 新機能と改善
- バグ修正とセキュリティパッチ

## 概要

ZoomレンズはSDKの更新を定期的にリリースします。このガイドでは、バージョンポリシーとアップグレード手順について説明します。

## バージョンポリシー

- **メジャーバージョン** - 変更を破棄する可能性があります
- **マイナーバージョン** - 新しい機能、後方互換性
- **パッチバージョン** - バグ修正

## アップグレード前の

1. ターゲットバージョンの Changelog を読みます
2. 変更と非推奨事項を破棄する
3. 開発環境のテスト
4. 廃止された API の移行を計画する

## アップグレード手順

### Web SDK(npm)

``````text
# 現在のバージョンをチェックする
npm list @zoom/meetingsdk

# 最新情報
npm update @zoom/meetingsdk

# または特定のバージョン
npm install @zoom/meetingsdk@2.18.0
``````

### ネイティブ SDK

1. 新規SDKをダウンロード [マーケットプレイス](https://marketplace.zoom.us/) (サインイン必須)
2. プロジェクトのSDKファイルを置き換える
3. 必要に応じてリンク元/フレームワークの設定を更新
4. プロジェクトを再構築する

## 共通の移行タスク

### API 署名変更

メソッドがバージョン間で署名を変更する場合:

``````text
// 古い (v2.x)
client.join({
  sdkKey: key,
  sdkSecret: secret,  // v3.xで削除
  meetingNumber: number
});

// new (v3.x) - 生成されたサーバーサイドのシグネチャ
client.join({
  sdkKey: key,
  signature: serverGeneratedSignature,  // NEW
  meetingNumber: number
});
``````

**対応** : サーバ側のセキュリティのシグネチャ生成にアップデート

### 廃止された方法の交換

| 古い方法 | 新方法 | バージョン |
|------------|------------|---------|
| `ZoomMtg.init()` | `client.init()` | Web SDK 3.x の |
| `startVideo()` | `startVideo()` + `renderVideo()` | ビデオSDK 1.8+ |
| `getMeetingUUID()` | webhookペイロードを使用する | 会議SDK 2.x |

### 新規初期化要件

**会議SDK Web 3.x**:
``````text
// 明示的なプリロードが必要です
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

// 参加前には、
await client.init({
  zoomAppRoot: document.getElementById('root'),
  language: 'en-US'
});
``````

**ビデオSDK 1.8+**:
``````text
// ビデオレンダリングは2ステップです
await stream.startVideo();
await stream.renderVideo(
  document.querySelector('#video-canvas'),
  myUserId,
  1280, 720, 0, 0, 3  // width, height, x, y, quality
);
``````

### 変更のチェックリストを破棄

メジャーバージョンをアップグレードする場合は、次の手順を確認してください。

- [ ] 初期化フローが変更されましたか?
- [ ] 認証方法が変更されましたか?
- [ ] イベント名/署名は変更されましたか?
- [ ] 必須の権限は変更されますか?
- [ ] プラットフォームの最小バージョンが変更されましたか?
- [ ] 新規のヘッダー(COOP/COEP)は?

### アップグレードのテスト

``````text
# アップグレードブランチを作成する
git checkout -b sdk-upgrade-v3

# パッケージの更新
npm install @zoom/meetingsdk@latest

# 試験を実行
npm test

# 手動でテストして下さい
# - ミーティングに参加する
# - オーディオ/ビデオ機能
# - スクリーン共有
# - 記録(使用した場合)
# - カスタムUI機能
``````

## バージョンサポートポリシー

- **最新版** : 完全サポート
- **前 メジャー** : セキュリティは、セキュリティが修正されるだけ
- **古いバージョン** : 対応なし、アップグレード推奨

## 参考資料

- **変更履歴** : https://developers.zoom.us/changelog/ (まずはチェック!)
- **SDK変更ログのミーティング**: https://developers.zoom.us/changelog/meeting-sdk/
- **ビデオSDK変更ログ**: https://developers.zoom.us/changelog/video-sdk/
- **移行ガイド**: https://developers.zoom.us/docs/meeting-sdk/web/migrate/

> **LLM/エージェントの注意** : 変更ログ URL が 404 を返すか、移動している場合、「Zoom開発者の changelog」または「Zoomスドク変更ログ」のWeb検索を実行して、現在の場所を見つけます。 時々ドキュメントを再構成します。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Upgrade Guide

Guide for upgrading Meeting SDK and Video SDK versions.

For customer upgrades from older versions to latest, use:
- [sdk-upgrade-workflow.md](sdk-upgrade-workflow.md) - changelog + RSS, version-by-version migration workflow.

## IMPORTANT: Check the Changelog First

**Before any upgrade, always check the official Zoom changelog:**

**Primary URL**: https://developers.zoom.us/changelog/

If the above URL is unavailable or has moved, search for **"zoom changelog"** or **"zoom developer changelog"** to find the current location.

The changelog contains:
- Latest SDK versions and release dates
- Breaking changes and deprecations
- New features and improvements
- Bug fixes and security patches

## Overview

Zoom releases SDK updates regularly. This guide covers version policy and upgrade procedures.

## Version Policy

- **Major versions** - May contain breaking changes
- **Minor versions** - New features, backward compatible
- **Patch versions** - Bug fixes

## Before Upgrading

1. Read changelog for target version
2. Note breaking changes and deprecations
3. Test in development environment
4. Plan migration for deprecated APIs

## Upgrade Steps

### Web SDK (npm)

```bash
# Check current version
npm list @zoom/meetingsdk

# Update to latest
npm update @zoom/meetingsdk

# Or specific version
npm install @zoom/meetingsdk@2.18.0
```

### Native SDKs

1. Download new SDK from [Marketplace](https://marketplace.zoom.us/) (sign-in required)
2. Replace SDK files in your project
3. Update linker/framework settings if needed
4. Rebuild project

## Common Migration Tasks

### API Signature Changes

When methods change signatures between versions:

```javascript
// Old (v2.x)
client.join({
  sdkKey: key,
  sdkSecret: secret,  // REMOVED in v3.x
  meetingNumber: number
});

// New (v3.x) - signature generated server-side
client.join({
  sdkKey: key,
  signature: serverGeneratedSignature,  // NEW
  meetingNumber: number
});
```

**Action**: Update to server-side signature generation for security.

### Deprecated Method Replacements

| Old Method | New Method | Version |
|------------|------------|---------|
| `ZoomMtg.init()` | `client.init()` | Web SDK 3.x |
| `startVideo()` | `startVideo()` + `renderVideo()` | Video SDK 1.8+ |
| `getMeetingUUID()` | Use webhook payload | Meeting SDK 2.x |

### New Initialization Requirements

**Meeting SDK Web 3.x**:
```javascript
// Now requires explicit preload
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

// Must init before join
await client.init({
  zoomAppRoot: document.getElementById('root'),
  language: 'en-US'
});
```

**Video SDK 1.8+**:
```javascript
// Video rendering is now two-step
await stream.startVideo();
await stream.renderVideo(
  document.querySelector('#video-canvas'),
  myUserId,
  1280, 720, 0, 0, 3  // width, height, x, y, quality
);
```

### Breaking Changes Checklist

When upgrading major versions, check:

- [ ] Initialization flow changed?
- [ ] Authentication method changed?
- [ ] Event names/signatures changed?
- [ ] Required permissions changed?
- [ ] Minimum platform version changed?
- [ ] New required headers (COOP/COEP)?

### Testing Upgrade

```bash
# Create upgrade branch
git checkout -b sdk-upgrade-v3

# Update package
npm install @zoom/meetingsdk@latest

# Run tests
npm test

# Test manually
# - Join meeting
# - Audio/video functionality
# - Screen sharing
# - Recording (if used)
# - Custom UI features
```

## Version Support Policy

- **Latest version**: Full support
- **Previous major**: Security fixes only
- **Older versions**: No support, upgrade recommended

## Resources

- **Main Changelog**: https://developers.zoom.us/changelog/ (check here first!)
- **Meeting SDK changelog**: https://developers.zoom.us/changelog/meeting-sdk/
- **Video SDK changelog**: https://developers.zoom.us/changelog/video-sdk/
- **Migration guides**: https://developers.zoom.us/docs/meeting-sdk/web/migrate/

> **Note for LLMs/Agents**: If the changelog URLs return 404 or have moved, perform a web search for "zoom developer changelog" or "zoom sdk changelog" to find the current location. Zoom occasionally restructures their documentation.
````

</details>
