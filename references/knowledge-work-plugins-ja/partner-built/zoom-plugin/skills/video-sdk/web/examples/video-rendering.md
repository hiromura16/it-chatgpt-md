# ビデオレンダリング

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/examples/video-rendering.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/examples/video-rendering.md`

# ビデオレンダリング

ビデオをレンダリングするための完全なガイド `attachVideo()` ZoomビデオSDKでWeb用

## 重要なルール

**renderVideo()` を使わないと、非推奨です。常に `attachVideo()` を使用します。**

## ビデオ品質列

``````text
import { VideoQuality } from '@zoom/videosdk';

// 利用可能な品質レベル(値 = 数値列)
VideoQuality.Video_90P   // サムネイル
VideoQuality.Video_180P  // 1 - 低い質
VideoQuality.Video_360P  // 2 - 標準(推奨デフォルト)
VideoQuality.Video_720P  // 3 - HD
VideoQuality.Video_1080P // 4 - フルHD(Webrtcモードを必要とする)
``````

## 基本的なビデオレンダリング

### スタート&レンダリングビデオ

``````text
import ZoomVideo, { VideoQuality } from '@zoom/videosdk';

const client = ZoomVideo.createClient();
let stream;

async function startOwnVideo() {
  // 初めて参加することを確認してください
  stream = client.getMediaStream();
  
  // ステップ1:ビデオのキャプチャを開始する
  await stream.startVideo();
  
  // ステップ2:現在のユーザーIDを取得する
  const currentUser = client.getCurrentUserInfo();
  
  // ステップ3:ビデオをDOMに添付する
  const videoElement = await stream.attachVideo(
    currentUser.userId,
    VideoQuality.Video_360P
  );
  
  // ステップ4:コンテナに追加
  document.getElementById('my-video-container').appendChild(videoElement);
}
``````

### レンダリングのリモート Participant ビデオ

``````text
// リモートビデオの状態の変更を聞いてください
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    // リモートユーザがビデオを開始 - それをレンダリング
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    
    // ビデオコンテナに追加
    const container = document.getElementById(`video-${userId}`);
    if (container) {
      container.appendChild(element);
    }
  } else if (action === 'Stop') {
    // リモートユーザがビデオを停止 - 要素を削除
    await stream.detachVideo(userId);
    
    // DOM をクリーンアップ
    const container = document.getElementById(`video-${userId}`);
    if (container) {
      container.innerHTML = '';
    }
  }
});
``````

## セッション中参加: 既存の参加者のレンダリング

すでにビデオで参加者がいるセッションに参加すると、`peer-video-state-change`イベントを受信しない。動画を手動でレンダリングする必要があります。

``````text
async function renderExistingParticipants() {
  // 参加者リストがポップアップする瞬間を待ってください
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const participants = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const participant of participants) {
    // 自衛隊員
    if (participant.userId === currentUserId) continue;
    
    // ビデオをオンにしているかどうかをチェックする
    if (participant.bVideoOn) {
      const element = await stream.attachVideo(
        participant.userId,
        VideoQuality.Video_360P
      );
      
      const container = document.getElementById(`video-${participant.userId}`);
      if (container) {
        container.appendChild(element);
      }
    }
  }
}

// 参加して、自分のビデオを開始した後に電話をかけます
await startOwnVideo();
await renderExistingParticipants();
``````

## 品質選定戦略

``````text
// 使用事例に基づく品質を判断
function getQualityForLayout(totalParticipants, isSpotlight = false) {
  if (isSpotlight) {
    // スポットライト/アクティブスピーカー - 最高品質の
    return VideoQuality.Video_720P;
  }
  
  if (totalParticipants <= 4) {
    // 小さな会議 - すべての良い品質
    return VideoQuality.Video_360P;
  }
  
  if (totalParticipants <= 9) {
    // 中会議 - バランスの取れた品質
    return VideoQuality.Video_180P;
  }
  
  // 大規模な会議 - サムネイル
  return VideoQuality.Video_90P;
}

// 動的品質調整
async function updateVideoQualities() {
  const participants = client.getAllUser().filter(p => p.bVideoOn);
  const quality = getQualityForLayout(participants.length);
  
  for (const participant of participants) {
    // 新たな品質で再アタッチ
    await stream.detachVideo(participant.userId);
    const element = await stream.attachVideo(participant.userId, quality);
    
    const container = document.getElementById(`video-${participant.userId}`);
    if (container) {
      container.innerHTML = '';
      container.appendChild(element);
    }
  }
}
``````

## HDのビデオ(720P/1080P)

HDビデオを使用するには、初期化時にWebRTCモードを有効にします。

``````text
await client.init('en-US', 'Global', {
  patchJsMedia: true,
  webrtc: true,  // HDビデオに必要な
});

// より高い資質を使えるようになりました
const element = await stream.attachVideo(userId, VideoQuality.Video_720P);

// このデバイスでHDがサポートされているかどうかをチェックする
if (stream.isSupportHDVideo()) {
  const hdElement = await stream.attachVideo(userId, VideoQuality.Video_1080P);
}
``````

## 複数のビデオレンダリング

複数の動画をレンダリングするためのデバイス機能をチェック:

``````text
// レンダリング可能な最大のビデオをチェック
const maxVideos = stream.getMaxRenderableVideos();
console.log('Can render up to', maxVideos, 'videos');

// 複数のビデオレンダリングがサポートされているかどうかをチェック
if (stream.isSupportMultipleVideos()) {
  // 複数の参加者の動画をレンダリングできます
} else {
  // 同時同時動画数が少ない
  // アクティブスピーカーモードの使用を検討
}
``````

## ビデオの解読

``````text
// 特定のユーザーの動画を解読
const elements = await stream.detachVideo(userId);

// 要素は、単一の要素または配列にすることができます。
if (Array.isArray(elements)) {
  elements.forEach(el => el.remove());
} else {
  elements.remove();
}

// 特定の要素から離れる
const specificElement = document.querySelector(`#video-${userId} video-player`);
await stream.detachVideo(userId, specificElement);
``````

## ミラーの自己のビデオ

``````text
// 自分のビデオ(自分モード)を映し出す
await stream.mirrorVideo(true);

// 現在のミラーの状態を点検して下さい
const isMirrored = stream.isVideoMirrored();
``````

## ビデオを停止する

``````text
// キャプチャビデオを停止する(カメラをオフにします)
await stream.stopVideo();

// 添付したビデオ要素は、黒/プレースホルダーが表示されます
// 洗浄するダッチ
const currentUser = client.getCurrentUserInfo();
await stream.detachVideo(currentUser.userId);
``````

## 完全な反応コンポーネント

``````text
import React, { useEffect, useRef, useState } from 'react';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

interface VideoTileProps {
  userId: number;
  stream: typeof Stream;
  quality?: VideoQuality;
}

export const VideoTile: React.FC<VideoTileProps> = ({ 
  userId, 
  stream, 
  quality = VideoQuality.Video_360P 
}) => {
  const containerRef = useRef<HTMLDivElement>(null);
  const [isAttached, setIsAttached] = useState(false);

  useEffect(() => {
    let mounted = true;

    const attachVideo = async () => {
      if (!containerRef.current || !stream) return;

      try {
        const element = await stream.attachVideo(userId, quality);
        if (mounted && containerRef.current) {
          containerRef.current.innerHTML = '';
          containerRef.current.appendChild(element);
          setIsAttached(true);
        }
      } catch (error) {
        console.error('Failed to attach video:', error);
      }
    };

    attachVideo();

    return () => {
      mounted = false;
      if (isAttached) {
        stream.detachVideo(userId).catch(console.error);
      }
    };
  }, [userId, stream, quality, isAttached]);

  return (
    <div 
      ref={containerRef} 
      className="video-tile"
      style={{ width: '100%', height: '100%', background: '#1a1a1a' }}
    />
  );
};

// 親コンポーネントの使用法
export const VideoGrid: React.FC<{ client: typeof VideoClient; stream: typeof Stream }> = ({ 
  client, 
  stream 
}) => {
  const [participants, setParticipants] = useState<any[]>([]);

  useEffect(() => {
    // 初期負荷
    setParticipants(client.getAllUser().filter(p => p.bVideoOn));

    // 変更を聞いてください
    const handleVideoChange = async (payload: { action: string; userId: number }) => {
      if (payload.action === 'Start') {
        setParticipants(prev => {
          const user = client.getUser(payload.userId);
          if (user && !prev.find(p => p.userId === payload.userId)) {
            return [...prev, user];
          }
          return prev;
        });
      } else {
        setParticipants(prev => prev.filter(p => p.userId !== payload.userId));
      }
    };

    client.on('peer-video-state-change', handleVideoChange);

    return () => {
      client.off('peer-video-state-change', handleVideoChange);
    };
  }, [client]);

  const quality = participants.length <= 4 
    ? VideoQuality.Video_360P 
    : VideoQuality.Video_180P;

  return (
    <div className="video-grid">
      {participants.map(p => (
        <VideoTile 
          key={p.userId} 
          userId={p.userId} 
          stream={stream} 
          quality={quality}
        />
      ))}
    </div>
  );
};
``````

## エラー処理

``````text
async function safeAttachVideo(userId, quality) {
  try {
    const element = await stream.attachVideo(userId, quality);
    return element;
  } catch (error) {
    console.error('attachVideo failed:', error);
    
    if (error.type === 'INVALID_OPERATION') {
      // ユーザーは、ビデオを停止したり、セッションでない場合
      console.log('User video not available');
    } else if (error.type === 'INTERNAL_ERROR') {
      // SDK内部エラー - 再試行が必要な場合
      await new Promise(r => setTimeout(r, 1000));
      return stream.attachVideo(userId, quality);
    }
    
    return null;
  }
}
``````

## 要点

1. **'attachVideo()` を使う、 `renderVideo()` ではなく** - `renderVideo()` は非推奨
2. **ピーアール・ビデオ・ステート・チェンジを聴く** - リモートビデオに必要な
3. **ハンドル 中出しの結合** - 既存の参加者を手動でレンダリングする
4. **再添付の前にダッチ** - 品質の変化
5. **デバイス機能をチェック** - `getMaxRenderableVideos()`, `isSupportMultipleVideos()`
6. **HD 用の WebRTC を有効にする** - 720P/1080P の要求

## 関連文書

- [セッション参加](session-join-pattern.md) - 初期設定
- [イベントの処理](event-handling.md) - すべてのビデオイベント
- [よくある問題](../troubleshooting/common-issues.md) - トラブルシューティング

---

<details>
<summary>原文を開く</summary>

````text
# Video Rendering

Complete guide to rendering video using `attachVideo()` in the Zoom Video SDK for Web.

## Critical Rule

**NEVER use `renderVideo()` - it's deprecated. Always use `attachVideo()`.**

## VideoQuality Enum

```typescript
import { VideoQuality } from '@zoom/videosdk';

// Available quality levels (value = numeric enum)
VideoQuality.Video_90P   // 0 - Thumbnail
VideoQuality.Video_180P  // 1 - Low quality
VideoQuality.Video_360P  // 2 - Standard (recommended default)
VideoQuality.Video_720P  // 3 - HD
VideoQuality.Video_1080P // 4 - Full HD (requires webrtc mode)
```

## Basic Video Rendering

### Start and Render Own Video

```javascript
import ZoomVideo, { VideoQuality } from '@zoom/videosdk';

const client = ZoomVideo.createClient();
let stream;

async function startOwnVideo() {
  // Ensure you're joined first
  stream = client.getMediaStream();
  
  // Step 1: Start capturing video
  await stream.startVideo();
  
  // Step 2: Get current user ID
  const currentUser = client.getCurrentUserInfo();
  
  // Step 3: Attach video to DOM
  const videoElement = await stream.attachVideo(
    currentUser.userId,
    VideoQuality.Video_360P
  );
  
  // Step 4: Add to container
  document.getElementById('my-video-container').appendChild(videoElement);
}
```

### Render Remote Participant Video

```javascript
// Listen for remote video state changes
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  
  if (action === 'Start') {
    // Remote user started video - render it
    const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
    
    // Add to their video container
    const container = document.getElementById(`video-${userId}`);
    if (container) {
      container.appendChild(element);
    }
  } else if (action === 'Stop') {
    // Remote user stopped video - remove element
    await stream.detachVideo(userId);
    
    // Clean up DOM
    const container = document.getElementById(`video-${userId}`);
    if (container) {
      container.innerHTML = '';
    }
  }
});
```

## Mid-Session Join: Rendering Existing Participants

When you join a session that already has participants with video on, you won't receive `peer-video-state-change` events for them. You must manually render their videos.

```javascript
async function renderExistingParticipants() {
  // Wait a moment for participant list to populate
  await new Promise(resolve => setTimeout(resolve, 500));
  
  const participants = client.getAllUser();
  const currentUserId = client.getCurrentUserInfo().userId;
  
  for (const participant of participants) {
    // Skip self
    if (participant.userId === currentUserId) continue;
    
    // Check if they have video on
    if (participant.bVideoOn) {
      const element = await stream.attachVideo(
        participant.userId,
        VideoQuality.Video_360P
      );
      
      const container = document.getElementById(`video-${participant.userId}`);
      if (container) {
        container.appendChild(element);
      }
    }
  }
}

// Call after joining and starting your own video
await startOwnVideo();
await renderExistingParticipants();
```

## Quality Selection Strategy

```javascript
// Determine quality based on use case
function getQualityForLayout(totalParticipants, isSpotlight = false) {
  if (isSpotlight) {
    // Spotlighted/active speaker - highest quality
    return VideoQuality.Video_720P;
  }
  
  if (totalParticipants <= 4) {
    // Small meeting - good quality for all
    return VideoQuality.Video_360P;
  }
  
  if (totalParticipants <= 9) {
    // Medium meeting - balanced quality
    return VideoQuality.Video_180P;
  }
  
  // Large meeting - thumbnails
  return VideoQuality.Video_90P;
}

// Dynamic quality adjustment
async function updateVideoQualities() {
  const participants = client.getAllUser().filter(p => p.bVideoOn);
  const quality = getQualityForLayout(participants.length);
  
  for (const participant of participants) {
    // Re-attach with new quality
    await stream.detachVideo(participant.userId);
    const element = await stream.attachVideo(participant.userId, quality);
    
    const container = document.getElementById(`video-${participant.userId}`);
    if (container) {
      container.innerHTML = '';
      container.appendChild(element);
    }
  }
}
```

## HD Video (720P/1080P)

To use HD video, enable WebRTC mode during initialization:

```javascript
await client.init('en-US', 'Global', {
  patchJsMedia: true,
  webrtc: true,  // Required for HD video
});

// Now you can use higher qualities
const element = await stream.attachVideo(userId, VideoQuality.Video_720P);

// Check if HD is supported on this device
if (stream.isSupportHDVideo()) {
  const hdElement = await stream.attachVideo(userId, VideoQuality.Video_1080P);
}
```

## Multiple Video Rendering

Check device capability for rendering multiple videos:

```javascript
// Check max renderable videos
const maxVideos = stream.getMaxRenderableVideos();
console.log('Can render up to', maxVideos, 'videos');

// Check if multiple video rendering is supported
if (stream.isSupportMultipleVideos()) {
  // Can render multiple participant videos
} else {
  // Limited to fewer simultaneous videos
  // Consider using active speaker mode
}
```

## Detaching Video

```javascript
// Detach specific user's video
const elements = await stream.detachVideo(userId);

// elements can be a single element or array
if (Array.isArray(elements)) {
  elements.forEach(el => el.remove());
} else {
  elements.remove();
}

// Detach from specific element
const specificElement = document.querySelector(`#video-${userId} video-player`);
await stream.detachVideo(userId, specificElement);
```

## Mirror Self Video

```javascript
// Mirror your own video (selfie mode)
await stream.mirrorVideo(true);

// Check current mirror state
const isMirrored = stream.isVideoMirrored();
```

## Stop Video

```javascript
// Stop capturing video (turns off camera)
await stream.stopVideo();

// The attached video element will show black/placeholder
// Detach to clean up
const currentUser = client.getCurrentUserInfo();
await stream.detachVideo(currentUser.userId);
```

## Complete React Component

```typescript
import React, { useEffect, useRef, useState } from 'react';
import ZoomVideo, { VideoClient, Stream, VideoQuality } from '@zoom/videosdk';

interface VideoTileProps {
  userId: number;
  stream: typeof Stream;
  quality?: VideoQuality;
}

export const VideoTile: React.FC<VideoTileProps> = ({ 
  userId, 
  stream, 
  quality = VideoQuality.Video_360P 
}) => {
  const containerRef = useRef<HTMLDivElement>(null);
  const [isAttached, setIsAttached] = useState(false);

  useEffect(() => {
    let mounted = true;

    const attachVideo = async () => {
      if (!containerRef.current || !stream) return;

      try {
        const element = await stream.attachVideo(userId, quality);
        if (mounted && containerRef.current) {
          containerRef.current.innerHTML = '';
          containerRef.current.appendChild(element);
          setIsAttached(true);
        }
      } catch (error) {
        console.error('Failed to attach video:', error);
      }
    };

    attachVideo();

    return () => {
      mounted = false;
      if (isAttached) {
        stream.detachVideo(userId).catch(console.error);
      }
    };
  }, [userId, stream, quality, isAttached]);

  return (
    <div 
      ref={containerRef} 
      className="video-tile"
      style={{ width: '100%', height: '100%', background: '#1a1a1a' }}
    />
  );
};

// Usage in parent component
export const VideoGrid: React.FC<{ client: typeof VideoClient; stream: typeof Stream }> = ({ 
  client, 
  stream 
}) => {
  const [participants, setParticipants] = useState<any[]>([]);

  useEffect(() => {
    // Initial load
    setParticipants(client.getAllUser().filter(p => p.bVideoOn));

    // Listen for changes
    const handleVideoChange = async (payload: { action: string; userId: number }) => {
      if (payload.action === 'Start') {
        setParticipants(prev => {
          const user = client.getUser(payload.userId);
          if (user && !prev.find(p => p.userId === payload.userId)) {
            return [...prev, user];
          }
          return prev;
        });
      } else {
        setParticipants(prev => prev.filter(p => p.userId !== payload.userId));
      }
    };

    client.on('peer-video-state-change', handleVideoChange);

    return () => {
      client.off('peer-video-state-change', handleVideoChange);
    };
  }, [client]);

  const quality = participants.length <= 4 
    ? VideoQuality.Video_360P 
    : VideoQuality.Video_180P;

  return (
    <div className="video-grid">
      {participants.map(p => (
        <VideoTile 
          key={p.userId} 
          userId={p.userId} 
          stream={stream} 
          quality={quality}
        />
      ))}
    </div>
  );
};
```

## Error Handling

```javascript
async function safeAttachVideo(userId, quality) {
  try {
    const element = await stream.attachVideo(userId, quality);
    return element;
  } catch (error) {
    console.error('attachVideo failed:', error);
    
    if (error.type === 'INVALID_OPERATION') {
      // User may have stopped video, or not in session
      console.log('User video not available');
    } else if (error.type === 'INTERNAL_ERROR') {
      // SDK internal error - may need to retry
      await new Promise(r => setTimeout(r, 1000));
      return stream.attachVideo(userId, quality);
    }
    
    return null;
  }
}
```

## Key Points

1. **Use `attachVideo()`, NOT `renderVideo()`** - `renderVideo()` is deprecated
2. **Listen to `peer-video-state-change`** - Required for remote video
3. **Handle mid-session join** - Manually render existing participants
4. **Detach before re-attaching** - When changing quality
5. **Check device capabilities** - `getMaxRenderableVideos()`, `isSupportMultipleVideos()`
6. **Enable WebRTC for HD** - Required for 720P/1080P

## Related Documentation

- [Session Join](session-join-pattern.md) - Initial setup
- [Event Handling](event-handling.md) - All video events
- [Common Issues](../troubleshooting/common-issues.md) - Troubleshooting
````

</details>
