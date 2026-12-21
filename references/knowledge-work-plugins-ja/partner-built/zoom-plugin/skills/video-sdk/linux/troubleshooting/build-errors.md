# 共通のビルドエラー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/build-errors.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/linux/troubleshooting/build-errors.md`

# 共通のビルドエラー

## CMake エラー

### エラー: "glib-2.0が見つからなかった"

``````text
sudo apt install -y libglib2.0-dev
``````

### エラー:「CMakeバージョンも古い」

``````text
# 最新CMakeをインストール
wget -O - https://apt.kitware.com/keys/kitware-archive-latest.asc | gpg --dearmor - | sudo tee /etc/apt/trusted.gpg.d/kitware.gpg
sudo apt-add-repository 'deb https://apt.kitware.com/ubuntu/ focal main'
sudo apt update
sudo apt install -y cmake
``````

## リンカエラー

### エラー: "CreateZoomVideoSDKObj' への未定義の参照

**原因** : libvideosdk.so をリンクしない

**解決方法**:
``````text
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk)
target_link_libraries(${PROJECT_NAME} videosdk)
``````

### エラー: Qt のシンボルを欠く

**解決方法** : Qt5ライブラリのリンク:
``````text
target_link_libraries(${PROJECT_NAME}
    videosdk
    Qt5Core Qt5Gui Qt5Network Qt5Qml Qt5Quick
)
``````

## Header エラーを含む

### エラー: " zoom_video_sdk_api.h : そのようなファイルやディレクトリはありません"

**解決方法**:
``````text
include_directories(
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/include/zoom_video_sdk
)
``````

### エラー: "helpers/zoom_video_sdk_*.h: そのようなファイルはありません"

**解決方法** : パスを両方含める:
``````text
include_directories(
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/include/zoom_video_sdk  # ヘルパー/相対的なものには
)
``````

## Runtime エラー

### エラー: "libvideosdk.so: 共有オブジェクトファイルを開くことができません"

**解決方法**:
``````text
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk
``````

または RPATH を置いて下さい:
``````text
set_target_properties(${PROJECT_NAME} PROPERTIES
    BUILD_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
    INSTALL_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
)
``````

## コンパイルエラー

### エラー:「ISO C++17」は、動的例外仕様を許可しません。

**解決方法** : SDKはC++17が必要です:
``````text
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
``````

### エラー: "pure virtual method" が呼び出される

**原因** : IZoomVideoSDKDelegate メソッドの実装を欠く。

**解決方法** : 全てデリゲート方式(空のスタブ)を実装する。

---

<details>
<summary>原文を開く</summary>

````text
# Common Build Errors

## CMake Errors

### Error: "Could not find glib-2.0"

```bash
sudo apt install -y libglib2.0-dev
```

### Error: "CMake version too old"

```bash
# Install latest CMake
wget -O - https://apt.kitware.com/keys/kitware-archive-latest.asc | gpg --dearmor - | sudo tee /etc/apt/trusted.gpg.d/kitware.gpg
sudo apt-add-repository 'deb https://apt.kitware.com/ubuntu/ focal main'
sudo apt update
sudo apt install -y cmake
```

## Linker Errors

### Error: "undefined reference to `CreateZoomVideoSDKObj'"

**Cause**: Not linking libvideosdk.so

**Solution**:
```cmake
link_directories(${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk)
target_link_libraries(${PROJECT_NAME} videosdk)
```

### Error: Missing Qt symbols

**Solution**: Link Qt5 libraries:
```cmake
target_link_libraries(${PROJECT_NAME}
    videosdk
    Qt5Core Qt5Gui Qt5Network Qt5Qml Qt5Quick
)
```

## Header Include Errors

### Error: "zoom_video_sdk_api.h: No such file or directory"

**Solution**:
```cmake
include_directories(
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/include/zoom_video_sdk
)
```

### Error: "helpers/zoom_video_sdk_*.h: No such file"

**Solution**: Include both paths:
```cmake
include_directories(
    ${CMAKE_SOURCE_DIR}/include
    ${CMAKE_SOURCE_DIR}/include/zoom_video_sdk  # For helpers/ relative includes
)
```

## Runtime Errors

### Error: "libvideosdk.so: cannot open shared object file"

**Solution**:
```bash
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/path/to/lib/zoom_video_sdk
```

Or set RPATH:
```cmake
set_target_properties(${PROJECT_NAME} PROPERTIES
    BUILD_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
    INSTALL_RPATH "${CMAKE_SOURCE_DIR}/lib/zoom_video_sdk"
)
```

## Compiler Errors

### Error: "ISO C++17 does not allow dynamic exception specifications"

**Solution**: SDK requires C++17:
```cmake
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
```

### Error: "pure virtual method called"

**Cause**: Missing IZoomVideoSDKDelegate method implementations.

**Solution**: Implement ALL delegate methods (even empty stubs).
````

</details>
