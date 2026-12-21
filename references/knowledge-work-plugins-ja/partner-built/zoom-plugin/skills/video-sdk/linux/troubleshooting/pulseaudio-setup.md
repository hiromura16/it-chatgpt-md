# Linux用PulseAudioセットアップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/pulseaudio-setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/pulseaudio-setup.md`

# Linux用PulseAudioセットアップ

## 必要なのはなぜPulseAudio

生のオーディオ機能では、Linux **要求のPulseAudio**用のZoom Video SDK。それなしでは、音声の生データコールバックは動作しません。

## インストール

``````text
sudo apt update
sudo apt install -y pulseaudio
``````

## 設定

### 1. 構成ファイルを作成する

``````text
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << 'CONFIG'
[General]
system.audio.type=default
CONFIG
``````

### 2. 起動パルスアウレオ(実行していない場合)

``````text
pulseaudio --check || pulseaudio --start
``````

## Docker/Headless セットアップ

Docker やヘッドレス環境の場合:

``````text
# インストールPulseAudio
apt-get update && apt-get install -y pulseaudio

# 仮想デバイスを作成する
pactl load-module module-null-sink sink_name=virtual_speaker
pactl load-module module-null-source source_name=virtual_mic

# Zoomの設定
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf
``````

**より良いアプローチ** :SDKで仮想音声スピーカー/マイクを使用する:

``````text
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
``````

## 認証

``````text
# チェックPulseAudioが実行されている
pulseaudio --check && echo "Running" || echo "Not running"

# オーディオデバイスをリストする
pactl list sinks short
pactl list sources short

# 設定をテストする
cat ~/.config/zoomus.conf
``````

## よくある問題

### 問題:PulseAudioは始まりません

``````text
# 既存のインスタンスをキル化
pulseaudio --kill

# 新鮮な食材を
pulseaudio --start

# ステータスの確認
pulseaudio --check
``````

### 課題: 許可拒否

``````text
# ユーザーがオーディオグループに追加する
sudo usermod -aG audio $USER

# ログアウトとログイン
``````

### 問題: Docker の音声なし

**解決方法** : システムオーディオではなくSDKで仮想音声デバイスを使用する。

---

<details>
<summary>原文を開く</summary>

````text
# PulseAudio Setup for Linux

## Why PulseAudio is Required

The Zoom Video SDK for Linux **requires PulseAudio** for raw audio functions. Without it, audio raw data callbacks will not work.

## Installation

```bash
sudo apt update
sudo apt install -y pulseaudio
```

## Configuration

### 1. Create Configuration File

```bash
mkdir -p ~/.config
cat > ~/.config/zoomus.conf << 'CONFIG'
[General]
system.audio.type=default
CONFIG
```

### 2. Start PulseAudio (if not running)

```bash
pulseaudio --check || pulseaudio --start
```

## Docker/Headless Setup

For Docker or headless environments:

```bash
# Install PulseAudio
apt-get update && apt-get install -y pulseaudio

# Create virtual devices
pactl load-module module-null-sink sink_name=virtual_speaker
pactl load-module module-null-source source_name=virtual_mic

# Configure Zoom
mkdir -p ~/.config
echo "[General]" > ~/.config/zoomus.conf
echo "system.audio.type=default" >> ~/.config/zoomus.conf
```

**Better Approach**: Use virtual audio speaker/mic in SDK:

```cpp
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
```

## Verification

```bash
# Check PulseAudio is running
pulseaudio --check && echo "Running" || echo "Not running"

# List audio devices
pactl list sinks short
pactl list sources short

# Test config
cat ~/.config/zoomus.conf
```

## Common Issues

### Issue: PulseAudio not starting

```bash
# Kill existing instance
pulseaudio --kill

# Start fresh
pulseaudio --start

# Check status
pulseaudio --check
```

### Issue: Permission denied

```bash
# Add user to audio group
sudo usermod -aG audio $USER

# Logout and login again
```

### Issue: No audio in Docker

**Solution**: Use virtual audio devices in SDK instead of system audio.
````

</details>
