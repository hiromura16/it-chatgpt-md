# Qt5 依存関係設定

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/qt-dependencies.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/qt-dependencies.md`

# Qt5 依存関係設定

## 重要な: バンドルされた Qt5、システム Qt5 を使用しないで下さい

**IMPORTANT** : ZoomSDKは必要です **SDK と同梱されている特定の Qt5 ライブラリ** . システムQt5をインストールしないでください。

## セットアップ手順

### 1. 抽出SDK

``````text
tar -xf zoom-video-sdk-linux_x86_64.tar.xz
cd zoom-video-sdk-linux_x86_64
``````

### 2. Qt5ライブラリのコピー

``````text
# Qt5 libs は SDK サンプルで
cp -r samples/qt_libs/Qt/lib/* lib/zoom_video_sdk/
``````

### 3. Symlinks の作成

``````text
cd lib/zoom_video_sdk

# 未バージョンのsymplinkを作成する
for lib in libQt5*.so.5; do
    ln -sf $lib ${lib%.5}
done

# 検証
ls -la libQt5*.so
``````

見るべき:
``````text
libQt5Core.so -> libQt5Core.so.5
libQt5Core.so.5の特長
libQt5Gui.so -> libQt5Gui.so.5
libQt5Gui.so.5 の使い方
...
``````

### 4. 図書館パスの設定

``````text
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk
``````

## CMakeLists.txt 設定

``````text
# SDKライブラリのリンク
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk)

target_link_libraries(${PROJECT_NAME}
    videosdk
    Qt5Core Qt5Gui Qt5Network Qt5Qml Qt5Quick
)

# 設定 RPATH
set_target_properties(${PROJECT_NAME} PROPERTIES
    BUILD_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
    INSTALL_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
)
``````

## 必須Qt5ライブラリ

- libQt5Core.so.5の特長
- libQt5Gui.so.5 の使い方
- libQt5Network.so.5(ネットワーク)
- libQt5Qml.so.5 の特長
- libQt5Quick.so.5 の特長

## よくある問題

### 課題:「libQt5Core.so.5:共有オブジェクトファイルを開くことができません」

**解決方法**:
``````text
# ライブラリパスをチェック
echo $LD_LIBRARY_PATH

# SDK lib ディレクトリーを追加
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk

# またはCMake RPATHで設定(推奨)
``````

### 問題:「バージョン」 Qt_5.15 'が見つかりません"

**原因** :SDK Qt5とシステムQt5の競合

**解決方法**:
1. パスからシステムQt5を削除
2. SDK Qt5ライブラリが最初に見つかったことを確認してください
3. CMakeでRPATHを正しく設定する

### 課題: シンリンクを欠く

**解決方法**:
``````text
cd lib/zoom_video_sdk
for lib in libQt5*.so.5; do ln -sf $lib ${lib%.5}; done
``````

---

<details>
<summary>原文を開く</summary>

````text
# Qt5 Dependencies Setup

## Critical: Use Bundled Qt5, NOT System Qt5

**IMPORTANT**: The Zoom SDK requires **specific Qt5 libraries bundled with the SDK**. Do NOT install system Qt5.

## Setup Steps

### 1. Extract SDK

```bash
tar -xf zoom-video-sdk-linux_x86_64.tar.xz
cd zoom-video-sdk-linux_x86_64
```

### 2. Copy Qt5 Libraries

```bash
# Qt5 libs are in SDK samples
cp -r samples/qt_libs/Qt/lib/* lib/zoom_video_sdk/
```

### 3. Create Symlinks

```bash
cd lib/zoom_video_sdk

# Create unversioned symlinks
for lib in libQt5*.so.5; do
    ln -sf $lib ${lib%.5}
done

# Verify
ls -la libQt5*.so
```

Should see:
```
libQt5Core.so -> libQt5Core.so.5
libQt5Core.so.5
libQt5Gui.so -> libQt5Gui.so.5
libQt5Gui.so.5
...
```

### 4. Set Library Path

```bash
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk
```

## CMakeLists.txt Configuration

```cmake
# Link SDK libraries
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk)

target_link_libraries(${PROJECT_NAME}
    videosdk
    Qt5Core Qt5Gui Qt5Network Qt5Qml Qt5Quick
)

# Set RPATH
set_target_properties(${PROJECT_NAME} PROPERTIES
    BUILD_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
    INSTALL_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
)
```

## Required Qt5 Libraries

- libQt5Core.so.5
- libQt5Gui.so.5
- libQt5Network.so.5
- libQt5Qml.so.5
- libQt5Quick.so.5

## Common Issues

### Issue: "libQt5Core.so.5: cannot open shared object file"

**Solution**:
```bash
# Check library path
echo $LD_LIBRARY_PATH

# Add SDK lib directory
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk

# Or set in CMake RPATH (recommended)
```

### Issue: "version `Qt_5.15' not found"

**Cause**: System Qt5 conflicting with SDK Qt5.

**Solution**:
1. Remove system Qt5 from path
2. Ensure SDK Qt5 libraries are found first
3. Set RPATH correctly in CMake

### Issue: Missing symlinks

**Solution**:
```bash
cd lib/zoom_video_sdk
for lib in libQt5*.so.5; do ln -sf $lib ${lib%.5}; done
```
````

</details>
