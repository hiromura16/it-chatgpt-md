# コンタクトセンター

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/SKILL.md`

## 定義情報

- 登録名　`build-zoom-contact-center-app`
- 用途　「Zoomコンタクトセンターの参考技術。アプリ、ウェブ、またはネイティブ統合を実行する際にコンタクトセンターワークフローにルーティングした後に使用します。エンゲージメントコンテキストとステート処理;キャンペーン;コールバック、バージョン・ドリフトトラブルシューティング」
呼び出しの例
  - 「コンタクトセンターSDK」
  - 「Zoomコンタクトセンター」
  - zccの
  - 「エンゲージメントコンテキスト」
  - 「エンゲージメントステータス」
  - 「カンパリン・スドク」
  - "スケジュールされたコールバック"
  - 「getengagementcontext」の一覧
  - 「onengagementstatuschange」のコンセプト
  - 「Zoomコンタクトセンターアプリ」


# /build-zoom-contact-center-app

アプリ、ウェブ、ネイティブモバイル表面を横断するZoomコンタクトセンターの統合の背景参照。

Zoomコンタクトセンターの実装ガイド:
- Zoomクライアントのコンタクトセンターアプリ(Zoom Apps SDKパス)
- ウェブチャンネル埋め込み ( chat/video/campaign )
- ネイティブモバイルSDK(Android/iOS)

公式の文書:
- https://developers.zoom.us/docs/contact-center/
- https://developers.zoom.us/docs/contact-center/web/sdk-reference/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html

## ルーティングガードレール

- ユーザーがZoom Contact Centerデスクトップクライアント内でアプリを構築している場合は、Zoom Apps SDKパスに滞在し、このスキルプラスを使用する `zoom-apps-sdk` .
- ユーザーがウェブサイト上でチャット/ビデオウィジェットを埋め込む場合、[web/SKILL.md](web/SKILL.ja.md)にルートします。
- ネイティブのAndroidやiOS SDKバイナリを統合している場合は、[android/SKILL.md](android/SKILL.ja.md)または[ios/SKILL.md](ios/SKILL.ja.md)にルートします。
- ユーザーがコンタクトセンターコールコントロールまたはキューAPIが必要な場合は、[../rest-api/SKILL.md](../rest-api/SKILL.ja.md)でチェーンをチェーンします。

## クイックリンク

詳細はこちら:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/forum-top-questions.md](references/forum-top-questions.md)
4. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
5. [references/samples-validation.md](references/samples-validation.md)
6. [references/environment-variables.md](references/environment-variables.md)
7. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
8. [RUNBOOK.md](RUNBOOK.md)

プラットフォームスキル:
- [android/SKILL.md](android/SKILL.ja.md)
- [ios/SKILL.md](ios/SKILL.ja.md)
- [web/SKILL.md](web/SKILL.ja.md)

## ドキュメント構造

``````text
contact-center/
├── SKILL.md(スキルムド)
├──RUNBOOK.md
├──コンセプト/
│ └──建築・ライフサイクル
├──シナリオ/
│ └──ハイレベル・シナリオ
├──参考文献/
│ ├── バージョンと互換性.md
│ ├── サンプル検証
│ └──環境変数.md
├──トラブルシューティング/
│ └── 共通ドリフト・ブレイクスモード
├──アンドロイド/
│ ├── SKILL.md
│ ├──コンセプト/スドク・ライフサイクル
│ ├──例/サービスパターン.md
│ ├──リファレンス/アンドロイドリファレンスマップ.md
│ └──トラブルシューティング/共通点
├── ios/
│ ├── SKILL.md
│ ├──コンセプト/スドク・ライフサイクル
│ ├──例/サービスパターン.md
│ ├── 参考/ios-reference-map.md
│ └──トラブルシューティング/共通点
└──Web/
    ├── SKILL.md(スキルムド)
    ├──コンセプト・ライフサイクル・アンド・エイベンツ
    ├──例/app-context-and-state.md
    ├──参考文献/web-reference-map.md
    └──トラブルシューティング/共通点
``````

## 共通のライフサイクルパターン

1. プラットフォームのコンテキストを初期化します。
2. チャンネル項目をビルドします。 ( `entryId` for chat/video/ZVA, `apiKey` スケジュールされたコールバックとキャンペーンフロー).
3. サービス/クライアントインスタンスを取得します。
4. ユーザインタラクションの前にリスナー/デリゲートを登録します。
5. 起動フロー(`fetchUI`、`startVideo`、またはWeb SDKのオープン/ショーパス)。
6. エンゲージメント状態の変更を処理する(`start`、`hold`、`resume`、`end`)、およびコンテキスト切り替え。
7. エンドフローとリリースリソース ( `endChat` / `endVideo` , `logout/logoff` , uninitialize/release).

## 高レベルシナリオ

- エージェントサイドパネルアプリでノートを1枚保存 `engagementId` コンテキスト切り替えを生き生きます。
- ウェブタグから起動したブラウザチャット/ビデオキャンペーン。
- ネイティブモバイルの顧客アプリ chat/video/scheduledコールバック
- キャンペーン主導のチャンネル選択(チャット、ZVA、ビデオ、スケジュールされたコールバック)。
- モバイルでビデオエンゲージメントを低下させるための再ジョイントフロー。
- ポストメッセージイベント契約でCRMソフトを埋め込むスマート。

詳しくは[scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)を参照してください。

## チェーン

- Auth と in-client アプリケーション ID: [../zoom-apps-sdk/SKILL.md](../zoom-apps-sdk/SKILL.ja.md) と [../oauth/SKILL.md](../oauth/SKILL.ja.md)
- コンタクトセンター REST ワークフロー: [../rest-api/SKILL.md](../rest-api/SKILL.ja.md)
- ウェブボイス/チャットチャンネルで参照: [../cobrowse-sdk/SKILL.md](../cobrowse-sdk/SKILL.ja.md)

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-contact-center-app
description: "Reference skill for Zoom Contact Center. Use after routing to a contact-center workflow when implementing app, web, or native integrations; engagement context and state handling; campaigns; callbacks; or version-drift troubleshooting."
triggers:
  - "contact center sdk"
  - "zoom contact center"
  - "zcc"
  - "engagement context"
  - "engagement status"
  - "campaign sdk"
  - "scheduled callback"
  - "getengagementcontext"
  - "onengagementstatuschange"
  - "zoom contact center app"
---

# /build-zoom-contact-center-app

Background reference for Zoom Contact Center integrations across app, web, and native mobile surfaces.

Implementation guidance for Zoom Contact Center across:
- Contact Center apps in the Zoom client (Zoom Apps SDK path)
- Web channel embeds (chat/video/campaign)
- Native mobile SDKs (Android/iOS)

Official docs:
- https://developers.zoom.us/docs/contact-center/
- https://developers.zoom.us/docs/contact-center/web/sdk-reference/
- https://marketplacefront.zoom.us/sdk/contact/android/index.html
- https://marketplacefront.zoom.us/sdk/contact/ios/index.html

## Routing Guardrail

- If the user is building an app inside the Zoom Contact Center desktop client, stay on the Zoom Apps SDK path and use this skill plus `zoom-apps-sdk`.
- If the user is embedding chat/video widgets on a website, route to [web/SKILL.md](web/SKILL.md).
- If the user is integrating native Android or iOS SDK binaries, route to [android/SKILL.md](android/SKILL.md) or [ios/SKILL.md](ios/SKILL.md).
- If the user needs Contact Center call-control or queue APIs, chain with [../rest-api/SKILL.md](../rest-api/SKILL.md).

## Quick Links

Start here:
1. [concepts/architecture-and-lifecycle.md](concepts/architecture-and-lifecycle.md)
2. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
3. [references/forum-top-questions.md](references/forum-top-questions.md)
4. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
5. [references/samples-validation.md](references/samples-validation.md)
6. [references/environment-variables.md](references/environment-variables.md)
7. [troubleshooting/common-drift-and-breaks.md](troubleshooting/common-drift-and-breaks.md)
8. [RUNBOOK.md](RUNBOOK.md)

Platform skills:
- [android/SKILL.md](android/SKILL.md)
- [ios/SKILL.md](ios/SKILL.md)
- [web/SKILL.md](web/SKILL.md)

## Documentation Structure

```
contact-center/
├── SKILL.md
├── RUNBOOK.md
├── concepts/
│   └── architecture-and-lifecycle.md
├── scenarios/
│   └── high-level-scenarios.md
├── references/
│   ├── versioning-and-compatibility.md
│   ├── samples-validation.md
│   └── environment-variables.md
├── troubleshooting/
│   └── common-drift-and-breaks.md
├── android/
│   ├── SKILL.md
│   ├── concepts/sdk-lifecycle.md
│   ├── examples/service-patterns.md
│   ├── references/android-reference-map.md
│   └── troubleshooting/common-issues.md
├── ios/
│   ├── SKILL.md
│   ├── concepts/sdk-lifecycle.md
│   ├── examples/service-patterns.md
│   ├── references/ios-reference-map.md
│   └── troubleshooting/common-issues.md
└── web/
    ├── SKILL.md
    ├── concepts/lifecycle-and-events.md
    ├── examples/app-context-and-state.md
    ├── references/web-reference-map.md
    └── troubleshooting/common-issues.md
```

## Common Lifecycle Pattern

1. Initialize platform context early.
2. Build a channel item (`entryId` for chat/video/ZVA, `apiKey` for scheduled callback and campaign flows).
3. Get service/client instance.
4. Register listeners/delegates before user interaction.
5. Start flow (`fetchUI`, `startVideo`, or web SDK open/show path).
6. Handle engagement state changes (`start`, `hold`, `resume`, `end`) and context switching.
7. End flow and release resources (`endChat`/`endVideo`, `logout/logoff`, uninitialize/release).

## High-Level Scenarios

- Agent side-panel app that stores notes per `engagementId` and survives context switching.
- Browser chat/video campaigns launched from web tags.
- Native mobile customer app for chat/video/scheduled callback.
- Campaign-driven channel selection (chat, ZVA, video, scheduled callback).
- Rejoin flow for dropped video engagements on mobile.
- Smart Embed CRM softphone with postMessage event contracts.

See [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md) for details.

## Chaining

- Auth and in-client app identity: [../zoom-apps-sdk/SKILL.md](../zoom-apps-sdk/SKILL.md) and [../oauth/SKILL.md](../oauth/SKILL.md)
- Contact Center REST workflows: [../rest-api/SKILL.md](../rest-api/SKILL.md)
- Cobrowse on web voice/chat channels: [../cobrowse-sdk/SKILL.md](../cobrowse-sdk/SKILL.md)

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
