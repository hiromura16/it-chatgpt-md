# SDK 建築パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/concepts/sdk-architecture-pattern.md`

# SDK 建築パターン

エレクトロン・ラッパーはサービス+コントローラー+でき事のコールバック モデルに続いて下さい。

## コアレイヤー

- `zoom_sdk` ブーツストラップ/ユースラッパー。
- 会議サービスファサード。
- 機能コントローラー(オーディオ、ビデオ、参加者、録音、共有、チャットなど)
- 設定サービス/コントローラ。
- オプションモジュール(データ、ウェビナー、AIコンパニオン、ホワイトボード、QA/polling)。

## 普遍的なパターン

1. サービス/コントローラーを入手する。
2. イベントコールバック(s)を登録します。
3. 呼び出した非同期アクション。
4. コールバック結果/エラーコードを処理します。

## 導入ガイダンス

- コールバックルーティングを1つの内部イベントバスに集中化します。
- 型付きラッパーメソッドをモジュールごとに使用して、呼び出し間違いを軽減します。
- 診断のためにSDKのリターン コードを一貫して記録して下さい。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern

Electron wrapper follows a service + controller + event callback model.

## Core layers

- `zoom_sdk` bootstrap/auth wrappers.
- Meeting service facade.
- Feature controllers (audio, video, participants, recording, share, chat, etc.).
- Settings service/controllers.
- Optional modules (raw data, webinar, AI companion, whiteboard, QA/polling).

## Universal pattern

1. Get service/controller.
2. Register event callback(s).
3. Invoke async action.
4. Handle callback result/error codes.

## Implementation guidance

- Centralize callback routing in one internal event bus.
- Use typed wrapper methods per module to reduce invocation mistakes.
- Log SDK return codes consistently for diagnostics.
````

</details>
