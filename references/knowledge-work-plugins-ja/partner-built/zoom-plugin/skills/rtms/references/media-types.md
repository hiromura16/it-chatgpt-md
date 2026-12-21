# RTMS - メディアタイプ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rtms/references/media-types.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rtms/references/media-types.md`

# RTMS - メディアタイプ

音声、ビデオ、トランスクリプト、チャット、画面共有データフォーマット。

## メディアタイプ ビットマスク

ビット単位で OR を使用して、タイプを組み合わせます。

| 種類 | バリュー | 大会名 | 説明 |
|------|-------|------------|-------------|
| オーディオ | 1 | `audio` | PCMのオーディオサンプル |
| 映像ビデオ | 2 | `video` | H.264 はフレームを符号化しました |
| スクリーンシェア | 4 | `sharescreen` | **映像から分離!** |
| トランスクリプト | 8 | `transcript` | リアルタイムのスピーチ-テキスト |
| チャット | 16 | `chat` | チャットメッセージの受信 |
| 全て すべて | 32 | イベント | すべてのメディアタイプ |

**例** : 音声+トランスクリプト = `1 | 8` = `9`

``````text
const mediaTypes = RTMSManager.MEDIA.AUDIO | RTMSManager.MEDIA.TRANSCRIPT;  // 9
``````

## オーディオ

| プロパティ | ソリューション |
|----------|---------|
| サンプル率 | 8kHz (0), **16kHzの (1)**, 32kHz (2), 48kHz (3) |
| リファレンス | **L16/PCM (1)の** , G.711 (2), G.722 (3), オプス (4) |
| チャンネル | **モノ (1)** ステレオ (2) |
| データオプション | **ミックス (1)** , マルチストリーム (2) |
| 送信速度 | **20ミリ秒** (推奨) |

**重要** : ステレオはOpusコーデックでのみ対応!

### 音声設定例

``````text
const audioParams = {
  content_type: 1,  // MEDIA_CONTENT_TYPE_RTP
  sample_rate: 1,   // 16kHzの
  channel: 1,       // モノクロ
  codec: 1,         // L16 (PCM)
  data_opt: 1,      // 混合ストリーム(参加者全員)
  send_rate: 20     // 20ms間隔
};
``````

### 音声処理

``````text
RTMSManager.on('audio', ({ buffer, userName, timestamp }) => {
  // バッファ = PCM 16ビットサンプル
  // 転写サービスに送信し、ファイルに保存など
  transcriptionService.process(buffer);
});
``````

## 映像ビデオ

| プロパティ | ソリューション |
|----------|---------|
| リファレンス | **H.264 (7)** ,JPG (5),PNG (6) |
| ソリューション | SD (1), **HD 720p (2)** , FHD 1080p (3), QHD 2K (4) |
| FPS | 1-30 (典型的に25) |
| データオプション | **シングルアクティブ (3)** , スピーカービュー (4), ギャラリービュー (5), **シングル個々のストリーム** (行進 2026) |

**ルール** : FB/PNG で fps &lt;=5、H.264 を fps > 5 に使用

### ビデオ構成例

``````text
const videoParams = {
  codec: 7,         // H.264
  resolution: 2,    // HD 720pの
  fps: 25,
  data_opt: 3       // シングルアクティブスピーカー
};
``````

### シングル個人参加ビデオ

2026年3月 選択する新しいパターンを追加しました。 **1回カメラのストリームを1回** .

必要なときに使用します。

- ユーザビジョン処理
- モデレータ選択カメラフィード
- アクティブなスピーカーの切り替えではなく、決定的な参加者の焦点

構成ルール:

- ビデオ`data_opt`を`VIDEO_SINGLE_INDIVIDUAL_STREAM`に設定します。
- 購読する `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
- 選択した `VIDEO_SUBSCRIPTION_REQ` を送信します。 `user_id`
- 新規サブスクリプションは、以前の参加者ストリームをオーバーライドします

これは、複数の参加者サブスクリプション機能ではありません。 現在 RTMS はサポートしているのは、 **ワンワンワン** 参加者の動画を一度に配信します。

### 加工ビデオ

``````text
RTMSManager.on('video', ({ buffer, userName, timestamp }) => {
  // バッファ = H.264 NAL単位
  // FFmpeg、保存、またはストリームでデコード
  videoDecoder.decode(buffer);
});
``````

## 画面共有(動画から順守)

画面共有は、通常のビデオ( msg_type 16対15)から**異なるイベント**を持っています。

| プロパティ | ソリューション |
|----------|---------|
| リファレンス | **JPG (5)** , PNG (6), H.264 (7) |
| ソリューション | SD (1), **HD 720p (2)** , FHD 1080p (3), QHD 2K (4) |
| FPS | **1-5** 静的コンテンツの場合、アニメーションの15-30 |

### スクリーン共有構成

``````text
const deskshareParams = {
  codec: 5,         // JPG (静的なスライドのためによい)
  resolution: 2,    // HD
  fps: 1            // スライドのための低いFPS
};
``````

### 処理画面の共有

``````text
RTMSManager.on('sharescreen', ({ buffer, userName, timestamp }) => {
  // バッファ = JPG/PNG画像またはH.264フレーム
  saveScreenCapture(buffer);
});
``````

## トランスクリプト

| プロパティ | バリュー |
|----------|-------|
| 形式 | JSON テキスト |
| コンテンツの種類 | 5 (MEDIA_CONTENT_TYPE_TEXT) |
| 語学学校 | 36 件サポート (下記参照) |
| `src_language` | 要求された言語の修正 |
| `enable_lid` | 言語識別をトグルする(デフォルトで有効) |

### 語学ID(共通)

| 中国語(簡体) | ID |
|----------|-----|
| 中国語(簡体) | 9 |
| 中国語(簡体) | 4 |
| 中国語(繁体) | 5 |
| 日系料理 | 20 |
| 韓国語 | 21 |
| スペイン語 | 28 |
| フランス語(フランス) | 13 |
| ドイツ語 | 14 |

**ヒント** : 固定言語を強制するために、 `src_language` と `enable_lid: false` を使用します。 `enable_lid` は、自動言語切り替えが必要な場合に有効です。

### トランスクリプト構造

``````text
{
  "user_id": "user_id",
  "user_name": "Speaker Name",
  "text": "Transcribed text content",
  "timestamp": 1234567890,
  "is_final": true
}
``````

### 処理の成績書

``````text
RTMSManager.on('transcript', ({ text, userName, timestamp }) => {
  // text = スピーチを翻訳する
  // is_final = 最終セグメントの真
  saveTranscript(userName, text);
});
``````

## チャット

| プロパティ | バリュー |
|----------|-------|
| 形式 | JSON テキスト |
| コンテンツの種類 | 5 (MEDIA_CONTENT_TYPE_TEXT) |

### チャットの処理

``````text
RTMSManager.on('chat', ({ text, userName, timestamp }) => {
  console.log(`[Chat] ${userName}: ${text}`);
  saveChatMessage(userName, text);
});
``````

## 完全な媒体の構成

``````text
const mediaParams = {
  audio: {
    content_type: 1,  // RTP
    sample_rate: 1,   // 16kHzの
    channel: 1,       // モノクロ
    codec: 1,         // L16 (PCM)
    data_opt: 1,      // 混合ストリーム
    send_rate: 20
  },
  video: {
    codec: 7,         // H.264
    resolution: 2,    // HD 720pの
    fps: 25,
    data_opt: 3       // シングルアクティブスピーカー
  },
  deskshare: {
    codec: 5,         // JPG
    resolution: 2,    // HD
    fps: 1
  },
  transcript: {
    content_type: 5,  // TEXT
    src_language: 9,  // 中国語(簡体)
    enable_lid: false
  },
  chat: {
    content_type: 5   // TEXT
  }
};
``````

## 参考資料

- **データ型**: https://developers.zoom.us/docs/rtms/data-types/
- **メディアのパラメータ**: https://developers.zoom.us/docs/rtms/media-parameter-definition/
- **MEDIA_PARAMETERS.md**: https://github.com/zoom/rtms-samples/blob/main/MEDIA_PARAMETERS.md

---

<details>
<summary>原文を開く</summary>

````text
# RTMS - Media Types

Audio, video, transcript, chat, and screen share data formats.

## Media Type Bitmask

Use bitwise OR to combine types:

| Type | Value | Event Name | Description |
|------|-------|------------|-------------|
| Audio | 1 | `audio` | PCM audio samples |
| Video | 2 | `video` | H.264 encoded frames |
| Screen Share | 4 | `sharescreen` | **Separate from video!** |
| Transcript | 8 | `transcript` | Real-time speech-to-text |
| Chat | 16 | `chat` | In-meeting chat messages |
| All | 32 | all events | All media types |

**Example**: Audio + Transcript = `1 | 8` = `9`

```javascript
const mediaTypes = RTMSManager.MEDIA.AUDIO | RTMSManager.MEDIA.TRANSCRIPT;  // 9
```

## Audio

| Property | Options |
|----------|---------|
| Sample Rate | 8kHz (0), **16kHz (1)**, 32kHz (2), 48kHz (3) |
| Codec | **L16/PCM (1)**, G.711 (2), G.722 (3), Opus (4) |
| Channels | **Mono (1)**, Stereo (2) |
| Data Option | **Mixed (1)**, Multi-stream (2) |
| Send Rate | **20ms** (recommended) |

**Important**: Stereo is ONLY supported with Opus codec!

### Audio Configuration Example

```javascript
const audioParams = {
  content_type: 1,  // MEDIA_CONTENT_TYPE_RTP
  sample_rate: 1,   // 16kHz
  channel: 1,       // Mono
  codec: 1,         // L16 (PCM)
  data_opt: 1,      // Mixed stream (all participants)
  send_rate: 20     // 20ms intervals
};
```

### Processing Audio

```javascript
RTMSManager.on('audio', ({ buffer, userName, timestamp }) => {
  // buffer = PCM 16-bit samples
  // Send to transcription service, save to file, etc.
  transcriptionService.process(buffer);
});
```

## Video

| Property | Options |
|----------|---------|
| Codec | **H.264 (7)**, JPG (5), PNG (6) |
| Resolution | SD (1), **HD 720p (2)**, FHD 1080p (3), QHD 2K (4) |
| FPS | 1-30 (typically 25) |
| Data Option | **Single active (3)**, Speaker view (4), Gallery view (5), **Single individual stream** (March 2026) |

**Rule**: Use JPG/PNG when fps <= 5, H.264 when fps > 5

### Video Configuration Example

```javascript
const videoParams = {
  codec: 7,         // H.264
  resolution: 2,    // HD 720p
  fps: 25,
  data_opt: 3       // Single active speaker
};
```

### Single Individual Participant Video

March 2026 added a new pattern for selecting **one participant camera stream at a time**.

Use it when you need:

- per-user vision processing
- a moderator-selected camera feed
- deterministic participant focus instead of active speaker switching

Configuration rules:

- set the video `data_opt` to `VIDEO_SINGLE_INDIVIDUAL_STREAM`
- subscribe to `PARTICIPANT_VIDEO_ON` / `PARTICIPANT_VIDEO_OFF`
- send `VIDEO_SUBSCRIPTION_REQ` with the chosen `user_id`
- a new subscription overrides the previous participant stream

This is not a multi-participant subscription feature. RTMS currently supports only **one** individual participant video stream at a time.

### Processing Video

```javascript
RTMSManager.on('video', ({ buffer, userName, timestamp }) => {
  // buffer = H.264 NAL units
  // Decode with FFmpeg, save, or stream
  videoDecoder.decode(buffer);
});
```

## Screen Share (SEPARATE from Video!)

Screen share has a **different event** from regular video (msg_type 16 vs 15).

| Property | Options |
|----------|---------|
| Codec | **JPG (5)**, PNG (6), H.264 (7) |
| Resolution | SD (1), **HD 720p (2)**, FHD 1080p (3), QHD 2K (4) |
| FPS | **1-5** for static content, 15-30 for animations |

### Screen Share Configuration

```javascript
const deskshareParams = {
  codec: 5,         // JPG (good for static slides)
  resolution: 2,    // HD
  fps: 1            // Low FPS for slides
};
```

### Processing Screen Share

```javascript
RTMSManager.on('sharescreen', ({ buffer, userName, timestamp }) => {
  // buffer = JPG/PNG image or H.264 frame
  saveScreenCapture(buffer);
});
```

## Transcript

| Property | Value |
|----------|-------|
| Format | JSON text |
| Content Type | 5 (MEDIA_CONTENT_TYPE_TEXT) |
| Languages | 36 supported (see below) |
| `src_language` | Fixed requested language |
| `enable_lid` | Toggle Language Identification (default enabled) |

### Language IDs (Common)

| Language | ID |
|----------|-----|
| English | 9 |
| Chinese (Simplified) | 4 |
| Chinese (Traditional) | 5 |
| Japanese | 20 |
| Korean | 21 |
| Spanish | 28 |
| French (France) | 13 |
| German | 14 |

**Tip**: Use `src_language` plus `enable_lid: false` to force a fixed language. Leave `enable_lid` enabled when you want automatic language switching.

### Transcript Structure

```json
{
  "user_id": "user_id",
  "user_name": "Speaker Name",
  "text": "Transcribed text content",
  "timestamp": 1234567890,
  "is_final": true
}
```

### Processing Transcript

```javascript
RTMSManager.on('transcript', ({ text, userName, timestamp }) => {
  // text = transcribed speech
  // is_final = true for finalized segments
  saveTranscript(userName, text);
});
```

## Chat

| Property | Value |
|----------|-------|
| Format | JSON text |
| Content Type | 5 (MEDIA_CONTENT_TYPE_TEXT) |

### Processing Chat

```javascript
RTMSManager.on('chat', ({ text, userName, timestamp }) => {
  console.log(`[Chat] ${userName}: ${text}`);
  saveChatMessage(userName, text);
});
```

## Complete Media Configuration

```javascript
const mediaParams = {
  audio: {
    content_type: 1,  // RTP
    sample_rate: 1,   // 16kHz
    channel: 1,       // Mono
    codec: 1,         // L16 (PCM)
    data_opt: 1,      // Mixed stream
    send_rate: 20
  },
  video: {
    codec: 7,         // H.264
    resolution: 2,    // HD 720p
    fps: 25,
    data_opt: 3       // Single active speaker
  },
  deskshare: {
    codec: 5,         // JPG
    resolution: 2,    // HD
    fps: 1
  },
  transcript: {
    content_type: 5,  // TEXT
    src_language: 9,  // English
    enable_lid: false
  },
  chat: {
    content_type: 5   // TEXT
  }
};
```

## Resources

- **Data types**: https://developers.zoom.us/docs/rtms/data-types/
- **Media params**: https://developers.zoom.us/docs/rtms/media-parameter-definition/
- **MEDIA_PARAMETERS.md**: https://github.com/zoom/rtms-samples/blob/main/MEDIA_PARAMETERS.md
````

</details>
