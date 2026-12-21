# 導入ガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/windows/references/deployment.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/windows/references/deployment.md`

# 導入ガイド

## 概要

ミーティングSDKアプリを解放または公開する際には、以下が必要になります。
1. SDKファイルを含めて `\bin`
2. 必要なMicrosoft VC++ランタイムライブラリを含める
3. 保護されたSDKファイルを再署名しない
4. アップグレードのクリーンアップコマンドを実行

---

## 必須 SDKファイル

**開発実績** からファイルを必要とする:
- `\lib` - リンクライブラリ
- `\h` - ヘッダーファイル
- `\bin` - 実行時間DLL

**Deployment/Release** のみ必要:
- `\bin` - 実行時間DLL(アプリのディレクトリにコピー)

---

## 保護されたファイル(再署名しない)

これらのファイル **再署名や新規のデジタル署名の追加はできません。** . これにより、原因は **エラー105035** と致命的なエラー:

``````text
CptControl.exe
CptHost.exe
CptInstall.exe
CptService.exe
CptShare.dll
zzhost.dll
zzplugin.dll
aomhost64.exe
``````

**解決方法** : ビルド/デプロイ中にコード署名プロセスでこれらのファイルをスキップします。

---

## Microsoft VC++ランタイムライブラリ

適切な Microsoft Visual C++ ランタイムライブラリをアプリに配布する必要があります。

### x64 建築(最も多く共通)

**削除** `bin/aomhost` ディレクトリは、DLL を SDK DLL と同じディレクトリにコピーします。

``````text
concrt140.dll
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
vcruntime140_1.dll
api-ms-win-core-console-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-console-l1-2-0.dll - リファレンスガイド
api-ms-win-core-datetime-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-debug-l1-1-0.dll の使い方
api-ms-win-core-errorhandling-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-file-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-file-l1-2-0.dll - リファレンスガイド
api-ms-win-core-file-l2-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-handle-l1-1-0.dll - ロードバンド
api-ms-win-core-heap-l1-1-0.dll - ルートを取得する »
api-ms-win-core-interlocked-l1-1-0.dll - リファレンスガイド
api-ms-win-core-libraryloader-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-localization-l1-2-0.dll - リファレンス・アーカイブ
api-ms-win-core-memory-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-namedpipe-l1-1-0.dll - リファレンス - ETAS
api-ms-win-core-processenvironment-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-processthreads-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-processthreads-l1-1-1.dll - リファレンスガイド
api-ms-win-core-profile-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-rtlサポート-l1-1-0.dll
api-ms-win-core-string-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-synch-l1-1-0.dll - リファレンス - ETAS
api-ms-win-core-synch-l1-2-0.dll - リファレンス - ETAS
api-ms-win-core-sysinfo-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-timezone-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-util-l1-1-0.dll - ロードキャスト - ロードキャスト - ロードバイク - ロードバイク - レース - ロードバイク - モトバイク - バイク -
api-ms-win-crt-conio-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-convert-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-environment-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-filesystem-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-crt-heap-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-locale-l1-1-0.dll - ルートを取得する »
api-ms-win-crt-math-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-multibyte-l1-1-0.dll - リファレンスガイド
api-ms-win-crt-private-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-process-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-runtime-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-stdio-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-string-l1-1-0.dll - リファレンス - ETAS
api-ms-win-crt-time-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-utility-l1-1-0.dll - 製造業向けの生産性向上ツール
ucrtbase.dll
``````

### x86 アーキテクチャ (32ビット)

これらのDLLをコピーして **両方とも** `bin` AND `bin/aomhost` ディレクトリ:

``````text
concrt140.dll
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
api-ms-win-core-console-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-console-l1-2-0.dll - リファレンスガイド
api-ms-win-core-datetime-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-debug-l1-1-0.dll の使い方
api-ms-win-core-errorhandling-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-file-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-file-l1-2-0.dll - リファレンスガイド
api-ms-win-core-file-l2-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-handle-l1-1-0.dll - ロードバンド
api-ms-win-core-heap-l1-1-0.dll - ルートを取得する »
api-ms-win-core-interlocked-l1-1-0.dll - リファレンスガイド
api-ms-win-core-libraryloader-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-localization-l1-2-0.dll - リファレンス・アーカイブ
api-ms-win-core-memory-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-namedpipe-l1-1-0.dll - リファレンス - ETAS
api-ms-win-core-processenvironment-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-processthreads-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-processthreads-l1-1-1.dll - リファレンスガイド
api-ms-win-core-profile-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-rtlサポート-l1-1-0.dll
api-ms-win-core-string-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-core-synch-l1-1-0.dll - リファレンス - ETAS
api-ms-win-core-synch-l1-2-0.dll - リファレンス - ETAS
api-ms-win-core-sysinfo-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-timezone-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-core-util-l1-1-0.dll - ロードキャスト - ロードキャスト - ロードバイク - ロードバイク - レース - ロードバイク - モトバイク - バイク -
api-ms-win-crt-conio-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-convert-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-environment-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-filesystem-l1-1-0.dll - リファレンス・アーカイブ
api-ms-win-crt-heap-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-locale-l1-1-0.dll - ルートを取得する »
api-ms-win-crt-math-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-multibyte-l1-1-0.dll - リファレンスガイド
api-ms-win-crt-private-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-process-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-runtime-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-stdio-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-string-l1-1-0.dll - リファレンス - ETAS
api-ms-win-crt-time-l1-1-0.dll - 製造業向けの生産性向上ツール
api-ms-win-crt-utility-l1-1-0.dll - 製造業向けの生産性向上ツール
ucrtbase.dll
API-MS-Win-core-xstate-l2-1-0.dll - ライセンス取得
``````

### ARM64 建築

**削除** とりあえず `bin/aomhost` ディレクトリは、これらの DLL をコピーします。

``````text
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_atomic_wait.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
concrt140.dll
``````

---

## アップグレードインストール

ユーザーがアプリの古いバージョンからアップグレードする場合、このコマンド**管理者権限で**を実行して、新しいバージョンをインストールします。

``````text
cptinstall.exe -uninstall
``````

これにより、古いパッケージを持っていたユーザーは、共有機能が正常に使用できることを確認します。

---

## ビジュアルスタジオプロジェクト構成

### 出力ディレクトリ
`bin` フォルダーに設定します。
- 構成プロパティ → 全般 → 出力ディレクトリ: `...\bin`

### ディレクトリーを含める
- 構成プロパティ → VC++ディレクトリ → ディレクトリーを含ま: `...\h`

### 図書館長所
- 構成プロパティ → VC++ ディレクトリ → ライブラリディレクトリ: `...\lib`

### リンカー出力
- リンガー → 一般 → 出力ファイル: ご希望の `.exe` 位置

### デバッグ情報(リリースビルド)
- C/C++ → デバッグ情報フォーマット: `None`

---

## 導入チェックリスト

- [ ] SDK DLLをコピーする `\bin` からアプリディレクトリへ
- [ ] 適切なVC++ランタイムDLLをアーキテクチャにコピーする
- [ ] x64/ARM64の場合:`bin/aomhost`ディレクトリを削除します
- [ ] x86の場合: 実行中のDLLをコピーして`bin`と`bin/aomhost`の両方にコピーします。
- [ ] コード署名から保護されたファイルを除外する
- [ ] インストールされていないクリーンマシンのテスト
- [ ] アップグレードプロセスに`cptinstall.exe -uninstall`を含める

---

## 一般的な展開の問題

### 「Missing DLL」エラー
**原因** : VC++ のランタイムライブラリは含まれていません
**修正方法** : 必要な実行時間DLLをアプリディレクトリにコピーする

### エラー105035
**原因** : 保護されたSDKファイルを再署名
**修正方法** : 署名しないでください `CptControl.exe` , `CptHost.exe` , `CptInstall.exe` , `CptService.exe` , `CptShare.dll` , `zzhost.dll` , `zzplugin.dll` , `aomhost64.exe`

### アップグレード後の機能を共有しない
**原因** : 旧CPTコンポーネントが登録済み
**修正方法** : 新規バージョンをインストールする前に、実行 `cptinstall.exe -uninstall`

### 開発者機械で動作するが、ターゲットにないアプリ
**原因** : VC++再配布可能を欠落させるターゲットマシン
**修正方法** : バンドルランタイムDLLまたはVC++ 2019再配布可能なインストールが必要です

---

## 代替:VC++再配布可能をインストール

DLL をバウンディングする代わりに、ユーザーは**Microsoft Visual C++ 2019の再配布**をインストールする必要があります。
- [VC++再配布可能をダウンロード](https://docs.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

しかし、DLL をバウンディングすると、より制御が得られるようになり、互換性が確保されます。

---

## 関連文書

- [エラーガイドを作成する](../troubleshooting/build-errors.md) - プロジェクト設定
- [よくある問題](../troubleshooting/common-issues.md) - エラー105035詳細
- [認証パターン](../examples/authentication-pattern.md) - 完全な作業コード

---

**更新履歴** : Zoomウィンドウ会議SDK v6.7.2.26830に基づく

---

<details>
<summary>原文を開く</summary>

````text
# Deployment Guide

## Overview

When releasing or publishing your Meeting SDK app, you need to:
1. Include SDK files from `\bin`
2. Include required Microsoft VC++ runtime libraries
3. NOT re-sign protected SDK files
4. Run cleanup command for upgrades

---

## Required SDK Files

**Development** requires files from:
- `\lib` - Link libraries
- `\h` - Header files
- `\bin` - Runtime DLLs

**Deployment/Release** only requires:
- `\bin` - Runtime DLLs (copy to your app's directory)

---

## Protected Files (DO NOT Re-sign)

These files **cannot be re-signed or have new digital signatures added**. Doing so causes **Error 105035** and fatal errors:

```
CptControl.exe
CptHost.exe
CptInstall.exe
CptService.exe
CptShare.dll
zzhost.dll
zzplugin.dll
aomhost64.exe
```

**Solution**: Skip these files in your code signing process during build/deployment.

---

## Microsoft VC++ Runtime Libraries

You must distribute the appropriate Microsoft Visual C++ runtime libraries with your app.

### x64 Architecture (Most Common)

**Remove** the `bin/aomhost` directory, then copy these DLLs to the same directory as SDK DLLs:

```
concrt140.dll
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
vcruntime140_1.dll
api-ms-win-core-console-l1-1-0.dll
api-ms-win-core-console-l1-2-0.dll
api-ms-win-core-datetime-l1-1-0.dll
api-ms-win-core-debug-l1-1-0.dll
api-ms-win-core-errorhandling-l1-1-0.dll
api-ms-win-core-file-l1-1-0.dll
api-ms-win-core-file-l1-2-0.dll
api-ms-win-core-file-l2-1-0.dll
api-ms-win-core-handle-l1-1-0.dll
api-ms-win-core-heap-l1-1-0.dll
api-ms-win-core-interlocked-l1-1-0.dll
api-ms-win-core-libraryloader-l1-1-0.dll
api-ms-win-core-localization-l1-2-0.dll
api-ms-win-core-memory-l1-1-0.dll
api-ms-win-core-namedpipe-l1-1-0.dll
api-ms-win-core-processenvironment-l1-1-0.dll
api-ms-win-core-processthreads-l1-1-0.dll
api-ms-win-core-processthreads-l1-1-1.dll
api-ms-win-core-profile-l1-1-0.dll
api-ms-win-core-rtlsupport-l1-1-0.dll
api-ms-win-core-string-l1-1-0.dll
api-ms-win-core-synch-l1-1-0.dll
api-ms-win-core-synch-l1-2-0.dll
api-ms-win-core-sysinfo-l1-1-0.dll
api-ms-win-core-timezone-l1-1-0.dll
api-ms-win-core-util-l1-1-0.dll
api-ms-win-crt-conio-l1-1-0.dll
api-ms-win-crt-convert-l1-1-0.dll
api-ms-win-crt-environment-l1-1-0.dll
api-ms-win-crt-filesystem-l1-1-0.dll
api-ms-win-crt-heap-l1-1-0.dll
api-ms-win-crt-locale-l1-1-0.dll
api-ms-win-crt-math-l1-1-0.dll
api-ms-win-crt-multibyte-l1-1-0.dll
api-ms-win-crt-private-l1-1-0.dll
api-ms-win-crt-process-l1-1-0.dll
api-ms-win-crt-runtime-l1-1-0.dll
api-ms-win-crt-stdio-l1-1-0.dll
api-ms-win-crt-string-l1-1-0.dll
api-ms-win-crt-time-l1-1-0.dll
api-ms-win-crt-utility-l1-1-0.dll
ucrtbase.dll
```

### x86 Architecture (32-bit)

Copy these DLLs to **both** `bin` AND `bin/aomhost` directories:

```
concrt140.dll
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
api-ms-win-core-console-l1-1-0.dll
api-ms-win-core-console-l1-2-0.dll
api-ms-win-core-datetime-l1-1-0.dll
api-ms-win-core-debug-l1-1-0.dll
api-ms-win-core-errorhandling-l1-1-0.dll
api-ms-win-core-file-l1-1-0.dll
api-ms-win-core-file-l1-2-0.dll
api-ms-win-core-file-l2-1-0.dll
api-ms-win-core-handle-l1-1-0.dll
api-ms-win-core-heap-l1-1-0.dll
api-ms-win-core-interlocked-l1-1-0.dll
api-ms-win-core-libraryloader-l1-1-0.dll
api-ms-win-core-localization-l1-2-0.dll
api-ms-win-core-memory-l1-1-0.dll
api-ms-win-core-namedpipe-l1-1-0.dll
api-ms-win-core-processenvironment-l1-1-0.dll
api-ms-win-core-processthreads-l1-1-0.dll
api-ms-win-core-processthreads-l1-1-1.dll
api-ms-win-core-profile-l1-1-0.dll
api-ms-win-core-rtlsupport-l1-1-0.dll
api-ms-win-core-string-l1-1-0.dll
api-ms-win-core-synch-l1-1-0.dll
api-ms-win-core-synch-l1-2-0.dll
api-ms-win-core-sysinfo-l1-1-0.dll
api-ms-win-core-timezone-l1-1-0.dll
api-ms-win-core-util-l1-1-0.dll
api-ms-win-crt-conio-l1-1-0.dll
api-ms-win-crt-convert-l1-1-0.dll
api-ms-win-crt-environment-l1-1-0.dll
api-ms-win-crt-filesystem-l1-1-0.dll
api-ms-win-crt-heap-l1-1-0.dll
api-ms-win-crt-locale-l1-1-0.dll
api-ms-win-crt-math-l1-1-0.dll
api-ms-win-crt-multibyte-l1-1-0.dll
api-ms-win-crt-private-l1-1-0.dll
api-ms-win-crt-process-l1-1-0.dll
api-ms-win-crt-runtime-l1-1-0.dll
api-ms-win-crt-stdio-l1-1-0.dll
api-ms-win-crt-string-l1-1-0.dll
api-ms-win-crt-time-l1-1-0.dll
api-ms-win-crt-utility-l1-1-0.dll
ucrtbase.dll
API-MS-Win-core-xstate-l2-1-0.dll
```

### ARM64 Architecture

**Remove** the `bin/aomhost` directory, then copy these DLLs:

```
msvcp140.dll
msvcp140_1.dll
msvcp140_2.dll
msvcp140_atomic_wait.dll
msvcp140_codecvt_ids.dll
vccorlib140.dll
vcruntime140.dll
concrt140.dll
```

---

## Upgrade Installation

When users upgrade from an older version of your app, run this command **with administrator privileges** before installing the new version:

```cmd
cptinstall.exe -uninstall
```

This ensures users who had an older package can use the share function normally.

---

## Visual Studio Project Configuration

### Output Directory
Set to the `bin` folder:
- Configuration Properties → General → Output Directory: `...\bin`

### Include Directories
- Configuration Properties → VC++ Directories → Include Directories: `...\h`

### Library Directories
- Configuration Properties → VC++ Directories → Library Directories: `...\lib`

### Linker Output
- Linker → General → Output File: Your desired `.exe` location

### Debug Information (Release builds)
- C/C++ → Debug Information Format: `None`

---

## Deployment Checklist

- [ ] Copy SDK DLLs from `\bin` to app directory
- [ ] Copy appropriate VC++ runtime DLLs for your architecture
- [ ] For x64/ARM64: Remove `bin/aomhost` directory
- [ ] For x86: Copy runtime DLLs to both `bin` and `bin/aomhost`
- [ ] Exclude protected files from code signing
- [ ] Test on clean machine without Visual Studio installed
- [ ] Include `cptinstall.exe -uninstall` in upgrade process

---

## Common Deployment Issues

### "Missing DLL" errors
**Cause**: VC++ runtime libraries not included
**Fix**: Copy all required runtime DLLs to app directory

### Error 105035
**Cause**: Re-signed protected SDK files
**Fix**: Don't sign `CptControl.exe`, `CptHost.exe`, `CptInstall.exe`, `CptService.exe`, `CptShare.dll`, `zzhost.dll`, `zzplugin.dll`, `aomhost64.exe`

### Share function not working after upgrade
**Cause**: Old CPT components still registered
**Fix**: Run `cptinstall.exe -uninstall` before installing new version

### App works on dev machine but not on target
**Cause**: Target machine missing VC++ redistributable
**Fix**: Either bundle runtime DLLs or require VC++ 2019 Redistributable installation

---

## Alternative: Install VC++ Redistributable

Instead of bundling DLLs, you can require users to install the **Microsoft Visual C++ 2019 Redistributable**:
- [Download VC++ Redistributable](https://docs.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)

However, bundling the DLLs gives you more control and ensures compatibility.

---

## Related Documentation

- [Build Errors Guide](../troubleshooting/build-errors.md) - Project setup
- [Common Issues](../troubleshooting/common-issues.md) - Error 105035 details
- [Authentication Pattern](../examples/authentication-pattern.md) - Complete working code

---

**Last Updated**: Based on Zoom Windows Meeting SDK v6.7.2.26830
````

</details>
