# 一般的な問題とソリューション

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/common-issues.md`

# 一般的な問題とソリューション

## セッション 課題を結合

### 課題:「セッションに参加できなかった」(エラー詳細なし)

**原因**:
1. 無効なJWTトークン
2. セッション名はJWT `tpc`のクレームに一致しません 
3. SDK の認証が間違っている
4. 有効期限トークン

**解決方法**:
``````text
# JWTトークンの再生
import jwt
import time

payload = {
    "app_key": SDK_KEY,
    "iat": int(time.time()) - 30,
    "exp": int(time.time()) + 7200,
    "tpc": "exact-session-name",  # セッション名にマッチする
    "role_type": 1  # 0=参加者、1=ホスト
}
token = jwt.encode(payload, SDK_SECRET, algorithm="HS256")
``````

### 課題:「認証失敗」

**解決方法** : JWT 生成における SDK_KEY と SDK_SECRET の検証を行います。

### 課題:セッションではパスワードが必要です

**解決方法**:
``````text
session_context.sessionPassword = "password";
``````

## 音声の問題

### 問題:音声コールバックなし

**原因** : 設定されていないPulseAudio

**解決方法** : 参照 [パルスアウディオセットアップ](pulseaudio-setup.md)

### 問題:ヘッドレスLinux上でのオーディオ

**解決方法** : 仮想音声を使用する:
``````text
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
``````

## ビデオの問題

### 問題:「LinuxはキャンバスAPIがない!」

**解決方法** : 生データパイプを使用する。 [未加工データ対キャンバス](../concepts/raw-data-vs-canvas.md) を参照してください。

### 問題: 受け取らないビデオ フレーム

**原因** : ユーザーのビデオパイプにサブスクライブしません。

**解決方法**:
``````text
void onUserVideoStatusChanged(..., IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
    for (int i = 0; i < userList->GetCount(); i++) {
        IZoomVideoSDKUser* user = userList->GetItem(i);
        IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
        pipe->subscribe(ZoomVideoSDKResolution_720P, videoDelegate);
    }
}
``````

## 課題の解決

### 課題:「libQt5Core.so.5:が見つかりません」

**解決方法** : 参照 [Qt の依存関係](qt-dependencies.md)

### 課題:SDKシンボルへの未定義の参照

**解決方法** : 参照 [エラーのビルド](build-errors.md)

## メモリの問題

### 課題:大きなビデオフレームでクラッシュ

**解決方法** :ヒープメモリモードを使用する:
``````text
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
``````

## SDK の初期エラー 7 ( Invalid_Parameter )

`sdk->initialize(initParams)` エラーコード 7 を返します。

1. **ドメインが間違っています** - プロトコルで `"https://zoom.us"` なければならない。 プレーン `"zoom.us"` はエラー7を引き起こします。
2. **パルスアウディオは動作しません** - ヘッドレスLinuxはPulseAudioが必要です。 [パルスアウディオセットアップ](pulseaudio-setup.md)を参照してください。
3. **ミス `~/.config/zoomus.conf`** - コンテンツに存在するもの:
``````text
   [一般]
   system.audio.type=デフォルト
``````

## GLib の本管は要求します

SDKはイベントディスパッチャにQt/GLibを内部で使用しています。 A `while (running) { sleep(500ms); }` ループは動作しません。 `onSessionJoin` 他のすべてのデリゲートコールバックは、決して火を発しません。

GLibメインループを使用する必要があります。

``````text
#include <glib.h>

static GMainLoop* loop = nullptr;

gboolean timeout_callback(gpointer data) {
    return TRUE;
}

loop = g_main_loop_new(NULL, FALSE);
g_timeout_add(100, timeout_callback, loop);
g_main_loop_run(loop);

if (loop) g_main_loop_quit(loop);
``````

完全な作業例は [セッション参加パターン](../examples/session-join-pattern.md) を参照してください。

## すべてのSDKコールは、メインスレッドから作られなければならない

すべてのZoomビデオSDK API呼び出しは、GLibメインスレッドから呼び出されなければなりません。`std::thread`または任意の背景スレッドが返す`ZoomVideoSDKErrors_Internal_Error`(エラーコード2)からSDKメソッドを呼び出す必要があります。

背景スレッドからSDK呼び出しをスケジュールするためには、 `g_idle_add()` を使用します。

``````text
struct CallContext {
    IZoomVideoSDK* sdk;
    std::string data;
};

static gboolean executeOnMainThread(gpointer data) {
    auto* ctx = static_cast<CallContext*>(data);
    // SDK 呼び出しをここに — これは、GLib のメインスレッドで実行します
    delete ctx;
    return G_SOURCE_REMOVE;
}

// 背景スレッドから:
auto* ctx = new CallContext{sdk_, someData};
g_idle_add(executeOnMainThread, ctx);
``````

`g_idle_add()` はスレッドセーフです。これは、GLib のメインループに動作するキューです。実際の例については、[コマンド・チャネル](../examples/command-channel.md) を参照してください。

## 速い診断チェックリスト

- [ ] インストールおよび構成されるPulseAudio
- [ ] ~/.config/zoomus.conf が存在します
- [ ] SDKからコピーしたQt5ライブラリ
- [ ] Qt5 のシンリンクが作成されました
- [ ] LD_LIBRARY_PATH 正しく設定
- [ ] JWTトークンは有効で期限が切れません
- [ ] セッション名はJWT `tpc`のクレームにマッチします
- [ ] メソッドの全てのデリゲート
- [ ] ヒープメモリモードを使用する
- [ ] 正しいコールバックでサブスクライブ
- [ ] ドメインが " https://zoom.us" (プロトコル付き)
- [ ] GLib のメイン ループを使用して(しばらく/睡眠ループではなく)
- [ ] メインスレッドから作られたSDK呼び出し(背景スレッドからg_idle_addを使用)

## エラーコード

| コード | 名称 | 意味する |
|------|------|---------|
| 0 | 成功事例 | 業務の成功 |
| 1001 | Auth_Error | 認証失敗 |
| 1003 | Auth_Wrong_Token | 無効なJWT |
| 1004 | Auth_Expired_Token | 期限切れのJWT |
| 3001 | Session_Join_Failed | 参加失敗 |
| 3008 | Session_Need_Password | パスワード必須 |
| 3009 | Session_Password_Wrong | パスワードが間違っている |
| 7 | Invalid_Parameter | 間違ったドメイン、PulseAudio を欠落させるか、zoomus.conf を欠落させる |
| 2 | Internal_Error | 間違ったスレッドから呼び出されるSDKメソッド(g_idle_add ) |

## サポートの利用

1. チェック [公式ドキュメント](https://developers.zoom.us/docs/video-sdk/linux/)
2. おすすめ商品 [フォーラム](https://devforum.zoom.us/)
3. レビュー [GitHub サンプル](https://github.com/zoom/videosdk-linux-raw-recording-sample)

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues and Solutions

## Session Join Issues

### Issue: "Failed to join session" (no error details)

**Causes**:
1. Invalid JWT token
2. Session name doesn't match JWT `tpc` claim  
3. Wrong SDK credentials
4. Expired token

**Solution**:
```python
# Regenerate JWT token
import jwt
import time

payload = {
    "app_key": SDK_KEY,
    "iat": int(time.time()) - 30,
    "exp": int(time.time()) + 7200,
    "tpc": "exact-session-name",  # MUST match sessionName
    "role_type": 1  # 0=participant, 1=host
}
token = jwt.encode(payload, SDK_SECRET, algorithm="HS256")
```

### Issue: "Authentication failed"

**Solution**: Verify SDK_KEY and SDK_SECRET in JWT generation.

### Issue: Session requires password

**Solution**:
```cpp
session_context.sessionPassword = "password";
```

## Audio Issues

### Issue: No audio callbacks

**Cause**: PulseAudio not configured.

**Solution**: See [PulseAudio Setup](pulseaudio-setup.md).

### Issue: Audio on headless Linux

**Solution**: Use virtual audio:
```cpp
session_context.virtualAudioSpeaker = new VirtualSpeaker();
session_context.virtualAudioMic = new VirtualMic();
```

## Video Issues

### Issue: "Linux has no Canvas API!"

**Solution**: Use Raw Data Pipe. See [Raw Data vs Canvas](../concepts/raw-data-vs-canvas.md).

### Issue: Video frames not received

**Cause**: Not subscribing to user's video pipe.

**Solution**:
```cpp
void onUserVideoStatusChanged(..., IVideoSDKVector<IZoomVideoSDKUser*>* userList) override {
    for (int i = 0; i < userList->GetCount(); i++) {
        IZoomVideoSDKUser* user = userList->GetItem(i);
        IZoomVideoSDKRawDataPipe* pipe = user->GetVideoPipe();
        pipe->subscribe(ZoomVideoSDKResolution_720P, videoDelegate);
    }
}
```

## Build Issues

### Issue: "libQt5Core.so.5: not found"

**Solution**: See [Qt Dependencies](qt-dependencies.md).

### Issue: Undefined reference to SDK symbols

**Solution**: See [Build Errors](build-errors.md).

## Memory Issues

### Issue: Crashes with large video frames

**Solution**: Use heap memory mode:
```cpp
init_params.videoRawDataMemoryMode = ZoomVideoSDKRawDataMemoryModeHeap;
```

## SDK Init Error 7 (Invalid_Parameter)

`sdk->initialize(initParams)` returns error code 7 when:

1. **Domain is wrong** - Must be `"https://zoom.us"` (with protocol). Plain `"zoom.us"` causes error 7.
2. **PulseAudio is not running** - Headless Linux requires PulseAudio. See [PulseAudio Setup](pulseaudio-setup.md).
3. **Missing `~/.config/zoomus.conf`** - Must exist with content:
   ```
   [General]
   system.audio.type=default
   ```

## GLib Main Loop Required

The SDK internally uses Qt/GLib for event dispatching. A `while (running) { sleep(500ms); }` loop does NOT work — `onSessionJoin` and all other delegate callbacks will never fire.

You MUST use a GLib main loop:

```cpp
#include <glib.h>

static GMainLoop* loop = nullptr;

gboolean timeout_callback(gpointer data) {
    return TRUE;
}

loop = g_main_loop_new(NULL, FALSE);
g_timeout_add(100, timeout_callback, loop);
g_main_loop_run(loop);

if (loop) g_main_loop_quit(loop);
```

See [Session Join Pattern](../examples/session-join-pattern.md) for the complete working example.

## All SDK Calls Must Be Made from the Main Thread

ALL Zoom Video SDK API calls must be called from the GLib main thread. Calling SDK methods from a `std::thread` or any background thread returns `ZoomVideoSDKErrors_Internal_Error` (error code 2).

Use `g_idle_add()` to schedule SDK calls from background threads:

```cpp
struct CallContext {
    IZoomVideoSDK* sdk;
    std::string data;
};

static gboolean executeOnMainThread(gpointer data) {
    auto* ctx = static_cast<CallContext*>(data);
    // Make SDK calls here — this runs on the GLib main thread
    delete ctx;
    return G_SOURCE_REMOVE;
}

// From a background thread:
auto* ctx = new CallContext{sdk_, someData};
g_idle_add(executeOnMainThread, ctx);
```

`g_idle_add()` is thread-safe — it queues work onto the GLib main loop. See [Command Channel](../examples/command-channel.md) for a real-world example.

## Quick Diagnostic Checklist

- [ ] PulseAudio installed and configured
- [ ] ~/.config/zoomus.conf exists
- [ ] Qt5 libraries copied from SDK
- [ ] Qt5 symlinks created
- [ ] LD_LIBRARY_PATH set correctly
- [ ] JWT token valid and not expired
- [ ] Session name matches JWT `tpc` claim
- [ ] All delegate methods implemented
- [ ] Using heap memory mode
- [ ] Subscribing in correct callbacks
- [ ] Domain set to "https://zoom.us" (with protocol)
- [ ] Using GLib main loop (not while/sleep loop)
- [ ] SDK calls made from main thread only (use g_idle_add from background threads)

## Error Codes

| Code | Name | Meaning |
|------|------|---------|
| 0 | Success | Operation succeeded |
| 1001 | Auth_Error | Authentication failed |
| 1003 | Auth_Wrong_Token | Invalid JWT |
| 1004 | Auth_Expired_Token | JWT expired |
| 3001 | Session_Join_Failed | Failed to join |
| 3008 | Session_Need_Password | Password required |
| 3009 | Session_Password_Wrong | Wrong password |
| 7 | Invalid_Parameter | Wrong domain, missing PulseAudio, or missing zoomus.conf |
| 2 | Internal_Error | SDK method called from wrong thread (use g_idle_add) |

## Getting Help

1. Check [Official Docs](https://developers.zoom.us/docs/video-sdk/linux/)
2. Search [Dev Forum](https://devforum.zoom.us/)
3. Review [GitHub Samples](https://github.com/zoom/videosdk-linux-raw-recording-sample)
````

</details>
