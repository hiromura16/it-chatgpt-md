# よくある問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/windows/troubleshooting/common-issues.md`

# よくある問題

ZoomビデオSDK Windowsの問題のための速い診断ガイド。

---

## 速い診断チェックリスト

| シンプトム | 同様に原因 | 解決方法 |
|---------|--------------|----------|
| コールバックは火をつけません | メッセージループを欠損 | [Windowsメッセージループ](windows-message-loop.md) |
| エラーの生成 | 注文/欠落ヘッダーを含める | [エラーのビルド](build-errors.md) |
| クラスのエラーを抽象化 | 委任方法の欠如 | [委任方法](../references/delegate-methods.md) |
| ビデオ購読が失敗 | 初期の過度な割賦 | 購読する `onUserVideoStatusChanged` |
| エラーコード2 | ビデオは準備が整っていない | 待ち時間 `status.isOn == true` |
| エラーコード 8 | 頻繁にコールするトオ | 通話間で`Sleep(200)`を追加 |
| DLLが見つかりません | DLL はコピーしない | 出力するSDK `bin\`をコピー |

---

## エラーコード(ZoomVideoSDKErrors)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| 0 | 成功事例 | 業務の成功 | - |
| 1 | Wrong_Usage | 正しく呼ばれる API | API のドキュメントをチェックする |
| 2 | Internal_Error | SDK内部エラー | 多くの場合: ビデオはまだ準備が整っていない |
| 3 | ユニニシャライズ | SDK は初期化されません | コールセンター `initialize()` 初めて |
| 4 | Memory_Error | メモリ割り当てが失敗しました | システムリソースをチェック |
| 5 | Load_Module_Error | DLL をロードできなかった | DLLs チェック |
| 6 | UnLoad_Module_Error | DLL をアンロードできなかった | - |
| 7 | Invalid_Parameter | 悪いパラメーター | NULLポインタ、HWNDをチェック |
| 8 | Call_Too_Frequently | あまりにも頻繁に呼び出される API | 追加された `Sleep(200)` |
| 9 | No_Impl | 機能が実装されていない | - |
| 10 | Dont_Support_Feature | 機能がサポートされていない | SDKバージョンの確認 |
| 100 | 未知の | 未知のエラー | ログをチェックする |

### Auth エラー (1000+)

| コード | 名称 | 解決方法 |
|------|------|----------|
| 1001 | Auth_Error | JWTトークンをチェック |
| 1002 | Auth_Empty_Key_or_Secret | 認証情報を提供 |
| 1003 | Auth_Wrong_Key_or_Secret | 資格情報を確認する |
| 1004 | Auth_DoesNot_Support_SDK | SDKバージョンの確認 |
| 1005 | Auth_Disable_SDK | Zoomサポートに連絡する |

### セッションエラー(3000+)

| コード | 名称 | 解決方法 |
|------|------|----------|
| 3001 | Session_Join_Failed | セッション名/トークンの確認 |
| 3002 | Session_No_Rights | 許可をチェックする |
| 3003 | Session_Already_In_Progress | まずは |
| 3005 | Session_Reconnecting | 再接続を待ちます |
| 3008 | Session_Need_Password | パスワードの提示 |
| 3009 | Session_Password_Wrong | パスワードの確認 |

---

## フェイル・理由を購読

`onVideoCanvasSubscribeFail` 火炎:

| コード | レイソン | 解決方法 |
|------|--------|----------|
| 0 | なし | - |
| 1 | ハンドブック10P | 既にHDサブスクリプションを持っている |
| 2 | ドキドキ | 最高2x 720p |
| 3 | HasSubscribeExceededLimit | 多数のサブスクリプションをtoo |
| 4 | HasSubscribeTwoShare | 最大2つのシェアサブスクリプション |
| 5 | HasSubscribeVideo1080POr720PAndOneShare | 結合された限界 |
| 6 | TooFrequentCall | 追加された `Sleep(200)` |

---

## 分類による共通課題

### セッションの問題

#### 「joinSession は成功を返しますが、onSessionJoin は決して火を止めません」

**原因** : Windows メッセージのループを欠く

**修正方法**:
``````text
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
``````

#### 「セッション参加がエラー3001で失敗する」

**原因** : 無効なJWTトークンまたはセッション名

**修正方法**:
1. JWTトークンが有効で期限切れでないことを確認します
2. セッション名がトークンにマッチするチェック
3. トークンが正しい役割(ホスト/アテンディー)を持っていることを確認します。

---

### ビデオの問題

#### "subscribeWithView はエラー 2" を返します。

**原因** : サブスクライブ時にビデオが準備されていない

**修正方法** : 申込は`onUserVideoStatusChanged`、`onUserJoin`は不可

``````text
void onUserVideoStatusChanged(..., userList) override {
    for (auto user : userList) {
        if (user->GetVideoPipe()->getVideoStatus().isOn) {
            user->GetVideoCanvas()->subscribeWithView(hwnd, ...);
        }
    }
}
``````

#### 「動画は黒画面」

**原因**:
1. カメラが起動しない
2. 間違ったHWND
3. サブスクリプションは無事に失敗しました

**フィックス**:
``````text
// 1. カメラを始動
sdk->getVideoHelper()->startVideo();

// 2. HWND が有効で可視性を検証
HWND hwnd = CreateWindow(...);
ShowWindow(hwnd, SW_SHOW);

// 3. 購読の戻り値をチェックする
ZoomVideoSDKErrors err = canvas->subscribeWithView(hwnd, ...);
if (err != ZoomVideoSDKErrors_Success) {
    std::cout << "Subscribe failed: " << err << std::endl;
}
``````

#### 「onVideoCanvasSubscribeFail 火災の理由 6」

**原因** : 頻繁に購読を呼ぶ

**修正方法** : サブスクリプション呼び出し間の遅延を追加します。
``````text
canvas->subscribeWithView(hwnd1, ...);
Sleep(200);  // 遅延の追加
canvas->subscribeWithView(hwnd2, ...);
``````

---

### 音声の問題

#### 「参加後の音声なし」

**原因** : 音声が接続されていない

**修正方法** : 音声をコネクトする `onSessionJoin` :
``````text
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();
}
``````

保障して下さい `audioOption.connect = false` 参加中:
``````text
context.audioOption.connect = false;  // コールバックで接続
``````

#### 「ミュート/ノーム」

**原因** : 接続前に音声をコントロールしようとする

**修正方法** : 接続するオーディオを待ちます。
``````text
void onUserAudioStatusChanged(...) override {
    if (user->getAudioStatus().isAudioConnected) {
        // ミュート/無ミュートに安全
    }
}
``````

---

### 課題の解決

#### 「抽象クラスをインスタンス化できない」

**原因** : メソッドの全てが実装されていない

**修正方法** : 80以上の全てのメソッドを実装する:
``````text
class MyDelegate : public IZoomVideoSDKDelegate {
    void onSessionJoin() override { }
    void onSessionLeave() override { }
    void onError(ZoomVideoSDKErrors, int) override { }
    // ... 80以上の方法
};
``````

おすすめ [委任方法](../references/delegate-methods.md) .

#### 「未解決の外部シンボル」

**原因** : sdk.lib がリンクされていない

**修正方法** : リンカ設定に追加します。
- 追加図書館のディレクトリ: `$(SolutionDir)SDK\lib`
- 追加依存関係: `sdk.lib`

---

### ランタイムの問題

#### 「DLLが見つかりません」

**原因** : 実行可能ディレクトリにSDK DLLは使用できません

**修正方法** : コピーする全てのDLLから `SDK\bin\` ディレクトリを出力する。

ポストビルイベント:
``````text
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
``````

#### 「出口にアプリケーションがクラッシュする」

**原因** : クリーンアップ注文が誤り

**修正方法** : 適切なクリーンアップシーケンス:
``````text
void Cleanup() {
    // 1. セッションを最初に残しておく
    if (sdk->isInSession()) {
        sdk->leaveSession(false);
    }
    
    // 2. 待ち時間 onSessionLeaveコールバック
    // (待ち合わせ時に処理メッセージ)
    
    // 3. クリーンアップSDK
    sdk->cleanup();
    
    // 4. 破壊的なSDKオブジェクト
    DestroyZoomVideoSDKObj();
}
``````

---

## ログオン

デバッグ用のSDKロギングを有効にします。

``````text
ZoomVideoSDKInitParams params;
params.enableLog = true;
params.logFilePrefix = L"zoom_video_sdk";
``````

ログは、次のようになります。 `%APPDATA%\ZoomVideoSDK\logs\`

---

## 関連文書

- [Windowsメッセージループ](windows-message-loop.md) - コールバックの問題
- [エラーのビルド](build-errors.md) - コンパイル/リンクエラー
- [委任方法](../references/delegate-methods.md) - 必須コールバック
- [ビデオレンダリング](../examples/video-rendering.md) - ビデオサブスクリプション
- [API リファレンス](../references/windows-reference.md) - エラーコード

---

**速い修正:**
1. コールバックは火をつけない → メッセージループを追加
2. エラー2 → 購読する `onUserVideoStatusChanged`
3. エラー8 → `Sleep(200)`を呼び出し間で追加する
4. 概要 → 80以上のデリゲートメソッドをすべて実装

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostic guide for Zoom Video SDK Windows issues.

---

## Quick Diagnostic Checklist

| Symptom | Likely Cause | Solution |
|---------|--------------|----------|
| Callbacks don't fire | Missing message loop | [Windows Message Loop](windows-message-loop.md) |
| Build errors | Include order / missing headers | [Build Errors](build-errors.md) |
| Abstract class error | Missing delegate methods | [Delegate Methods](../references/delegate-methods.md) |
| Video subscribe fails | Subscribing too early | Subscribe in `onUserVideoStatusChanged` |
| Error code 2 | Video not ready | Wait for `status.isOn == true` |
| Error code 8 | Too frequent calls | Add `Sleep(200)` between calls |
| DLL not found | DLLs not copied | Copy SDK `bin\` to output |

---

## Error Codes (ZoomVideoSDKErrors)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| 0 | Success | Operation succeeded | - |
| 1 | Wrong_Usage | API called incorrectly | Check API documentation |
| 2 | Internal_Error | SDK internal error | Often: video not ready yet |
| 3 | Uninitialize | SDK not initialized | Call `initialize()` first |
| 4 | Memory_Error | Memory allocation failed | Check system resources |
| 5 | Load_Module_Error | Failed to load DLL | Check DLLs are present |
| 6 | UnLoad_Module_Error | Failed to unload DLL | - |
| 7 | Invalid_Parameter | Bad parameter | Check NULL pointers, HWNDs |
| 8 | Call_Too_Frequently | API called too often | Add `Sleep(200)` |
| 9 | No_Impl | Feature not implemented | - |
| 10 | Dont_Support_Feature | Feature not supported | Check SDK version |
| 100 | Unknown | Unknown error | Check logs |

### Auth Errors (1000+)

| Code | Name | Solution |
|------|------|----------|
| 1001 | Auth_Error | Check JWT token |
| 1002 | Auth_Empty_Key_or_Secret | Provide credentials |
| 1003 | Auth_Wrong_Key_or_Secret | Verify credentials |
| 1004 | Auth_DoesNot_Support_SDK | Check SDK version |
| 1005 | Auth_Disable_SDK | Contact Zoom support |

### Session Errors (3000+)

| Code | Name | Solution |
|------|------|----------|
| 3001 | Session_Join_Failed | Check session name/token |
| 3002 | Session_No_Rights | Check permissions |
| 3003 | Session_Already_In_Progress | Leave first |
| 3005 | Session_Reconnecting | Wait for reconnect |
| 3008 | Session_Need_Password | Provide password |
| 3009 | Session_Password_Wrong | Check password |

---

## Subscribe Fail Reasons

When `onVideoCanvasSubscribeFail` fires:

| Code | Reason | Solution |
|------|--------|----------|
| 0 | None | - |
| 1 | HasSubscribe1080POr720P | Already have HD subscription |
| 2 | HasSubscribeTwo720P | Max 2x 720p |
| 3 | HasSubscribeExceededLimit | Too many subscriptions |
| 4 | HasSubscribeTwoShare | Max 2 share subscriptions |
| 5 | HasSubscribeVideo1080POr720PAndOneShare | Combined limit |
| 6 | TooFrequentCall | Add `Sleep(200)` |

---

## Common Issues by Category

### Session Issues

#### "joinSession returns success but onSessionJoin never fires"

**Cause**: Missing Windows message loop

**Fix**:
```cpp
while (!done) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    Sleep(10);
}
```

#### "Session join fails with error 3001"

**Cause**: Invalid JWT token or session name

**Fix**:
1. Verify JWT token is valid and not expired
2. Check session name matches token
3. Ensure token has correct role (host/attendee)

---

### Video Issues

#### "subscribeWithView returns error 2"

**Cause**: Video not ready when subscribing

**Fix**: Subscribe in `onUserVideoStatusChanged`, not `onUserJoin`:

```cpp
void onUserVideoStatusChanged(..., userList) override {
    for (auto user : userList) {
        if (user->GetVideoPipe()->getVideoStatus().isOn) {
            user->GetVideoCanvas()->subscribeWithView(hwnd, ...);
        }
    }
}
```

#### "Video shows black screen"

**Causes**:
1. Camera not started
2. Wrong HWND
3. Subscription failed silently

**Fixes**:
```cpp
// 1. Start your camera
sdk->getVideoHelper()->startVideo();

// 2. Verify HWND is valid and visible
HWND hwnd = CreateWindow(...);
ShowWindow(hwnd, SW_SHOW);

// 3. Check subscribe return value
ZoomVideoSDKErrors err = canvas->subscribeWithView(hwnd, ...);
if (err != ZoomVideoSDKErrors_Success) {
    std::cout << "Subscribe failed: " << err << std::endl;
}
```

#### "onVideoCanvasSubscribeFail fires with reason 6"

**Cause**: Calling subscribe too frequently

**Fix**: Add delay between subscribe calls:
```cpp
canvas->subscribeWithView(hwnd1, ...);
Sleep(200);  // Add delay
canvas->subscribeWithView(hwnd2, ...);
```

---

### Audio Issues

#### "No audio after joining"

**Cause**: Audio not connected

**Fix**: Connect audio in `onSessionJoin`:
```cpp
void onSessionJoin() override {
    sdk->getAudioHelper()->startAudio();
}
```

Also ensure `audioOption.connect = false` during join:
```cpp
context.audioOption.connect = false;  // Connect in callback
```

#### "Cannot mute/unmute"

**Cause**: Trying to control audio before connected

**Fix**: Wait for audio to be connected:
```cpp
void onUserAudioStatusChanged(...) override {
    if (user->getAudioStatus().isAudioConnected) {
        // Now safe to mute/unmute
    }
}
```

---

### Build Issues

#### "Cannot instantiate abstract class"

**Cause**: Not all delegate methods implemented

**Fix**: Implement ALL 80+ methods:
```cpp
class MyDelegate : public IZoomVideoSDKDelegate {
    void onSessionJoin() override { }
    void onSessionLeave() override { }
    void onError(ZoomVideoSDKErrors, int) override { }
    // ... all 80+ methods
};
```

See [Delegate Methods](../references/delegate-methods.md).

#### "Unresolved external symbol"

**Cause**: sdk.lib not linked

**Fix**: Add to linker settings:
- Additional Library Directories: `$(SolutionDir)SDK\lib`
- Additional Dependencies: `sdk.lib`

---

### Runtime Issues

#### "DLL not found"

**Cause**: SDK DLLs not in executable directory

**Fix**: Copy all DLLs from `SDK\bin\` to output directory.

Post-Build Event:
```cmd
xcopy /Y /D "$(SolutionDir)SDK\bin\*.*" "$(OutDir)"
```

#### "Application crashes on exit"

**Cause**: Cleanup order incorrect

**Fix**: Proper cleanup sequence:
```cpp
void Cleanup() {
    // 1. Leave session first
    if (sdk->isInSession()) {
        sdk->leaveSession(false);
    }
    
    // 2. Wait for onSessionLeave callback
    // (process messages while waiting)
    
    // 3. Cleanup SDK
    sdk->cleanup();
    
    // 4. Destroy SDK object
    DestroyZoomVideoSDKObj();
}
```

---

## Logging

Enable SDK logging for debugging:

```cpp
ZoomVideoSDKInitParams params;
params.enableLog = true;
params.logFilePrefix = L"zoom_video_sdk";
```

Logs are written to: `%APPDATA%\ZoomVideoSDK\logs\`

---

## Related Documentation

- [Windows Message Loop](windows-message-loop.md) - Callback issues
- [Build Errors](build-errors.md) - Compile/link errors
- [Delegate Methods](../references/delegate-methods.md) - Required callbacks
- [Video Rendering](../examples/video-rendering.md) - Video subscription
- [API Reference](../references/windows-reference.md) - Error codes

---

**Quick fixes:**
1. Callbacks don't fire → Add message loop
2. Error 2 → Subscribe in `onUserVideoStatusChanged`
3. Error 8 → Add `Sleep(200)` between calls
4. Abstract class → Implement all 80+ delegate methods
````

</details>
