# 一般的な問題とトラブルシューティングチェックリスト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/troubleshooting/common-issues.md`

# 一般的な問題とトラブルシューティングチェックリスト

## 迅速な診断ワークフロー

### 課題とランタイムの問題のビルド

**課題を解決** = コンパイル時の問題(バーチャルスタジオエラー)
**実行時の問題**=実行可能(認証、ミーティングに参加する)を実行する際の問題

このフローチャートを使用する:

``````text
コードはコンパイルされますか?
─├ なし → 「建物問題チェックリスト」をご覧ください
└ ◯ 認証が成功するの?
          ─├ なし → 下記「認証問題」をご覧ください
          └ ◯ ◯ → 会議の成功は?
                   ─├ なし → 「参加する課題を解決する」 をご覧ください。
                   └ ◯ ・・・ 映像キャプチャは?
                            ─├ なし → 「動画キャプチャの問題」をご覧ください
                            └ ◯ ◯ → 全てセットです!
``````

---

## 課題のチェックリストの構築

### ✅ コンパイルエラーと `uint32_t` , `AudioType` , または `YUVRawDataI420`

**症状**:
- `Error C2061: syntax error: identifier 'uint32_t'`
- `Error C3646: 'GetAudioJoinType': unknown override specifier`
- `Error: use of undefined type 'YUVRawDataI420'`

**チェックリスト**:
- [ ] `#include &lt;windows.h>` ファイルは、すべてのファイルに含まれている FIRST です。
- [ ] `#include &lt;cstdint>` は、すべてのファイルで `&lt;windows.h>` 直後に
- [ ] `meeting_audio_interface.h` 含まれる BEFORE `meeting_participants_ctrl_interface.h`
- [ ] `zoom_sdk_raw_data_def.h` 生のビデオデータの使用時に含まれます

**修正方法** : 詳細なソリューションについては、 [エラーガイドを作成する](build-errors.md) を参照してください。

---

### ✅ 「Abstract Classをインスタンス化できない」エラー

**症状**:
- `Error C2259: 'AuthServiceEventListener': cannot instantiate abstract class`
- `note: due to following members: 'void IAuthServiceEvent::onNotificationServiceStatus(...)': is abstract`　（記載の抽象メソッドが実装されていません）

**チェックリスト**:
- [ ] あらゆる純粋な仮想メソッドを実装 `IAuthServiceEvent` (6メソッド)
- [ ] あらゆる純粋な仮想メソッドを実装 `IMeetingServiceEvent` (9メソッド)
- [ ] WIN32条件付きメソッド(ただし、 `#if defined(WIN32)` )
- [ ] 署名の不一致をキャッチするために `override` キーワードを使用
- [ ] 検証済みのメソッドのシグネチャは、SDKヘッダーに正確にマッチします。

**修正方法** : 完全な方法リストは [インターフェース方法ガイド](../references/interface-methods.md) を参照してください。

---

### ✅ リンカエラー

**症状**:
- `LNK2019: unresolved external symbol`
- `Error: Cannot open file 'sdk.lib'`

**チェックリスト**:
- [ ] プロジェクトプロパティ → リンカ → 全般 → 追加ライブラリディレクトリにSDKライブラリディレクトリを追加
  - `$(SolutionDir)SDK\x64\lib`
- [ ] 追加された `sdk.lib` プロジェクトプロパティ → リンカ → 入力 → 追加依存関係
- [ ] 検証済みSDKアーキテクチャは、プロジェクトアーキテクチャ(x64)と一致します
- [ ] SDK DLL ( `sdk.dll` ) は、実行可能か PATH と同じディレクトリにあります。

**修正方法**:
1. プロジェクト → プロパティを右クリック
2. 構成: すべての構成、プラットホーム:x64
3. リンガー → 一般 → 追加ライブラリディレクトリ: [追加] `$(SolutionDir)SDK\x64\lib`
4. リンガー → 入力 → 追加依存関係: `sdk.lib` を追加
5. 出力ディレクトリに `SDK\x64\bin\sdk.dll` をコピーする

---

## ランタイムの問題

### ✅ 認証タイムアウト(CRITICAL!)

**症状**:
- 「待ち時間...」メッセージは印刷し続ける
- 「ERROR:認証タイムアウト30秒後に」
- `onAuthenticationReturn()` コールバックなしの火

**根本原因** : 時間の99%、これは **欠乏のWindowsメッセージループ**で、JWTトークンの問題ではありません!

**チェックリスト**:
- [ ] 認証待ち時に1個追加 `PeekMessage()`ループ
- [ ] 追加された `PeekMessage()` メインイベントループでループ
- [ ] `PM_REMOVE` フラグを使っている `PeekMessage()`
- [ ] 各メッセージの`TranslateMessage()`と`DispatchMessage()`を呼び出します

**修正方法** : 完全なソリューションについては、 [Windowsメッセージループガイド](windows-message-loop.md) を参照してください。

**クイックテスト** : この最小メッセージループを追加します。
``````text
while (!g_authenticated) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
``````

`onAuthenticationReturn()` 突然火を浴びると、問題がメッセージループだったと確認した。

---

### ✅ エラーコードで認証失敗

**症状**:
- `onAuthenticationReturn()` 火事、非成功コード
- 「認証が失敗しました: [エラーコード]」

**認証エラーコード**:

| コード | 量子の価値 | 意味する | 解決方法 |
|------|------------|---------|----------|
| 0 | `AUTHRET_SUCCESS` | ✅ 成功 | N/A |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | JWTトークンまたはアプリシークレットが空です | JWTトークン文字列を空にしない |
| 2 | `AUTHRET_JWTTOKENWRONG` | 無効なJWTトークン形式または署名 | JWTトークンを再生し、アプリの認証情報を確認します。 |
| 3 | `AUTHRET_OVERTIME` | JWTトークンが期限切れ | 新鮮なタイムスタンプでJWTを再生 |
| 4 | `AUTHRET_NETWORKISSUE` | ネットワーク接続の問題 | ファイアウォール、プロキシ設定、インターネット接続をチェック |
| 16 | `AUTHRET_CLIENT_INCOMPATIBLE` | Zoomサービスと互換性のないSDKバージョン | SDKを最新バージョンにアップデート |

**チェックリスト**:
- [ ] JWTトークンは正しくフォーマットされます(点によって区切られる3つの部品)
- [ ] 最後の時間内にJWTトークンが生成されました
- [ ] App の資格情報(SDK キー/シークレット)は JWT トークン生成に一致します
- [ ] システムクロックは正確です(JWT検証は時間感度です)
- [ ] Zoomドメインをブロックするファイアウォールの背後にある(*.zoom.us、*.zoomgov.com)

**JWTトークンの再生方法**:
``````text
// Node.js の例
const jwt = require('jsonwebtoken');
const token = jwt.sign(
  { 
    appKey: 'YOUR_SDK_KEY',
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 7200,  // 2時間
    tokenExp: Math.floor(Date.now() / 1000) + 7200
  },
  'YOUR_SDK_SECRET'
);
``````

---

### ✅ 会議は失敗に参加します

**症状**:
- `onMeetingStatusChanged()` 火事と火事 `MEETING_STATUS_FAILED`
- 「会議の実行に失敗しました: [エラーコード]」

**会議エラーコード**:

| コード | 量子の価値 | 意味する | 解決方法 |
|------|------------|---------|----------|
| 0 | `MEETING_SUCCESS` | ✅ 成功 | N/A |
| 1 | `MEETING_FAIL_NETWORK_ERR` | ネットワークエラー | インターネット接続をチェック |
| 2 | `MEETING_FAIL_RECONNECT_ERR` | 接続が失敗しました | 参加資格 |
| 3 | `MEETING_FAIL_MMR_ERR` | マルチメディアルータエラー | Zoomサポートに連絡する |
| 4 | `MEETING_FAIL_PASSWORD_ERR` | パスワードのやり取りが間違っている | パスワードの確認 |
| 5 | `MEETING_FAIL_SESSION_ERR` | 無効なミーティングセッション | 会議番号の確認 |
| 6 | `MEETING_FAIL_MEETING_OVER` | 会議終了 | 異なる会議に参加 |
| 7 | `MEETING_FAIL_MEETING_NOT_START` | 会議が始まりません | ホストが起動するのを待ってください |
| 8 | `MEETING_FAIL_MEETING_NOT_EXIST` | 無効なミーティング番号 | 会議番号の確認 |
| 9 | `MEETING_FAIL_MEETING_USER_FULL` | 定員の会議 | スロットを待ち、またはライブストリームを使用する |
| 10 | `MEETING_FAIL_CLIENT_INCOMPATIBLE` | SDKバージョンの互換性 | SDKの更新 |

**チェックリスト**:
- [ ] 会議番号は正しい(10-11桁)
- [ ] ミーティングパスワードが正しい(必要であれば)
- [ ] 入社前に認証を成功
- [ ] 会議は現在活動中です(ホストが起動しました)
- [ ] 会議は容量に達しません
- [ ] 利用方法 `SDK_UT_WITHOUT_LOGIN` JWT auth のユーザタイプ

**一般的な問題の修正**:
``````text
// 正しい参加パターン
JoinParam joinParam;
joinParam.userType = SDK_UT_WITHOUT_LOGIN;  // JWT auth のお問い合わせ

JoinParam4WithoutLogin withoutLoginParam;
withoutLoginParam.meetingNumber = 1234567890;  // 会議番号
withoutLoginParam.userName = L"Bot User";
withoutLoginParam.psw = L"meeting_password";  // パスワードがない場合
withoutLoginParam.vanityID = nullptr;
withoutLoginParam.customer_key = nullptr;
withoutLoginParam.webinarToken = nullptr;
withoutLoginParam.isVideoOff = false;
withoutLoginParam.isAudioOff = false;

joinParam.param.withoutloginuserJoin = withoutLoginParam;
meetingService->Join(joinParam);
``````

---

### ✅ コールバックは燃えない

**症状**:
- `SetEvent()` 呼び出しがコールバックは実行しません
- 認証/ミーティングステータスの変更が出力されない

**チェックリスト**:
- [ ] Windows メッセージループが実行中(上記認証タイムアウトを参照)
- [ ] イベントリスナーポインターが有効です(未削除)
- [ ] イベントリスナーは、BEFORE が SDK メソッドを呼び出して設定します。
- [ ] リスナーを割り当てる `new` を使用する(SDK はライフサイクルを管理します)

**修正方法**:
``````text
// CORRECT:SDKアクション前のリスナーの設定
AuthServiceEventListener* authListener = new AuthServiceEventListener(&OnAuthComplete);
authService->SetEvent(authListener);
authService->SDKAuth(authContext);  // コールバックが機能するようになりました

// WRONG: 後リスナーを置きます
authService->SDKAuth(authContext);
authService->SetEvent(authListener);  // 後半!
``````

---

## ビデオキャプチャの問題

### ✅ 未加工ビデオデータは受け取らない

**症状**:
- `onRawDataFrameReceived()` 火事なし
- `onRawDataStatusChanged()` 火炎が、フレームなし

**チェックリスト**:
- [ ] コール `StartRawRecording()` ミーティングに参加した後
- [ ] 利用する動画ストリームを購読します `Subscribe(userId, Raw_Video_On)`
- [ ] 正しく実装された `IZoomSDKRendererDelegate` インターフェイス
- [ ] 生データヘルパーを作成しました。 `CreateRawdataRenderer()`
- [ ] レンダーデレゲートの設定: `setRawDataResolution(...)` と `subscribe(...)`

**修正方法** : ワークフローの完全化は、 [未加工ビデオ キャプチャガイド](../examples/raw-video-capture.md) を参照してください。

**クイックテスト**:
``````text
// 会議に成功した後
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
recordingCtrl->StartRawRecording();

IZoomSDKVideoSource* videoSource = rawDataHelper->GetRawdataVideoSourceHelper();
videoSource->subscribe(userId, Raw_Video_On);
``````

---

### ✅ ビデオデータフォーマットの問題

**症状**:
- フレームを受け取るが、ビデオは破損している
- 間違ったフレームのサイズか色

**チェックリスト**:
- [ ] YUV420(I420)フォーマットを使用して、RGBではなく
- [ ] バッファサイズは`width * height * 1.5`バイト(`width * height * 3`ではない)です。
- [ ] Y平面: `width * height` バイト
- [ ] U平面: `(width/2) * (height/2)`バイト 
- [ ] V平面: `(width/2) * (height/2)` バイト
- [ ] 回転は正しく(0°、90°、180°、270°)扱われます

**YUV420レイアウト**:
``````text
幅: 1920、高さ: 1080
トータルバイト: 1920 * 1080 * 1.5 = 3,110,400バイト

Y平面:[0〜2,073,599](1920×1080バイト)
U平面:[2,073,600〜2,592,639](960 * 540バイト)
V平面:[2,592,640〜3,110,399](960 * 540バイト)
``````

---

## ネットワークとファイアウォールの問題

### ✅ SDK ネットワーク要件

**症状**:
- `AUTHRET_NETWORKISSUE` エラーコード
- `MEETING_FAIL_NETWORK_ERR` エラーコード
- 初期化時のタイムアウト

**必要なファイアウォール規則**:
- [ ] アウトバウンド HTTPS を許可します。 (ポート 443) に `*.zoom.us`
- [ ] アウトバウンド HTTPS を許可します。 (ポート 443) に `*.zoomgov.com` (政府向け)
- [ ] UDP ポートをメディア用に 8801-8810 許可する
- [ ] プロキシ要求認証(またはプロキシ設定)の背後にあるわけではありません。

**接続をテストする方法**:
``````text
# DNS の解像度をテストする
ping zoom.us
ping us01web.zoom.us

# HTTPS 接続のテスト
curl https://zoom.us
curl https://us01web.zoom.us
``````

**プロキシ構成**(必要であれば):
``````text
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
// 必要に応じてプロキシ設定を追加
// initParam.proxy = ; 
``````

---

## 一般的なデバッグのヒント

### SDK のログ作成を有効に

``````text
InitParam initParam;
initParam.enableLogByDefault = true;  // ログを有効にします
initParam.enableGenerateDump = true;   // クラッシュダンプを有効にする
``````

ログの場所: `%APPDATA%\Zoom\logs\` または `C:\Users\[username]\AppData\Roaming\Zoom\logs\`

### コールバックにデバッグ出力を追加

``````text
void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    std::cout << "[DEBUG] onAuthenticationReturn called! Code: " << ret << std::endl;
    // ここにあなたのロジック
}
``````

### Windowsのデバッガーの使用

コールバックメソッドでブレークポイントを設定して、呼び出しているかどうかを検証します。
- `onAuthenticationReturn()`
- `onMeetingStatusChanged()`

ブレイクポイントがヒットしなくなった場合 → メッセージループの問題
ブレイクポイントがヒットしたが、コードが間違っている→論理問題

### SDK のバージョンを検証

`SDK/x64/version.txt` または `sdk.dll` プロパティ → [詳細] タブをチェックする

異なるバージョンには異なるバージョンがあります。
- 必須コールバックメソッド
- エラーコード
- API の動作

ガイドは **対応機種:SDK V6.7.2.26830** .

---

## "X を見ると Y をやる"クイックリファレンス

| あなた 見る | これをやってみよう |
|---------|---------|
| `uint32_t` エラー | 加える `#include &lt;cstdint>` 後に `&lt;windows.h>` |
| `AudioType` エラー | 含める `meeting_audio_interface.h` 前 `meeting_participants_ctrl_interface.h` |
| `YUVRawDataI420` エラー | 含める `zoom_sdk_raw_data_def.h` |
| クラスのエラーを抽象化 | すべての仮想メソッドを実装する([インターフェース方法ガイド](../references/interface-methods.md)参照) |
| 認証タイムアウト | Windows メッセージ ループを追加 (参照 [メッセージループガイド](windows-message-loop.md) ) |
| `AUTHRET_JWTTOKENWRONG` | 正しいアプリの認証情報でJWTトークンを再生する |
| `AUTHRET_OVERTIME` | JWTトークンが期限切れになり、新しいトークンを生成します |
| `MEETING_FAIL_PASSWORD_ERR` | パスワードの不当なミーティングやパスワードの提示がない |
| `MEETING_FAIL_MEETING_NOT_EXIST` | 無効なミーティング番号、10-11桁の認証 |
| コールバックが発砲しない | Windows メッセージ ループを追加, 最初に呼び出された `SetEvent()` を検証 |
| ビデオフレームなし | コールセンター `StartRawRecording()` とりあえず `Subscribe()` 入会後 |

---

## 完全なSDKの間違いコード参照

このページでは、公式のZoomドキュメントから包括的なエラーコード表を配布しています。

### グローバルなSDKエラーコード(SDKERR_*)

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | `SDKERR_SUCCESS` | 成功事例 |
| 1 | `SDKERR_NO_IMPL` | 現在、この機能は使用できません。 |
| 2 | `SDKERR_WRONG_USEAGE` | 機能の誤った使用 |
| 3 | `SDKERR_INVALID_PARAMETER` | 間違った変数 |
| 4 | `SDKERR_MODULE_LOAD_FAILED` | ロードモジュールの失敗 |
| 5 | `SDKERR_MEMORY_FAILED` | 記憶が割り当てられません |
| 6 | `SDKERR_SERVICE_FAILED` | 内部サービスエラー |
| 7 | `SDKERR_UNINITIALIZE` | 使用前にSDKを初期化しない |
| 8 | `SDKERR_UNAUTHENTICATION` | ご使用前にSDKが承認されていない |
| 9 | `SDKERR_NORECORDINGINPROCESS` | 録音が進行中 |
| 10 | `SDKERR_TRANSCODER_NOFOUND` | トランスコーダモジュールが見つかりません |
| 11 | `SDKERR_VIDEO_NOTREADY` | ビデオサービスは準備が整っていない |
| 12 | `SDKERR_NO_PERMISSION` | 許可なし |
| 13 | `SDKERR_UNKNOWN` | 未知のエラー |
| 14 | `SDKERR_OTHER_SDK_INSTANCE_RUNNING` | 別の SDK インスタンスが進行中 |
| 15 | `SDKERR_INTERNAL_ERROR` | SDK内部エラー |
| 16 | `SDKERR_NO_AUDIODEVICE_ISFOUND` | オーディオデバイスが見つかりません |
| 17 | `SDKERR_NO_VIDEODEVICE_ISFOUND` | ビデオデバイスが見つかりません |
| 18 | `SDKERR_TOO_FREQUENT_CALL` | API は頻繁に呼ばれる |
| 19 | `SDKERR_FAIL_ASSIGN_USER_PRIVILEGE` | 新規の特典でユーザが割り当てられません |
| 20 | `SDKERR_MEETING_DONT_SUPPORT_FEATURE` | 現行の会議は、機能のリクエストをサポートしていません |
| 21 | `SDKERR_MEETING_NOT_SHARE_SENDER` | 現在のユーザはプレゼンターではありません |
| 22 | `SDKERR_MEETING_YOU_HAVE_NO_SHARE` | 共有はありません |
| 23 | `SDKERR_MEETING_VIEWTYPE_PARAMETER_IS_WRONG` | 誤り `ViewType` パラメータ |
| 24 | `SDKERR_MEETING_ANNOTATION_IS_OFF` | 注釈は無効です |
| 25 | `SDKERR_SETTING_OS_DONT_SUPPORT` | 現在のOSは設定をサポートしていません |
| 26 | `SDKERR_EMAIL_LOGIN_IS_DISABLED` | 電子メールのログインは無効です |
| 27 | `SDKERR_HARDWARE_NOT_MEET_FOR_VB` | コンピュータは仮想背景のための最低の条件を満たしません |
| 28 | `SDKERR_NEED_USER_CONFIRM_RECORD_DISCLAIMER` | 記録の免責条項を処理する必要があります |
| 29 | `SDKERR_NO_SHARE_DATA` | 共有から生データがない |
| 30 | `SDKERR_SHARE_CANNOT_SUBSCRIBE_MYSELF` | 自分のストリームを購読することはできません |
| 31 | `SDKERR_NOT_IN_MEETING` | 会議ではない場合 |

### 認証エラーコード(AUTHRET_*)

| コード | 名称 | 説明 | 解決方法 |
|------|------|-------------|----------|
| 0 | `AUTHRET_SUCCESS` | 認証の成功 | N/A |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | SDKキーまたはシークレットが空 | JWTトークン文字列を空にしない |
| 2 | `AUTHRET_KEYORSECRETWRONG` | SDKキーやシークレットが間違っています | アプリの認証情報マッチをチェック |
| 3 | `AUTHRET_ACCOUNTNOTSUPPORT` | SDK をサポートしていないアカウント | 確認画面にSDKアクセス |
| 4 | `AUTHRET_ACCOUNTNOTENABLESDK` | 口座にSDKが有効になっていない | SDK を有効にしてアカウントを有効化 |
| 5 | `AUTHRET_UNKNOWN` | 未知のエラー | ログをチェックする |
| 6 | `AUTHRET_SERVICE_BUSY` | サービスの混雑状況 | 後退 |
| 7 | `AUTHRET_NONE` | 初期状態 | N/A |
| 8 | `AUTHRET_OVERTIME` | タイムアウト | ネットワーク、リトライの確認 |
| 9 | `AUTHRET_NETWORKISSUE` | ネットワークの問題 | ファイアウォール/プロキシをチェックする |
| 10 | `AUTHRET_CLIENT_INCOMPATIBLE` | このSDKバージョンでは、アカウントがサポートしていません。 | SDKの更新 |
| 11 | `AUTHRET_JWTTOKENWRONG` | JWTトークンが間違っています | 正しい認証情報でJWTを再生する |

### ログインエラーコード(LoginFail_*)

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | `LoginFail_None` | 初期状態 |
| 1 | `LoginFail_EmailLoginDisable` | 電子メールのログインは無効です |
| 2 | `LoginFail_UserNotExist` | ユーザは存在しません |
| 3 | `LoginFail_WrongPassword` | パスワードが間違っている |
| 4 | `LoginFail_AccountLocked` | 口座がロックされます |
| 5 | `LoginFail_SDKNeedUpdate` | SDKバージョンがサポートされていない |
| 6 | `LoginFail_TooManyFailedAttempts` | 失敗した試みを何度も繰り返して |
| 7 | `LoginFail_SMSCodeError` | SMS の検証コードエラー |
| 8 | `LoginFail_SMSCodeExpired` | SMS認証コードが期限切れ |
| 9 | `LoginFail_PhoneNumberFormatInValid` | 電話番号形式 無効 |
| 10 | `LoginFail_LoginTokenInvalid` | ログイントークンが無効です |
| 11 | `LoginFail_UserDisagreeLoginDisclaimer` | ユーザがログイン解除を解除 |
| 12 | `LoginFail_Mfa_Required` | MFA は必須です。 |
| 13 | `LoginFail_Need_Bitrthday_ask` | DOB情報の提供 |
| 100 | `LoginFail_OtherIssue` | その他問題 |

### ブレイクアウトルームエラーコード(BOControllerError_*)

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | `BOControllerError_NULL_POINTER` | BO コントローラーは、初期化されていない SDK が null です。 |
| 1 | `BOControllerError_WRONG_CURRENT_STATUS` | 現在の状態が間違っている |
| 2 | `BOControllerError_TOKEN_NOT_READY` | トークンは準備が整っていない |
| 3 | `BOControllerError_NO_PRIVILEGE` | 特典なし |
| 4 | `BOControllerError_BO_LIST_IS_UPLOADING` | BOリストをアップロード |
| 5 | `BOControllerError_UPLOAD_FAIL` | BOリストアップロード失敗 |
| 6 | `BOControllerError_NO_ONE_HAS_BEEN_ASSIGNED` | BOに割り当てられたユーザはいません |
| 100 | `BOControllerError_UNKNOWN` | 未知のエラー |

### 電話エラーコード(PhoneFailedReason_*)

| コード | 名称 | 説明 |
|------|------|-------------|
| 0 | `PhoneFailedReason_None` | 初期状態 |
| 1 | `PhoneFailedReason_Busy` | お電話でのお問い合わせは、 |
| 2 | `PhoneFailedReason_Not_Available` | ご利用いただけないサービス |
| 3 | `PhoneFailedReason_User_Hangup` | ユーザが空腹 |
| 4 | `PhoneFailedReason_Other_Fail` | その他の故障 |
| 5 | `PhoneFailedReason_No_Answer` | 回答なし |
| 6 | `PhoneFailedReason_Block_No_Host` | ホストの参加前にブロックされたコールアウト |
| 7 | `PhoneFailedReason_Block_High_Rate` | 高コストでブロック |
| 8 | `PhoneFailedReason_Block_Too_Frequent` | 高周波によるブロック |

### OBF/匿名のエラーコードを結合 (2026 施行)

**重要な日付**:
- **2026年2月7日** : OBFトークンは有効である必要があります(よく整形されず、期限切れではありません)
- **2026年3月2日** : 匿名は許可されなくなり、有効なOBF/ZAKトークンを提供

| コード | 名称 | 説明 |
|------|------|-------------|
| 503 | `MEETING_FAIL_USER_LEVEL_TOKEN_NOT_HAVE_HOST_ZAK_OBF` | 権限トークンで生データにアクセスするには、ホストが認可したOBFトークンも提供しなければなりません。 |
| 504 | `MEETING_FAIL_APP_CAN_NOT_ANONYMOUS_JOIN_MEETING` | 匿名は許可されていません。 ZAKまたはOBFトークンを提供 |
| 6603 | `RESULT_UNKNOWN_ERROR` | ミーティングSDKアプリケーションをブロックするアカウント |

### 一般的なネットワーク/サーバーエラーコード

| コード | 説明 | 解決方法 |
|------|-------------|----------|
| 5 | データの接続が失敗 | ネットワーク接続の確認 |
| 15 | ミーティングコマンドの作成失敗 | HTTP設定リクエストの確認 |
| 1002 | ユーザパスワードが間違っている | パスワードの確認 |
| 1019 | 6 回の失敗の試みの後でロックされた網のログイン | 再活性化のためのサポートに連絡する |
| 3023 | SDK認証の失敗:SDKキー/シークレットの無効化 | 認証情報をチェック |
| 3024 | SDK を使用したアカウントはサポートしません | ライセンスタイプを検証 |
| 5003 | サーバからの応答が30秒以内に | 後退 |
| 4502 | 無効な再発会議 - ミーティングの発生なし | 会議の再発を検証する |
| 5004 | DNS は、失敗を解決します | ネットワークアダプタをチェック |
| 102006 | 会議は存在しません | 会議番号の確認 |
| 102011 | クライアントバージョンは、最小限の要件よりも低い | 最新のSDKをダウンロード |
| 102012 | クライアントバージョンが最大許容値よりも高い | 最新のSDKをダウンロード |
| 102014 | 会議トークンが期限切れ | 新しいトークンをゲット |
| 103008 | サーバが忙しく | 後退 |
| 103024 | リクエストされた機能をサポートしていないアカウント | アカウント機能の確認 |
| 103025 | 口座はコールアウトをサポートしていません | コールアウト機能の検証 |
| 103037 | 多数の出願依頼 | 頻度要求を減らす |
| 103039 | アカウントはブラックリストに登録されています | コンタクトサポート |
| 102004/103001 | 会議は既に存在しています | 異なる会議番号を使用する |
| 102010/103006 | 出席者制限に達した | より多くの出席のための接触の販売 |
| 102015/103011 | 会議は締められます | ホストに連絡してロック解除 |
| 102016/103014 | 口座制限 | コンタクトサポート |

---

## ファイル署名エラー (105035)

**シンプトム** : SDK の実行時にエラーコード `105035`

**根本原因** : 保護されたSDKファイルへの新規署名の再署名または追加

**保護されたファイル(再署名しない)**:
- `CptControl.exe`
- `CptHost.exe`
- `CptInstall.exe`
- `CptService.exe`
- `CptShare.dll`
- `zzhost.dll`
- `zzplugin.dll`
- `aomhost64.exe`

**解決方法** : ビルド/デプロイ処理中にこれらのファイルを署名するスキップします。再署名なしでエラーが主張している場合は、[Zoom開発者フォーラム](https://devforum.zoom.us/)を参照してください。

---

## 問題はまだありましたか?

1. **SDK のログをチェック**: `%APPDATA%\Zoom\logs\`
2. **デバッグ出力を有効にする** : `std::cout` をすべてのコールバックに追加します。
3. **SDKバージョンの検証** : 異なるバージョンには異なる要件があります
4. **作業事例のレビュー** : 作業コードの完全参照 [認証パターン](../examples/authentication-pattern.md)
5. **Zoom開発者フォーラムをチェック**: https://devforum.zoom.us/

---

## 関連文書

- [Windowsメッセージループ](windows-message-loop.md) - なぜコールバックが火をしないのか
- [エラーガイドを作成する](build-errors.md) - ヘッダー依存問題
- [インターフェース方法ガイド](../references/interface-methods.md) - 必要な仮想メソッド
- [認証パターン](../examples/authentication-pattern.md) - 完全な作業のコード

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues & Troubleshooting Checklist

## Quick Diagnostic Workflow

### Build Issues vs Runtime Issues

**Build issues** = Problems during compilation (Visual Studio errors)
**Runtime issues** = Problems when running the executable (authentication, joining meetings)

Use this flowchart:

```
Does your code compile?
├─ NO  → See "Build Issues Checklist" below
└─ YES → Does authentication succeed?
          ├─ NO  → See "Authentication Issues" below
          └─ YES → Does meeting join succeed?
                   ├─ NO  → See "Meeting Join Issues" below
                   └─ YES → Does video capture work?
                            ├─ NO  → See "Video Capture Issues" below
                            └─ YES → You're all set!
```

---

## Build Issues Checklist

### ✅ Compiler Errors with `uint32_t`, `AudioType`, or `YUVRawDataI420`

**Symptoms**:
- `Error C2061: syntax error: identifier 'uint32_t'`
- `Error C3646: 'GetAudioJoinType': unknown override specifier`
- `Error: use of undefined type 'YUVRawDataI420'`

**Checklist**:
- [ ] `#include <windows.h>` is the FIRST include in every file
- [ ] `#include <cstdint>` is right after `<windows.h>` in every file
- [ ] `meeting_audio_interface.h` is included BEFORE `meeting_participants_ctrl_interface.h`
- [ ] `zoom_sdk_raw_data_def.h` is included when using raw video data

**Fix**: See [Build Errors Guide](build-errors.md) for detailed solutions.

---

### ✅ "Cannot Instantiate Abstract Class" Error

**Symptoms**:
- `Error C2259: 'AuthServiceEventListener': cannot instantiate abstract class`
- `note: due to following members: 'void IAuthServiceEvent::onNotificationServiceStatus(...)': is abstract`

**Checklist**:
- [ ] Implemented ALL pure virtual methods from `IAuthServiceEvent` (6 methods)
- [ ] Implemented ALL pure virtual methods from `IMeetingServiceEvent` (9 methods)
- [ ] Included WIN32-conditional methods (even though they're in `#if defined(WIN32)`)
- [ ] Used `override` keyword to catch signature mismatches
- [ ] Verified method signatures match SDK headers exactly

**Fix**: See [Interface Methods Guide](../references/interface-methods.md) for complete method lists.

---

### ✅ Linker Errors

**Symptoms**:
- `LNK2019: unresolved external symbol`
- `Error: Cannot open file 'sdk.lib'`

**Checklist**:
- [ ] Added SDK library directory to Project Properties → Linker → General → Additional Library Directories
  - `$(SolutionDir)SDK\x64\lib`
- [ ] Added `sdk.lib` to Project Properties → Linker → Input → Additional Dependencies
- [ ] Verified SDK architecture matches project architecture (both x64)
- [ ] SDK DLL (`sdk.dll`) is in the same directory as the executable or in PATH

**Fix**:
1. Right-click project → Properties
2. Configuration: All Configurations, Platform: x64
3. Linker → General → Additional Library Directories: Add `$(SolutionDir)SDK\x64\lib`
4. Linker → Input → Additional Dependencies: Add `sdk.lib`
5. Copy `SDK\x64\bin\sdk.dll` to your output directory

---

## Runtime Issues

### ✅ Authentication Timeout (CRITICAL!)

**Symptoms**:
- "Still waiting..." messages keep printing
- "ERROR: Authentication timeout after 30 seconds"
- `onAuthenticationReturn()` callback NEVER fires

**Root Cause**: 99% of the time, this is a **missing Windows message loop**, NOT a JWT token issue!

**Checklist**:
- [ ] Added `PeekMessage()` loop during authentication wait
- [ ] Added `PeekMessage()` loop in main event loop
- [ ] Using `PM_REMOVE` flag with `PeekMessage()`
- [ ] Calling `TranslateMessage()` and `DispatchMessage()` for each message

**Fix**: See [Windows Message Loop Guide](windows-message-loop.md) for complete solution.

**Quick test**: Add this minimal message loop:
```cpp
while (!g_authenticated) {
    MSG msg;
    while (PeekMessage(&msg, NULL, 0, 0, PM_REMOVE)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
```

If `onAuthenticationReturn()` suddenly fires, you confirmed the issue was the message loop.

---

### ✅ Authentication Fails with Error Code

**Symptoms**:
- `onAuthenticationReturn()` fires but with non-success code
- "Authentication failed: [error code]"

**Authentication Error Codes**:

| Code | Enum Value | Meaning | Solution |
|------|------------|---------|----------|
| 0 | `AUTHRET_SUCCESS` | ✅ Success | N/A |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | JWT token or app secret is empty | Verify JWT token string is not empty |
| 2 | `AUTHRET_JWTTOKENWRONG` | Invalid JWT token format or signature | Regenerate JWT token, verify app credentials |
| 3 | `AUTHRET_OVERTIME` | JWT token expired | Regenerate JWT with fresh timestamp |
| 4 | `AUTHRET_NETWORKISSUE` | Network connection problem | Check firewall, proxy settings, internet connection |
| 16 | `AUTHRET_CLIENT_INCOMPATIBLE` | SDK version incompatible with Zoom service | Update SDK to latest version |

**Checklist**:
- [ ] JWT token is correctly formatted (3 parts separated by dots)
- [ ] JWT token was generated within the last hour
- [ ] App credentials (SDK Key/Secret) match JWT token generation
- [ ] System clock is accurate (JWT validation is time-sensitive)
- [ ] Not behind a firewall blocking Zoom domains (*.zoom.us, *.zoomgov.com)

**How to regenerate JWT token**:
```javascript
// Node.js example
const jwt = require('jsonwebtoken');
const token = jwt.sign(
  { 
    appKey: 'YOUR_SDK_KEY',
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 7200,  // 2 hours
    tokenExp: Math.floor(Date.now() / 1000) + 7200
  },
  'YOUR_SDK_SECRET'
);
```

---

### ✅ Meeting Join Fails

**Symptoms**:
- `onMeetingStatusChanged()` fires with `MEETING_STATUS_FAILED`
- "Join meeting failed: [error code]"

**Meeting Error Codes**:

| Code | Enum Value | Meaning | Solution |
|------|------------|---------|----------|
| 0 | `MEETING_SUCCESS` | ✅ Success | N/A |
| 1 | `MEETING_FAIL_NETWORK_ERR` | Network error | Check internet connection |
| 2 | `MEETING_FAIL_RECONNECT_ERR` | Reconnection failed | Retry joining |
| 3 | `MEETING_FAIL_MMR_ERR` | Multi-media router error | Contact Zoom support |
| 4 | `MEETING_FAIL_PASSWORD_ERR` | Wrong meeting password | Verify password |
| 5 | `MEETING_FAIL_SESSION_ERR` | Invalid meeting session | Verify meeting number |
| 6 | `MEETING_FAIL_MEETING_OVER` | Meeting has ended | Join a different meeting |
| 7 | `MEETING_FAIL_MEETING_NOT_START` | Meeting hasn't started | Wait for host to start |
| 8 | `MEETING_FAIL_MEETING_NOT_EXIST` | Invalid meeting number | Verify meeting number |
| 9 | `MEETING_FAIL_MEETING_USER_FULL` | Meeting at capacity | Wait for slot or use livestream |
| 10 | `MEETING_FAIL_CLIENT_INCOMPATIBLE` | SDK version incompatible | Update SDK |

**Checklist**:
- [ ] Meeting number is correct (10-11 digits)
- [ ] Meeting password is correct (if required)
- [ ] Authenticated successfully before joining
- [ ] Meeting is currently active (host has started it)
- [ ] Meeting hasn't reached capacity
- [ ] Using `SDK_UT_WITHOUT_LOGIN` user type for JWT auth

**Fix for common issues**:
```cpp
// Correct join pattern
JoinParam joinParam;
joinParam.userType = SDK_UT_WITHOUT_LOGIN;  // REQUIRED for JWT auth

JoinParam4WithoutLogin withoutLoginParam;
withoutLoginParam.meetingNumber = 1234567890;  // Your meeting number
withoutLoginParam.userName = L"Bot User";
withoutLoginParam.psw = L"meeting_password";  // Empty if no password
withoutLoginParam.vanityID = nullptr;
withoutLoginParam.customer_key = nullptr;
withoutLoginParam.webinarToken = nullptr;
withoutLoginParam.isVideoOff = false;
withoutLoginParam.isAudioOff = false;

joinParam.param.withoutloginuserJoin = withoutLoginParam;
meetingService->Join(joinParam);
```

---

### ✅ Callbacks Not Firing

**Symptoms**:
- `SetEvent()` called but callbacks never execute
- Authentication/meeting status changes but no output

**Checklist**:
- [ ] Windows message loop is running (see Authentication Timeout above)
- [ ] Event listener pointer is valid (not deleted prematurely)
- [ ] Event listener is set BEFORE calling SDK methods
- [ ] Using `new` to allocate listener (SDK manages lifecycle)

**Fix**:
```cpp
// CORRECT: Set listener before SDK actions
AuthServiceEventListener* authListener = new AuthServiceEventListener(&OnAuthComplete);
authService->SetEvent(authListener);
authService->SDKAuth(authContext);  // Now callbacks will work

// WRONG: Set listener after
authService->SDKAuth(authContext);
authService->SetEvent(authListener);  // Too late!
```

---

## Video Capture Issues

### ✅ Raw Video Data Not Received

**Symptoms**:
- `onRawDataFrameReceived()` never fires
- `onRawDataStatusChanged()` fires but no frames

**Checklist**:
- [ ] Called `StartRawRecording()` after joining meeting
- [ ] Subscribed to video streams using `Subscribe(userId, Raw_Video_On)`
- [ ] Implemented `IZoomSDKRendererDelegate` interface correctly
- [ ] Created raw data helper: `CreateRawdataRenderer()`
- [ ] Set renderer delegate: `setRawDataResolution(...)` and `subscribe(...)`

**Fix**: See [Raw Video Capture Guide](../examples/raw-video-capture.md) for complete workflow.

**Quick test**:
```cpp
// After successfully joining meeting
IMeetingRecordingController* recordingCtrl = meetingService->GetMeetingRecordingController();
recordingCtrl->StartRawRecording();

IZoomSDKVideoSource* videoSource = rawDataHelper->GetRawdataVideoSourceHelper();
videoSource->subscribe(userId, Raw_Video_On);
```

---

### ✅ Video Data Format Issues

**Symptoms**:
- Receiving frames but video looks corrupted
- Wrong frame size or color

**Checklist**:
- [ ] Using YUV420 (I420) format, not RGB
- [ ] Buffer size is `width * height * 1.5` bytes (not `width * height * 3`)
- [ ] Y plane: `width * height` bytes
- [ ] U plane: `(width/2) * (height/2)` bytes  
- [ ] V plane: `(width/2) * (height/2)` bytes
- [ ] Rotation is handled correctly (0°, 90°, 180°, 270°)

**YUV420 Layout**:
```
Width: 1920, Height: 1080
Total bytes: 1920 * 1080 * 1.5 = 3,110,400 bytes

Y plane: [0 to 2,073,599]       (1920 * 1080 bytes)
U plane: [2,073,600 to 2,592,639]  (960 * 540 bytes)
V plane: [2,592,640 to 3,110,399]  (960 * 540 bytes)
```

---

## Network & Firewall Issues

### ✅ SDK Network Requirements

**Symptoms**:
- `AUTHRET_NETWORKISSUE` error code
- `MEETING_FAIL_NETWORK_ERR` error code
- Timeouts during initialization

**Required Firewall Rules**:
- [ ] Allow outbound HTTPS (port 443) to `*.zoom.us`
- [ ] Allow outbound HTTPS (port 443) to `*.zoomgov.com` (for government)
- [ ] Allow UDP ports 8801-8810 for media
- [ ] Not behind a proxy requiring authentication (or proxy configured)

**How to test connectivity**:
```bash
# Test DNS resolution
ping zoom.us
ping us01web.zoom.us

# Test HTTPS connectivity
curl https://zoom.us
curl https://us01web.zoom.us
```

**Proxy configuration** (if required):
```cpp
InitParam initParam;
initParam.strWebDomain = L"https://zoom.us";
// Add proxy settings if needed
// initParam.proxy = ...; 
```

---

## General Debugging Tips

### Enable SDK Logging

```cpp
InitParam initParam;
initParam.enableLogByDefault = true;  // Enable logs
initParam.enableGenerateDump = true;   // Enable crash dumps
```

Logs location: `%APPDATA%\Zoom\logs\` or `C:\Users\[username]\AppData\Roaming\Zoom\logs\`

### Add Debug Output to Callbacks

```cpp
void AuthServiceEventListener::onAuthenticationReturn(AuthResult ret) {
    std::cout << "[DEBUG] onAuthenticationReturn called! Code: " << ret << std::endl;
    // Your logic here
}
```

### Use Windows Debugger

Set breakpoints in callback methods to verify they're being called:
- `onAuthenticationReturn()`
- `onMeetingStatusChanged()`

If breakpoints never hit → Message loop issue
If breakpoints hit but code is wrong → Logic issue

### Verify SDK Version

Check `SDK/x64/version.txt` or `sdk.dll` properties → Details tab

Different versions have different:
- Required callback methods
- Error codes
- API behavior

This guide is for **SDK v6.7.2.26830**.

---

## "If You See X, Do Y" Quick Reference

| You See | Do This |
|---------|---------|
| `uint32_t` error | Add `#include <cstdint>` after `<windows.h>` |
| `AudioType` error | Include `meeting_audio_interface.h` before `meeting_participants_ctrl_interface.h` |
| `YUVRawDataI420` error | Include `zoom_sdk_raw_data_def.h` |
| Abstract class error | Implement ALL virtual methods (see [Interface Methods Guide](../references/interface-methods.md)) |
| Authentication timeout | Add Windows message loop (see [Message Loop Guide](windows-message-loop.md)) |
| `AUTHRET_JWTTOKENWRONG` | Regenerate JWT token with correct app credentials |
| `AUTHRET_OVERTIME` | JWT token expired, generate a fresh one |
| `MEETING_FAIL_PASSWORD_ERR` | Wrong meeting password or no password provided |
| `MEETING_FAIL_MEETING_NOT_EXIST` | Invalid meeting number, verify 10-11 digits |
| Callbacks not firing | Add Windows message loop, verify `SetEvent()` called first |
| No video frames | Call `StartRawRecording()` and `Subscribe()` after joining |

---

## Complete SDK Error Code Reference

This section provides comprehensive error code tables from official Zoom documentation.

### Global SDK Error Codes (SDKERR_*)

| Code | Name | Description |
|------|------|-------------|
| 0 | `SDKERR_SUCCESS` | Success |
| 1 | `SDKERR_NO_IMPL` | This feature is currently not available |
| 2 | `SDKERR_WRONG_USEAGE` | Incorrect usage of the feature |
| 3 | `SDKERR_INVALID_PARAMETER` | Wrong parameter |
| 4 | `SDKERR_MODULE_LOAD_FAILED` | Loading module failed |
| 5 | `SDKERR_MEMORY_FAILED` | No memory allocated |
| 6 | `SDKERR_SERVICE_FAILED` | Internal service error |
| 7 | `SDKERR_UNINITIALIZE` | SDK is not initialized before use |
| 8 | `SDKERR_UNAUTHENTICATION` | SDK is not authorized before use |
| 9 | `SDKERR_NORECORDINGINPROCESS` | No recording is in progress |
| 10 | `SDKERR_TRANSCODER_NOFOUND` | Transcoder module is not found |
| 11 | `SDKERR_VIDEO_NOTREADY` | The video service is not ready |
| 12 | `SDKERR_NO_PERMISSION` | No permission |
| 13 | `SDKERR_UNKNOWN` | Unknown error |
| 14 | `SDKERR_OTHER_SDK_INSTANCE_RUNNING` | Another SDK instance is in progress |
| 15 | `SDKERR_INTERNAL_ERROR` | SDK internal error |
| 16 | `SDKERR_NO_AUDIODEVICE_ISFOUND` | No audio device is found |
| 17 | `SDKERR_NO_VIDEODEVICE_ISFOUND` | No video device is found |
| 18 | `SDKERR_TOO_FREQUENT_CALL` | API calls too frequent |
| 19 | `SDKERR_FAIL_ASSIGN_USER_PRIVILEGE` | User cannot be assigned with the new privilege |
| 20 | `SDKERR_MEETING_DONT_SUPPORT_FEATURE` | The current meeting does not support the request feature |
| 21 | `SDKERR_MEETING_NOT_SHARE_SENDER` | The current user is not the presenter |
| 22 | `SDKERR_MEETING_YOU_HAVE_NO_SHARE` | There is no sharing |
| 23 | `SDKERR_MEETING_VIEWTYPE_PARAMETER_IS_WRONG` | Incorrect `ViewType` parameters |
| 24 | `SDKERR_MEETING_ANNOTATION_IS_OFF` | Annotation is disabled |
| 25 | `SDKERR_SETTING_OS_DONT_SUPPORT` | Current OS doesn't support the setting |
| 26 | `SDKERR_EMAIL_LOGIN_IS_DISABLED` | Email login is disabled |
| 27 | `SDKERR_HARDWARE_NOT_MEET_FOR_VB` | Computer doesn't meet minimum requirements for virtual background |
| 28 | `SDKERR_NEED_USER_CONFIRM_RECORD_DISCLAIMER` | Need to process recording disclaimer |
| 29 | `SDKERR_NO_SHARE_DATA` | There is no raw data from sharing |
| 30 | `SDKERR_SHARE_CANNOT_SUBSCRIBE_MYSELF` | Cannot subscribe to my own stream |
| 31 | `SDKERR_NOT_IN_MEETING` | Not in the meeting |

### Authentication Error Codes (AUTHRET_*)

| Code | Name | Description | Solution |
|------|------|-------------|----------|
| 0 | `AUTHRET_SUCCESS` | Authentication success | N/A |
| 1 | `AUTHRET_KEYORSECRETEMPTY` | SDK key or secret is empty | Verify JWT token string is not empty |
| 2 | `AUTHRET_KEYORSECRETWRONG` | SDK key or secret is incorrect | Check app credentials match |
| 3 | `AUTHRET_ACCOUNTNOTSUPPORT` | Account does not support SDK | Verify account has SDK access |
| 4 | `AUTHRET_ACCOUNTNOTENABLESDK` | Account does not have SDK enabled | Enable SDK for account |
| 5 | `AUTHRET_UNKNOWN` | Unknown error | Check logs |
| 6 | `AUTHRET_SERVICE_BUSY` | Service is busy | Retry later |
| 7 | `AUTHRET_NONE` | Initial status | N/A |
| 8 | `AUTHRET_OVERTIME` | Timeout | Check network, retry |
| 9 | `AUTHRET_NETWORKISSUE` | Network issues | Check firewall/proxy |
| 10 | `AUTHRET_CLIENT_INCOMPATIBLE` | Account does not support this SDK version | Update SDK |
| 11 | `AUTHRET_JWTTOKENWRONG` | JWT token is wrong | Regenerate JWT with correct credentials |

### Login Error Codes (LoginFail_*)

| Code | Name | Description |
|------|------|-------------|
| 0 | `LoginFail_None` | Initial status |
| 1 | `LoginFail_EmailLoginDisable` | Email login is disabled |
| 2 | `LoginFail_UserNotExist` | User does not exist |
| 3 | `LoginFail_WrongPassword` | Incorrect password |
| 4 | `LoginFail_AccountLocked` | Account is locked |
| 5 | `LoginFail_SDKNeedUpdate` | SDK version is unsupported |
| 6 | `LoginFail_TooManyFailedAttempts` | Too many failed attempts |
| 7 | `LoginFail_SMSCodeError` | SMS verification code error |
| 8 | `LoginFail_SMSCodeExpired` | SMS verification code expired |
| 9 | `LoginFail_PhoneNumberFormatInValid` | Phone number format invalid |
| 10 | `LoginFail_LoginTokenInvalid` | Login token is invalid |
| 11 | `LoginFail_UserDisagreeLoginDisclaimer` | User disagreed login disclaimer |
| 12 | `LoginFail_Mfa_Required` | MFA is required |
| 13 | `LoginFail_Need_Bitrthday_ask` | Need to provide DOB information |
| 100 | `LoginFail_OtherIssue` | Other issue |

### Breakout Room Error Codes (BOControllerError_*)

| Code | Name | Description |
|------|------|-------------|
| 0 | `BOControllerError_NULL_POINTER` | BO controller is null, SDK not initialized |
| 1 | `BOControllerError_WRONG_CURRENT_STATUS` | Incorrect current status |
| 2 | `BOControllerError_TOKEN_NOT_READY` | Token is not ready |
| 3 | `BOControllerError_NO_PRIVILEGE` | No privilege |
| 4 | `BOControllerError_BO_LIST_IS_UPLOADING` | BO list is uploading |
| 5 | `BOControllerError_UPLOAD_FAIL` | BO list upload failed |
| 6 | `BOControllerError_NO_ONE_HAS_BEEN_ASSIGNED` | No user assigned to BO |
| 100 | `BOControllerError_UNKNOWN` | Unknown error |

### Phone Error Codes (PhoneFailedReason_*)

| Code | Name | Description |
|------|------|-------------|
| 0 | `PhoneFailedReason_None` | Initial status |
| 1 | `PhoneFailedReason_Busy` | Telephone service is busy |
| 2 | `PhoneFailedReason_Not_Available` | Service not available |
| 3 | `PhoneFailedReason_User_Hangup` | User hung up |
| 4 | `PhoneFailedReason_Other_Fail` | Other failure |
| 5 | `PhoneFailedReason_No_Answer` | No answer |
| 6 | `PhoneFailedReason_Block_No_Host` | Call-out blocked before host joins |
| 7 | `PhoneFailedReason_Block_High_Rate` | Blocked due to high cost |
| 8 | `PhoneFailedReason_Block_Too_Frequent` | Blocked due to high frequency |

### OBF/Anonymous Join Error Codes (2026 Enforcement)

**Important Dates**:
- **February 7, 2026**: OBF tokens must be valid (well-formed, not expired)
- **March 2, 2026**: Anonymous joins no longer allowed - must provide valid OBF/ZAK token

| Code | Name | Description |
|------|------|-------------|
| 503 | `MEETING_FAIL_USER_LEVEL_TOKEN_NOT_HAVE_HOST_ZAK_OBF` | To access raw data with privilege token, must also provide OBF token authorized by host |
| 504 | `MEETING_FAIL_APP_CAN_NOT_ANONYMOUS_JOIN_MEETING` | Anonymous joins not allowed. Provide ZAK or OBF token |
| 6603 | `RESULT_UNKNOWN_ERROR` | Account is blocking your Meeting SDK application |

### General Network/Server Error Codes

| Code | Description | Solution |
|------|-------------|----------|
| 5 | Failed to create data connection | Check network connection |
| 15 | Failed to send create meeting command | Check HTTP request configuration |
| 1002 | Wrong user password | Check password |
| 1019 | Web login locked after 6 failed attempts | Contact support to reactivate |
| 3023 | SDK authentication failure: invalid SDK key/secret | Check credentials |
| 3024 | Account does not support using SDK | Verify license type |
| 5003 | No response from server in 30 seconds | Retry later |
| 4502 | Invalid recurring meeting - no meeting occurrence | Verify meeting recurrence |
| 5004 | DNS resolve failure | Check network adaptor |
| 102006 | Conference does not exist | Verify meeting number |
| 102011 | Client version lower than minimum required | Download latest SDK |
| 102012 | Client version higher than maximum allowed | Download latest SDK |
| 102014 | Conference token expired | Get new token |
| 103008 | Server is too busy | Retry later |
| 103024 | Account does not support requested feature | Verify account features |
| 103025 | Account does not support call out | Verify call out feature |
| 103037 | Too many pending requests | Reduce request frequency |
| 103039 | Account is in blacklist | Contact support |
| 102004/103001 | Conference already exists | Use different meeting number |
| 102010/103006 | Attendee limit reached | Contact sales for more attendees |
| 102015/103011 | Conference is locked | Contact host to unlock |
| 102016/103014 | Account restricted | Contact support |

---

## File Signing Error (105035)

**Symptom**: Error Code `105035` when running the SDK

**Root Cause**: Re-signing or adding new signatures to protected SDK files

**Protected Files (DO NOT re-sign)**:
- `CptControl.exe`
- `CptHost.exe`
- `CptInstall.exe`
- `CptService.exe`
- `CptShare.dll`
- `zzhost.dll`
- `zzplugin.dll`
- `aomhost64.exe`

**Solution**: Skip signing these files during your build/deployment process. If error persists without re-signing, visit the [Zoom Developer Forum](https://devforum.zoom.us/).

---

## Still Having Issues?

1. **Check SDK logs**: `%APPDATA%\Zoom\logs\`
2. **Enable debug output**: Add `std::cout` to all callbacks
3. **Verify SDK version**: Different versions have different requirements
4. **Review working example**: See complete working code in [Authentication Pattern](../examples/authentication-pattern.md)
5. **Check Zoom Developer Forums**: https://devforum.zoom.us/

---

## Related Documentation

- [Windows Message Loop](windows-message-loop.md) - Why callbacks don't fire
- [Build Errors Guide](build-errors.md) - Header dependency issues
- [Interface Methods Guide](../references/interface-methods.md) - Required virtual methods
- [Authentication Pattern](../examples/authentication-pattern.md) - Complete working auth code

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
