# 反応ホック(@zoom/videosdk-react)

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/examples/react-hooks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/examples/react-hooks.md`

# 反応ホック(@zoom/videosdk-react)

ZoomビデオSDKをReactアプリに統合するためのカスタムホックとコンポーネントを提供する公式React SDK。

## インストール

``````text
npm install @zoom/videosdk
npm install https://github.com/zoom/videosdk-react/releases/download/v0.0.1/zoom-videosdk-react-0.0.1.tgz
``````

**前提条件:**
- リアクト 18+
- ビデオSDKアカウントと資格情報

## 最初の手順

``````text
import { 
  useSession, 
  useSessionUsers, 
  VideoPlayerComponent, 
  VideoPlayerContainerComponent 
} from '@zoom/videosdk-react';

function VideoChat() {
  const { isInSession, isLoading, isError } = useSession(
    "session123", 
    "your_jwt_token", 
    "User Name"
  );
  
  const participants = useSessionUsers();
  
  if (isLoading) return <div>Joining session...</div>;
  if (isError) return <div>Error joining session</div>;
  
  return (
    <div>
      {isInSession && (
        <VideoPlayerContainerComponent>
          {participants.map(participant => (
            <VideoPlayerComponent 
              key={participant.userId} 
              user={participant} 
            />
          ))}
        </VideoPlayerContainerComponent>
      )}
    </div>
  );
}
``````

## 利用できるホック

### useSession

Zoomビデオセッションの完全なライフサイクルを管理します。

``````text
const { isInSession, isLoading, isError, error } = useSession(
  topic,           // セッショントピック/ID
  token,           // JWT認証トークン
  userName,        // ディスプレイ名
  sessionPassword, // 任意セッションパスワード
  sessionIdleTimeoutMins, // 任意アイドルタイムアウト
  {
    disableVideo: false,
    disableAudio: false,
    language: "en-US",
    dependentAssets: "Global",
    waitBeforeJoining: 0,     // オートジョイント前の遅延
    endSessionOnLeave: false, // ホストの葉が残っているときのセッションを終了します
  }
);
``````

**値を返す:**
| 項目 | 種類 | 説明 |
|-------|------|-------------|
| `isInSession` | ブーリアン | セッション中の現在 |
| `isLoading` | ブーリアン | セッションは進行中です |
| `isError` | ブーリアン | エラーが発生しました |
| `error` | エラー | どんな場合もエラーオブジェクト |

### useSessionUsers

セッション参加者全員に、参照安定性をリアルタイムでアクセス可能。

``````text
const participants = useSessionUsers();

// 参加者は、パーティシパントオブジェクトの配列です
participants.map(p => (
  <div key={p.userId}>
    {p.displayName} - {p.bVideoOn ? 'Video On' : 'Video Off'}
  </div>
));
``````

### useMyself

現在のセッションでローカルユーザーにアクセスします。

``````text
const myself = useMyself();

return (
  <div>
    {myself.userName} - {myself.bVideoOn ? 'Video On' : 'Video Off'}
  </div>
);
``````

### useScreenShareUsers

現在、画面を共有しているユーザーを取得します。

``````text
const screenshareusers = useScreenShareUsers();

<ScreenShareContainerComponent>
  {screenshareusers.map(userId => (
    <ScreenSharePlayerComponent key={userId} userId={userId} />
  ))}
</ScreenShareContainerComponent>
``````

### useVideoState

ビデオキャプチャの状態を管理し、制御します。

``````text
const { isVideoOn, toggleVideo, setVideo } = useVideoState();

// ビデオをオン/オフに切り替える
<button onClick={() => toggleVideo({ fps: 30 })}>
  {isVideoOn ? 'Turn Off Video' : 'Turn On Video'}
</button>

// ビデオ状態を明示的に設定する
<button onClick={() => setVideo(true, { fps: 15 })}>
  Enable Video
</button>
``````

### useAudioState

包括的な音声状態管理。

``````text
const { 
  isAudioMuted, 
  isCapturingAudio, 
  toggleMute, 
  toggleCapture,
  setMute,
  setCapture
} = useAudioState();

// ミュートを切り替える
<button onClick={toggleMute}>
  {isAudioMuted ? 'Unmute' : 'Mute'}
</button>

// オーディオキャプチャを切り替える
<button onClick={toggleCapture}>
  {isCapturingAudio ? 'Stop Audio' : 'Start Audio'}
</button>
``````

### useScreenshare

画面共有機能の管理

``````text
const { ScreenshareRef, startScreenshare } = useScreenshare();

return (
  <div>
    <LocalScreenShareComponent ref={ScreenshareRef} />
    <button onClick={() => startScreenshare({ audio: true })}>
      Start Screen Share
    </button>
  </div>
);
``````

## コンポーネント

### VideoPlayerContainerComponent

**必須容器** ビデオプレーヤーの場合。 `VideoPlayerComponent` をラップする必要があります。

``````text
<VideoPlayerContainerComponent style={{ width: '100%', height: '400px' }}>
  {participants.map(participant => (
    <VideoPlayerComponent key={participant.userId} user={participant} />
  ))}
</VideoPlayerContainerComponent>
``````

### VideoPlayerComponent

個々の参加者のビデオストリームをレンダリングします。

``````text
const participants = useSessionUsers();

<VideoPlayerComponent user={participants[0]} />
``````

### ScreenShareContainerComponent

**必須容器** 画面共有プレーヤーのため。

``````text
<ScreenShareContainerComponent style={{ width: '100%', height: '400px' }}>
  {screenshareusers.map(userId => (
    <ScreenSharePlayerComponent key={userId} userId={userId} />
  ))}
</ScreenShareContainerComponent>
``````

### ScreenSharePlayerComponent

レンダリング画面共有ストリーム。

``````text
<ScreenSharePlayerComponent userId={screenshareusers[0]} />
``````

## 完全な例

``````text
import React from 'react';
import { 
  useSession, 
  useSessionUsers,
  useMyself,
  useVideoState,
  useAudioState,
  useScreenshare,
  useScreenShareUsers,
  VideoPlayerComponent, 
  VideoPlayerContainerComponent,
  ScreenSharePlayerComponent,
  ScreenShareContainerComponent,
  LocalScreenShareComponent
} from '@zoom/videosdk-react';

interface VideoCallProps {
  topic: string;
  token: string;
  userName: string;
}

export const VideoCall: React.FC<VideoCallProps> = ({ topic, token, userName }) => {
  // セッション管理
  const { isInSession, isLoading, isError, error } = useSession(
    topic, 
    token, 
    userName,
    undefined, // パスワードなし
    undefined, // デフォルトアイドルタイムアウト
    {
      disableVideo: false,
      disableAudio: false,
    }
  );

  // 参加人数
  const participants = useSessionUsers();
  const myself = useMyself();
  const screenshareUsers = useScreenShareUsers();

  // メディアコントロール
  const { isVideoOn, toggleVideo } = useVideoState();
  const { isAudioMuted, isCapturingAudio, toggleMute, toggleCapture } = useAudioState();
  const { ScreenshareRef, startScreenshare } = useScreenshare();

  // ローディングの状態
  if (isLoading) {
    return <div className="loading">Joining session...</div>;
  }

  // エラー状態
  if (isError) {
    return <div className="error">Error: {error?.message}</div>;
  }

  // セッションではない場合
  if (!isInSession) {
    return <div>Not in session</div>;
  }

  return (
    <div className="video-call">
      {/* Video Grid */}
      <VideoPlayerContainerComponent className="video-grid">
        {participants.map(participant => (
          <div key={participant.userId} className="video-tile">
            <VideoPlayerComponent user={participant} />
            <div className="participant-name">{participant.displayName}</div>
          </div>
        ))}
      </VideoPlayerContainerComponent>

      {/* Screen Share */}
      {screenshareUsers.length > 0 && (
        <ScreenShareContainerComponent className="screenshare-view">
          {screenshareUsers.map(userId => (
            <ScreenSharePlayerComponent key={userId} userId={userId} />
          ))}
        </ScreenShareContainerComponent>
      )}

      {/* Local Screen Share Preview */}
      <LocalScreenShareComponent ref={ScreenshareRef} />

      {/* Controls */}
      <div className="controls">
        {/* Audio */}
        {!isCapturingAudio ? (
          <button onClick={toggleCapture}>Join Audio</button>
        ) : (
          <button onClick={toggleMute}>
            {isAudioMuted ? '🔇 Unmute' : '🔊 Mute'}
          </button>
        )}

        {/* Video */}
        <button onClick={() => toggleVideo()}>
          {isVideoOn ? '📹 Stop Video' : '📷 Start Video'}
        </button>

        {/* Screen Share */}
        <button onClick={() => startScreenshare({ audio: true })}>
          🖥️ Share Screen
        </button>
      </div>

      {/* Participant Info */}
      <div className="info">
        <p>Logged in as: {myself?.userName}</p>
        <p>Participants: {participants.length}</p>
      </div>
    </div>
  );
};
``````

## @zoom/videosdk との相互運用性

React SDKはコアと一緒に動作するように設計されている `@zoom/videosdk` . 両方を使うことができます:

``````text
import ZoomVideo from '@zoom/videosdk';
import { useSession, useSessionUsers } from '@zoom/videosdk-react';

// 一般的なパターンに React のホックを使用する
const { isInSession } = useSession(topic, token, userName);
const participants = useSessionUsers();

// 高度な機能のための基礎的なクライアントにアクセス
const client = ZoomVideo.createClient();
const chatClient = client.getChatClient();
const recordingClient = client.getRecordingClient();
``````

## プロジェクト構成

``````text
src/
├──コンポーネント/ # React コンポーネント
│ ├── VideoPlayerComponent の使い方
│ ├── VideoPlayerContainerComponent の使い方
│ ├── ScreenSharePlayerComponent(スクリーンシェアプレイヤーコンポーネント)
│ ├── ScreenShareContainerComponent(スクリーンシェアコンテーナーコンポーネント)
│ └── LocalScreenShareComponent の使い方
├── ホク/ # カスタム反応ホク
│ ├── 利用セッション
│ ├──SessionUsers を使う
│ ├── 利用するMyself
│ ├──VideoStateを使う
│ ├──AudioState を使う
│ ├──スクリーンシェア
│ └──スクリーンシェアユーザーズ
└── インデックス.ts # 主輸出
``````

## 主な利点

| メリット | 説明 |
|---------|-------------|
| **簡体字状態** | 自動参加者状態管理 |
| **参照の安定性** | ホックは安定した参照を維持します |
| **TypeScript サポート** | 含まれているフルタイプの定義 |
| **フレキシブル** | コアSDKと一緒に使用 |
| **カスタマイズ可能** | コンポーネントは標準のReact propsを受け入れます |

## オフィシャルリポジトリ

- **GitHub**: [zoom/videosdk-react](https://github.com/zoom/videosdk-react)

## 関連文書

- [セッション参加パターン](session-join-pattern.md) - マニュアルSDKの使用状況
- [ビデオレンダリング](video-rendering.md) - マニュアルアタッチビデオ()パターン
- [イベントの処理](event-handling.md) - イベントパターン

---

<details>
<summary>原文を開く</summary>

````text
# React Hooks (@zoom/videosdk-react)

Official React SDK that provides custom hooks and components for integrating Zoom Video SDK into React apps.

## Installation

```bash
npm install @zoom/videosdk
npm install https://github.com/zoom/videosdk-react/releases/download/v0.0.1/zoom-videosdk-react-0.0.1.tgz
```

**Prerequisites:**
- React 18+
- Zoom Video SDK account and credentials

## Quick Start

```tsx
import { 
  useSession, 
  useSessionUsers, 
  VideoPlayerComponent, 
  VideoPlayerContainerComponent 
} from '@zoom/videosdk-react';

function VideoChat() {
  const { isInSession, isLoading, isError } = useSession(
    "session123", 
    "your_jwt_token", 
    "User Name"
  );
  
  const participants = useSessionUsers();
  
  if (isLoading) return <div>Joining session...</div>;
  if (isError) return <div>Error joining session</div>;
  
  return (
    <div>
      {isInSession && (
        <VideoPlayerContainerComponent>
          {participants.map(participant => (
            <VideoPlayerComponent 
              key={participant.userId} 
              user={participant} 
            />
          ))}
        </VideoPlayerContainerComponent>
      )}
    </div>
  );
}
```

## Available Hooks

### useSession

Manages the complete lifecycle of a Zoom video session.

```tsx
const { isInSession, isLoading, isError, error } = useSession(
  topic,           // Session topic/ID
  token,           // JWT authentication token
  userName,        // Display name
  sessionPassword, // Optional session password
  sessionIdleTimeoutMins, // Optional idle timeout
  {
    disableVideo: false,
    disableAudio: false,
    language: "en-US",
    dependentAssets: "Global",
    waitBeforeJoining: 0,     // Delay before auto-joining
    endSessionOnLeave: false, // End session when host leaves
  }
);
```

**Return values:**
| Field | Type | Description |
|-------|------|-------------|
| `isInSession` | boolean | Currently in session |
| `isLoading` | boolean | Session join in progress |
| `isError` | boolean | Error occurred |
| `error` | Error | Error object if any |

### useSessionUsers

Provides real-time access to all session participants with reference stability.

```tsx
const participants = useSessionUsers();

// participants is an array of Participant objects
participants.map(p => (
  <div key={p.userId}>
    {p.displayName} - {p.bVideoOn ? 'Video On' : 'Video Off'}
  </div>
));
```

### useMyself

Access the local user in the current session.

```tsx
const myself = useMyself();

return (
  <div>
    {myself.userName} - {myself.bVideoOn ? 'Video On' : 'Video Off'}
  </div>
);
```

### useScreenShareUsers

Get users who are currently sharing their screen.

```tsx
const screenshareusers = useScreenShareUsers();

<ScreenShareContainerComponent>
  {screenshareusers.map(userId => (
    <ScreenSharePlayerComponent key={userId} userId={userId} />
  ))}
</ScreenShareContainerComponent>
```

### useVideoState

Manages video capture state and controls.

```tsx
const { isVideoOn, toggleVideo, setVideo } = useVideoState();

// Toggle video on/off
<button onClick={() => toggleVideo({ fps: 30 })}>
  {isVideoOn ? 'Turn Off Video' : 'Turn On Video'}
</button>

// Set video state explicitly
<button onClick={() => setVideo(true, { fps: 15 })}>
  Enable Video
</button>
```

### useAudioState

Comprehensive audio state management.

```tsx
const { 
  isAudioMuted, 
  isCapturingAudio, 
  toggleMute, 
  toggleCapture,
  setMute,
  setCapture
} = useAudioState();

// Toggle mute
<button onClick={toggleMute}>
  {isAudioMuted ? 'Unmute' : 'Mute'}
</button>

// Toggle audio capture
<button onClick={toggleCapture}>
  {isCapturingAudio ? 'Stop Audio' : 'Start Audio'}
</button>
```

### useScreenshare

Manages screen sharing functionality.

```tsx
const { ScreenshareRef, startScreenshare } = useScreenshare();

return (
  <div>
    <LocalScreenShareComponent ref={ScreenshareRef} />
    <button onClick={() => startScreenshare({ audio: true })}>
      Start Screen Share
    </button>
  </div>
);
```

## Components

### VideoPlayerContainerComponent

**Required container** for video players. Must wrap all `VideoPlayerComponent` instances.

```tsx
<VideoPlayerContainerComponent style={{ width: '100%', height: '400px' }}>
  {participants.map(participant => (
    <VideoPlayerComponent key={participant.userId} user={participant} />
  ))}
</VideoPlayerContainerComponent>
```

### VideoPlayerComponent

Renders individual participant video streams.

```tsx
const participants = useSessionUsers();

<VideoPlayerComponent user={participants[0]} />
```

### ScreenShareContainerComponent

**Required container** for screen share players.

```tsx
<ScreenShareContainerComponent style={{ width: '100%', height: '400px' }}>
  {screenshareusers.map(userId => (
    <ScreenSharePlayerComponent key={userId} userId={userId} />
  ))}
</ScreenShareContainerComponent>
```

### ScreenSharePlayerComponent

Renders screen share streams.

```tsx
<ScreenSharePlayerComponent userId={screenshareusers[0]} />
```

## Complete Example

```tsx
import React from 'react';
import { 
  useSession, 
  useSessionUsers,
  useMyself,
  useVideoState,
  useAudioState,
  useScreenshare,
  useScreenShareUsers,
  VideoPlayerComponent, 
  VideoPlayerContainerComponent,
  ScreenSharePlayerComponent,
  ScreenShareContainerComponent,
  LocalScreenShareComponent
} from '@zoom/videosdk-react';

interface VideoCallProps {
  topic: string;
  token: string;
  userName: string;
}

export const VideoCall: React.FC<VideoCallProps> = ({ topic, token, userName }) => {
  // Session management
  const { isInSession, isLoading, isError, error } = useSession(
    topic, 
    token, 
    userName,
    undefined, // no password
    undefined, // default idle timeout
    {
      disableVideo: false,
      disableAudio: false,
    }
  );

  // Participants
  const participants = useSessionUsers();
  const myself = useMyself();
  const screenshareUsers = useScreenShareUsers();

  // Media controls
  const { isVideoOn, toggleVideo } = useVideoState();
  const { isAudioMuted, isCapturingAudio, toggleMute, toggleCapture } = useAudioState();
  const { ScreenshareRef, startScreenshare } = useScreenshare();

  // Loading state
  if (isLoading) {
    return <div className="loading">Joining session...</div>;
  }

  // Error state
  if (isError) {
    return <div className="error">Error: {error?.message}</div>;
  }

  // Not in session
  if (!isInSession) {
    return <div>Not in session</div>;
  }

  return (
    <div className="video-call">
      {/* Video Grid */}
      <VideoPlayerContainerComponent className="video-grid">
        {participants.map(participant => (
          <div key={participant.userId} className="video-tile">
            <VideoPlayerComponent user={participant} />
            <div className="participant-name">{participant.displayName}</div>
          </div>
        ))}
      </VideoPlayerContainerComponent>

      {/* Screen Share */}
      {screenshareUsers.length > 0 && (
        <ScreenShareContainerComponent className="screenshare-view">
          {screenshareUsers.map(userId => (
            <ScreenSharePlayerComponent key={userId} userId={userId} />
          ))}
        </ScreenShareContainerComponent>
      )}

      {/* Local Screen Share Preview */}
      <LocalScreenShareComponent ref={ScreenshareRef} />

      {/* Controls */}
      <div className="controls">
        {/* Audio */}
        {!isCapturingAudio ? (
          <button onClick={toggleCapture}>Join Audio</button>
        ) : (
          <button onClick={toggleMute}>
            {isAudioMuted ? '🔇 Unmute' : '🔊 Mute'}
          </button>
        )}

        {/* Video */}
        <button onClick={() => toggleVideo()}>
          {isVideoOn ? '📹 Stop Video' : '📷 Start Video'}
        </button>

        {/* Screen Share */}
        <button onClick={() => startScreenshare({ audio: true })}>
          🖥️ Share Screen
        </button>
      </div>

      {/* Participant Info */}
      <div className="info">
        <p>Logged in as: {myself?.userName}</p>
        <p>Participants: {participants.length}</p>
      </div>
    </div>
  );
};
```

## Interoperability with @zoom/videosdk

The React SDK is designed to work alongside the core `@zoom/videosdk`. You can use both:

```tsx
import ZoomVideo from '@zoom/videosdk';
import { useSession, useSessionUsers } from '@zoom/videosdk-react';

// Use React hooks for common patterns
const { isInSession } = useSession(topic, token, userName);
const participants = useSessionUsers();

// Access the underlying client for advanced features
const client = ZoomVideo.createClient();
const chatClient = client.getChatClient();
const recordingClient = client.getRecordingClient();
```

## Project Structure

```
src/
├── components/          # React components
│   ├── VideoPlayerComponent
│   ├── VideoPlayerContainerComponent
│   ├── ScreenSharePlayerComponent
│   ├── ScreenShareContainerComponent
│   └── LocalScreenShareComponent
├── hooks/               # Custom React hooks
│   ├── useSession
│   ├── useSessionUsers
│   ├── useMyself
│   ├── useVideoState
│   ├── useAudioState
│   ├── useScreenshare
│   └── useScreenShareUsers
└── index.ts             # Main exports
```

## Key Benefits

| Benefit | Description |
|---------|-------------|
| **Simplified State** | Automatic participant state management |
| **Reference Stability** | Hooks maintain stable references |
| **TypeScript Support** | Full type definitions included |
| **Flexible** | Use alongside core SDK |
| **Customizable** | Components accept standard React props |

## Official Repository

- **GitHub**: [zoom/videosdk-react](https://github.com/zoom/videosdk-react)

## Related Documentation

- [Session Join Pattern](session-join-pattern.md) - Manual SDK usage
- [Video Rendering](video-rendering.md) - Manual attachVideo() patterns
- [Event Handling](event-handling.md) - Event patterns
````

</details>
