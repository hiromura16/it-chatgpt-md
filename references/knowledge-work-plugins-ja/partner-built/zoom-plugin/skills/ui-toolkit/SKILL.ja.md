# 画面部品集

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/ui-toolkit/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/ui-toolkit/SKILL.md`

## 定義情報

- 登録名　`ui-toolkit/web`
- 用途　「Zoom Video SDK UI Toolkit のリファレンススキル。React UI をビルドする際、フルカスタムビデオSDKインターフェースを構築する代わりに、Web動画ワークフローにルーティングした後に使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「ui toolskit」の使い方
  - 「Zoomイン」
  - 「プレビルドビデオui」
  - 「ビデオ会議ui」
  - 「Zoomビデオuiツールキット」
  - 「uitoolkit」の
  - 「既製のZoomui」


# ZoomビデオSDK UIツールキット

ビルド済みのZoom Video SDK UI ToolkitのWeb上の背景参照。 優先 `choose-zoom-approach` ユーザーがまだミーティングSDKが必要な場合は、まず最初に。

**公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
**API リファレンス**: https://marketplacefront.zoom.us/sdk/uitoolkit/web/
**NPMパッケージ**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
**ライブデモ**: https://sdk.zoom.com/videosdk-uitoolkit

## クイックリンク

**UI Toolkit に新しいものがありますか? このパスに従ってください。**

1. **最初の手順** - 5分で走る(以下参照)
2. **JWT認証** - サーバー側のトークン生成(必須)
3. **複合対部品** - あなたのアプローチを選択する 
4. **フレームワークの統合** - React、Vue、Angular、Next.js パターン
5. **統合インデックス** - このファイルで下のセクションを参照してください。

**問題がありますか?**
- セッションが参加しない → JWT認証(最も一般的な問題)をチェック
- React 18 のピア依存エラー → インストールセクションを参照してください
- CSS がロードされていない → 参照 [問題への対処](troubleshooting/common-issues.md)
- 部品が表示されない → コンポーネントのライフサイクルをチェック
- プレッションライトチェックで開始 → [5分ランブック](RUNBOOK.md)

## 概要

Zoom Video SDK UI Toolkit は、最小限のコードでビデオ会議体験を完成させる **ビルド済みのビデオUIライブラリ** です。 生のビデオSDKとは異なり、UI Toolkit は以下を提供します。

- ✅ **既読のUI** - 箱からプロフェッショナルなビデオインターフェイス
- ✅ **ゼロUIコード** - ビデオレイアウト、コントロール、または参加者管理を構築する必要はありません
- ✅ **フレームワークの非浸透性** - React、Vue、Angular、Next.js、VバニラJS で動作します。
- ✅ **カスタマイズ可能** - 有効化、テーマをカスタマイズする機能を選択する
- ✅ **組み込み機能** - チャット、画面共有、設定、仮想背景を含む

**UI Toolkit を使用するとき:**
- 完全なビデオソリューションをすぐに欲しい
- ZoomのようなUIの一貫性が必要です
- カスタムビデオUIを作成する必要はありません
- 標準的な機能(チャット、共有、参加者)が必要です。

**代わりに未加工ビデオSDKを使用するとき:**
- 完全なカスタムUI制御が必要です
- スタンダードなビデオ体験を制作しています。
- 生のビデオ/オーディオデータへのアクセスが必要です
- 独自のレンダリングパイプラインを構築したい

## インストール

``````text
npm install @zoom/videosdk-zoom-ui-toolkit jsrsasign
npm install -D @types/jsrsasign
``````

**注意:** : インストールしたバージョンのパッケージのピア依存関係(React 18 は一般的に必須)に依存します。

## 最初の手順

### 基本利用(Vanilla JS)

``````text
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const container = document.getElementById("sessionContainer");

const config = {
  videoSDKJWT: "your_jwt_token",
  sessionName: "my-session",
  userName: "John Doe",
  sessionPasscode: "",
  features: ["video", "audio", "share", "chat", "users", "settings"],
};

uitoolkit.joinSession(container, config);

uitoolkit.onSessionJoined(() => {
  console.log("Session joined");
});

uitoolkit.onSessionClosed(() => {
  console.log("Session closed");
});
``````

### Next.js/React 連携

``````text
'use client';

import { useEffect, useRef } from 'react';

export default function VideoSession({ jwt, sessionName, userName }) {
  const containerRef = useRef<HTMLDivElement>(null);
  const uitoolkitRef = useRef<any>(null);

  useEffect(() => {
    let isMounted = true;

    const init = async () => {
      const uitoolkitModule = await import('@zoom/videosdk-zoom-ui-toolkit');
      const uitoolkit = uitoolkitModule.default;
      uitoolkitRef.current = uitoolkit;
      
      // TypeScript が CSS のインポートを疑う場合、アプリの設定でそれらを許可します。
      // (例えばグローバルで `declare module \"*.css\";` )、CSSをインポートするなど
      // ここにインライン化するのではなく、グローバルエントリーポイント(Next.js layout/_app)。
      await import('@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css');

      if (!isMounted || !containerRef.current) return;

      const config: any = {
        videoSDKJWT: jwt,
        sessionName: sessionName,
        userName: userName,
        sessionPasscode: '',
        features: ['video', 'audio', 'share', 'chat', 'users', 'settings'],
      };

      uitoolkit.joinSession(containerRef.current, config);
      uitoolkit.onSessionJoined(() => console.log('Joined'));
      uitoolkit.onSessionClosed(() => console.log('Closed'));
    };

    init();

    return () => {
      isMounted = false;
      if (uitoolkitRef.current && containerRef.current) {
        try {
          uitoolkitRef.current.closeSession(containerRef.current);
        } catch (e) {}
      }
    };
  }, [jwt, sessionName, userName]);

  return <div ref={containerRef} style={{ width: '100%', height: '100vh' }} />;
}
``````

## 利用できる特徴

| 機能 | 説明 |
|---------|-------------|
| `video` | ビデオレイアウトを有効にし、送信/受信ビデオ |
| `audio` | オーディオボタン、送信/受信オーディオを表示 |
| `share` | スクリーン共有 |
| `chat` | セッションメッセージ |
| `users` | 参加リスト |
| `settings` | デバイス選択、仮想背景 |
| `preview` | プレハブカメラ/マイクプレビュー |
| `recording` | クラウド録画(有料プラン) |
| `leave` | セッションボタンを離れる |

## 問題への対処

- [troubleshooting/common-issues.md](troubleshooting/common-issues.md) - CSS、SSR、JWT/セッション参加、カスタマイズ制限

## JWTトークン生成(サーバー・サイド)

**必須** : サーバ上でJWTトークンを生成し、SDKの秘密クライアント側を露出させない。

### Node.js / Next.js API ルート

``````text
import { NextRequest, NextResponse } from 'next/server';
import { KJUR } from 'jsrsasign';

const ZOOM_VIDEO_SDK_KEY = process.env.ZOOM_VIDEO_SDK_KEY;
const ZOOM_VIDEO_SDK_SECRET = process.env.ZOOM_VIDEO_SDK_SECRET;

export async function POST(request: NextRequest) {
  const { sessionName, role, userName } = await request.json();

  if (!sessionName || role === undefined) {
    return NextResponse.json({ error: 'Missing params' }, { status: 400 });
  }

  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 60 * 60 * 2; // 2時間

  const oHeader = { alg: 'HS256', typ: 'JWT' };
  const oPayload = {
    app_key: ZOOM_VIDEO_SDK_KEY,
    role_type: role, // 0 = 参加者、1 = ホスト
    tpc: sessionName,
    version: 1,
    iat,
    exp,
    user_identity: userName || 'User',
  };

  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(oHeader),
    JSON.stringify(oPayload),
    ZOOM_VIDEO_SDK_SECRET
  );

  return NextResponse.json({ signature });
}
``````

### JWTペイロードフィールド

| 項目 | 必須 | 説明 |
|-------|----------|-------------|
| `app_key` | はい | ビデオSDKキー |
| `role_type` | はい | 0 = 参加者、1 = ホスト |
| `tpc` | はい | セッション/トピック名 |
| `version` | はい | 常に 1 |
| `iat` | はい | 発行(Unix タイムスタンプ) |
| `exp` | はい | 有効期限(Unixのタイムスタンプ) |
| `user_identity` | いいえ | ユーザー識別子 |

## API リファレンス

### コアメソッド

``````text
uitoolkit.joinSession(container, config);
uitoolkit.closeSession(container);
``````

### イベントリスナー

``````text
uitoolkit.onSessionJoined(callback);
uitoolkit.onSessionClosed(callback);
uitoolkit.offSessionJoined(callback);
uitoolkit.offSessionClosed(callback);
``````

### コンポーネントメソッド

``````text
uitoolkit.showChatComponent(container);
uitoolkit.hideChatComponent(container);
uitoolkit.showUsersComponent(container);
uitoolkit.hideUsersComponent(container);
uitoolkit.showControlsComponent(container);
uitoolkit.hideControlsComponent(container);
uitoolkit.showSettingsComponent(container);
uitoolkit.hideSettingsComponent(container);
uitoolkit.hideAllComponents();
``````

## CDN 利用(ビルドステップなし)

``````text
<link rel="stylesheet" href="https://source.zoom.us/uitoolkit/2.3.5-1/videosdk-zoom-ui-toolkit.css" />
<script src="https://source.zoom.us/uitoolkit/2.3.5-1/videosdk-zoom-ui-toolkit.min.umd.js"></script>

<div id="sessionContainer"></div>

<script>
  const uitoolkit = window.UIToolkit;
  
  uitoolkit.joinSession(document.getElementById('sessionContainer'), {
    videoSDKJWT: 'your_jwt',
    sessionName: 'my-session',
    userName: 'User',
    features: ['video', 'audio', 'chat']
  });
</script>
``````

## basePath で Next.js を

サブパスでNext.jsをデプロイする場合:

``````text
// 次回.config.ts
const nextConfig = {
  basePath: "/your-app-path",
  assetPrefix: "/your-app-path",
};
``````

完全なパスで API のルートを取得する:
``````text
fetch('/your-app-path/api/token', { ... })
``````

## 前提条件

1. **ZoomビデオSDKの資格情報** から [Zoomマーケットプレイス](https://marketplace.zoom.us/)
2. **反応する** インストールしたUI Toolkitパッケージと互換性のあるバージョン(ピアデプスのチェック、React 18は共通)
3. **サーバーサイドJWT生成**(SDKの秘密を露出しない)
4. **現代ブラウザ** WebRTC対応

## ブラウザのサポート

| ブラウザ | バージョン |
|---------|---------|
| クロム染料 | 78+ |
| フィリッシュ | 76+ |
| サファリ | 14.1+ |
| エッジ | 79+ |

## よくある問題

| 問題 | 解決方法 |
|-------|----------|
| `peer react@"^18.0.0"` エラー | インストールされたUI Toolkitパッケージで必要なReactバージョンを使用する(ピアデプスのチェック、React 18は共通) |
| CSS インポート TypeScript エラー | TS/CSS の処理(グローバル `*.css` モジュール宣言を優先)の設定、サブウェイトデモを除く `@ts-ignore` を避けます。 |
| Config 型エラー | 設定を`any`としてタイプして下さい |
| API は HTML を JSON ではなく返します | 取得するURLでベースパスをチェック |

## 参考資料

- **GitHub**: https://github.com/zoom/videosdk-zoom-ui-toolkit-web
- **UI Toolkit ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **Authエンドポイント サンプル**: https://github.com/zoom/videosdk-auth-endpoint-sample
- **マーケットプレイス**: https://marketplace.zoom.us/

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

すべてのUI Toolkit文書の完全ナビゲーション。

## ここからスタート

UI Toolkit に新しいものがありますか? この学習パスに従ってください。

1. [SKILL.md](SKILL.ja.md) - 概要とクイックスタート
2. [5分ランブック](RUNBOOK.md) - ディープデバッグ前のプリフライトチェック
3. **クイックスタートガイド** - 作業コード5分(スキルmd参照)
4. **JWT認証** - サーバー側のトークン生成(スキルを参照してください。md)
5. **モードを選択** - 複合対コンポーネント(スキルを参照してください。md)

## 経営理念

UI Toolkitの仕組みについて:

- **複合対部品** - UI Toolkitを使用する2つの方法(スキルを参照してください。md)
- **UI Toolkitアーキテクチャ** - 内部でビデオSDKをラップする方法
- **機能構成** - 機能の理解オプション構造
- **セッションライフサイクル** - 参加 → アクティブ → 退去 → 破壊の流れ

## 447 完全なガイド

### はじめに
- **インストール** - NPM インストールと React 18 の設定 (スキルを参照してください。md)
- **クイックスタート - コンポジット** - 1つのコンテナーでフルUI(スキルを参照してください。md)
- **クイックスタート - コンポーネント** - 個々のUIピース(スキルを参照してください。md)
- **JWT認証** - サーバー側のトークン生成(スキルを参照してください。md)

### フレームワークの統合
- **React の統合** - ホック、useEffectパターン(スキルを参照してください。md)
- **Vue.js の統合** - コンポジションAPIとオプションAPI(スキル.md 参照)
- **角の統合** - コンポーネントのライフサイクル (スキルを参照してください。md)
- **Next.js の統合** - App ルーター、サーバーコンポーネント (詳細は craft.md)
- **バニラ JavaScript** - フレームワーク使用量なし(スキルmd参照)

### 高度なトピック
- **コンポーネントのライフサイクル** - マウント、アンマウント、クリーンアップパターン
- **イベントリスナー** - セッションイベントへの反応
- **セッション管理** - プログラマティックコントロール
- **品質管理統計** - モニター接続品質
- **カスタムテーマ** - テーマのカスタマイズ
- **バーチャルの背景** - カスタム背景画像

## javascript APIリファレンス

API のドキュメントを完成:

- **コアメソッド** (スキル・md 参照)
  - `joinSession()` - ビデオセッションを開始する
  - `closeSession()` - セッションを終了し、UIを削除
  - `destroy()` - UI Toolkitインスタンスをクリーンアップ
  - `leaveSession()` - UIを破壊することなく残します

- **コンポーネントメソッド** (スキル・md 参照)
  - `showControlsComponent()` - ディスプレイコントロールバー
  - `showChatComponent()` - チャットパネルの表示
  - `showUsersComponent()` - 参加者リストの表示
  - `showSettingsComponent()` - ディスプレイ設定パネル
  - `hideAllComponents()` - すべてのコンポーネントを非表示

- **イベントリスナー** (スキル・md 参照)
  - `onSessionJoined()` - セッションが正常に参加しました
  - `onSessionClosed()` - セッション終了
  - `onSessionDestroyed()` - UI Toolkitが破壊された
  - `onViewTypeChange()` - モード変更の表示
  - `on()` - ビデオSDKイベントの購読
  - `off()` - イベントから退会

- **情報方法** (スキル・md 参照)
  - `getSessionInfo()` - セッションの詳細を取得する
  - `getCurrentUserInfo()` - 現在のユーザーを取得する
  - `getAllUser()` - 参加者全員にご参加ください
  - `getClient()` - ビデオSDKクライアントのフォローを解除
  - `version()` - バージョン情報の取得

- **制御方法** (スキル・md 参照)
  - `changeViewType()` - スイッチビューモード
  - `mirrorVideo()` - ミラーセルフビデオ
  - `isSupportCustomLayout()` - デバイスサポートをチェック

- **統計方法** (スキル・md 参照)
  - `subscribeAudioStatisticData()` - オーディオ品質スタット
  - `subscribeVideoStatisticData()` - ビデオ品質統計
  - `subscribeShareStatisticData()` - 品質に関する統計情報を共有する

## ◀ 設定

- **機能構成** (スキル・md 参照)
  - `featuresOptions` 構造
  - 音声/ビデオオプション
  - Chat, Users, Settings
  - バーチャルの背景
  - 記録、キャプション(有料機能)
  - テーマのカスタマイズ
  - モードを見る

- **セッション構成** (スキル・md 参照)
  - 必須: `videoSDKJWT` , `sessionName` , `userName`
  - オプション: `sessionPasscode` , `sessionIdleTimeoutMins`
  - デバッグモード
  - ウェブエンドポイント
  - 言語設定

## ✨ トラブルシューティング

### よくある問題
- React 18 のピア依存性エラー
- JWTトークン無効
- CSS がロードされない
- 部品は示しません
- セッション参加失敗

参照: [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

### フレームワーク固有の問題
- 反応:SSR、水和、クリーンアップ
- ヴュ: 反応、ライフサイクル
- 角:モジュールの輸入、AOT
- Next.js: App Router, basePath の使い方

### セッションの問題
- 認証障害
- 接続の問題
- ビデオ/オーディオが機能しない
- 画面共有の問題

## 📦 Sample Applications

**オフィシャルリポジトリ**:

| フレームワーク | リポジトリ | 主な機能 |
|-----------|------------|--------------|
| 反応する | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | ホック、TypeScript |
| Vue.js | [videosdk-zoom-ui-toolkit-vuejs-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample) | コンポジションAPI |
| アナギュラー | [videosdk-zoom-ui-toolkit-angular-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample) | サービス、ガード |
| JavaScript | [videosdk-zoom-ui-toolkit-javascript-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample) | バニラJS |
| Authエンドポイント | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | Node.js JWTの特長 |

## コネクターの外部リソース

- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/uitoolkit/web/
- **NPMパッケージ**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **マーケットプレイス**: https://marketplace.zoom.us/
- **開発者フォーラム**: https://devforum.zoom.us/
- **ライブデモ**: https://sdk.zoom.com/videosdk-uitoolkit
- **変更履歴**: https://developers.zoom.us/changelog/ui-toolkit/web/

## Mackerel学習パス

### 初心者向け
1. 読む [SKILL.md](SKILL.ja.md) 概要
2. クイックスタート - 複合
3. サーバ上でJWTを生成
4. 初回セッションに参加
5. 利用可能な機能の探索

### 中間体
1. コンポーネントモードを試す
2. イベントリスナーの追加
3. テーマをカスタマイズ
4. 仮想背景を追加する
5. フレームワークと統合

### アドバンスト
1. ビデオSDKのベースリング
2. 質の高い統計を購読する
3. すべての端の箱を扱います
4. カスタムレイアウトの実装
5. 制作準備アプリの構築

## クイックリファレンスカード

### 最小限の作業例

``````text
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const config = {
  videoSDKJWT: "YOUR_JWT",
  sessionName: "test-session",
  userName: "User",
  featuresOptions: {
    video: { enable: true },
    audio: { enable: true }
  }
};

uitoolkit.joinSession(document.getElementById("container"), config);
uitoolkit.onSessionJoined(() => console.log("Joined"));
uitoolkit.onSessionClosed(() => uitoolkit.destroy());
``````

### 会員規約

1. ✅ **常に** JWTサーバー側を生成
2. ✅ **常に** コール `destroy()` クリーンアップ
3. ✅ **常に** React 18 を使う (17/19 ではない)
4. ✅ **常に** CSS ファイルをインポートする
5. 〇 **決してない** SDK の秘密クライアント側を割く
6. 〇 **決してない** スキップ `onSessionClosed` クリーンアップ
7. ❌ **決してない** コンポーネントを呼び出しる前に `joinSession`

## UXサポート

- **開発者フォーラム**: https://devforum.zoom.us/
- **開発者サポート**: https://developers.zoom.us/support/
- **プレミアサポート**: https://explore.zoom.us/en/support-plans/developer/

---

**ナビゲーション**: [← SKILL.mdに戻る](SKILL.ja.md)

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: ui-toolkit/web
description: "Reference skill for Zoom Video SDK UI Toolkit. Use after routing to a web video workflow when you want prebuilt React UI instead of building a fully custom Video SDK interface."
user-invocable: false
triggers:
  - "ui toolkit"
  - "zoom ui"
  - "prebuilt video ui"
  - "video conferencing ui"
  - "zoom video ui toolkit"
  - "uitoolkit"
  - "ready-made zoom ui"
---

# Zoom Video SDK UI Toolkit

Background reference for the prebuilt Zoom Video SDK UI Toolkit on web. Prefer `choose-zoom-approach` first when the user might still need Meeting SDK instead.

**Official Documentation**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
**API Reference**: https://marketplacefront.zoom.us/sdk/uitoolkit/web/
**NPM Package**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
**Live Demo**: https://sdk.zoom.com/videosdk-uitoolkit

## Quick Links

**New to UI Toolkit? Follow this path:**

1. **Quick Start** - Get running in 5 minutes (see below)
2. **JWT Authentication** - Server-side token generation (required)
3. **Composite vs Components** - Choose your approach  
4. **Framework Integration** - React, Vue, Angular, Next.js patterns
5. **Integrated Index** - see the section below in this file

**Having issues?**
- Session not joining → Check JWT Authentication (most common issue)
- React 18 peer dependency error → See Installation section
- CSS not loading → See [Troubleshooting](troubleshooting/common-issues.md)
- Components not showing → Check Component Lifecycle
- Start with preflight checks → [5-Minute Runbook](RUNBOOK.md)

## Overview

The Zoom Video SDK UI Toolkit is a **pre-built video UI library** that renders complete video conferencing experiences with minimal code. Unlike the raw Video SDK, the UI Toolkit provides:

- ✅ **Ready-to-use UI** - Professional video interface out of the box
- ✅ **Zero UI code** - No need to build video layouts, controls, or participant management
- ✅ **Framework agnostic** - Works with React, Vue, Angular, Next.js, vanilla JS
- ✅ **Highly customizable** - Choose which features to enable, customize themes
- ✅ **Built-in features** - Chat, screen share, settings, virtual backgrounds included

**When to use UI Toolkit:**
- You want a complete video solution quickly
- You need Zoom-like UI consistency
- You don't want to build custom video UI
- You need standard features (chat, share, participants)

**When to use raw Video SDK instead:**
- You need complete custom UI control
- You're building a non-standard video experience
- You need access to raw video/audio data
- You want to build your own rendering pipeline

## Installation

```bash
npm install @zoom/videosdk-zoom-ui-toolkit jsrsasign
npm install -D @types/jsrsasign
```

**Note**: React support depends on the UI Toolkit version. Check the package peer dependencies for your installed version (React 18 is commonly required).

## Quick Start

### Basic Usage (Vanilla JS)

```javascript
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const container = document.getElementById("sessionContainer");

const config = {
  videoSDKJWT: "your_jwt_token",
  sessionName: "my-session",
  userName: "John Doe",
  sessionPasscode: "",
  features: ["video", "audio", "share", "chat", "users", "settings"],
};

uitoolkit.joinSession(container, config);

uitoolkit.onSessionJoined(() => {
  console.log("Session joined");
});

uitoolkit.onSessionClosed(() => {
  console.log("Session closed");
});
```

### Next.js / React Integration

```typescript
'use client';

import { useEffect, useRef } from 'react';

export default function VideoSession({ jwt, sessionName, userName }) {
  const containerRef = useRef<HTMLDivElement>(null);
  const uitoolkitRef = useRef<any>(null);

  useEffect(() => {
    let isMounted = true;

    const init = async () => {
      const uitoolkitModule = await import('@zoom/videosdk-zoom-ui-toolkit');
      const uitoolkit = uitoolkitModule.default;
      uitoolkitRef.current = uitoolkit;
      
      // If TypeScript complains about CSS imports, configure your app to allow them
      // (for example via a global `declare module \"*.css\";`), or import the CSS from
      // a global entrypoint (Next.js layout/_app) instead of inlining here.
      await import('@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css');

      if (!isMounted || !containerRef.current) return;

      const config: any = {
        videoSDKJWT: jwt,
        sessionName: sessionName,
        userName: userName,
        sessionPasscode: '',
        features: ['video', 'audio', 'share', 'chat', 'users', 'settings'],
      };

      uitoolkit.joinSession(containerRef.current, config);
      uitoolkit.onSessionJoined(() => console.log('Joined'));
      uitoolkit.onSessionClosed(() => console.log('Closed'));
    };

    init();

    return () => {
      isMounted = false;
      if (uitoolkitRef.current && containerRef.current) {
        try {
          uitoolkitRef.current.closeSession(containerRef.current);
        } catch (e) {}
      }
    };
  }, [jwt, sessionName, userName]);

  return <div ref={containerRef} style={{ width: '100%', height: '100vh' }} />;
}
```

## Available Features

| Feature | Description |
|---------|-------------|
| `video` | Enable video layout and send/receive video |
| `audio` | Show audio button, send/receive audio |
| `share` | Screen sharing |
| `chat` | In-session messaging |
| `users` | Participant list |
| `settings` | Device selection, virtual background |
| `preview` | Pre-join camera/mic preview |
| `recording` | Cloud recording (paid plan) |
| `leave` | Leave/end session button |

## Troubleshooting

- **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)** - CSS, SSR, JWT/session join, customization limits

## JWT Token Generation (Server-Side)

**Required**: Generate JWT tokens on your server, never expose SDK secret client-side.

### Node.js / Next.js API Route

```typescript
import { NextRequest, NextResponse } from 'next/server';
import { KJUR } from 'jsrsasign';

const ZOOM_VIDEO_SDK_KEY = process.env.ZOOM_VIDEO_SDK_KEY;
const ZOOM_VIDEO_SDK_SECRET = process.env.ZOOM_VIDEO_SDK_SECRET;

export async function POST(request: NextRequest) {
  const { sessionName, role, userName } = await request.json();

  if (!sessionName || role === undefined) {
    return NextResponse.json({ error: 'Missing params' }, { status: 400 });
  }

  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + 60 * 60 * 2; // 2 hours

  const oHeader = { alg: 'HS256', typ: 'JWT' };
  const oPayload = {
    app_key: ZOOM_VIDEO_SDK_KEY,
    role_type: role, // 0 = participant, 1 = host
    tpc: sessionName,
    version: 1,
    iat,
    exp,
    user_identity: userName || 'User',
  };

  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(oHeader),
    JSON.stringify(oPayload),
    ZOOM_VIDEO_SDK_SECRET
  );

  return NextResponse.json({ signature });
}
```

### JWT Payload Fields

| Field | Required | Description |
|-------|----------|-------------|
| `app_key` | Yes | Your Video SDK Key |
| `role_type` | Yes | 0 = participant, 1 = host |
| `tpc` | Yes | Session/topic name |
| `version` | Yes | Always 1 |
| `iat` | Yes | Issued at (Unix timestamp) |
| `exp` | Yes | Expiration (Unix timestamp) |
| `user_identity` | No | User identifier |

## API Reference

### Core Methods

```javascript
uitoolkit.joinSession(container, config);
uitoolkit.closeSession(container);
```

### Event Listeners

```javascript
uitoolkit.onSessionJoined(callback);
uitoolkit.onSessionClosed(callback);
uitoolkit.offSessionJoined(callback);
uitoolkit.offSessionClosed(callback);
```

### Component Methods

```javascript
uitoolkit.showChatComponent(container);
uitoolkit.hideChatComponent(container);
uitoolkit.showUsersComponent(container);
uitoolkit.hideUsersComponent(container);
uitoolkit.showControlsComponent(container);
uitoolkit.hideControlsComponent(container);
uitoolkit.showSettingsComponent(container);
uitoolkit.hideSettingsComponent(container);
uitoolkit.hideAllComponents();
```

## CDN Usage (No Build Step)

```html
<link rel="stylesheet" href="https://source.zoom.us/uitoolkit/2.3.5-1/videosdk-zoom-ui-toolkit.css" />
<script src="https://source.zoom.us/uitoolkit/2.3.5-1/videosdk-zoom-ui-toolkit.min.umd.js"></script>

<div id="sessionContainer"></div>

<script>
  const uitoolkit = window.UIToolkit;
  
  uitoolkit.joinSession(document.getElementById('sessionContainer'), {
    videoSDKJWT: 'your_jwt',
    sessionName: 'my-session',
    userName: 'User',
    features: ['video', 'audio', 'chat']
  });
</script>
```

## Next.js with basePath

When deploying Next.js under a subpath:

```typescript
// next.config.ts
const nextConfig = {
  basePath: "/your-app-path",
  assetPrefix: "/your-app-path",
};
```

Fetch API routes with full path:
```typescript
fetch('/your-app-path/api/token', { ... })
```

## Prerequisites

1. **Zoom Video SDK credentials** from [Zoom Marketplace](https://marketplace.zoom.us/)
2. **React** version compatible with your installed UI Toolkit package (check peer deps; React 18 is common)
3. **Server-side JWT generation** (never expose SDK secret)
4. **Modern browser** with WebRTC support

## Browser Support

| Browser | Version |
|---------|---------|
| Chrome | 78+ |
| Firefox | 76+ |
| Safari | 14.1+ |
| Edge | 79+ |

## Common Issues

| Issue | Solution |
|-------|----------|
| `peer react@"^18.0.0"` error | Use the React version required by the installed UI Toolkit package (check peer deps; React 18 is common) |
| CSS import TypeScript error | Configure TS/CSS handling (prefer a global `*.css` module declaration); avoid `@ts-ignore` except in throwaway demos |
| Config type error | Type config as `any` |
| API returns HTML not JSON | Check basePath in fetch URL |

## Resources

- **GitHub**: https://github.com/zoom/videosdk-zoom-ui-toolkit-web
- **UI Toolkit Docs**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **Auth Endpoint Sample**: https://github.com/zoom/videosdk-auth-endpoint-sample
- **Marketplace**: https://marketplace.zoom.us/

---

## Integrated Index

_This section was migrated from `SKILL.md`._

Complete navigation for all UI Toolkit documentation.

## 📚 Start Here

New to the UI Toolkit? Follow this learning path:

1. **[SKILL.md](SKILL.md)** - Main overview and quick start
2. **[5-Minute Runbook](RUNBOOK.md)** - Preflight checks before deep debugging
3. **Quick Start Guide** - Working code in 5 minutes (see skill.md)
4. **JWT Authentication** - Server-side token generation (see skill.md)
5. **Choose Your Mode** - Composite vs Components (see skill.md)

## 🎯 Core Concepts

Understanding how UI Toolkit works:

- **Composite vs Components** - Two ways to use UI Toolkit (see skill.md)
- **UI Toolkit Architecture** - How it wraps Video SDK internally
- **Feature Configuration** - Understanding featuresOptions structure
- **Session Lifecycle** - Join → Active → Leave/Close → Destroy flow

## 📖 Complete Guides

### Getting Started
- **Installation** - NPM install and React 18 setup (see skill.md)
- **Quick Start - Composite** - Full UI in one container (see skill.md)
- **Quick Start - Components** - Individual UI pieces (see skill.md)
- **JWT Authentication** - Server-side token generation (see skill.md)

### Framework Integration
- **React Integration** - Hooks, useEffect patterns (see skill.md)
- **Vue.js Integration** - Composition API and Options API (see skill.md)
- **Angular Integration** - Component lifecycle (see skill.md)
- **Next.js Integration** - App Router, Server Components (see skill.md)
- **Vanilla JavaScript** - No framework usage (see skill.md)

### Advanced Topics
- **Component Lifecycle** - Mount, unmount, cleanup patterns
- **Event Listeners** - React to session events
- **Session Management** - Programmatic control
- **Quality Statistics** - Monitor connection quality
- **Custom Themes** - Theme customization
- **Virtual Backgrounds** - Custom background images

## 📚 API Reference

Complete API documentation:

- **Core Methods** (see skill.md)
  - `joinSession()` - Start a video session
  - `closeSession()` - End session and remove UI
  - `destroy()` - Clean up UI Toolkit instance
  - `leaveSession()` - Leave without destroying UI

- **Component Methods** (see skill.md)
  - `showControlsComponent()` - Display control bar
  - `showChatComponent()` - Display chat panel
  - `showUsersComponent()` - Display participants list
  - `showSettingsComponent()` - Display settings panel
  - `hideAllComponents()` - Hide all components

- **Event Listeners** (see skill.md)
  - `onSessionJoined()` - Session joined successfully
  - `onSessionClosed()` - Session ended
  - `onSessionDestroyed()` - UI Toolkit destroyed
  - `onViewTypeChange()` - View mode changed
  - `on()` - Subscribe to Video SDK events
  - `off()` - Unsubscribe from events

- **Information Methods** (see skill.md)
  - `getSessionInfo()` - Get session details
  - `getCurrentUserInfo()` - Get current user
  - `getAllUser()` - Get all participants
  - `getClient()` - Get underlying Video SDK client
  - `version()` - Get version info

- **Control Methods** (see skill.md)
  - `changeViewType()` - Switch view mode
  - `mirrorVideo()` - Mirror self video
  - `isSupportCustomLayout()` - Check device support

- **Statistics Methods** (see skill.md)
  - `subscribeAudioStatisticData()` - Audio quality stats
  - `subscribeVideoStatisticData()` - Video quality stats
  - `subscribeShareStatisticData()` - Share quality stats

## 🔧 Configuration

- **Feature Configuration** (see skill.md)
  - `featuresOptions` structure
  - Audio/Video options
  - Chat, Users, Settings
  - Virtual Background
  - Recording, Captions (paid features)
  - Theme customization
  - View modes

- **Session Configuration** (see skill.md)
  - Required: `videoSDKJWT`, `sessionName`, `userName`
  - Optional: `sessionPasscode`, `sessionIdleTimeoutMins`
  - Debug mode
  - Web endpoint
  - Language settings

## ⚠️ Troubleshooting

### Common Issues
- React 18 peer dependency error
- JWT token invalid
- CSS not loading
- Components not showing
- Session join failures

See: **[troubleshooting/common-issues.md](troubleshooting/common-issues.md)**

### Framework-Specific Issues
- React: SSR, hydration, cleanup
- Vue: Reactivity, lifecycle
- Angular: Module imports, AOT
- Next.js: App Router, basePath

### Session Issues
- Authentication failures
- Connection problems
- Video/audio not working
- Screen share issues

## 📦 Sample Applications

**Official Repositories**:

| Framework | Repository | Key Features |
|-----------|------------|--------------|
| React | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | Hooks, TypeScript |
| Vue.js | [videosdk-zoom-ui-toolkit-vuejs-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample) | Composition API |
| Angular | [videosdk-zoom-ui-toolkit-angular-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample) | Services, Guards |
| JavaScript | [videosdk-zoom-ui-toolkit-javascript-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample) | Vanilla JS |
| Auth Endpoint | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | Node.js JWT |

## 🌐 External Resources

- **Official Documentation**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **API Reference**: https://marketplacefront.zoom.us/sdk/uitoolkit/web/
- **NPM Package**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **Marketplace**: https://marketplace.zoom.us/
- **Developer Forum**: https://devforum.zoom.us/
- **Live Demo**: https://sdk.zoom.com/videosdk-uitoolkit
- **Changelog**: https://developers.zoom.us/changelog/ui-toolkit/web/

## 🎓 Learning Path

### Beginner
1. Read [SKILL.md](SKILL.md) overview
2. Follow Quick Start - Composite
3. Generate JWT on server
4. Join your first session
5. Explore available features

### Intermediate
1. Try Component Mode
2. Add event listeners
3. Customize theme
4. Add virtual backgrounds
5. Integrate with your framework

### Advanced
1. Access underlying Video SDK
2. Subscribe to quality statistics
3. Handle all edge cases
4. Implement custom layouts
5. Build production-ready app

## 📋 Quick Reference Card

### Minimal Working Example

```javascript
import uitoolkit from "@zoom/videosdk-zoom-ui-toolkit";
import "@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css";

const config = {
  videoSDKJWT: "YOUR_JWT",
  sessionName: "test-session",
  userName: "User",
  featuresOptions: {
    video: { enable: true },
    audio: { enable: true }
  }
};

uitoolkit.joinSession(document.getElementById("container"), config);
uitoolkit.onSessionJoined(() => console.log("Joined"));
uitoolkit.onSessionClosed(() => uitoolkit.destroy());
```

### Must-Remember Rules

1. ✅ **Always** generate JWT server-side
2. ✅ **Always** call `destroy()` on cleanup
3. ✅ **Always** use React 18 (not 17/19)
4. ✅ **Always** import CSS file
5. ❌ **Never** expose SDK secret client-side
6. ❌ **Never** skip `onSessionClosed` cleanup
7. ❌ **Never** call components before `joinSession`

## 📞 Support

- **Developer Forum**: https://devforum.zoom.us/
- **Developer Support**: https://developers.zoom.us/support/
- **Premier Support**: https://explore.zoom.us/en/support-plans/developer/

---

**Navigation**: [← Back to SKILL.md](SKILL.md)

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
