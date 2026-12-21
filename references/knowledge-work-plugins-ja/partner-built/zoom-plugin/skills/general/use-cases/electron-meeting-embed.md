# 電子会議の埋め込まれる

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/electron-meeting-embed.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/electron-meeting-embed.md`

# 電子会議の埋め込まれる

デスクトップ電子アプリケーション内で埋め込まれたZoom会議が必要な場合は、このフローを使用します。

## 使用する場面

- デスクトップアプリを電子で発送します。
- アプリワークフローでネイティブなミーティングコントロールが必要
- 基本的な結合/リーブ(録音、参加者、共有、生データ)を超えたモジュールを会議する必要があります。

## スキルチェーン

1. [meeting-sdk/electron](../../meeting-sdk/electron/SKILL.ja.md)
2. [zoom-oauth](../../oauth/SKILL.ja.md)

## 典型的な流れ

1. バックエンドサイン ショートライブSDK JWT
2. SDK を初期化し、認証する電子アプリです。
3. App は、ミーティングに参加/開始し、コントローラーをバインドします。
4. オプションの高度なモジュール(データを描画、ウェビナー、ホワイトボード)が必要に応じて有効になっています。
5. アプリの葉を離れ、明示的なSDKクリーンアップを実行します。

## 参考資料

- [電子会議SDKスキル](../../meeting-sdk/electron/SKILL.ja.md)
- [ライフサイクルワークフロー](../../meeting-sdk/electron/concepts/lifecycle-workflow.md)
- [予期しないと矛盾](../../meeting-sdk/electron/troubleshooting/deprecated-and-contradictions.md)

---

<details>
<summary>原文を開く</summary>

````text
# Electron Meeting Embed

Use this flow when you need Zoom meetings embedded inside a desktop Electron application.

## When to Use

- You ship a desktop app with Electron.
- You need native-like meeting controls in app workflows.
- You need meeting modules beyond basic join/leave (recording, participants, share, raw data).

## Skill Chain

1. [meeting-sdk/electron](../../meeting-sdk/electron/SKILL.md)
2. [zoom-oauth](../../oauth/SKILL.md)

## Typical Flow

1. Backend signs short-lived Meeting SDK JWT.
2. Electron app initializes SDK and authenticates.
3. App joins/starts meeting and binds controllers.
4. Optional advanced modules (raw data, webinar, whiteboard) are enabled as needed.
5. App leaves and performs explicit SDK cleanup.

## References

- [Electron Meeting SDK Skill](../../meeting-sdk/electron/SKILL.md)
- [Lifecycle Workflow](../../meeting-sdk/electron/concepts/lifecycle-workflow.md)
- [Deprecated and Contradictions](../../meeting-sdk/electron/troubleshooting/deprecated-and-contradictions.md)
````

</details>
