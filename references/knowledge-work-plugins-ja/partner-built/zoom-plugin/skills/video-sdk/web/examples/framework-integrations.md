# フレームワークの統合

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/examples/framework-integrations.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/examples/framework-integrations.md`

# フレームワークの統合

一般的なフレームワークの公式クイックスタートとパターン。

## Next.js(アプリルータ)

オフィシャルレポ: [zoom/videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart)

### プロジェクト構成

``````text
app/
├── api/
│ └── サイン/
│ └── route.ts # サーバーサイド JWT 生成
├──動画/
│ └── page.tsx # 動画通話コンポーネント
├──レイアウト.tsx
└──ページ.tsx

.env.local(エンヴ)
├── ZOOM_SDK_KEY ="your-key" は、
└── ZOOM_SDK_SECRET ="your-secret" は、
``````

### サーバーサイドJWT生成(アプリルータ)

``````text
// app/api/signature/route.ts
import { NextRequest, NextResponse } from 'next/server';
import KJUR from 'jsrsasign';

export async function POST(request: NextRequest) {
  const { topic, role } = await request.json();
  
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2; // 2時間
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    tpc: topic,
    role_type: role || 1,
    version: 1,
    iat,
    exp,
  };
  
  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET!
  );
  
  return NextResponse.json({ signature });
}
``````

### クライアントコンポーネント(アプリルータ)

``````text
// app/video/page.tsx
'use client';

import { useEffect, useState, useRef } from 'react';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

export default function VideoPage() {
  const [client, setClient] = useState<typeof VideoClient | null>(null);
  const [stream, setStream] = useState<typeof Stream | null>(null);
  const [isJoined, setIsJoined] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const init = async () => {
      const zmClient = ZoomVideo.createClient();
      await zmClient.init('en-US', 'Global', { patchJsMedia: true });
      setClient(zmClient);
    };
    init();

    return () => {
      ZoomVideo.destroyClient();
    };
  }, []);

  const joinSession = async (topic: string, userName: string) => {
    if (!client) return;

    // API ルートから署名を取得する
    const res = await fetch('/api/signature', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, role: 1 }),
    });
    const { signature } = await res.json();

    // セッションに参加する
    await client.join(topic, signature, userName);
    const mediaStream = client.getMediaStream();
    setStream(mediaStream);
    setIsJoined(true);
  };

  const startVideo = async () => {
    if (!stream || !client) return;
    await stream.startVideo();
    const currentUser = client.getCurrentUserInfo();
    const element = await stream.attachVideo(
      currentUser.userId,
      VideoQuality.Video_360P
    );
    containerRef.current?.appendChild(element);
  };

  return (
    <div>
      {!isJoined ? (
        <button onClick={() => joinSession('my-topic', 'User')}>
          Join Session
        </button>
      ) : (
        <>
          <div ref={containerRef} />
          <button onClick={startVideo}>Start Video</button>
        </>
      )}
    </div>
  );
}
``````

### SSRの検討

**CRITICAL** : クライアント側のみでWebAssemblyを利用し、実行する必要があります。

``````text
// 〇 WRONG:トップレベルのインポートは、SSRの問題を引き起こします
import ZoomVideo from '@zoom/videosdk';

// ✅ CORRECT:動的インポートまたは「クライアントを使用する」ディレクティブ
'use client';

// 動的インポートを使用する
const ZoomVideo = dynamic(() => import('@zoom/videosdk'), { ssr: false });
``````

---

## Next.js(ページルータ)

支店: [pages-router](https://github.com/zoom/videosdk-nextjs-quickstart/tree/pages-router)

### サーバーサイドJWT(ページルータ)

``````text
// pages/api/signature.ts
import type { NextApiRequest, NextApiResponse } from 'next';
import KJUR from 'jsrsasign';

export default function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { topic, role } = req.body;
  
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2;
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    tpc: topic,
    role_type: role || 1,
    version: 1,
    iat,
    exp,
  };
  
  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET!
  );
  
  res.status(200).json({ signature });
}
``````

### クライアントコンポーネント(ページルータ)

``````text
// pages/video.tsx
import { useEffect, useState } from 'react';
import dynamic from 'next/dynamic';

// SSRの問題を防ぐための動的インポート
const VideoComponent = dynamic(() => import('../components/Video'), {
  ssr: false,
});

export default function VideoPage() {
  return <VideoComponent />;
}
``````

---

## ボー 3 / ヌクスト 3

オフィシャルレポ: [zoom/videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart)

### 構成 APIパターン

``````text
<!-- components/VideoSession.vue -->
<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

const props = defineProps<{
  topic: string;
  signature: string;
  userName: string;
}>();

const client = ref<typeof VideoClient | null>(null);
const stream = ref<typeof Stream | null>(null);
const isJoined = ref(false);
const videoContainer = ref<HTMLDivElement | null>(null);

// 参加者リスト
const participants = ref<any[]>([]);

onMounted(async () => {
  // クライアントの初期化
  const zmClient = ZoomVideo.createClient();
  await zmClient.init('en-US', 'Global', { patchJsMedia: true });
  client.value = zmClient;

  // イベントリスナーの設定
  zmClient.on('user-added', updateParticipants);
  zmClient.on('user-removed', updateParticipants);
  zmClient.on('user-updated', updateParticipants);
  zmClient.on('peer-video-state-change', handleVideoChange);
});

onUnmounted(async () => {
  if (client.value) {
    await client.value.leave();
    ZoomVideo.destroyClient();
  }
});

const updateParticipants = () => {
  if (client.value) {
    participants.value = client.value.getAllUser();
  }
};

const handleVideoChange = async (payload: { action: string; userId: number }) => {
  if (!stream.value || !videoContainer.value) return;

  if (payload.action === 'Start') {
    const element = await stream.value.attachVideo(
      payload.userId,
      VideoQuality.Video_360P
    );
    videoContainer.value.appendChild(element);
  } else {
    await stream.value.detachVideo(payload.userId);
  }
};

const joinSession = async () => {
  if (!client.value) return;

  await client.value.join(props.topic, props.signature, props.userName);
  stream.value = client.value.getMediaStream();
  isJoined.value = true;
  updateParticipants();
};

const startVideo = async () => {
  if (!stream.value || !client.value) return;
  await stream.value.startVideo();
  
  const currentUser = client.value.getCurrentUserInfo();
  const element = await stream.value.attachVideo(
    currentUser.userId,
    VideoQuality.Video_360P
  );
  videoContainer.value?.appendChild(element);
};

const toggleMute = async () => {
  if (!stream.value) return;
  const muted = stream.value.isAudioMuted();
  if (muted) {
    await stream.value.unmuteAudio();
  } else {
    await stream.value.muteAudio();
  }
};
</script>

<template>
  <div class="video-session">
    <div v-if="!isJoined">
      <button @click="joinSession">Join Session</button>
    </div>

    <div v-else>
      <div ref="videoContainer" class="video-container" />

      <div class="participants">
        <div v-for="p in participants" :key="p.userId">
          {{ p.displayName }} - {{ p.bVideoOn ? 'Video On' : 'Video Off' }}
        </div>
      </div>

      <div class="controls">
        <button @click="startVideo">Start Video</button>
        <button @click="toggleMute">Toggle Mute</button>
      </div>
    </div>
  </div>
</template>
``````

### Nuxt 3 プラグイン (クライアントのみ)

``````text
// plugins/videosdk.client.ts
import ZoomVideo from '@zoom/videosdk';

export default defineNuxtPlugin(() => {
  return {
    provide: {
      zoomVideo: ZoomVideo,
    },
  };
});
``````

``````text
<!-- pages/video.vue -->
<script setup>
const { $zoomVideo } = useNuxtApp();

// $zoomVideo.createClient() などを使用してください。
</script>
``````

---

## 政府のためのZoomレンズ(ZFG)

政府向けZoomを使用する場合は、別々のSDKキーが必要です。 [マーケットプレイス.zoomgov.com](https://marketplace.zoomgov.com/) .

### オプション1:ZFG固有のパッケージバージョン

``````text
{
  "dependencies": {
    "@zoom/videosdk": "1.11.0-zfg"
  }
}
``````

``````text
client.init('en-US', 'Global');
``````

### オプション2:カスタムWebエンドポイント

``````text
client.init('en-US', 'https://source.zoomgov.com/videosdk/1.11.0/lib', {
  webEndpoint: 'www.zoomgov.com',
});
``````

---

## 公式サンプルリポジトリ

| フレームワーク | リポジトリ | 営業部 |
|-----------|------------|--------|
| バニラJS/TS | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) | マスター |
| 反応する | [videosdk-react](https://github.com/zoom/videosdk-react) | 主旨 |
| Next.js(アプリ) | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | app-router |
| Next.js(ページ) | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | pages-router |
| Vue/Nuxt | [videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart) | 主旨 |
| UI Toolkit(React) の使い方 | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | 主旨 |
| Authエンドポイント | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | 主旨 |

---

## フレームワーク間で共通パターン

### 1. 顧客側だけ

SDK はクライアント側を実行しなければなりません。全てのフレームワークは、この処理を行なう必要があります。

| フレームワーク | 解決方法 |
|-----------|----------|
| Next.js | `'use client'` または `dynamic(..., { ssr: false })` |
| ヌクスト 3 | `.client.ts` プラグインまたは `&lt;ClientOnly>` |
| ヴュースパ | 特別な取り扱いは必要ありません |

### 2. ライフサイクル管理

``````text
// 常にこの注文に従う:
const client = ZoomVideo.createClient();
await client.init(...);
await client.join(...);
const stream = client.getMediaStream(); // 参加後のみ()

// マウント解除のクリーンアップ
await client.leave();
ZoomVideo.destroyClient();
``````

### 3. イベント主導のビデオレンダリング

``````text
// すべてのフレームワークは、このパターンを使用する必要があります
client.on('peer-video-state-change', async ({ action, userId }) => {
  if (action === 'Start') {
    const el = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(el);
  } else {
    await stream.detachVideo(userId);
  }
});
``````

## 関連文書

- [React のホック](react-hooks.md) - @zoom/videosdk-react
- [セッション参加](session-join-pattern.md) - コアSDKパターン
- [ビデオレンダリング](video-rendering.md) - 添付動画() 詳細

---

<details>
<summary>原文を開く</summary>

````text
# Framework Integrations

Official quickstarts and patterns for popular frameworks.

## Next.js (App Router)

Official repo: [zoom/videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart)

### Project Structure

```
app/
├── api/
│   └── signature/
│       └── route.ts      # Server-side JWT generation
├── video/
│   └── page.tsx          # Video call component
├── layout.tsx
└── page.tsx

.env.local
├── ZOOM_SDK_KEY="your-key"
└── ZOOM_SDK_SECRET="your-secret"
```

### Server-Side JWT Generation (App Router)

```typescript
// app/api/signature/route.ts
import { NextRequest, NextResponse } from 'next/server';
import KJUR from 'jsrsasign';

export async function POST(request: NextRequest) {
  const { topic, role } = await request.json();
  
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2; // 2 hours
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    tpc: topic,
    role_type: role || 1,
    version: 1,
    iat,
    exp,
  };
  
  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET!
  );
  
  return NextResponse.json({ signature });
}
```

### Client Component (App Router)

```tsx
// app/video/page.tsx
'use client';

import { useEffect, useState, useRef } from 'react';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

export default function VideoPage() {
  const [client, setClient] = useState<typeof VideoClient | null>(null);
  const [stream, setStream] = useState<typeof Stream | null>(null);
  const [isJoined, setIsJoined] = useState(false);
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const init = async () => {
      const zmClient = ZoomVideo.createClient();
      await zmClient.init('en-US', 'Global', { patchJsMedia: true });
      setClient(zmClient);
    };
    init();

    return () => {
      ZoomVideo.destroyClient();
    };
  }, []);

  const joinSession = async (topic: string, userName: string) => {
    if (!client) return;

    // Get signature from API route
    const res = await fetch('/api/signature', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, role: 1 }),
    });
    const { signature } = await res.json();

    // Join session
    await client.join(topic, signature, userName);
    const mediaStream = client.getMediaStream();
    setStream(mediaStream);
    setIsJoined(true);
  };

  const startVideo = async () => {
    if (!stream || !client) return;
    await stream.startVideo();
    const currentUser = client.getCurrentUserInfo();
    const element = await stream.attachVideo(
      currentUser.userId,
      VideoQuality.Video_360P
    );
    containerRef.current?.appendChild(element);
  };

  return (
    <div>
      {!isJoined ? (
        <button onClick={() => joinSession('my-topic', 'User')}>
          Join Session
        </button>
      ) : (
        <>
          <div ref={containerRef} />
          <button onClick={startVideo}>Start Video</button>
        </>
      )}
    </div>
  );
}
```

### SSR Considerations

**CRITICAL**: The Video SDK uses WebAssembly and must run client-side only.

```tsx
// ❌ WRONG: Importing at top level causes SSR issues
import ZoomVideo from '@zoom/videosdk';

// ✅ CORRECT: Dynamic import or use 'use client' directive
'use client';

// Or use dynamic import
const ZoomVideo = dynamic(() => import('@zoom/videosdk'), { ssr: false });
```

---

## Next.js (Pages Router)

Branch: [pages-router](https://github.com/zoom/videosdk-nextjs-quickstart/tree/pages-router)

### Server-Side JWT (Pages Router)

```typescript
// pages/api/signature.ts
import type { NextApiRequest, NextApiResponse } from 'next';
import KJUR from 'jsrsasign';

export default function handler(req: NextApiRequest, res: NextApiResponse) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { topic, role } = req.body;
  
  const iat = Math.floor(Date.now() / 1000) - 30;
  const exp = iat + 60 * 60 * 2;
  
  const header = { alg: 'HS256', typ: 'JWT' };
  const payload = {
    app_key: process.env.ZOOM_SDK_KEY,
    tpc: topic,
    role_type: role || 1,
    version: 1,
    iat,
    exp,
  };
  
  const signature = KJUR.jws.JWS.sign(
    'HS256',
    JSON.stringify(header),
    JSON.stringify(payload),
    process.env.ZOOM_SDK_SECRET!
  );
  
  res.status(200).json({ signature });
}
```

### Client Component (Pages Router)

```tsx
// pages/video.tsx
import { useEffect, useState } from 'react';
import dynamic from 'next/dynamic';

// Dynamic import to prevent SSR issues
const VideoComponent = dynamic(() => import('../components/Video'), {
  ssr: false,
});

export default function VideoPage() {
  return <VideoComponent />;
}
```

---

## Vue 3 / Nuxt 3

Official repo: [zoom/videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart)

### Composition API Pattern

```vue
<!-- components/VideoSession.vue -->
<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

const props = defineProps<{
  topic: string;
  signature: string;
  userName: string;
}>();

const client = ref<typeof VideoClient | null>(null);
const stream = ref<typeof Stream | null>(null);
const isJoined = ref(false);
const videoContainer = ref<HTMLDivElement | null>(null);

// Reactive participants list
const participants = ref<any[]>([]);

onMounted(async () => {
  // Initialize client
  const zmClient = ZoomVideo.createClient();
  await zmClient.init('en-US', 'Global', { patchJsMedia: true });
  client.value = zmClient;

  // Set up event listeners
  zmClient.on('user-added', updateParticipants);
  zmClient.on('user-removed', updateParticipants);
  zmClient.on('user-updated', updateParticipants);
  zmClient.on('peer-video-state-change', handleVideoChange);
});

onUnmounted(async () => {
  if (client.value) {
    await client.value.leave();
    ZoomVideo.destroyClient();
  }
});

const updateParticipants = () => {
  if (client.value) {
    participants.value = client.value.getAllUser();
  }
};

const handleVideoChange = async (payload: { action: string; userId: number }) => {
  if (!stream.value || !videoContainer.value) return;

  if (payload.action === 'Start') {
    const element = await stream.value.attachVideo(
      payload.userId,
      VideoQuality.Video_360P
    );
    videoContainer.value.appendChild(element);
  } else {
    await stream.value.detachVideo(payload.userId);
  }
};

const joinSession = async () => {
  if (!client.value) return;

  await client.value.join(props.topic, props.signature, props.userName);
  stream.value = client.value.getMediaStream();
  isJoined.value = true;
  updateParticipants();
};

const startVideo = async () => {
  if (!stream.value || !client.value) return;
  await stream.value.startVideo();
  
  const currentUser = client.value.getCurrentUserInfo();
  const element = await stream.value.attachVideo(
    currentUser.userId,
    VideoQuality.Video_360P
  );
  videoContainer.value?.appendChild(element);
};

const toggleMute = async () => {
  if (!stream.value) return;
  const muted = stream.value.isAudioMuted();
  if (muted) {
    await stream.value.unmuteAudio();
  } else {
    await stream.value.muteAudio();
  }
};
</script>

<template>
  <div class="video-session">
    <div v-if="!isJoined">
      <button @click="joinSession">Join Session</button>
    </div>

    <div v-else>
      <div ref="videoContainer" class="video-container" />

      <div class="participants">
        <div v-for="p in participants" :key="p.userId">
          {{ p.displayName }} - {{ p.bVideoOn ? 'Video On' : 'Video Off' }}
        </div>
      </div>

      <div class="controls">
        <button @click="startVideo">Start Video</button>
        <button @click="toggleMute">Toggle Mute</button>
      </div>
    </div>
  </div>
</template>
```

### Nuxt 3 Plugin (Client-Only)

```typescript
// plugins/videosdk.client.ts
import ZoomVideo from '@zoom/videosdk';

export default defineNuxtPlugin(() => {
  return {
    provide: {
      zoomVideo: ZoomVideo,
    },
  };
});
```

```vue
<!-- pages/video.vue -->
<script setup>
const { $zoomVideo } = useNuxtApp();

// Use $zoomVideo.createClient() etc.
</script>
```

---

## Zoom For Government (ZFG)

If using Zoom For Government, you need a separate SDK key from [marketplace.zoomgov.com](https://marketplace.zoomgov.com/).

### Option 1: ZFG-Specific Package Version

```json
{
  "dependencies": {
    "@zoom/videosdk": "1.11.0-zfg"
  }
}
```

```javascript
client.init('en-US', 'Global');
```

### Option 2: Custom WebEndpoint

```javascript
client.init('en-US', 'https://source.zoomgov.com/videosdk/1.11.0/lib', {
  webEndpoint: 'www.zoomgov.com',
});
```

---

## Official Sample Repositories

| Framework | Repository | Branch |
|-----------|------------|--------|
| Vanilla JS/TS | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) | master |
| React | [videosdk-react](https://github.com/zoom/videosdk-react) | main |
| Next.js (App) | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | app-router |
| Next.js (Pages) | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | pages-router |
| Vue/Nuxt | [videosdk-vue-nuxt-quickstart](https://github.com/zoom/videosdk-vue-nuxt-quickstart) | main |
| UI Toolkit (React) | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | main |
| Auth Endpoint | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | main |

---

## Common Patterns Across Frameworks

### 1. Client-Side Only

The SDK must run client-side. All frameworks need to handle this:

| Framework | Solution |
|-----------|----------|
| Next.js | `'use client'` or `dynamic(..., { ssr: false })` |
| Nuxt 3 | `.client.ts` plugin or `<ClientOnly>` |
| Vue SPA | No special handling needed |

### 2. Lifecycle Management

```typescript
// Always follow this order:
const client = ZoomVideo.createClient();
await client.init(...);
await client.join(...);
const stream = client.getMediaStream(); // ONLY after join()

// Cleanup on unmount
await client.leave();
ZoomVideo.destroyClient();
```

### 3. Event-Driven Video Rendering

```typescript
// All frameworks should use this pattern
client.on('peer-video-state-change', async ({ action, userId }) => {
  if (action === 'Start') {
    const el = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(el);
  } else {
    await stream.detachVideo(userId);
  }
});
```

## Related Documentation

- [React Hooks](react-hooks.md) - @zoom/videosdk-react
- [Session Join](session-join-pattern.md) - Core SDK patterns
- [Video Rendering](video-rendering.md) - attachVideo() details
````

</details>
