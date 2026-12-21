# セットアップガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/setup-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/setup-guide.md`

# セットアップガイド

このガイドは、統合構造に焦点を当てています。 ワンクリックインストールスクリプトではありません。

## 前提条件

- 選択したSDKパッケージと互換性のあるElectron + Nodeツールチェーン。
- Nodeアドオンコンパイル用のネイティブビルドツールチェーン。
- SDK JWT の署名のためのバックエンドエンドポイント。

## 最小限の設定チェックリスト

1. ミーティングSDK電子パッケージとネイティブアーティファクトを追加。
2. SDK の呼び出し用のワイヤプリロード/メインプロセス API
3. JWT世代のセキュアなバックエンドエンドポイントを実装
4. アプリレベルの追加 init/auth/join ライフサイクルハンドラ。
5. SDK コールバックやエラーコードの周りの構造化されたロギングを追加します。

## セキュリティベースライン

- SDK の秘密をクライアントから守ってください。
- 暗号化とアクセス制御で、任意の生データ輸送をゲートします。
- レンダラーとメインプロセス間ですべてのIPC境界を検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Setup Guide

This guide focuses on integration structure, not one-click install scripts.

## Prerequisites

- Electron + Node toolchain compatible with your chosen SDK package.
- Native build toolchain for Node addon compilation.
- Backend endpoint for SDK JWT signing.

## Minimal setup checklist

1. Add Meeting SDK Electron package and native artifacts.
2. Wire preload/main process APIs for SDK invocation.
3. Implement secure backend endpoint for JWT generation.
4. Add app-level init/auth/join lifecycle handlers.
5. Add structured logging around SDK callbacks and error codes.

## Security baseline

- Keep SDK secret off client.
- Gate any raw data transport with encryption and access controls.
- Validate all IPC boundaries between renderer and main process.
````

</details>
