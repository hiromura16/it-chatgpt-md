# UI Toolkitで事前ビルドされたビデオUI

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/prebuilt-video-ui.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/prebuilt-video-ui.md`

# UI Toolkitで事前ビルドされたビデオUI

Zoomの既製のUIコンポーネントを使用して数分でビデオ会議アプリを作成できます。

## ユースケース

独自のUIをゼロから構築することなく、Webアプリケーションにビデオ会議をすばやく追加する必要があります。 Zoom Video SDK UI Toolkitは、フレームワーク全体で機能する完全で生産準備の行き届いたビデオインターフェイスを提供します。

## UI Toolkit を使用するとき

- ✅ 速いビデオ会議が必要(時間、週ではない)
- ✅ZoomのようなUIの一貫性を望んで下さい
- ✅ カスタムビデオUIを作成するリソースがないので
- ✅ 標準機能(チャット、共有、参加者、設定)が必要です
- ✅フレームワークアグノスティックソリューション(React、Vue、Angular、バニラJS)を募集

## 使用しない時(未加工ビデオSDKの代わりに使用して下さい)

- 〇 完全なカスタムUI制御が必要
- 〇 建物非標準映像体験 
- ÷ 処理のための未加工ビデオ/オーディオデータへのアクセスが必要
- 〇 カスタムレンダリングパイプラインをしたい

## 建築設計

``````text
┌─────────────────────────────────────────────────────────────┐
│ あなたのWebアプリケーション │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│ │ 御殿様(フロントエンド) React/Vue/Angular/Vanilla 会員規約
│  │                                                        │  │
│  │  ┌──────────────────────────────────────────────┐    │  │
│ │ │ ZoomUIツールキット │ │ │ │
│  │  │  ┌────────────────────────────────────────┐  │    │  │
│ │ │
│ │ │
│ │ │
│ │ │
│ │ │
│ │ │
│  │  │  └────────────────────────────────────────┘  │    │  │
│  │  │                                                │    │  │
│  │  │  ┌────────────────────────────────────────┐  │    │  │
│ │ │ │ ZoomビデオSDK(アンダーリングエンジン) │ │ │ │ │ │
│ │ │
│ │ │
│ │ │
│  │  │  └────────────────────────────────────────┘  │    │  │
│  │  └──────────────────────────────────────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│ │ バックエンド( Node.js/Python/Any ) │ │
│  │  ┌────────────────────────────────────────────────┐  │  │
│ │ │
│ │ │ • 動画 SDK の秘密(Never expose!) を利用 │ │ │ │ │
│ │ │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
``````

## 導入事例

### 1. UI Toolkitをインストール

``````text
npm install @zoom/videosdk-zoom-ui-toolkit
npm install react@18 react-dom@18  # 必須のピア依存性
``````

### 2. サーバー・サイド JWT 生成 (必須)

``````text
// バックエンド: api/zoom-token/route.ts
import { KJUR } from 'jsrsasign';

export async function POST(request) {
  const { sessionName, role, userName } = await request.json();
  
  const payload = {
    app_key: process.env.ZOOM_VIDEO_SDK_KEY,
    role_type: role, // 0 = 参加者、1 = ホスト
    tpc: sessionName,
    version: 1,
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 7200 // 2時間
  };
  
  const token = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }),
    JSON.stringify(payload),
    process.env.ZOOM_VIDEO_SDK_SECRET
  );
  
  return Response.json({ signature: token });
}
``````

### 3. フロントエンドの統合(React例)

``````text
'use client';
import { useEffect, useRef } from 'react';

export default function VideoSession({ sessionName, userName }) {
  const containerRef = useRef<HTMLDivElement>(null);
  const uitoolkitRef = useRef<any>(null);

  useEffect(() => {
    let mounted = true;

    const init = async () => {
      // バックエンドからJWTをフェッチ
      const response = await fetch('/api/zoom-token', {
        method: 'POST',
        body: JSON.stringify({ sessionName, userName, role: 1 })
      });
      const { signature } = await response.json();

      // UI Toolkitのインポート
      const uitoolkitModule = await import('@zoom/videosdk-zoom-ui-toolkit');
      const uitoolkit = uitoolkitModule.default;
      uitoolkitRef.current = uitoolkit;
      
      // @ts-ignore からのツイート
      await import('@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css');

      if (!mounted || !containerRef.current) return;

      // セッションの設定
      const config = {
        videoSDKJWT: signature,
        sessionName,
        userName,
        featuresOptions: {
          video: { enable: true },
          audio: { enable: true },
          share: { enable: true },
          chat: { enable: true },
          users: { enable: true },
          settings: { enable: true }
        }
      };

      // セッションに参加する
      uitoolkit.joinSession(containerRef.current, config);
      
      uitoolkit.onSessionJoined(() => console.log('Joined'));
      uitoolkit.onSessionClosed(() => console.log('Closed'));
    };

    init();

    return () => {
      mounted = false;
      if (uitoolkitRef.current && containerRef.current) {
        uitoolkitRef.current.closeSession(containerRef.current);
        uitoolkitRef.current.destroy();
      }
    };
  }, [sessionName, userName]);

  return <div ref={containerRef} style={{ width: '100%', height: '100vh' }} />;
}
``````

それだけです! 完全に機能的なビデオ会議UIを持っています。

## 機能 あなたがアウト・オブ・ザ・ボックスを得る

| 機能 | 説明 |
|---------|-------------|
| **ビデオグリッド** | オートスイッチによるギャラリーやスピーカーのビュー |
| **オーディオコントロール** | ミュート/アンミュート、デバイス選択、背景ノイズ抑制 |
| **ビデオコントロール** | カメラのオン/オフ、装置の選択、バーチャル バックグラウンド |
| **スクリーンシェア** | 画面/ウィンドウを注釈付けサポートで共有 |
| **チャット** | 絵文字サポートによるセッションメッセージ |
| **参加人数** | ホスト制御(ミュート、削除など)によるユーザーリスト |
| **設定** | デバイス管理、品質統計、テーマ選択 |
| **反応** | 絵文字の反応と手持ちを上げました |

## カスタム化オプション

### 有効化する機能を選択する

``````text
const config = {
  // 他は構成します
  featuresOptions: {
    preview: { enable: true },        // プレジョイントデバイスチェック
    video: { enable: true },
    audio: { enable: true },
    share: { enable: true },
    chat: { enable: true },
    users: { enable: true },
    settings: { enable: true },
    virtualBackground: {
      enable: true,
      virtualBackgrounds: [
        { url: '/bg1.jpg', displayName: 'Office' }
      ]
    },
    recording: { enable: false },     // 有料プランが必要です
    caption: { enable: false },       // 有料プランが必要です
    theme: {
      enable: true,
      defaultTheme: 'dark'            // 'light' | 'dark' | 'blue' | 'green' _ 'green' _ 's _ 's' _ 's _' _ 's _'s _' _ "b' _" _ "b' _"
    }
  }
};
``````

### 2つのUIモード

**合成モード** (フルUI - 最も簡単です):
``````text
// シングルコールは、ビデオUIを完了します
uitoolkit.joinSession(container, config);
``````

**コンポーネントモード** (カスタムレイアウト):
``````text
// ご希望の個人作品を表示
uitoolkit.joinSession(container, config);
uitoolkit.showControlsComponent(controlsContainer);
uitoolkit.showChatComponent(chatContainer);
uitoolkit.showUsersComponent(usersContainer);
``````

## 関連ユースケース

- [カスタムビデオ体験](custom-video.md) - 実際のUIに生のビデオSDKが必要な場合
- [SDK の統合会議](embed-meetings.md) - Zoom会議の埋め込みのため
- [リアルタイムメディアストリーム](real-time-media-streams.md) - 生媒体アクセスが必要な場合

## 関連スキル

- [zoom-ui-toolkit](../../ui-toolkit/SKILL.ja.md) - UI Toolkitのドキュメントを完成
- [zoom-video-sdk](../../video-sdk/web/SKILL.ja.md) - 未加工ビデオSDK (UI Toolkitが十分でない時)
- [zoom-general](../SKILL.ja.md) - 一般的なZoomプラットフォームの知識

## セキュリティベストプラクティス

1. **ビデオSDKの秘密を決して露出しません** バックエンドコード
2. **サーバサイドのJWTを生成** 秘密を使って
3. **適切なJWTの有効期限を設定する**(1-2時間)
4. **ユーザーの身元を検証** トークンを生成する前に
5. **HTTPS の使用** 生産展開のため

## 生産チェックリスト

- [ ] JWT生成はサーバー側のみ
- [ ] コンポーネントのアンマウント上の適切なクリーンアップ (1 `uitoolkit.destroy()`)
- [ ] ネットワーク問題のエラー処理
- [ ] JWT の fetch の間に州を荷を積むこと
- [ ] ブラウザ間でのテスト(Chrome、Firefox、Safari、Edge)
- [ ] モバイルレスポンシブテスト(モバイルをターゲットとする場合)
- [ ] 製造のために有効な HTTPS
- [ ] SDK 認証のための環境変数

## 開発時間比較

| アプローチ | 開発時間 | 活動内容 |
|----------|-----------------|--------|
| **UIツールキット** | 1-3日 | 低い-低下の解決 |
| **未加工ビデオSDK** | 2-4週 | 高度なUIを全て構築 |
| **会議SDK** | 3-5日 | 中 - 埋め込まれたZoom会議 |

## 成長するUI Toolkitの場合

UI Toolkit よりもカスタマイズが必要な場合は、

1. **SDK の実行**:
``````text
   const client = uitoolkit.getClient(); // 生のビデオSDKの顧客を得て下さい
   uitoolkit.on('user-added', (payload) => {
     // 80以上のSDKイベントを聴く
   });
``````

2. **生のビデオSDKへの移行**:
   - JWTの生成を続けよう
   - UI ToolkitをカスタムUIに置き換える
   - 同じセッション/トークンアーキテクチャを使用する
   - 移行ガイドの [zoom-video-sdk](../../video-sdk/web/SKILL.ja.md) を参照してください。

## 普通のゴッチャ

1. **反応 18 必須** : UI Toolkitは、React 18を具体的に(17か19ではなく)
2. **CSS インポート** : インポート(インポート) `videosdk-zoom-ui-toolkit.css` または UI が未作成
3. **クリーンアップ 必須** : 常に呼ぶ `destroy()` メモリ漏れ防止のため、アンマウント
4. **JWTセキュリティ** : 常にサーバエンドポイントを使用する前に、SDK シークレットをオンにしない

## 参考資料

- **スキル**: [zoom-ui-toolkit](../../ui-toolkit/SKILL.ja.md)
- **ライブデモ**: https://sdk.zoom.com/videosdk-uitoolkit
- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **NPMパッケージ**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **サンプルアプリ**:
  - 反応: https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample
  - Vue.js: https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample
  - 角: https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample
  - JavaScript: https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample

---

<details>
<summary>原文を開く</summary>

````text
# Pre-built Video UI with UI Toolkit

Build video conferencing apps in minutes using Zoom's ready-made UI components.

## Use Case

You need to add video conferencing to your web application quickly without building custom UI from scratch. The Zoom Video SDK UI Toolkit provides a complete, production-ready video interface that works across frameworks.

## When to Use UI Toolkit

- ✅ Need video conferencing fast (hours, not weeks)
- ✅ Want Zoom-like UI consistency
- ✅ Don't have resources to build custom video UI
- ✅ Need standard features (chat, share, participants, settings)
- ✅ Want framework-agnostic solution (React, Vue, Angular, vanilla JS)

## When NOT to Use (Use Raw Video SDK Instead)

- ❌ Need complete custom UI control
- ❌ Building non-standard video experiences  
- ❌ Need access to raw video/audio data for processing
- ❌ Want custom rendering pipeline

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│ Your Web Application                                        │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Your Frontend (React/Vue/Angular/Vanilla JS)        │  │
│  │                                                        │  │
│  │  ┌──────────────────────────────────────────────┐    │  │
│  │  │  Zoom UI Toolkit                              │    │  │
│  │  │  ┌────────────────────────────────────────┐  │    │  │
│  │  │  │  Pre-built UI Components               │  │    │  │
│  │  │  │  • Video Grid/Gallery                  │  │    │  │
│  │  │  │  • Control Bar                         │  │    │  │
│  │  │  │  • Chat Panel                          │  │    │  │
│  │  │  │  • Participants List                   │  │    │  │
│  │  │  │  • Settings Panel                      │  │    │  │
│  │  │  └────────────────────────────────────────┘  │    │  │
│  │  │                                                │    │  │
│  │  │  ┌────────────────────────────────────────┐  │    │  │
│  │  │  │  Zoom Video SDK (Underlying Engine)   │  │    │  │
│  │  │  │  • WebRTC                              │  │    │  │
│  │  │  │  • Media Processing                    │  │    │  │
│  │  │  │  • Session Management                  │  │    │  │
│  │  │  └────────────────────────────────────────┘  │    │  │
│  │  └──────────────────────────────────────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Your Backend (Node.js/Python/Any)                   │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │  JWT Generation Endpoint                        │  │  │
│  │  │  • Uses Video SDK Secret (NEVER expose!)        │  │  │
│  │  │  • Generates session tokens                     │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Implementation

### 1. Install UI Toolkit

```bash
npm install @zoom/videosdk-zoom-ui-toolkit
npm install react@18 react-dom@18  # Required peer dependency
```

### 2. Server-Side JWT Generation (Required)

```typescript
// Backend: api/zoom-token/route.ts
import { KJUR } from 'jsrsasign';

export async function POST(request) {
  const { sessionName, role, userName } = await request.json();
  
  const payload = {
    app_key: process.env.ZOOM_VIDEO_SDK_KEY,
    role_type: role, // 0 = participant, 1 = host
    tpc: sessionName,
    version: 1,
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 7200 // 2 hours
  };
  
  const token = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify({ alg: 'HS256', typ: 'JWT' }),
    JSON.stringify(payload),
    process.env.ZOOM_VIDEO_SDK_SECRET
  );
  
  return Response.json({ signature: token });
}
```

### 3. Frontend Integration (React Example)

```typescript
'use client';
import { useEffect, useRef } from 'react';

export default function VideoSession({ sessionName, userName }) {
  const containerRef = useRef<HTMLDivElement>(null);
  const uitoolkitRef = useRef<any>(null);

  useEffect(() => {
    let mounted = true;

    const init = async () => {
      // Fetch JWT from your backend
      const response = await fetch('/api/zoom-token', {
        method: 'POST',
        body: JSON.stringify({ sessionName, userName, role: 1 })
      });
      const { signature } = await response.json();

      // Import UI Toolkit
      const uitoolkitModule = await import('@zoom/videosdk-zoom-ui-toolkit');
      const uitoolkit = uitoolkitModule.default;
      uitoolkitRef.current = uitoolkit;
      
      // @ts-ignore
      await import('@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css');

      if (!mounted || !containerRef.current) return;

      // Configure session
      const config = {
        videoSDKJWT: signature,
        sessionName,
        userName,
        featuresOptions: {
          video: { enable: true },
          audio: { enable: true },
          share: { enable: true },
          chat: { enable: true },
          users: { enable: true },
          settings: { enable: true }
        }
      };

      // Join session
      uitoolkit.joinSession(containerRef.current, config);
      
      uitoolkit.onSessionJoined(() => console.log('Joined'));
      uitoolkit.onSessionClosed(() => console.log('Closed'));
    };

    init();

    return () => {
      mounted = false;
      if (uitoolkitRef.current && containerRef.current) {
        uitoolkitRef.current.closeSession(containerRef.current);
        uitoolkitRef.current.destroy();
      }
    };
  }, [sessionName, userName]);

  return <div ref={containerRef} style={{ width: '100%', height: '100vh' }} />;
}
```

That's it! You now have a fully functional video conferencing UI.

## Features You Get Out-of-the-Box

| Feature | Description |
|---------|-------------|
| **Video Grid** | Gallery and speaker views with automatic switching |
| **Audio Controls** | Mute/unmute, device selection, background noise suppression |
| **Video Controls** | Camera on/off, device selection, virtual backgrounds |
| **Screen Share** | Share screen/window with annotation support |
| **Chat** | In-session messaging with emoji support |
| **Participants** | User list with host controls (mute, remove, etc.) |
| **Settings** | Device management, quality statistics, theme selection |
| **Reactions** | Emoji reactions and raised hand |

## Customization Options

### Choose Which Features to Enable

```javascript
const config = {
  // ... other config
  featuresOptions: {
    preview: { enable: true },        // Pre-join device check
    video: { enable: true },
    audio: { enable: true },
    share: { enable: true },
    chat: { enable: true },
    users: { enable: true },
    settings: { enable: true },
    virtualBackground: {
      enable: true,
      virtualBackgrounds: [
        { url: '/bg1.jpg', displayName: 'Office' }
      ]
    },
    recording: { enable: false },     // Requires paid plan
    caption: { enable: false },       // Requires paid plan
    theme: {
      enable: true,
      defaultTheme: 'dark'            // 'light' | 'dark' | 'blue' | 'green'
    }
  }
};
```

### Two UI Modes

**Composite Mode** (Full UI - Easiest):
```javascript
// Single call gets you complete video UI
uitoolkit.joinSession(container, config);
```

**Component Mode** (Custom Layouts):
```javascript
// Show individual pieces where you want
uitoolkit.joinSession(container, config);
uitoolkit.showControlsComponent(controlsContainer);
uitoolkit.showChatComponent(chatContainer);
uitoolkit.showUsersComponent(usersContainer);
```

## Related Use Cases

- **[Custom Video Experiences](custom-video.md)** - When you need raw Video SDK for custom UI
- **[Meeting SDK Integration](embed-meetings.md)** - For Zoom Meeting embedding
- **[Real-Time Media Streams](real-time-media-streams.md)** - When you need raw media access

## Related Skills

- **[zoom-ui-toolkit](../../ui-toolkit/SKILL.md)** - Complete UI Toolkit documentation
- **[zoom-video-sdk](../../video-sdk/web/SKILL.md)** - Raw Video SDK (when UI Toolkit isn't enough)
- **[zoom-general](../SKILL.md)** - General Zoom platform knowledge

## Security Best Practices

1. **NEVER expose Video SDK Secret** in frontend code
2. **ALWAYS generate JWT server-side** using the secret
3. **Set appropriate JWT expiration** (1-2 hours typical)
4. **Validate user identity** before generating tokens
5. **Use HTTPS** for production deployments

## Production Checklist

- [ ] JWT generation is server-side only
- [ ] Proper cleanup on component unmount (`uitoolkit.destroy()`)
- [ ] Error handling for network issues
- [ ] Loading states during JWT fetch
- [ ] Testing across browsers (Chrome, Firefox, Safari, Edge)
- [ ] Mobile responsive testing (if targeting mobile)
- [ ] HTTPS enabled for production
- [ ] Environment variables for SDK credentials

## Development Time Comparison

| Approach | Development Time | Effort |
|----------|-----------------|--------|
| **UI Toolkit** | 1-3 days | Low - Drop-in solution |
| **Raw Video SDK** | 2-4 weeks | High - Build all UI |
| **Meeting SDK** | 3-5 days | Medium - Embed Zoom Meetings |

## When You Outgrow UI Toolkit

If you need more customization than UI Toolkit provides:

1. **Access underlying SDK**:
   ```javascript
   const client = uitoolkit.getClient(); // Get raw Video SDK client
   uitoolkit.on('user-added', (payload) => {
     // Listen to 80+ raw SDK events
   });
   ```

2. **Migrate to raw Video SDK**:
   - Keep your JWT generation
   - Replace UI Toolkit with custom UI
   - Use same session/token architecture
   - See [zoom-video-sdk](../../video-sdk/web/SKILL.md) for migration guide

## Common Gotchas

1. **React 18 Required**: UI Toolkit needs React 18 specifically (not 17 or 19)
2. **CSS Import**: Must import `videosdk-zoom-ui-toolkit.css` or UI will be unstyled
3. **Cleanup Required**: Always call `destroy()` on unmount to prevent memory leaks
4. **JWT Security**: NEVER put SDK secret in frontend - always use server endpoint

## Resources

- **Skill**: [zoom-ui-toolkit](../../ui-toolkit/SKILL.md)
- **Live Demo**: https://sdk.zoom.com/videosdk-uitoolkit
- **Official Docs**: https://developers.zoom.us/docs/video-sdk/web/ui-toolkit/
- **NPM Package**: https://www.npmjs.com/package/@zoom/videosdk-zoom-ui-toolkit
- **Sample Apps**:
  - React: https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample
  - Vue.js: https://github.com/zoom/videosdk-zoom-ui-toolkit-vuejs-sample
  - Angular: https://github.com/zoom/videosdk-zoom-ui-toolkit-angular-sample
  - JavaScript: https://github.com/zoom/videosdk-zoom-ui-toolkit-javascript-sample
````

</details>
