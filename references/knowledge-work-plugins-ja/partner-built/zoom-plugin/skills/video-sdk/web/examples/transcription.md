# ライブトランスクリプション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/web/examples/transcription.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/web/examples/transcription.md`

# ライブトランスクリプション

ライブトランスクリプションをWeb用Zoom Video SDKで実装するための完全ガイド。

## 前提条件

- ライブトランスクリプションはZoomアカウントで有効にする必要があります
- セッションはライブトランスクリプション機能が使用可能である必要があります

## トランスクリプションクライアントの取得

``````text
// セッションに参加した後に、トランスクリプションクライアントをゲット
const transcriptionClient = client.getLiveTranscriptionClient();
``````

## 基本操作

### ライブのトランスクリプションを開始

``````text
try {
  await transcriptionClient.startLiveTranscription();
  console.log('Live transcription started');
} catch (error) {
  console.error('Failed to start transcription:', error);
}
``````

### トランスクリプションステータスの確認

``````text
const status = transcriptionClient.getLiveTranscriptionStatus();

console.log('Transcription enabled:', status.isLiveTranscriptionEnabled);
console.log('Caption language:', status.captionLanguage);
console.log('Translation settings:', status.translatedSetting);
``````

### 会話をセットする

``````text
import { LiveTranscriptionLanguage } from '@zoom/videosdk';

// 会話する言語を設定します
await transcriptionClient.setSpeakingLanguage(
  LiveTranscriptionLanguage.English
);
``````

### 翻訳言語のセット

``````text
// 別の言語への転写を翻訳する
await transcriptionClient.setTranslationLanguage(
  LiveTranscriptionLanguage.Spanish
);

// 翻訳の禁止
await transcriptionClient.setTranslationLanguage(); // 引数なし
``````

## 翻訳メッセージを受け取る

``````text
// 転写テキストを聴く
client.on('caption-message', (payload) => {
  const {
    msgId,       // メッセージID
    text,        // テキストを記述する
    userId,      // スピーカーのユーザーID
    displayName, // スピーカーの表示名
    source,      // 'キャプション' または 'translation'
    language,    // 語学コード
    done,        // true = 最終、false = 中間
    timestamp,   // Unix タイムスタンプ
  } = payload;

  if (done) {
    // 最終転写 - 永久に表示
    addFinalTranscription(displayName, text);
  } else {
    // 中間結果 - 場所で更新
    updateInterimTranscription(displayName, text);
  }
});
``````

## トランスクリプションイベント

### キャプションステータス変更

``````text
client.on('caption-status', (payload) => {
  const {
    autoCaption,        // 自動キャプション機能
    language,           // 字幕言語名
    lang,               // 語学コード
    sessionLanguage,    // セッションの転写言語
    translationStarted, // 翻訳活動
  } = payload;

  console.log('Caption status:', payload);
});
``````

### 機能を有効に/無効

``````text
client.on('caption-enable', (isEnabled) => {
  if (isEnabled) {
    showCaptionUI();
  } else {
    hideCaptionUI();
  }
});
``````

### キャプション言語ロック

``````text
client.on('caption-language-lock', (isLocked) => {
  if (isLocked) {
    // ホストは、転写言語をロックしました
    disableLanguageSelector();
  } else {
    enableLanguageSelector();
  }
});
``````

### ホストの無効なキャプション

``````text
client.on('caption-host-disable', (isDisabled) => {
  if (isDisabled) {
    console.log('Host has disabled captions');
    hideCaptionUI();
  }
});
``````

## 翻訳履歴を取得する

``````text
// 完全な転写履歴を取得する
const history = transcriptionClient.getFullTranscriptionHistory();

// 大規模な履歴(100,000+レコード)の約束を返す
if (history instanceof Promise) {
  const records = await history;
  displayHistory(records);
} else {
  displayHistory(history);
}

// 最新の転写をゲット
const latest = transcriptionClient.getLatestTranscription();
console.log('Latest:', latest);

// 最新情報をお届け
const latestTranslation = transcriptionClient.getLatestTranslation();
console.log('Latest translation:', latestTranslation);
``````

## 現在の言語を取得する

``````text
// 現在の転写言語を取得する
const transcriptionLang = transcriptionClient.getCurrentTranscriptionLanguage();
console.log('Transcription language:', transcriptionLang);

// 翻訳言語を翻訳する
const translationLang = transcriptionClient.getCurrentTranslationLanguage();
console.log('Translation language:', translationLang);
``````

## ホストコントロール

### トランスクリプション言語をロックする

``````text
// ホストは、転写言語をロックすることができます
await transcriptionClient.lockTranscriptionLanguage(true);  // ロッカー
await transcriptionClient.lockTranscriptionLanguage(false); // ノロック
``````

### 無効なキャプション

``````text
// ホストは全員のキャプションを無効にすることができます
await transcriptionClient.disableCaptions(true);  // 免責事項
await transcriptionClient.disableCaptions(false); // 有効活用
``````

## 完全なトランスクリプション・マネージャー

``````text
import { LiveTranscriptionLanguage } from '@zoom/videosdk';

class TranscriptionManager {
  constructor(client) {
    this.client = client;
    this.transcriptionClient = null;
    this.transcriptions = [];
    this.interimMap = new Map(); // スピーカーによるインタラクション結果を追跡
    this.onTranscriptionUpdate = null;
    this.onStatusChange = null;
  }

  init() {
    this.transcriptionClient = this.client.getLiveTranscriptionClient();
    this.setupEventListeners();
  }

  setupEventListeners() {
    // トランスクリプションメッセージ
    this.client.on('caption-message', (payload) => {
      this.handleCaptionMessage(payload);
    });

    // ステータス変更
    this.client.on('caption-status', (payload) => {
      if (this.onStatusChange) {
        this.onStatusChange(payload);
      }
    });

    // 機能/無効化
    this.client.on('caption-enable', (isEnabled) => {
      if (this.onStatusChange) {
        this.onStatusChange({ enabled: isEnabled });
      }
    });
  }

  handleCaptionMessage(payload) {
    const { userId, displayName, text, done, source, timestamp } = payload;
    const key = `${userId}-${source}`;

    if (done) {
      // 最終結果 - 中間から最終的な結果に移動
      this.interimMap.delete(key);
      this.transcriptions.push({
        userId,
        displayName,
        text,
        source,
        timestamp,
        isFinal: true,
      });
    } else {
      // 中間結果 - 場所で更新
      this.interimMap.set(key, {
        userId,
        displayName,
        text,
        source,
        timestamp,
        isFinal: false,
      });
    }

    if (this.onTranscriptionUpdate) {
      this.onTranscriptionUpdate(this.getAllTranscriptions());
    }
  }

  getAllTranscriptions() {
    // 最終的な転写を現在の中間結果と組み合わせる
    const interim = Array.from(this.interimMap.values());
    return [...this.transcriptions, ...interim];
  }

  async start() {
    await this.transcriptionClient.startLiveTranscription();
  }

  async setSpeakingLanguage(language) {
    await this.transcriptionClient.setSpeakingLanguage(language);
  }

  async setTranslationLanguage(language) {
    await this.transcriptionClient.setTranslationLanguage(language);
  }

  async disableTranslation() {
    await this.transcriptionClient.setTranslationLanguage();
  }

  getStatus() {
    return this.transcriptionClient.getLiveTranscriptionStatus();
  }

  async getHistory() {
    const history = this.transcriptionClient.getFullTranscriptionHistory();
    if (history instanceof Promise) {
      return await history;
    }
    return history;
  }
}

// 使い方
const transcriptionManager = new TranscriptionManager(client);
transcriptionManager.init();

transcriptionManager.onTranscriptionUpdate = (transcriptions) => {
  renderTranscriptions(transcriptions);
};

// 転写開始
document.getElementById('start-captions').onclick = async () => {
  await transcriptionManager.start();
};

// 語学学習
document.getElementById('language-select').onchange = async (e) => {
  await transcriptionManager.setSpeakingLanguage(e.target.value);
};
``````

## 反応コンポーネント

``````text
import React, { useState, useEffect, useRef } from 'react';
import { VideoClient, LiveTranscriptionLanguage } from '@zoom/videosdk';

interface TranscriptionEntry {
  displayName: string;
  text: string;
  timestamp: number;
  isFinal: boolean;
  source: string;
}

interface TranscriptionProps {
  client: typeof VideoClient;
  isHost: boolean;
}

export const LiveTranscription: React.FC<TranscriptionProps> = ({ 
  client, 
  isHost 
}) => {
  const [transcriptions, setTranscriptions] = useState<TranscriptionEntry[]>([]);
  const [interimMap] = useState(new Map<string, TranscriptionEntry>());
  const [isEnabled, setIsEnabled] = useState(false);
  const [speakingLanguage, setSpeakingLanguage] = useState<string>('');
  const containerRef = useRef<HTMLDivElement>(null);
  
  const transcriptionClient = client.getLiveTranscriptionClient();

  useEffect(() => {
    // 初期状態の取得
    const status = transcriptionClient.getLiveTranscriptionStatus();
    setIsEnabled(status.isLiveTranscriptionEnabled);

    // ハンドルのキャプションメッセージ
    const handleCaption = (payload: any) => {
      const { userId, displayName, text, done, source, timestamp } = payload;
      const key = `${userId}-${source}`;

      if (done) {
        interimMap.delete(key);
        setTranscriptions(prev => [...prev, {
          displayName,
          text,
          timestamp,
          isFinal: true,
          source,
        }]);
      } else {
        interimMap.set(key, {
          displayName,
          text,
          timestamp,
          isFinal: false,
          source,
        });
        // 力は再レンダリングをします
        setTranscriptions(prev => [...prev]);
      }
    };

    const handleEnable = (enabled: boolean) => {
      setIsEnabled(enabled);
    };

    client.on('caption-message', handleCaption);
    client.on('caption-enable', handleEnable);

    return () => {
      client.off('caption-message', handleCaption);
      client.off('caption-enable', handleEnable);
    };
  }, [client, transcriptionClient, interimMap]);

  // 自動スクロールロール
  useEffect(() => {
    if (containerRef.current) {
      containerRef.current.scrollTop = containerRef.current.scrollHeight;
    }
  }, [transcriptions]);

  const startTranscription = async () => {
    await transcriptionClient.startLiveTranscription();
  };

  const handleLanguageChange = async (e: React.ChangeEvent<HTMLSelectElement>) => {
    const language = e.target.value as LiveTranscriptionLanguage;
    setSpeakingLanguage(language);
    await transcriptionClient.setSpeakingLanguage(language);
  };

  // 最終回と中間演算を組み合わせて表示
  const allTranscriptions = [
    ...transcriptions,
    ...Array.from(interimMap.values()),
  ].sort((a, b) => a.timestamp - b.timestamp);

  return (
    <div className="transcription-panel">
      <div className="transcription-header">
        <h3>Live Transcription</h3>
        
        {!isEnabled && (
          <button onClick={startTranscription}>
            Enable Captions
          </button>
        )}

        <select value={speakingLanguage} onChange={handleLanguageChange}>
          <option value="">Select Language</option>
          <option value={LiveTranscriptionLanguage.English}>English</option>
          <option value={LiveTranscriptionLanguage.Spanish}>Spanish</option>
          <option value={LiveTranscriptionLanguage.French}>French</option>
          <option value={LiveTranscriptionLanguage.German}>German</option>
          <option value={LiveTranscriptionLanguage.Chinese}>Chinese</option>
          <option value={LiveTranscriptionLanguage.Japanese}>Japanese</option>
        </select>
      </div>

      <div className="transcription-content" ref={containerRef}>
        {allTranscriptions.map((entry, index) => (
          <div 
            key={`${entry.timestamp}-${index}`}
            className={`transcription-entry ${entry.isFinal ? 'final' : 'interim'}`}
          >
            <span className="speaker">{entry.displayName}:</span>
            <span className="text">{entry.text}</span>
          </div>
        ))}
      </div>

      <style jsx>{`
        .transcription-panel {
          display: flex;
          flex-direction: column;
          height: 300px;
          border: 1px solid #ddd;
          border-radius: 8px;
        }
        .transcription-header {
          padding: 10px;
          border-bottom: 1px solid #ddd;
          display: flex;
          align-items: center;
          gap: 10px;
        }
        .transcription-content {
          flex: 1;
          overflow-y: auto;
          padding: 10px;
        }
        .transcription-entry {
          margin-bottom: 8px;
        }
        .transcription-entry.interim {
          color: #888;
          font-style: italic;
        }
        .speaker {
          font-weight: bold;
          margin-right: 5px;
        }
      `}</style>
    </div>
  );
};
``````

## 利用可能な言語

``````text
// ライブトランスクリプション言語 enum
LiveTranscriptionLanguage.English
LiveTranscriptionLanguage.Spanish
LiveTranscriptionLanguage.French
LiveTranscriptionLanguage.German
LiveTranscriptionLanguage.Italian
LiveTranscriptionLanguage.Portuguese
LiveTranscriptionLanguage.Russian
LiveTranscriptionLanguage.Chinese
LiveTranscriptionLanguage.Japanese
LiveTranscriptionLanguage.Korean
// ・・・
``````

## 要点

1. **インターニム対決勝** - `done=false` は暫定的 (アップディット), `done=true` は最終
2. **転写開始** - コール `startLiveTranscription()` 有効
3. **会話言語のセット** - 話している言語のシステムに教えてください
4. **翻訳は任意です** - 利用方法 `setTranslationLanguage()` 必要であれば
5. **ハンドルの大きい歴史** - `getFullTranscriptionHistory()` は Promise を返す

## 主なイベント

| イベント情報 | いつか | ペイロード |
|-------|------|---------|
| `caption-message` | 翻訳テキストが受信 | テキスト、スピーカー、完了されたフラグ |
| `caption-status` | ステータス変更 | 言語、有効な状態 |
| `caption-enable` | 機能/無効化 | ブーリアン |
| `caption-language-lock` | ホストによってロックされる言語 | ブーリアン |
| `caption-host-disable` | ホストの無効なキャプション | ブーリアン |

## 関連文書

- [イベントの処理](event-handling.md) - トランスクリプションイベント
- [API リファレンス](../references/web-reference.md) - 完全なLiveTranscriptionClient API

---

<details>
<summary>原文を開く</summary>

````text
# Live Transcription

Complete guide to implementing live transcription in the Zoom Video SDK for Web.

## Prerequisites

- Live transcription must be enabled on your Zoom account
- Session must have live transcription feature available

## Getting the Transcription Client

```javascript
// Get transcription client after joining session
const transcriptionClient = client.getLiveTranscriptionClient();
```

## Basic Operations

### Start Live Transcription

```javascript
try {
  await transcriptionClient.startLiveTranscription();
  console.log('Live transcription started');
} catch (error) {
  console.error('Failed to start transcription:', error);
}
```

### Check Transcription Status

```javascript
const status = transcriptionClient.getLiveTranscriptionStatus();

console.log('Transcription enabled:', status.isLiveTranscriptionEnabled);
console.log('Caption language:', status.captionLanguage);
console.log('Translation settings:', status.translatedSetting);
```

### Set Speaking Language

```javascript
import { LiveTranscriptionLanguage } from '@zoom/videosdk';

// Set the language you're speaking
await transcriptionClient.setSpeakingLanguage(
  LiveTranscriptionLanguage.English
);
```

### Set Translation Language

```javascript
// Translate transcriptions to another language
await transcriptionClient.setTranslationLanguage(
  LiveTranscriptionLanguage.Spanish
);

// Disable translation
await transcriptionClient.setTranslationLanguage(); // No argument
```

## Receiving Transcription Messages

```javascript
// Listen for transcription text
client.on('caption-message', (payload) => {
  const {
    msgId,       // Message ID
    text,        // Transcribed text
    userId,      // Speaker's user ID
    displayName, // Speaker's display name
    source,      // 'caption' or 'translation'
    language,    // Language code
    done,        // true = final, false = interim
    timestamp,   // Unix timestamp
  } = payload;

  if (done) {
    // Final transcription - display permanently
    addFinalTranscription(displayName, text);
  } else {
    // Interim result - update in place
    updateInterimTranscription(displayName, text);
  }
});
```

## Transcription Events

### Caption Status Changes

```javascript
client.on('caption-status', (payload) => {
  const {
    autoCaption,        // Auto-captioning enabled
    language,           // Caption language name
    lang,               // Language code
    sessionLanguage,    // Session's transcription language
    translationStarted, // Translation active
  } = payload;

  console.log('Caption status:', payload);
});
```

### Captions Enabled/Disabled

```javascript
client.on('caption-enable', (isEnabled) => {
  if (isEnabled) {
    showCaptionUI();
  } else {
    hideCaptionUI();
  }
});
```

### Caption Language Locked

```javascript
client.on('caption-language-lock', (isLocked) => {
  if (isLocked) {
    // Host has locked the transcription language
    disableLanguageSelector();
  } else {
    enableLanguageSelector();
  }
});
```

### Host Disabled Captions

```javascript
client.on('caption-host-disable', (isDisabled) => {
  if (isDisabled) {
    console.log('Host has disabled captions');
    hideCaptionUI();
  }
});
```

## Get Transcription History

```javascript
// Get full transcription history
const history = transcriptionClient.getFullTranscriptionHistory();

// May return Promise for large histories (100,000+ records)
if (history instanceof Promise) {
  const records = await history;
  displayHistory(records);
} else {
  displayHistory(history);
}

// Get latest transcription
const latest = transcriptionClient.getLatestTranscription();
console.log('Latest:', latest);

// Get latest translation
const latestTranslation = transcriptionClient.getLatestTranslation();
console.log('Latest translation:', latestTranslation);
```

## Get Current Languages

```javascript
// Get current transcription language
const transcriptionLang = transcriptionClient.getCurrentTranscriptionLanguage();
console.log('Transcription language:', transcriptionLang);

// Get current translation language
const translationLang = transcriptionClient.getCurrentTranslationLanguage();
console.log('Translation language:', translationLang);
```

## Host Controls

### Lock Transcription Language

```javascript
// Host can lock the transcription language
await transcriptionClient.lockTranscriptionLanguage(true);  // Lock
await transcriptionClient.lockTranscriptionLanguage(false); // Unlock
```

### Disable Captions

```javascript
// Host can disable captions for everyone
await transcriptionClient.disableCaptions(true);  // Disable
await transcriptionClient.disableCaptions(false); // Enable
```

## Complete Transcription Manager

```javascript
import { LiveTranscriptionLanguage } from '@zoom/videosdk';

class TranscriptionManager {
  constructor(client) {
    this.client = client;
    this.transcriptionClient = null;
    this.transcriptions = [];
    this.interimMap = new Map(); // Track interim results by speaker
    this.onTranscriptionUpdate = null;
    this.onStatusChange = null;
  }

  init() {
    this.transcriptionClient = this.client.getLiveTranscriptionClient();
    this.setupEventListeners();
  }

  setupEventListeners() {
    // Transcription messages
    this.client.on('caption-message', (payload) => {
      this.handleCaptionMessage(payload);
    });

    // Status changes
    this.client.on('caption-status', (payload) => {
      if (this.onStatusChange) {
        this.onStatusChange(payload);
      }
    });

    // Captions enabled/disabled
    this.client.on('caption-enable', (isEnabled) => {
      if (this.onStatusChange) {
        this.onStatusChange({ enabled: isEnabled });
      }
    });
  }

  handleCaptionMessage(payload) {
    const { userId, displayName, text, done, source, timestamp } = payload;
    const key = `${userId}-${source}`;

    if (done) {
      // Final result - move from interim to final
      this.interimMap.delete(key);
      this.transcriptions.push({
        userId,
        displayName,
        text,
        source,
        timestamp,
        isFinal: true,
      });
    } else {
      // Interim result - update in place
      this.interimMap.set(key, {
        userId,
        displayName,
        text,
        source,
        timestamp,
        isFinal: false,
      });
    }

    if (this.onTranscriptionUpdate) {
      this.onTranscriptionUpdate(this.getAllTranscriptions());
    }
  }

  getAllTranscriptions() {
    // Combine final transcriptions with current interim results
    const interim = Array.from(this.interimMap.values());
    return [...this.transcriptions, ...interim];
  }

  async start() {
    await this.transcriptionClient.startLiveTranscription();
  }

  async setSpeakingLanguage(language) {
    await this.transcriptionClient.setSpeakingLanguage(language);
  }

  async setTranslationLanguage(language) {
    await this.transcriptionClient.setTranslationLanguage(language);
  }

  async disableTranslation() {
    await this.transcriptionClient.setTranslationLanguage();
  }

  getStatus() {
    return this.transcriptionClient.getLiveTranscriptionStatus();
  }

  async getHistory() {
    const history = this.transcriptionClient.getFullTranscriptionHistory();
    if (history instanceof Promise) {
      return await history;
    }
    return history;
  }
}

// Usage
const transcriptionManager = new TranscriptionManager(client);
transcriptionManager.init();

transcriptionManager.onTranscriptionUpdate = (transcriptions) => {
  renderTranscriptions(transcriptions);
};

// Start transcription
document.getElementById('start-captions').onclick = async () => {
  await transcriptionManager.start();
};

// Change language
document.getElementById('language-select').onchange = async (e) => {
  await transcriptionManager.setSpeakingLanguage(e.target.value);
};
```

## React Component

```typescript
import React, { useState, useEffect, useRef } from 'react';
import { VideoClient, LiveTranscriptionLanguage } from '@zoom/videosdk';

interface TranscriptionEntry {
  displayName: string;
  text: string;
  timestamp: number;
  isFinal: boolean;
  source: string;
}

interface TranscriptionProps {
  client: typeof VideoClient;
  isHost: boolean;
}

export const LiveTranscription: React.FC<TranscriptionProps> = ({ 
  client, 
  isHost 
}) => {
  const [transcriptions, setTranscriptions] = useState<TranscriptionEntry[]>([]);
  const [interimMap] = useState(new Map<string, TranscriptionEntry>());
  const [isEnabled, setIsEnabled] = useState(false);
  const [speakingLanguage, setSpeakingLanguage] = useState<string>('');
  const containerRef = useRef<HTMLDivElement>(null);
  
  const transcriptionClient = client.getLiveTranscriptionClient();

  useEffect(() => {
    // Get initial status
    const status = transcriptionClient.getLiveTranscriptionStatus();
    setIsEnabled(status.isLiveTranscriptionEnabled);

    // Handle caption messages
    const handleCaption = (payload: any) => {
      const { userId, displayName, text, done, source, timestamp } = payload;
      const key = `${userId}-${source}`;

      if (done) {
        interimMap.delete(key);
        setTranscriptions(prev => [...prev, {
          displayName,
          text,
          timestamp,
          isFinal: true,
          source,
        }]);
      } else {
        interimMap.set(key, {
          displayName,
          text,
          timestamp,
          isFinal: false,
          source,
        });
        // Force re-render
        setTranscriptions(prev => [...prev]);
      }
    };

    const handleEnable = (enabled: boolean) => {
      setIsEnabled(enabled);
    };

    client.on('caption-message', handleCaption);
    client.on('caption-enable', handleEnable);

    return () => {
      client.off('caption-message', handleCaption);
      client.off('caption-enable', handleEnable);
    };
  }, [client, transcriptionClient, interimMap]);

  // Auto-scroll
  useEffect(() => {
    if (containerRef.current) {
      containerRef.current.scrollTop = containerRef.current.scrollHeight;
    }
  }, [transcriptions]);

  const startTranscription = async () => {
    await transcriptionClient.startLiveTranscription();
  };

  const handleLanguageChange = async (e: React.ChangeEvent<HTMLSelectElement>) => {
    const language = e.target.value as LiveTranscriptionLanguage;
    setSpeakingLanguage(language);
    await transcriptionClient.setSpeakingLanguage(language);
  };

  // Combine final and interim transcriptions for display
  const allTranscriptions = [
    ...transcriptions,
    ...Array.from(interimMap.values()),
  ].sort((a, b) => a.timestamp - b.timestamp);

  return (
    <div className="transcription-panel">
      <div className="transcription-header">
        <h3>Live Transcription</h3>
        
        {!isEnabled && (
          <button onClick={startTranscription}>
            Enable Captions
          </button>
        )}

        <select value={speakingLanguage} onChange={handleLanguageChange}>
          <option value="">Select Language</option>
          <option value={LiveTranscriptionLanguage.English}>English</option>
          <option value={LiveTranscriptionLanguage.Spanish}>Spanish</option>
          <option value={LiveTranscriptionLanguage.French}>French</option>
          <option value={LiveTranscriptionLanguage.German}>German</option>
          <option value={LiveTranscriptionLanguage.Chinese}>Chinese</option>
          <option value={LiveTranscriptionLanguage.Japanese}>Japanese</option>
        </select>
      </div>

      <div className="transcription-content" ref={containerRef}>
        {allTranscriptions.map((entry, index) => (
          <div 
            key={`${entry.timestamp}-${index}`}
            className={`transcription-entry ${entry.isFinal ? 'final' : 'interim'}`}
          >
            <span className="speaker">{entry.displayName}:</span>
            <span className="text">{entry.text}</span>
          </div>
        ))}
      </div>

      <style jsx>{`
        .transcription-panel {
          display: flex;
          flex-direction: column;
          height: 300px;
          border: 1px solid #ddd;
          border-radius: 8px;
        }
        .transcription-header {
          padding: 10px;
          border-bottom: 1px solid #ddd;
          display: flex;
          align-items: center;
          gap: 10px;
        }
        .transcription-content {
          flex: 1;
          overflow-y: auto;
          padding: 10px;
        }
        .transcription-entry {
          margin-bottom: 8px;
        }
        .transcription-entry.interim {
          color: #888;
          font-style: italic;
        }
        .speaker {
          font-weight: bold;
          margin-right: 5px;
        }
      `}</style>
    </div>
  );
};
```

## Available Languages

```typescript
// LiveTranscriptionLanguage enum
LiveTranscriptionLanguage.English
LiveTranscriptionLanguage.Spanish
LiveTranscriptionLanguage.French
LiveTranscriptionLanguage.German
LiveTranscriptionLanguage.Italian
LiveTranscriptionLanguage.Portuguese
LiveTranscriptionLanguage.Russian
LiveTranscriptionLanguage.Chinese
LiveTranscriptionLanguage.Japanese
LiveTranscriptionLanguage.Korean
// ... and more
```

## Key Points

1. **Interim vs Final** - `done=false` is interim (updating), `done=true` is final
2. **Start transcription** - Call `startLiveTranscription()` to enable
3. **Set speaking language** - Tell the system what language you're speaking
4. **Translation is optional** - Use `setTranslationLanguage()` if needed
5. **Handle large histories** - `getFullTranscriptionHistory()` may return Promise

## Key Events

| Event | When | Payload |
|-------|------|---------|
| `caption-message` | Transcription text received | Text, speaker, done flag |
| `caption-status` | Status changes | Language, enabled state |
| `caption-enable` | Captions enabled/disabled | Boolean |
| `caption-language-lock` | Language locked by host | Boolean |
| `caption-host-disable` | Host disabled captions | Boolean |

## Related Documentation

- [Event Handling](event-handling.md) - Transcription events
- [API Reference](../references/web-reference.md) - Full LiveTranscriptionClient API
````

</details>
