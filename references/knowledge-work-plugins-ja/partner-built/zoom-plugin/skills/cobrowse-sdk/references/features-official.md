# 共同ブラウスSDK - 特徴

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/references/features-official.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/references/features-official.md`

# 共同ブラウスSDK - 特徴

注釈、マスキング、高度な機能。

## 概要

Cobrowse SDKには、プライバシー、コラボレーション、カスタマイズなどの機能が含まれています。

## 注釈

エージェントは、共有画面上で描画およびハイライトできます。

### 注釈を有効にする

``````text
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  features: {
    annotations: true
  }
});
``````

### 注釈ツール

| ツール | 説明 |
|------|-------------|
| ポインター | カーソル位置をハイライト |
| ドロー | 自由画 |
| ハイライト | 透明なハイライト |
| ツイート | 要素へのポイント |

## プライバシーのマスキング

エージェントから機密情報を隠す。

### マスク要素

``````text
<!-- Add data attribute to sensitive fields -->
<input type="text" data-cobrowse-mask="true" placeholder="SSN" />
<input type="password" data-cobrowse-mask="true" />
<div data-cobrowse-mask="true">Sensitive content</div>
``````

### CSSセレクターによるマスク

``````text
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  masking: {
    selectors: [
      '.sensitive-data',
      '#credit-card-field',
      '[data-private]'
    ]
  }
});
``````

## 自分のPIN(BYOP)を持参

Zoom生成PINではなく、独自のPINシステムを使用します。

``````text
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  byop: {
    enabled: true,
    pin: 'YOUR_CUSTOM_PIN'
  }
});
``````

## セッションコントロール

### 終了セッション

``````text
cobrowse.endSession();
``````

### Pause/Resume

``````text
cobrowse.pause();
cobrowse.resume();
``````

### イベント情報

``````text
cobrowse.on('sessionStarted', (session) => {
  console.log('Session started:', session.pin);
});

cobrowse.on('agentJoined', (agent) => {
  console.log('Agent joined:', agent.name);
});

cobrowse.on('sessionEnded', () => {
  console.log('Session ended');
});
``````

## 参考資料

- **機能 docs**: https://developers.zoom.us/docs/cobrowse-sdk/add-features/

---

<details>
<summary>原文を開く</summary>

````text
# Cobrowse SDK - Features

Annotations, masking, and advanced features.

## Overview

Cobrowse SDK includes features for privacy, collaboration, and customization.

## Annotations

Agents can draw and highlight on the shared screen.

### Enable Annotations

```javascript
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  features: {
    annotations: true
  }
});
```

### Annotation Tools

| Tool | Description |
|------|-------------|
| Pointer | Highlight cursor position |
| Draw | Freehand drawing |
| Highlight | Transparent highlight |
| Arrow | Point to elements |

## Privacy Masking

Hide sensitive information from agents.

### Mask Elements

```html
<!-- Add data attribute to sensitive fields -->
<input type="text" data-cobrowse-mask="true" placeholder="SSN" />
<input type="password" data-cobrowse-mask="true" />
<div data-cobrowse-mask="true">Sensitive content</div>
```

### Mask by CSS Selector

```javascript
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  masking: {
    selectors: [
      '.sensitive-data',
      '#credit-card-field',
      '[data-private]'
    ]
  }
});
```

## Bring Your Own PIN (BYOP)

Use your own PIN system instead of Zoom-generated PINs.

```javascript
const cobrowse = new ZoomCobrowse({
  sdkKey: SDK_KEY,
  token: token,
  byop: {
    enabled: true,
    pin: 'YOUR_CUSTOM_PIN'
  }
});
```

## Session Control

### End Session

```javascript
cobrowse.endSession();
```

### Pause/Resume

```javascript
cobrowse.pause();
cobrowse.resume();
```

### Events

```javascript
cobrowse.on('sessionStarted', (session) => {
  console.log('Session started:', session.pin);
});

cobrowse.on('agentJoined', (agent) => {
  console.log('Agent joined:', agent.name);
});

cobrowse.on('sessionEnded', () => {
  console.log('Session ended');
});
```

## Resources

- **Features docs**: https://developers.zoom.us/docs/cobrowse-sdk/add-features/
````

</details>
