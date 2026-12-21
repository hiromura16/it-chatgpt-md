# Zoomアプリマーケットプレイス

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/marketplace.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/marketplace.md`

# Zoomアプリマーケットプレイス

Zoomマーケットプレイス開発者ポータルをナビゲートします。

## 概要

[Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)は、Zoomアプリを作成、設定、公開する場所です。

## はじめに

1. 行き方 [マーケットプレイス.zoom.us](https://marketplace.zoom.us/)
2. Zoomアカウントでサインイン
3. クリック **開発** → **アプリのビルド**
4. アプリの種類を選択してください
5. アプリの設定

## ポータルセクション

### 開発

- **アプリのビルド** - 新しいアプリを作成する
- **管理する** - 既存のアプリを編集する
- **ログアウト** - API と Webhook のログを表示

### アプリの構成

| セクション | 目的 |
|---------|---------|
| **アプリの認証** | SDK キー/シークレット、クライアント ID/シークレット |
| **スコープ** | OAuth 権限の設定 |
| **機能** | ミーティングSDK、ビデオSDK、Webhooksを有効にする |
| **アクティベーション** | アプリのインストール可能にする |

## SDKのダウンロード

**重要:** 署名後、マーケットプレイスからSDKやビデオSDKを配布します。公開パッケージマネージャでは利用できません(npm経由でWeb SDKを除く)。

1. アプリの**資料ダウンロード**セクションに移動します
2. プラットフォームを選択(iOS、Android、Windows、macOS、Linux)
3. SDKパッケージのダウンロード

## 資格情報

### OAuth アプリ

- **クライアントID** - パブリック識別子
- **クライアントシークレット** - 秘密、サーバ側だけを保ちましょう

### SDKアプリ

- **SDKキー** - JWT のペイロードで使用される
- **SDK シークレット** - JWT に署名するために使用される、秘密を保持する

## 出版出版

マーケットプレースに公開するには:

1. 完全なアプリ構成
2. レビューを提出する
3. フィードバックをアドレス
4. 承認取得
5. ライブを行く

## 参考資料

- **マーケットプレイス**: https://marketplace.zoom.us/
- **開発者ドキュメント**: https://developers.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Zoom App Marketplace

Navigate the Zoom Marketplace developer portal.

## Overview

The [Zoom App Marketplace](https://marketplace.zoom.us/) is where you create, configure, and publish Zoom apps.

## Getting Started

1. Go to [marketplace.zoom.us](https://marketplace.zoom.us/)
2. Sign in with your Zoom account
3. Click **Develop** → **Build App**
4. Choose app type
5. Configure app settings

## Portal Sections

### Develop

- **Build App** - Create new apps
- **Manage** - Edit existing apps
- **Logs** - View API and webhook logs

### App Configuration

| Section | Purpose |
|---------|---------|
| **App Credentials** | SDK Key/Secret, Client ID/Secret |
| **Scopes** | Configure OAuth permissions |
| **Feature** | Enable Meeting SDK, Video SDK, Webhooks |
| **Activation** | Make app installable |

## SDK Downloads

**Important:** Meeting SDK and Video SDK must be downloaded from Marketplace after signing in. They are not available on public package managers (except Web SDKs via npm).

1. Go to your app's **Download** section
2. Select platform (iOS, Android, Windows, macOS, Linux)
3. Download SDK package

## Credentials

### OAuth Apps

- **Client ID** - Public identifier
- **Client Secret** - Keep secret, server-side only

### SDK Apps

- **SDK Key** - Used in JWT payload
- **SDK Secret** - Used to sign JWT, keep secret

## Publishing

To publish to Marketplace:

1. Complete app configuration
2. Submit for review
3. Address feedback
4. Get approved
5. Go live

## Resources

- **Marketplace**: https://marketplace.zoom.us/
- **Developer docs**: https://developers.zoom.us/
````

</details>
