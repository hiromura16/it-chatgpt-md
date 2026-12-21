# 共通事項

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/SKILL.md`

## 定義情報

- 登録名　`zoom-general`
- 用途　相互プロダクトZoomリファレンススキル。共有プラットフォームのガイダンス、アプリモデルの比較、認証コンテキスト、スコープ、市場調査、API-vs-MCPルーティングが必要な場合はワークフローがクリアな状態にある後に使用します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「Zoomインテグレーション」
  - 「はじめに」
  - 「Zoomスドク」
  - 「Zoomプラットフォーム」
  - 「Zoomアピ」をチョイス
  - 「Zoomスコープ」
  - 「マーケットプレイス」
  - 「クロスプロダクツ」
  - "apis 対 mcp"
  - "api 対 mcp"


# Zoom総合(クロスプロダクトスキル)

副産物Zoomに関する背景参照。ワークフロースキルを優先し、共有プラットフォームのガイダンスとルーティングの詳細にこのファイルを使用します。

## 複雑な開発者のクエリをルート化する方法 `zoom-general`

分類器およびチェーン層として `zoom-general` を使用して下さい:

1. クエリ内の製品信号を検出する
2. 第一次スキルを1つ選びます
3. auth、イベント、デプロイエッジの二次スキルを添付
4. 同じ自信と一致した2つのルートが一致するときだけ、一瞬の分裂を要求する

最小限の実装:

``````text
type SkillId =
  | 'zoom-general'
  | 'zoom-rest-api'
  | 'zoom-webhooks'
  | 'zoom-oauth'
  | 'zoom-meeting-sdk-web-component-view'
  | 'zoom-video-sdk'
  | 'zoom-mcp';

const hasAny = (q: string, words: string[]) => words.some((w) => q.includes(w));

function detectSignals(rawQuery: string) {
  const q = rawQuery.toLowerCase();
  return {
    meetingCustomUi: hasAny(q, ['zoom meeting', 'custom ui', 'component view', 'embed meeting']),
    customVideo: hasAny(q, ['video sdk', 'custom video session', 'peer-video-state-change']),
    restApi: hasAny(q, ['rest api', '/v2/', 'create meeting', 'list users', 's2s oauth']),
    webhooks: hasAny(q, ['webhook', 'x-zm-signature', 'event subscription', 'crc']),
    oauth: hasAny(q, ['oauth', 'pkce', 'token refresh', 'account_credentials']),
    mcp: hasAny(q, ['zoom mcp', 'agentic retrieval', 'tools/list', 'semantic meeting search']),
  };
}

function pickPrimarySkill(s: ReturnType<typeof detectSignals>): SkillId {
  if (s.meetingCustomUi) return 'zoom-meeting-sdk-web-component-view';
  if (s.mcp) return 'zoom-mcp';
  if (s.restApi) return 'zoom-rest-api';
  if (s.customVideo) return 'zoom-video-sdk';
  return 'zoom-general';
}

function buildChain(primary: SkillId, s: ReturnType<typeof detectSignals>): SkillId[] {
  const chain = [primary];
  if (s.oauth && !chain.includes('zoom-oauth')) chain.push('zoom-oauth');
  if (s.webhooks && !chain.includes('zoom-webhooks')) chain.push('zoom-webhooks');
  return chain;
}
``````

事例:

- `Create a meeting, configure webhooks, and handle OAuth token refresh` ->
  `zoom-rest-api -> zoom-oauth -> zoom-webhooks`
- `Build a custom video UI for a Zoom meeting on web` ->
  `zoom-meeting-sdk-web-component-view`

完全なTypeScriptの実装とハンドオフ契約のために、使用
[references/routing-implementation.md](references/routing-implementation.md).

## パスを選ぶ

| いう... | このスキルを使う |
|--------------|----------------|
| 実際のZoom会議でカスタムWeb UIを構築 | [zoom-meeting-sdk-web-component-view](../meeting-sdk/web/component-view/SKILL.ja.md) |
| 決定的な構築 automation/configuration/reporting 明示的な要求制御を使って | [zoom-rest-api](../rest-api/SKILL.ja.md) |
| イベント通知を受信(HTTPプッシュ) | [zoom-webhooks](../webhooks/SKILL.ja.md) |
| イベント通知を受け取る(WebSocket、低レイテンシ) | [zoom-websockets](../websockets/SKILL.ja.md) |
| アプリでZoom会議を埋め込む | [zoom-meeting-sdk](../meeting-sdk/SKILL.ja.md) |
| カスタムビデオ体験(Web、React Native、Flutter、Android、iOS、macOS、Unity、Linux) | [zoom-video-sdk](../video-sdk/SKILL.ja.md) |
| Zoomクライアント内で実行するアプリを構築 | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) |
| アップロードされたメディアを配信または保存したメディアをAIサービスScribeで配信 | [ニュースレター](../scribe/SKILL.ja.md) |
| 会議からのアクセスライブ audio/video/transcripts | [zoom-rtms](../rtms/SKILL.ja.md) |
| 協力的な閲覧を可能とする | [zoom-cobrowse-sdk](../cobrowse-sdk/SKILL.ja.md) |
| コンタクトセンターアプリとチャネル統合の構築 | [contact-center](../contact-center/SKILL.ja.md) |
| バーチャルエージェントのWeb/モバイルチャットボット体験をビルドする | [virtual-agent](../virtual-agent/SKILL.ja.md) |
| Zoom電話の統合(スマートエンベッド、電話API、webhooks、URIフロー)の構築 | [携帯電話](../phone/SKILL.ja.md) |
| チームチャットアプリと統合の構築 | [zoom-team-chat](../team-chat/SKILL.ja.md) |
| リベット(auth + webhooks + API)でサーバーサイドの統合を構築 | [rivet-sdk](../rivet-sdk/SKILL.ja.md) |
| 実行します browser/device/network プレッライト診断 参加前に | [probe-sdk](../probe-sdk/SKILL.ja.md) |
| Video SDK 用の事前ビルドされた UI コンポーネントを追加 | [zoom-ui-toolkit](../ui-toolkit/SKILL.ja.md) |
| OAuth認証(全ての付与タイプ)を実施 | [zoom-oauth](../oauth/SKILL.ja.md) |
| Zoomデータ上にAI主導のツールワークフロー(AI Companion/agents)を構築 | [zoom-mcp](../zoom-mcp/SKILL.ja.md) |
| ZoomホワイトボードMCPを上回るAI主導のホワイトボードワークフローを構築 | [zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.ja.md) |
| 安定した API コア + AI ツール層でエンタープライズ AI システムを構築 | [zoom-rest-api](../rest-api/SKILL.ja.md) + [zoom-mcp](../zoom-mcp/SKILL.ja.md) |

## 計画チェックポイント:リベットSDK(オプション)

ユーザがサーバ側の統合を計画し始めて、auth + webhooks + API 呼び出しを組み合わせるとき、まずこれを尋ねます。

- `Rivet SDKは、Zoomの認証処理、Webhook受信、型付きAPIラッパーをまとめたNode.jsフレームワークです。`
- `Rivet SDKでひな型を素早く作りますか。それともRivetを使わずOAuthとRESTを直接実装しますか。`

回答後のルーティング:

- ユーザーがリベットを選択した場合:チェーン `rivet-sdk` + `oauth` + `rest-api` .
- ユーザーがリベットを解除する場合:チェーン`oauth`+`rest-api`(+ `webhooks`または必要に応じて製品スキル)。

### SDK と REST ルーティング マトリックス (ハードストップ)

| ユーザーインテント | 正しいパス | ルートを行わない |
|-------------|--------------|-----------------|
| アプリUIでZoom会議を埋め込む | `zoom-meeting-sdk` | REST-only `join_url` フロー |
| 実際のZoom会議用のカスタムWeb UIの構築 | `zoom-meeting-sdk-web-component-view` | `zoom-video-sdk` |
| カスタムビデオUI /セッションアプリの構築 | `zoom-video-sdk` | SDK または REST ミーティングリンク |
| ブラウザの参加リンク/ミーティングリソースの管理 | `zoom-rest-api` | ミーティングSDKの実装 |

ルーティングガードレール:
- SDK の組み込み/join 動作を要求する場合、SDK パスに滞在します。
- プロンプトが**会議**プラス**カスタムUI /ビデオ/レイアウト/埋め込み**と言う場合、`zoom-meeting-sdk-web-component-view`を好む。
- Zoom会議ではなく、カスタムセッション製品を構築する場合にのみ`zoom-video-sdk`を使用します。
- ユーザーが明示的に混合アーキテクチャを要求しない限り、リソース管理、レポート、またはリンク配布用のRESTパスのみを使用します。
- 実行可能な分類/チェーンロジックとエラー処理については、[references/routing-implementation.md](references/routing-implementation.md)を参照してください。

### API と MCP ルーティング マトリックス (ハードストップ)

| ユーザーインテント | 正しいパス | おすすめの理由 |
|-------------|--------------|-----|
| 決定的なバックエンドの自動化、アカウント/ユーザー構成、レポート、スケジュールされたジョブ | `zoom-rest-api` | 明示的な要求/応答制御と反復可能な動作 |
| AIエージェントは、ツールを動的に選択し、クロスプラットフォームのAIツールの相互運用性 | `zoom-mcp` | MCP は、動的ツールの検出とエージェントのワークフローに最適 |
| エンタープライズAIアーキテクチャ(安定コア+適応型AIレイヤー) | `zoom-rest-api + zoom-mcp` | API は、コアシステムアクションを実行します。MCP は、硬化した AI ツール/コンテキストを調べます |

ルーティングガードレール:
- MCP 専用のルーティングで、決定的なバックエンド API を交換しないでください。
- タスクがAIエージェントツールのオーケストレーションであるときに、REST-firstルーティングを強制しないでください。
- ユーザが安定したオートメーションとAI主導のやり取りの両方を必要とするときに、ハイブリッドルーティングを優先します。
- MCP リモートサーバは、ストリーム可能な HTTP/SSE 上で動作します。このパスを使用して、対象のクライアント/エージェントが MCP トランスポートをサポート (例えば Claude または VS コード)。
- 特定のテナントカスタムMCPエンドポイントのプロビジョニングを設計しないでください。ZoomMCPエンドポイントはインスタンス/クラスターレベルで共有されます。
- 出典 https://developers.zoom.us/docs/mcp/library/resources/apis-vs-mcp/

### 適性決断(ルーティング前のマスク)

プロンプトが同じ自信を持つ API と MCP パスにマッチすると、実行前に 1 つの短い分裂を要求します。

- `決められた処理を行うREST APIの自動化、AIエージェント向けMCPツール、両者の併用のどれを希望しますか。`

以下のようにルートします。
- REST 回答 → `zoom-rest-api`
- MCP 回答 → `zoom-mcp`
- ハイブリッド回答 → `zoom-rest-api + zoom-mcp`

### MCP の可用性とトポロジーノート

- Zoomホスト型MCPアクセスが進化しています。 ドキュメントは、Zoomが製品スコープ型のMCPサーバー(例会議、チームチャット、ホワイトボード)を公開するモデルを示しています。
- 親MCPのエントリーポイントとして `zoom-mcp` を使用してください。
- [zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.ja.md) にホワイトボード固有の MCP リクエストをルートします。
- 要求が製品固有のMCPカバレッジが存在する場合、そのMCP製品表面へのルートは最初に行われます。それ以外の場合は、REST/SDKのスキルを使用して決定的な実装を行います。

### Webhooks と WebSockets

イベント通知を受け取るが、それぞれ異なる。

| ビジョン | ウェビオク | zoom-websockets |
|--------|---------------|-----------------|
| 接続方法 | エンドポイントに HTTP POST を | 持続的なWebSocket |
| レイテンシー | より高く | ダウンロー |
| セキュリティ | 公共のエンドポイントが必要 | 露出したエンドポイントなし |
| 設定 | シンプル | より複雑な |
| 最安値 | ほとんどのユースケース | リアルタイム、セキュリティに敏感 |

## 一般的な使用事例

| ユースケース | 説明 | 必要なスキル |
|----------|-------------|---------------|
| [会議+ Webhooks + OAuthが更新](references/meeting-webhooks-oauth-refresh-orchestration.md) | ミーティングを作成、リアルタイムの更新を処理し、OAuthトークンを1つの設計で安全に更新 | [zoom-rest-api](../rest-api/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) + [zoom-webhooks](../webhooks/SKILL.ja.md) |
| [スクライブのトランスクリプションパイプライン](use-cases/scribe-transcription-pipeline.md) | アップロードしたファイルやS3アーカイブをAIサービススクライブと高速モードまたはバッチジョブで記述する | [ニュースレター](../scribe/SKILL.ja.md) + オプション [zoom-rest-api](../rest-api/SKILL.ja.md) + オプション [zoom-webhooks](../webhooks/SKILL.ja.md) |
| [API と MCP のルーティング](use-cases/apis-vs-mcp-routing.md) | 決定するZoom API、AI主導のMCP、またはハイブリッド設計のルート | [zoom-rest-api](../rest-api/SKILL.ja.md) および/または [zoom-mcp](../zoom-mcp/SKILL.ja.md) |
| [カスタムミーティングUI(Web)](use-cases/custom-meeting-ui-web.md) | Meeting SDK Component View を使用して Web アプリで実際のZoom会議用のカスタムビデオ UI を作成 | [zoom-meeting-sdk-web-component-view](../meeting-sdk/web/component-view/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [会議自動化](use-cases/meeting-automation.md) | スケジュール、更新、会議のプログラムを手動で削除する | [zoom-rest-api](../rest-api/SKILL.ja.md) |
| [会議ボット](use-cases/meeting-bots.md) | ミーティングに参加したボットをビルドする AI/transcription/recording | [meeting-sdk/linux](../meeting-sdk/linux/SKILL.ja.md) + [zoom-rest-api](../rest-api/SKILL.ja.md) + オプション [zoom-webhooks](../webhooks/SKILL.ja.md) |
| [大規模会議プラットフォーム](use-cases/high-volume-meeting-platform.md) | 会議作成とイベント処理を、レトリー、キュー、および調整で設計 | [zoom-rest-api](../rest-api/SKILL.ja.md) + [zoom-webhooks](../webhooks/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [記録と転写](use-cases/recording-transcription.md) | 録画をダウンロードし、トランスクリプトを入手 | [zoom-webhooks](../webhooks/SKILL.ja.md) + [zoom-rest-api](../rest-api/SKILL.ja.md) |
| [録画ダウンロードパイプライン](use-cases/recording-download-pipeline.md) | 自己記憶装置(S3、GCS等)への自動ダウンロード記録 | [zoom-webhooks](../webhooks/SKILL.ja.md) + [zoom-rest-api](../rest-api/SKILL.ja.md) |
| [リアルタイムメディアストリーム](use-cases/real-time-media-streams.md) | WebSocket 経由でライブオーディオ、ビデオ、トランスクリプトにアクセスする | [zoom-rtms](../rtms/SKILL.ja.md) + [zoom-webhooks](../webhooks/SKILL.ja.md) |
| [ミーティングアプリ](use-cases/in-meeting-apps.md) | Zoom会議内で実行するアプリの構築 | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [React ネイティブミーティングのエンベッド](use-cases/react-native-meeting-embed.md) | iOS/Android React ネイティブアプリへのミーティングを埋め込む | [zoom-meeting-sdk-react-native](../meeting-sdk/react-native/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [ネイティブミーティングSDKマルチプラットフォーム配信](use-cases/native-meeting-sdk-multi-platform.md) | アンドロイド、iOS、macOS、および非現実のミーティングSDKを1つのauth/version戦略で統合 | [zoom-meeting-sdk](../meeting-sdk/SKILL.ja.md) + プラットフォームスキル |
| [ネイティブビデオSDKマルチプラットフォーム配信](use-cases/native-video-sdk-multi-platform.md) | アンドロイド、iOS、macOS、Unity Video SDK の実装を 1 つの auth/version 戦略で一元化 | [zoom-video-sdk](../video-sdk/SKILL.ja.md) + プラットフォームスキル |
| [電子会議の埋め込まれる](use-cases/electron-meeting-embed.md) | デスクトップ電子アプリへのミーティングを埋め込む | [zoom-meeting-sdk-electron](../meeting-sdk/electron/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [フラッタビデオセッション](use-cases/flutter-video-sessions.md) | Flutter でカスタムモバイルビデオセッションを作成 | [zoom-video-sdk-flutter](../video-sdk/flutter/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [React ネイティブビデオセッション](use-cases/react-native-video-sessions.md) | React Native でカスタムモバイルビデオセッションを作成 | [zoom-video-sdk-react-native](../video-sdk/react-native/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [没入型体験](use-cases/immersive-experiences.md) | レイヤー API によるカスタムビデオレイアウト | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) |
| [コラボレーションアプリ](use-cases/collaborative-apps.md) | 会議でリアルタイム共有状態 | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) |
| [コンタクトセンターアプリのライフサイクルとコンテキスト切り替え](use-cases/contact-center-app-lifecycle-and-context-switching.md) | エンゲージメントイベントやマルチエンゲージメント状態を処理するコンタクトセンターアプリの構築 | [contact-center](../contact-center/SKILL.ja.md) + [zoom-apps-sdk](../zoom-apps-sdk/SKILL.ja.md) |
| [バーチャルエージェントキャンペーン Webとモバイル Wrapper](use-cases/virtual-agent-campaign-web-mobile-wrapper.md) | ウェブとネイティブモバイルラッパーを横断してキャンペーン主導のボットフローを1つ提供 | [virtual-agent](../virtual-agent/SKILL.ja.md) + [contact-center](../contact-center/SKILL.ja.md) |
| [バーチャルエージェントの知識ベース同期パイプライン](use-cases/virtual-agent-knowledge-base-sync-pipeline.md) | 外部の知識コンテンツを Web 同期またはカスタム API コネクタを使用してZoom仮想エージェントに同期 | [virtual-agent](../virtual-agent/SKILL.ja.md) + [zoom-rest-api](../rest-api/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) |
| [Zoom電話スマートエンベッドCRMの統合](use-cases/zoom-phone-smart-embed-crm.md) | ビルドCRMダイアルとスマートエンベッドプラス電話APIを使用してログフローをダイヤルし、呼び出します | [携帯電話](../phone/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) + [zoom-webhooks](../webhooks/SKILL.ja.md) |
| [リベットイベント駆動APIオーケスト](use-cases/rivet-event-driven-api-orchestrator.md) | Rivet モジュール クライアントによる webhooks と API のアクションを組み合わせる Node.js バックエンドの構築 | [rivet-sdk](../rivet-sdk/SKILL.ja.md) + [zoom-oauth](../oauth/SKILL.ja.md) + [zoom-rest-api](../rest-api/SKILL.ja.md) |
| [プローブSDKのプリペイティゲート](use-cases/probe-sdk-preflight-readiness-gate.md) | SDK またはビデオ SDK の参加前に browser/device/network 診断および信頼性ポリシーを追加 | [probe-sdk](../probe-sdk/SKILL.ja.md) + [zoom-meeting-sdk](../meeting-sdk/SKILL.ja.md) または [zoom-video-sdk](../video-sdk/SKILL.ja.md) |

## 完全使用率指数

- [API と MCP のルーティング](use-cases/apis-vs-mcp-routing.md) : 公式Zoom基準でAPI専用、MCP専用、ハイブリッドルーティングを選択
- [AI のコンパニオンの統合](use-cases/ai-companion-integration.md) : ZoomAIのコンパニオン機能をアプリワークフローに接続します。
- [AIの統合](use-cases/ai-integration.md) : Zoomデータ面を用いたサスパライズ、転写、アシスタントロジックを追加
- [バックエンドオートメーション(S2S OAuth)](use-cases/backend-automation-s2s-oauth.md) : サーバ側ジョブをアカウントレベルの OAuth 認証情報で実行します。
- [コラボレーションアプリ](use-cases/collaborative-apps.md) : 共有アプリの状態とインタラクションを組み込む。
- [コンタクトセンターの統合](use-cases/contact-center-integration.md) : Zoomコンタクトセンター信号を外部システムに接続します。
- [コンタクトセンターアプリのライフサイクルとコンテキスト切り替え](use-cases/contact-center-app-lifecycle-and-context-switching.md) : コンタクトセンターアプリでイベント主導のエンゲージメント状態と安全なコンテキスト切り替えを実行します。
- [バーチャルエージェントキャンペーン Webとモバイル Wrapper](use-cases/virtual-agent-campaign-web-mobile-wrapper.md) : キャンペーンベースのバーチャルエージェントチャットをウェブサイトとAndroid/iOS WebView のラッパーに展開します。
- [バーチャルエージェントの知識ベース同期パイプライン](use-cases/virtual-agent-knowledge-base-sync-pipeline.md) : ナレッジベースのインジェクションをWeb同期戦略やカスタムAPIコネクタで自動化します。
- [Zoom電話スマートエンベッドCRMの統合](use-cases/zoom-phone-smart-embed-crm.md) : スマートエンベッドイベント、電話API、CRMワークフローをマイグレーションセーフなデータ処理と統合します。
- [リベットイベント駆動APIオーケスト](use-cases/rivet-event-driven-api-orchestrator.md) : Node.js バックエンドをビルドし、Webhook の処理と API のオーケストレーションをリベットで組み合わせます。
- [プローブSDKのプリペイティゲート](use-cases/probe-sdk-preflight-readiness-gate.md) : 会議やビデオセッションワークフローを起動する前に、 browser/device/network 診断を実行します。
- [カスタムビデオ](use-cases/custom-video.md) : カスタムセッションUXの映像SDKと関連コンポーネント間で決定
- [カスタムミーティングUI(Web)](use-cases/custom-meeting-ui-web.md) : ミーティングSDKコンポーネントビューを使用して、実際のZoom会議の周りのカスタムUIを使用できます。
- [スクライブのトランスクリプションパイプライン](use-cases/scribe-transcription-pipeline.md) : オンデマンドファイル転写とバッチアーカイブ処理のAIサービスScribeを利用します。
- [ビデオSDKは、独自のストレージを保有](use-cases/video-sdk-bring-your-own-storage.md) : 独自のS3バケットに直接書き込むために、ビデオSDKクラウド録画を設定。
- [カスタマーサポートの共同閲覧](use-cases/customer-support-cobrowsing.md) : 顧客エージェントの共同閲覧支援フローを実装
- [埋め込まれた会議](use-cases/embed-meetings.md) : アプリにZoom会議体験を組み込む
- [フォーム完成アシスタント](use-cases/form-completion-assistant.md) : フォーム充填と完了支援のためのガイドフローの構築
- [HDのビデオ決断](use-cases/hd-video-resolution.md) : 高精細映像の要求を有効かつトラブルシューティングします。
- [大規模会議プラットフォーム](use-cases/high-volume-meeting-platform.md) : 分散型ミーティング作成とイベント処理をコンクリートフォールバックパターンで構築する。
- [没入型体験](use-cases/immersive-experiences.md) : ZoomアプリレイヤーAPIを使用して、カスタムのミーティングビジュアルに使用できます。
- [ミーティングアプリ](use-cases/in-meeting-apps.md) : ミーティングとウェビナーのコンテキスト内で直接実行するZoomアプリを構築します。
- [マーケットプレイス出版](use-cases/marketplace-publishing.md) : マーケットプレイスレビューを通じてZoomアプリを準備し、出荷します。
- [会議自動化](use-cases/meeting-automation.md) : 会議の作成、更新、管理
- [会議ボット](use-cases/meeting-bots.md) : ミーティングの参加、キャプチャ、リアルタイム解析用のボットを構築します。
- [ネイティブミーティングSDKマルチプラットフォーム配信](use-cases/native-meeting-sdk-multi-platform.md) : Android、iOS、macOS、Unreal Meeting SDK の配信を共有auth とバージョン管理で標準化します。
- [ネイティブビデオSDKマルチプラットフォーム配信](use-cases/native-video-sdk-multi-platform.md) : Android、iOS、macOS、Unity Video SDK の配信を標準化し、共有auth とバージョン管理を行います。
- [イベントとのミーティングの詳細](use-cases/meeting-details-with-events.md) : REST retrieval と webhook イベントストリームを組み合わせます。
- [分数計算](use-cases/minutes-calculation.md) : 会議/セッション間での計算と分数のメトリック。
- [ビルド済みビデオUI](use-cases/prebuilt-video-ui.md) : UI Toolkit を使用して、ビデオ SDK ベースの UI の配信を高速化
- [QSSモニタリング](use-cases/qss-monitoring.md) : Zoom品質統計と性能指標を監視します。
- [未加工録音](use-cases/raw-recording.md) : レコードのカスタム化とパイプライン処理のための生のストリームをキャプチャします。
- [電子会議の埋め込まれる](use-cases/electron-meeting-embed.md) : 電子デスクトップアプリケーションで会議を埋め込む。
- [フラッタビデオセッション](use-cases/flutter-video-sessions.md) : Flutter モバイルアプリでビデオ SDK セッションを作成
- [React ネイティブミーティングのエンベッド](use-cases/react-native-meeting-embed.md): ミーティングSDKをReact Nativeアプリに組み込む
- [React ネイティブビデオセッション](use-cases/react-native-video-sessions.md) : React Native でカスタムビデオセッションを作成
- [リアルタイムメディアストリーム](use-cases/real-time-media-streams.md) : RTMS を介してライブメディア/トランスクリプトストリームを消費します。
- [録画ダウンロードパイプライン](use-cases/recording-download-pipeline.md) : 記録検索と保存パイプラインを自動化します。
- [記録と転写](use-cases/recording-transcription.md) : 録画とトランスクリプトのワークフローを管理します。
- [ミーティングとイベントの購読](use-cases/retrieve-meeting-and-subscribe-events.md) : イベントサブスクリプションでRESTミーティングフェッチに参加してください。
- [SaaSアプリ OAuth 統合](use-cases/saas-app-oauth-integration.md) : 複数のテナントSaaSアプリでユーザーレベルのOAuthを実行します。
- [SDKのサイズ最適化](use-cases/sdk-size-optimization.md) : SDKベースのアプリのバンドル/ランタイムフットプリントを削減
- [SDK WrapperとGUIの特長](use-cases/sdk-wrappers-gui.md) : SDK の周辺で、ラッパーパターンとGUIフレームワークの評価
- [チームチャットLMボット](use-cases/team-chat-llm-bot.md) : LLM の応答でチームチャットボットを構築します。
- [試験・開発](use-cases/testing-development.md) : ローカルテストパターン、モック、安全な開発ループ
- [トークンとスコープのトラブルシューティング](use-cases/token-and-scope-troubleshooting.md) : OAuthスコープとトークンの不一致の問題のデバッグ
- [トランスクリプションボット(Linux)](use-cases/transcription-bot-linux.md) : ライブトランスクリプションのワーClaude用のLinuxミーティングボットを実行します。
- [利用報告と分析](use-cases/usage-reporting-analytics.md) : 利用状況・報告データを収集・分析する
- [ユーザとミーティングの作成](use-cases/user-and-meeting-creation.md) : 暫定ユーザとスケジュール会議を1つのフローで行います。
- [Web SDK の埋め込み](use-cases/web-sdk-embedding.md) : ブラウザベースのWebアプリで会議体験を組み込む
- [Server-to-Server OAuth と Webhooks](use-cases/server-to-server-oauth-with-webhooks.md) : オンデマンド処理で、アカウント OAuth を組み合わせる。
- [会議リンクとエミブディング](use-cases/meeting-links-vs-embedding.md) : 間から選ぶ `join_url` 配布とSDKの埋め込み。
- [エンタープライズアプリの展開](use-cases/enterprise-app-deployment.md) : エンタープライズスケールでZoomの統合を展開、管理、運用

## 前提条件

1. Zoomアカウント(プロ、ビジネス、またはエンタープライズ)
2. アプリ作成 [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
3. OAuth 認証情報(クライアント ID とシークレット)

## 参考資料

- [既知の制限とキルク](references/known-limitations.md)

## 最初の手順

1. 行き方 [マーケットプレイス.zoom.us](https://marketplace.zoom.us/)
2. クリック **開発** → **アプリのビルド**
3. アプリの種類([references/app-types.md](references/app-types.md)参照)
4. OAuth とスコープの設定
5. 認証情報をアプリケーションにコピーする

## 詳細な参照

- [references/authentication.md](references/authentication.md) - OAuth 2.0、S2S OAuth、JWT パターン
- [references/app-types.md](references/app-types.md) - アプリの種類に関する決定ガイド
- [references/scopes.md](references/scopes.md) - OAuth スコープ参照
- [references/marketplace.md](references/marketplace.md) - マーケットプレイスポータルナビゲーション
- [references/query-routing-playbook.md](references/query-routing-playbook.md) - 適切な専門スキルに複雑なクエリをルート
- [references/interview-answer-routing.md](references/interview-answer-routing.md) - Zoom・ジェラルルーティングのためのショートインタビュー対応パターン
- [references/routing-implementation.md](references/routing-implementation.md) - コンクリート型スクリプトクエリ分類とスキルハンドオフ契約
- [references/automatic-skill-chaining-rest-webhooks.md](references/automatic-skill-chaining-rest-webhooks.md) - REST + Webhook チェーンワークフローの実行可能なプロセス
- [references/meeting-webhooks-oauth-refresh-orchestration.md](references/meeting-webhooks-oauth-refresh-orchestration.md) - 会議作成のためのコンクリート設計+ webhookの更新+ OAuthトークンのリフレッシュ
- [references/distributed-meeting-fallback-architecture.md](references/distributed-meeting-fallback-architecture.md) - 大量の分散アーキテクチャと、網膜、および再構成フォールバック
- [references/community-repos.md](references/community-repos.md) - 製品の公式Zoomサンプルリポジトリをキュレーション

## SDKメンテナンス

- [references/sdk-upgrade-guide.md](references/sdk-upgrade-guide.md) - バージョンポリシー、アップグレード手順
- [references/sdk-upgrade-workflow.md](references/sdk-upgrade-workflow.md) - 変更ログ + RSS, バージョン別再利用可能なアップグレードワークフロー
- [references/sdk-logs-troubleshooting.md](references/sdk-logs-troubleshooting.md) - SDK ログの収集

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/
- **マーケットプレイス**: https://marketplace.zoom.us/
- **開発者フォーラム**: https://devforum.zoom.us/

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-general
description: Cross-product Zoom reference skill. Use after the workflow is clear when you need shared platform guidance, app-model comparisons, authentication context, scopes, marketplace considerations, or API-vs-MCP routing.
user-invocable: false
triggers:
  - "zoom integration"
  - "getting started"
  - "which zoom sdk"
  - "zoom platform"
  - "choose zoom api"
  - "zoom scopes"
  - "marketplace"
  - "cross-product"
  - "apis vs mcp"
  - "api vs mcp"
---

# Zoom General (Cross-Product Skills)

Background reference for cross-product Zoom questions. Prefer the workflow skills first, then use this file for shared platform guidance and routing detail.

## How `zoom-general` Routes a Complex Developer Query

Use `zoom-general` as the classifier and chaining layer:

1. detect product signals in the query
2. pick one primary skill
3. attach secondary skills for auth, events, or deployment edges
4. ask one short clarifier only when two routes match with similar confidence

Minimal implementation:

```ts
type SkillId =
  | 'zoom-general'
  | 'zoom-rest-api'
  | 'zoom-webhooks'
  | 'zoom-oauth'
  | 'zoom-meeting-sdk-web-component-view'
  | 'zoom-video-sdk'
  | 'zoom-mcp';

const hasAny = (q: string, words: string[]) => words.some((w) => q.includes(w));

function detectSignals(rawQuery: string) {
  const q = rawQuery.toLowerCase();
  return {
    meetingCustomUi: hasAny(q, ['zoom meeting', 'custom ui', 'component view', 'embed meeting']),
    customVideo: hasAny(q, ['video sdk', 'custom video session', 'peer-video-state-change']),
    restApi: hasAny(q, ['rest api', '/v2/', 'create meeting', 'list users', 's2s oauth']),
    webhooks: hasAny(q, ['webhook', 'x-zm-signature', 'event subscription', 'crc']),
    oauth: hasAny(q, ['oauth', 'pkce', 'token refresh', 'account_credentials']),
    mcp: hasAny(q, ['zoom mcp', 'agentic retrieval', 'tools/list', 'semantic meeting search']),
  };
}

function pickPrimarySkill(s: ReturnType<typeof detectSignals>): SkillId {
  if (s.meetingCustomUi) return 'zoom-meeting-sdk-web-component-view';
  if (s.mcp) return 'zoom-mcp';
  if (s.restApi) return 'zoom-rest-api';
  if (s.customVideo) return 'zoom-video-sdk';
  return 'zoom-general';
}

function buildChain(primary: SkillId, s: ReturnType<typeof detectSignals>): SkillId[] {
  const chain = [primary];
  if (s.oauth && !chain.includes('zoom-oauth')) chain.push('zoom-oauth');
  if (s.webhooks && !chain.includes('zoom-webhooks')) chain.push('zoom-webhooks');
  return chain;
}
```

Example:

- `Create a meeting, configure webhooks, and handle OAuth token refresh` ->
  `zoom-rest-api -> zoom-oauth -> zoom-webhooks`
- `Build a custom video UI for a Zoom meeting on web` ->
  `zoom-meeting-sdk-web-component-view`

For the full TypeScript implementation and handoff contract, use
[references/routing-implementation.md](references/routing-implementation.md).

## Choose Your Path

| I want to... | Use this skill |
|--------------|----------------|
| Build a custom web UI around a real Zoom meeting | **[zoom-meeting-sdk-web-component-view](../meeting-sdk/web/component-view/SKILL.md)** |
| Build deterministic automation/configuration/reporting with explicit request control | **[zoom-rest-api](../rest-api/SKILL.md)** |
| Receive event notifications (HTTP push) | **[zoom-webhooks](../webhooks/SKILL.md)** |
| Receive event notifications (WebSocket, low-latency) | **[zoom-websockets](../websockets/SKILL.md)** |
| Embed Zoom meetings in my app | **[zoom-meeting-sdk](../meeting-sdk/SKILL.md)** |
| Build custom video experiences (Web, React Native, Flutter, Android, iOS, macOS, Unity, Linux) | **[zoom-video-sdk](../video-sdk/SKILL.md)** |
| Build an app that runs inside Zoom client | **[zoom-apps-sdk](../zoom-apps-sdk/SKILL.md)** |
| Transcribe uploaded or stored media with AI Services Scribe | **[scribe](../scribe/SKILL.md)** |
| Access live audio/video/transcripts from meetings | **[zoom-rtms](../rtms/SKILL.md)** |
| Enable collaborative browsing for support | **[zoom-cobrowse-sdk](../cobrowse-sdk/SKILL.md)** |
| Build Contact Center apps and channel integrations | **[contact-center](../contact-center/SKILL.md)** |
| Build Virtual Agent web/mobile chatbot experiences | **[virtual-agent](../virtual-agent/SKILL.md)** |
| Build Zoom Phone integrations (Smart Embed, Phone API, webhooks, URI flows) | **[phone](../phone/SKILL.md)** |
| Build Team Chat apps and integrations | **[zoom-team-chat](../team-chat/SKILL.md)** |
| Build server-side integrations with Rivet (auth + webhooks + APIs) | **[rivet-sdk](../rivet-sdk/SKILL.md)** |
| Run browser/device/network preflight diagnostics before join | **[probe-sdk](../probe-sdk/SKILL.md)** |
| Add pre-built UI components for Video SDK | **[zoom-ui-toolkit](../ui-toolkit/SKILL.md)** |
| Implement OAuth authentication (all grant types) | **[zoom-oauth](../oauth/SKILL.md)** |
| Build AI-driven tool workflows (AI Companion/agents) over Zoom data | **[zoom-mcp](../zoom-mcp/SKILL.md)** |
| Build AI-driven Whiteboard workflows over Zoom Whiteboard MCP | **[zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.md)** |
| Build enterprise AI systems with stable API core + AI tool layer | **[zoom-rest-api](../rest-api/SKILL.md)** + **[zoom-mcp](../zoom-mcp/SKILL.md)** |

## Planning Checkpoint: Rivet SDK (Optional)

When a user starts planning a server-side integration that combines auth + webhooks + API calls, ask this first:

- `Rivet SDK is a Node.js framework that bundles Zoom auth handling, webhook receivers, and typed API wrappers.`
- `Do you want to use Rivet SDK for faster scaffolding, or do you prefer a direct OAuth + REST implementation without Rivet?`

Routing after answer:

- If user chooses Rivet: chain `rivet-sdk` + `oauth` + `rest-api`.
- If user declines Rivet: chain `oauth` + `rest-api` (+ `webhooks` or product skill as needed).

### SDK vs REST Routing Matrix (Hard Stop)

| User intent | Correct path | Do not route to |
|-------------|--------------|-----------------|
| Embed Zoom meeting in app UI | `zoom-meeting-sdk` | REST-only `join_url` flow |
| Build custom web UI for a real Zoom meeting | `zoom-meeting-sdk-web-component-view` | `zoom-video-sdk` |
| Build custom video UI/session app | `zoom-video-sdk` | Meeting SDK or REST meeting links |
| Get browser join links / manage meeting resources | `zoom-rest-api` | Meeting SDK join implementation |

Routing guardrails:
- If user asks for SDK embed/join behavior, stay in SDK path.
- If the prompt says **meeting** plus **custom UI/video/layout/embed**, prefer `zoom-meeting-sdk-web-component-view`.
- Only use `zoom-video-sdk` when the user is building a custom session product rather than a Zoom meeting.
- Only use REST path for resource management, reporting, or link distribution unless user explicitly requests a mixed architecture.
- For executable classification/chaining logic and error handling, see [references/routing-implementation.md](references/routing-implementation.md).

### API vs MCP Routing Matrix (Hard Stop)

| User intent | Correct path | Why |
|-------------|--------------|-----|
| Deterministic backend automation, account/user configuration, reporting, scheduled jobs | `zoom-rest-api` | Explicit request/response control and repeatable behavior |
| AI agent chooses tools dynamically, cross-platform AI tool interoperability | `zoom-mcp` | MCP is optimized for dynamic tool discovery and agentic workflows |
| Enterprise AI architecture (stable core + adaptive AI layer) | `zoom-rest-api + zoom-mcp` | APIs run core system actions; MCP exposes curated AI tools/context |

Routing guardrails:
- Do not replace deterministic backend APIs with MCP-only routing.
- Do not force raw REST-first routing when the task is AI-agent tool orchestration.
- Prefer hybrid routing when the user needs both stable automation and AI-driven interactions.
- MCP remote server works over Streamable HTTP/SSE; use this path when the target client/agent supports MCP transports (for example Claude or VS Code).
- Do not design per-tenant custom MCP endpoint provisioning; Zoom MCP endpoints are shared at instance/cluster level.
- Source: https://developers.zoom.us/docs/mcp/library/resources/apis-vs-mcp/

### Ambiguity Resolution (Ask Before Routing)

When a prompt matches both API and MCP paths with similar confidence, ask one short clarifier before execution:

- `Do you want deterministic REST API automation, AI-agent MCP tooling, or a hybrid of both?`

Then route as:
- REST answer → `zoom-rest-api`
- MCP answer → `zoom-mcp`
- Hybrid answer → `zoom-rest-api + zoom-mcp`

### MCP Availability and Topology Notes

- Zoom-hosted MCP access is evolving; docs indicate a model where Zoom exposes product-scoped MCP servers (for example Meetings, Team Chat, Whiteboard).
- Use `zoom-mcp` as the parent MCP entry point.
- Route Whiteboard-specific MCP requests to **[zoom-mcp/whiteboard](../zoom-mcp/whiteboard/SKILL.md)**.
- When a request is product-specific and MCP coverage exists, route to that MCP product surface first; otherwise use REST/SDK skills for deterministic implementation.

### Webhooks vs WebSockets

Both receive event notifications, but differ in approach:

| Aspect | webhooks | zoom-websockets |
|--------|---------------|-----------------|
| Connection | HTTP POST to your endpoint | Persistent WebSocket |
| Latency | Higher | Lower |
| Security | Requires public endpoint | No exposed endpoint |
| Setup | Simpler | More complex |
| Best for | Most use cases | Real-time, security-sensitive |

## Common Use Cases

| Use Case | Description | Skills Needed |
|----------|-------------|---------------|
| [Meeting + Webhooks + OAuth Refresh](references/meeting-webhooks-oauth-refresh-orchestration.md) | Create a meeting, process real-time updates, and refresh OAuth tokens safely in one design | [zoom-rest-api](../rest-api/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) + [zoom-webhooks](../webhooks/SKILL.md) |
| [Scribe Transcription Pipeline](use-cases/scribe-transcription-pipeline.md) | Transcribe uploaded files or S3 archives with AI Services Scribe using fast mode or batch jobs | [scribe](../scribe/SKILL.md) + optional [zoom-rest-api](../rest-api/SKILL.md) + optional [zoom-webhooks](../webhooks/SKILL.md) |
| [APIs vs MCP Routing](use-cases/apis-vs-mcp-routing.md) | Decide whether to route to deterministic Zoom APIs, AI-driven MCP, or a hybrid design | [zoom-rest-api](../rest-api/SKILL.md) and/or [zoom-mcp](../zoom-mcp/SKILL.md) |
| [Custom Meeting UI (Web)](use-cases/custom-meeting-ui-web.md) | Build a custom video UI for a real Zoom meeting in a web app using Meeting SDK Component View | [zoom-meeting-sdk-web-component-view](../meeting-sdk/web/component-view/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Meeting Automation](use-cases/meeting-automation.md) | Schedule, update, delete meetings programmatically | [zoom-rest-api](../rest-api/SKILL.md) |
| [Meeting Bots](use-cases/meeting-bots.md) | Build bots that join meetings for AI/transcription/recording | [meeting-sdk/linux](../meeting-sdk/linux/SKILL.md) + [zoom-rest-api](../rest-api/SKILL.md) + optional [zoom-webhooks](../webhooks/SKILL.md) |
| [High-Volume Meeting Platform](use-cases/high-volume-meeting-platform.md) | Design distributed meeting creation and event processing with retries, queues, and reconciliation | [zoom-rest-api](../rest-api/SKILL.md) + [zoom-webhooks](../webhooks/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Recording & Transcription](use-cases/recording-transcription.md) | Download recordings, get transcripts | [zoom-webhooks](../webhooks/SKILL.md) + [zoom-rest-api](../rest-api/SKILL.md) |
| [Recording Download Pipeline](use-cases/recording-download-pipeline.md) | Auto-download recordings to your own storage (S3, GCS, etc.) | [zoom-webhooks](../webhooks/SKILL.md) + [zoom-rest-api](../rest-api/SKILL.md) |
| [Real-Time Media Streams](use-cases/real-time-media-streams.md) | Access live audio, video, transcripts via WebSocket | [zoom-rtms](../rtms/SKILL.md) + [zoom-webhooks](../webhooks/SKILL.md) |
| [In-Meeting Apps](use-cases/in-meeting-apps.md) | Build apps that run inside Zoom meetings | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [React Native Meeting Embed](use-cases/react-native-meeting-embed.md) | Embed meetings into iOS/Android React Native apps | [zoom-meeting-sdk-react-native](../meeting-sdk/react-native/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Native Meeting SDK Multi-Platform Delivery](use-cases/native-meeting-sdk-multi-platform.md) | Align Android, iOS, macOS, and Unreal Meeting SDK implementations under one auth/version strategy | [zoom-meeting-sdk](../meeting-sdk/SKILL.md) + platform skills |
| [Native Video SDK Multi-Platform Delivery](use-cases/native-video-sdk-multi-platform.md) | Align Android, iOS, macOS, and Unity Video SDK implementations under one auth/version strategy | [zoom-video-sdk](../video-sdk/SKILL.md) + platform skills |
| [Electron Meeting Embed](use-cases/electron-meeting-embed.md) | Embed meetings into desktop Electron apps | [zoom-meeting-sdk-electron](../meeting-sdk/electron/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Flutter Video Sessions](use-cases/flutter-video-sessions.md) | Build custom mobile video sessions in Flutter | [zoom-video-sdk-flutter](../video-sdk/flutter/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [React Native Video Sessions](use-cases/react-native-video-sessions.md) | Build custom mobile video sessions in React Native | [zoom-video-sdk-react-native](../video-sdk/react-native/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Immersive Experiences](use-cases/immersive-experiences.md) | Custom video layouts with Layers API | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.md) |
| [Collaborative Apps](use-cases/collaborative-apps.md) | Real-time shared state in meetings | [zoom-apps-sdk](../zoom-apps-sdk/SKILL.md) |
| [Contact Center App Lifecycle and Context Switching](use-cases/contact-center-app-lifecycle-and-context-switching.md) | Build Contact Center apps that handle engagement events and multi-engagement state | [contact-center](../contact-center/SKILL.md) + [zoom-apps-sdk](../zoom-apps-sdk/SKILL.md) |
| [Virtual Agent Campaign Web and Mobile Wrapper](use-cases/virtual-agent-campaign-web-mobile-wrapper.md) | Deliver one campaign-driven bot flow across web and native mobile wrappers | [virtual-agent](../virtual-agent/SKILL.md) + [contact-center](../contact-center/SKILL.md) |
| [Virtual Agent Knowledge Base Sync Pipeline](use-cases/virtual-agent-knowledge-base-sync-pipeline.md) | Sync external knowledge content into Zoom Virtual Agent using web sync or custom API connectors | [virtual-agent](../virtual-agent/SKILL.md) + [zoom-rest-api](../rest-api/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) |
| [Zoom Phone Smart Embed CRM Integration](use-cases/zoom-phone-smart-embed-crm.md) | Build CRM dialer and call logging flows using Smart Embed plus Phone APIs | [phone](../phone/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) + [zoom-webhooks](../webhooks/SKILL.md) |
| [Rivet Event-Driven API Orchestrator](use-cases/rivet-event-driven-api-orchestrator.md) | Build a Node.js backend that combines webhooks and API actions through Rivet module clients | [rivet-sdk](../rivet-sdk/SKILL.md) + [zoom-oauth](../oauth/SKILL.md) + [zoom-rest-api](../rest-api/SKILL.md) |
| [Probe SDK Preflight Readiness Gate](use-cases/probe-sdk-preflight-readiness-gate.md) | Add browser/device/network diagnostics and readiness policy before Meeting SDK or Video SDK joins | [probe-sdk](../probe-sdk/SKILL.md) + [zoom-meeting-sdk](../meeting-sdk/SKILL.md) or [zoom-video-sdk](../video-sdk/SKILL.md) |

## Complete Use-Case Index

- [APIs vs MCP Routing](use-cases/apis-vs-mcp-routing.md): choose API-only, MCP-only, or hybrid routing using official Zoom criteria.
- [AI Companion Integration](use-cases/ai-companion-integration.md): connect Zoom AI Companion capabilities into your app workflow.
- [AI Integration](use-cases/ai-integration.md): add summarization, transcription, or assistant logic using Zoom data surfaces.
- [Backend Automation (S2S OAuth)](use-cases/backend-automation-s2s-oauth.md): run server-side jobs with account-level OAuth credentials.
- [Collaborative Apps](use-cases/collaborative-apps.md): build shared in-meeting app state and interactions.
- [Contact Center Integration](use-cases/contact-center-integration.md): connect Zoom Contact Center signals into external systems.
- [Contact Center App Lifecycle and Context Switching](use-cases/contact-center-app-lifecycle-and-context-switching.md): implement event-driven engagement state and safe context switching in Contact Center apps.
- [Virtual Agent Campaign Web and Mobile Wrapper](use-cases/virtual-agent-campaign-web-mobile-wrapper.md): deploy campaign-based Virtual Agent chat across website and Android/iOS WebView wrappers.
- [Virtual Agent Knowledge Base Sync Pipeline](use-cases/virtual-agent-knowledge-base-sync-pipeline.md): automate knowledge-base ingestion with web sync strategy or custom API connector.
- [Zoom Phone Smart Embed CRM Integration](use-cases/zoom-phone-smart-embed-crm.md): integrate Smart Embed events, Phone APIs, and CRM workflows with migration-safe data handling.
- [Rivet Event-Driven API Orchestrator](use-cases/rivet-event-driven-api-orchestrator.md): build a Node.js backend that combines webhook handling and API orchestration with Rivet.
- [Probe SDK Preflight Readiness Gate](use-cases/probe-sdk-preflight-readiness-gate.md): run browser/device/network diagnostics before launching meeting or video session workflows.
- [Custom Video](use-cases/custom-video.md): decide between Video SDK and related components for custom session UX.
- [Custom Meeting UI (Web)](use-cases/custom-meeting-ui-web.md): use Meeting SDK Component View for a custom UI around a real Zoom meeting.
- [Scribe Transcription Pipeline](use-cases/scribe-transcription-pipeline.md): use AI Services Scribe for on-demand file transcription and batch archive processing.
- [Video SDK Bring Your Own Storage](use-cases/video-sdk-bring-your-own-storage.md): configure Video SDK cloud recordings to write directly to your own S3 bucket.
- [Customer Support Cobrowsing](use-cases/customer-support-cobrowsing.md): implement customer-agent collaborative browsing support flows.
- [Embed Meetings](use-cases/embed-meetings.md): embed Zoom meeting experience into your app.
- [Form Completion Assistant](use-cases/form-completion-assistant.md): build guided flows for form filling and completion assistance.
- [HD Video Resolution](use-cases/hd-video-resolution.md): enable and troubleshoot high-definition video requirements.
- [High-Volume Meeting Platform](use-cases/high-volume-meeting-platform.md): build distributed meeting creation and event processing with concrete fallback patterns.
- [Immersive Experiences](use-cases/immersive-experiences.md): use Zoom Apps Layers APIs for custom in-meeting visuals.
- [In-Meeting Apps](use-cases/in-meeting-apps.md): build Zoom Apps that run directly inside meeting and webinar contexts.
- [Marketplace Publishing](use-cases/marketplace-publishing.md): prepare and ship a Zoom app through Marketplace review.
- [Meeting Automation](use-cases/meeting-automation.md): create, update, and manage meetings programmatically.
- [Meeting Bots](use-cases/meeting-bots.md): build bots for meeting join, capture, and real-time analysis.
- [Native Meeting SDK Multi-Platform Delivery](use-cases/native-meeting-sdk-multi-platform.md): standardize Android, iOS, macOS, and Unreal Meeting SDK delivery with shared auth and version controls.
- [Native Video SDK Multi-Platform Delivery](use-cases/native-video-sdk-multi-platform.md): standardize Android, iOS, macOS, and Unity Video SDK delivery with shared auth and version controls.
- [Meeting Details with Events](use-cases/meeting-details-with-events.md): combine REST retrieval with webhook event streams.
- [Minutes Calculation](use-cases/minutes-calculation.md): compute usage and minute metrics across meetings/sessions.
- [Prebuilt Video UI](use-cases/prebuilt-video-ui.md): use UI Toolkit for faster Video SDK-based UI delivery.
- [QSS Monitoring](use-cases/qss-monitoring.md): monitor Zoom quality statistics and performance indicators.
- [Raw Recording](use-cases/raw-recording.md): capture raw streams for custom recording and processing pipelines.
- [Electron Meeting Embed](use-cases/electron-meeting-embed.md): embed meetings in an Electron desktop application.
- [Flutter Video Sessions](use-cases/flutter-video-sessions.md): build Video SDK sessions in Flutter mobile apps.
- [React Native Meeting Embed](use-cases/react-native-meeting-embed.md): embed Meeting SDK into React Native apps.
- [React Native Video Sessions](use-cases/react-native-video-sessions.md): build custom video sessions in React Native.
- [Real-Time Media Streams](use-cases/real-time-media-streams.md): consume live media/transcript streams via RTMS.
- [Recording Download Pipeline](use-cases/recording-download-pipeline.md): automate recording retrieval and storage pipelines.
- [Recording & Transcription](use-cases/recording-transcription.md): manage post-meeting recordings and transcript workflows.
- [Retrieve Meeting and Subscribe Events](use-cases/retrieve-meeting-and-subscribe-events.md): join REST meeting fetch with event subscriptions.
- [SaaS App OAuth Integration](use-cases/saas-app-oauth-integration.md): implement user-level OAuth in multi-tenant SaaS apps.
- [SDK Size Optimization](use-cases/sdk-size-optimization.md): reduce bundle/runtime footprint for SDK-based apps.
- [SDK Wrappers and GUI](use-cases/sdk-wrappers-gui.md): evaluate wrapper patterns and GUI frameworks around SDKs.
- [Team Chat LLM Bot](use-cases/team-chat-llm-bot.md): build a Team Chat bot with LLM-powered responses.
- [Testing and Development](use-cases/testing-development.md): local testing patterns, mocks, and safe development loops.
- [Token and Scope Troubleshooting](use-cases/token-and-scope-troubleshooting.md): debug OAuth scope and token mismatch issues.
- [Transcription Bot (Linux)](use-cases/transcription-bot-linux.md): run Linux meeting bots for live transcription workloads.
- [Usage Reporting and Analytics](use-cases/usage-reporting-analytics.md): collect and analyze usage/reporting data.
- [User and Meeting Creation](use-cases/user-and-meeting-creation.md): provision users and schedule meetings in one flow.
- [Web SDK Embedding](use-cases/web-sdk-embedding.md): embed meeting experiences in browser-based web apps.
- [Server-to-Server OAuth with Webhooks](use-cases/server-to-server-oauth-with-webhooks.md): combine account OAuth with event-driven backend processing.
- [Meeting Links vs Embedding](use-cases/meeting-links-vs-embedding.md): choose between `join_url` distribution and SDK embedding.
- [Enterprise App Deployment](use-cases/enterprise-app-deployment.md): deploy, govern, and operate Zoom integrations at enterprise scale.

## Prerequisites

1. Zoom account (Pro, Business, or Enterprise)
2. App created in [Zoom App Marketplace](https://marketplace.zoom.us/)
3. OAuth credentials (Client ID and Secret)

## References

- [Known Limitations & Quirks](references/known-limitations.md)

## Quick Start

1. Go to [marketplace.zoom.us](https://marketplace.zoom.us/)
2. Click **Develop** → **Build App**
3. Select app type (see [references/app-types.md](references/app-types.md))
4. Configure OAuth and scopes
5. Copy credentials to your application

## Detailed References

- **[references/authentication.md](references/authentication.md)** - OAuth 2.0, S2S OAuth, JWT patterns
- **[references/app-types.md](references/app-types.md)** - Decision guide for app types
- **[references/scopes.md](references/scopes.md)** - OAuth scopes reference
- **[references/marketplace.md](references/marketplace.md)** - Marketplace portal navigation
- **[references/query-routing-playbook.md](references/query-routing-playbook.md)** - Route complex queries to the right specialized skills
- **[references/interview-answer-routing.md](references/interview-answer-routing.md)** - Short interview-ready answer pattern for zoom-general routing
- **[references/routing-implementation.md](references/routing-implementation.md)** - Concrete TypeScript query classification and skill handoff contract
- **[references/automatic-skill-chaining-rest-webhooks.md](references/automatic-skill-chaining-rest-webhooks.md)** - Executable process for REST + webhook chained workflows
- **[references/meeting-webhooks-oauth-refresh-orchestration.md](references/meeting-webhooks-oauth-refresh-orchestration.md)** - Concrete design for meeting creation + webhook updates + OAuth token refresh
- **[references/distributed-meeting-fallback-architecture.md](references/distributed-meeting-fallback-architecture.md)** - High-volume distributed architecture with retries, circuit breakers, and reconciliation fallbacks
- **[references/community-repos.md](references/community-repos.md)** - Curated official Zoom sample repositories by product

## SDK Maintenance

- **[references/sdk-upgrade-guide.md](references/sdk-upgrade-guide.md)** - Version policy, upgrade steps
- **[references/sdk-upgrade-workflow.md](references/sdk-upgrade-workflow.md)** - Changelog + RSS, version-by-version reusable upgrade workflow
- **[references/sdk-logs-troubleshooting.md](references/sdk-logs-troubleshooting.md)** - Collecting SDK logs

## Resources

- **Official docs**: https://developers.zoom.us/
- **Marketplace**: https://marketplace.zoom.us/
- **Developer forum**: https://devforum.zoom.us/

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
