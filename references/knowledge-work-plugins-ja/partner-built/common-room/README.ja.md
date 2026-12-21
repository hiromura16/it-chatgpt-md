# Common Roomによる顧客調査の案内

[総合目次](../../README.md) ｜ [Common Roomによる顧客調査](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/README.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/README.md`

# 一般的な部屋プラグイン

GTM ワークフローは、共通ルームのアカウントリサーチ、コンタクトリサーチ、コールプレップおよびフォローアップ、パーソナライズアウトリーチ、プロスペクティブ、アカウント、チャンピオンウォッチリスト、連絡先アクション、マネージャーレポート、ROIアトリビューション、週単位のブリーフィングによって機能します。

## 概要

このプラグインは、Claude を Common Room の MCP サーバーに接続し、最も一般的な担当者ワークフローをカバーする 10 つのスキルで装備します。すべての出力は、実際の Common Room シグナルデーター 1 番目の製品信号、2 番目 パーティ コミュニティ シグナル、3 番目 パーティ 固有のシグナル、および RoomieAI と Spark からの研究にすべて配置されます。

## コンタクトデータとオプトアウト

コンタクトデータは、ワークスペースがコモンルーム(CRM、製品、コミュニティ、ウェブサイト)に接続し、Common Roomのエンリッチメントとプロスペクターデータから接続するツールから来ます。 Common Room は、お客様の会社に代わって接続されたツールからデータを処理します。 充実とプロスペクターデータの基礎は、ライセンスされたベンダーのデータセットや公に利用可能なソースから来るかどうかにかかわらず、ビジネス連絡先データを提供するコモンルームの正当な利益です。 参照してください。 [個人情報保護方針](https://www.commonroom.io/privacy-policy/) .

Common Room は、複数のサードパーティのデータベンダーと公開可能なソースからデータを集約します。これらのベンダーは、専門的な連絡先情報をカバーする商用ライセンスデータセットを提供します。

コモンズ・ルームの充実データベースにデータが表示される個人は、該当するプライバシー法に基づくCommon Roomの充実データベースから削除を求める権利を有します。 個別に、この[Zoom 共通ルームデータ 主題の要求の権利の形態](https://zoom.us/dsar-form)を通じてデータの販売をオプトアウトするリクエストを送信できます。 カリフォルニア州では、コモンルームを含むすべての登録済み企業をカバーする単一の削除要求を送信するために、州の[リクエストとオプトアウトプラットフォーム(DROP)の削除](https://privacy.ca.gov/drop/)を使用することができる個人。

## 条件:

- **共用室 MCP** ( `mcp.commonroom.io/mcp` ) は接続して認証する必要があります。これは、すべてのプラグイン機能の第一次データソースです。
- **カレンダーのコネクター**(オプション) — オートミーティングの検索を `call-prep` と `weekly-prep-brief` で有効にします。接続されていない場合、両方のスキルは、代わりにミーティングの詳細を尋ねます。
- **会話インテリジェンスコネクタ** (オプション) — Zoomまたはガンスクリプトでログ呼び出しを `call-prep` . 1 なし, スキルは、あなたのノートを要求します。.
- **許可されたアクション** — シーケンス登録、コールリスト、CRMエクスポートは、設定→ OAuthクライアント → 許可されたアクションでそれらをオンにするためにワークスペース管理者が必要です。
- **セールスフォースの機会** — `roi-attribution` 共通ルームにマップされた機会が必要です。

## スキル

スキルは会話をトリガーされます。必要なことを記述し、Claudeは正しいスキルを自動的にロードします。

| スキル | トリガーフレーズ |
|-------|----------------|
| `account-research` | 「会社検索」、「ドメインについて教えてください」、「購入委員会の「会社」で購入しました」 |
| `contact-research` | 「誰が[名前]」「「メールを探し」、 "research [contact]」、「は[name]」、"温かいリード"です。 |
| `call-prep` | 「会社と電話を送ろう」、「会社との電話をログに」、電話から出てきたものを」 |
| `compose-outreach` | 「[人]に接近を漂流」、「メールを[名前]に書き込む」、「[連絡先]のメッセージを作成する」 |
| `prospect` | 「【基準】にマッチする企業、」の「見込み客リストの構築」、「この出席者リストを修飾する」 |
| `watchlist` | 「自分のアカウントで何が変わったのか」と、当社のチャンピオンが転職した仕事の「今日は何をすべきか」 |
| `contact-actions` | 「[署名]を[続編]に、コールリストに「プッシュ [セグメント]」、 "通過するID」にすべての人が入れます。 |
| `manager-report` | 「私のチームをやってみたい」と「1:1を[担当者]に迎え、チームワークをした」 |
| `roi-attribution` | 「いつまでもクローズドウォンがいたんだ」「[プレイ]リードパイプライン」 |
| `weekly-prep-brief` | 「週刊プレップ・ブリーフ」『今週の予報』、『今週の電話はどうしたらいいのか』 |

## コマンド

複雑なワークフローの2つのコマンドで、明示的な呼び出しから恩恵を受けることができます。

| コマンド | 使い方 |
|---------|-------|
| `/generate-account-plan &lt;company>` | ステークホルダーマッピング、エンゲージメント分析、機会、リスク、行動項目による包括的な戦略的アカウントプラン |
| `/weekly-brief [日付範囲]` | 週単位のプリップブリーフを生成します(次の7日間にデフォルト) |

## それぞれのスキルが生み出すもの

**会計研究** — 完全な概要、ターゲットフィールドの質問、正直なスパースデータ応答、およびMCPデータの+ LLM推論を組み合わせる4つのパターンを処理します。最近のニュースのためのWeb検索が含まれています。自動的に「マイセグメント」の範囲。 競合他社がプロスペクターのCommon Roomにまだ見つかり、購入委員会をマップし、ギャップの候補をします。

**コンタクトリサーチ** — 電子メールやname+companyによる検索。ID、CRMフィールド、スコア、ウェブサイト訪問、アクティビティ履歴、スパーク分析、会話スターターの検索。名前と会社によって、ProspectorのCommon Roomにまだない人々を見つけます。

**コールプレプ** — 企業スナップショット、アタットリープロファイル、信号ハイライト、調整された話ポイント、可能性のある異議、および推奨されるコール結果。 接続されている場合、Gong /通話記録アクティビティを優先します。 呼び出し後、ログの活動、アカウントノート、またはメモのロールタグ。

**作曲 アウトリーチ** — Common Room シグナルと Web 検索のホックに基づいた 3 つのパーソナライズされたフォーマット (メール、コールスクリプト、LinkedIn メッセージ)。利用可能なときにユーザーの会社の位置に合わせて調整します。適切なシーケンスで連絡先を照会し、最初に確認して編集できるRoomieAIメッセージを使用します。

**提案** — ネット・ニュー・企業(ProspectorCompany)と既存のアカウント(組織)の区別。反復的な改善とルカライゼーイ([X]のような企業を検索)をサポートします。 検体は、新効結果を満たしています。 あなたのIPCに対してそれを修飾するためにリストを貼り付ける。 フィットをセグメントに保存します。

**週刊プレップ・ブリーフ** — 外部通話を7日以内にカバーする完全なブリーフリング: 企業スナップショット、アテンディプロファイル、シグナル、および会議ごとの推奨目的。

**ウォッチリスト** — 最後のチェックから変更されたアカウントとチャンピオンをスワイプします。: 意図したスパイク、新しい人々 が関与する、買い手、左のチャンピオン、新しい会社に移動しました。各チャンピオンの新会社をあなたの ICP に対してスコアし、何を行動するかランク付けし、フォローアップを研究、アウトリーチまたは連絡先アクションに手を当てます。 スケジュールされた実行と同様に動作します。

**コンタクトアクション** — 名付けされた連絡先、セグメント、フィルタまたはシグナルからオーディエンスをビルドします。除外を追加します。カウントとサンプルをプレビューします。順番やキャンペーンにそれらを登録し、コールリストに追加したり、承認したCRMにエクスポートしたり、連絡先ごとに結果が報告したり、失敗の修正を行います。

**マネージャーレポート** — チーム全体と1回のリプ活動数でチームスナップショットを撮影, 1:1 コーチングフラグでプレップ, チームが機能し、トレンド. それは、スコアやレップをランクしません. レポート内の任意のリストはセグメントになることができます.

**ROIの属性** — パイプライン、勝ち、および「タッチ」の定義を最初に合意し、Salesforce 結果をカウントし、アカウントまたは連絡先、ラベルが相関的に活動を返す属性を、分類されたアカウントをセグメントとして保存することができます。

## 設定

1. 共同作業設定で Common Room MCP サーバーが接続され認証されていることを確認してください。
2. (オプション) コールプレップと週単位のブリーフィングで自動会議用ルックアップ用のカレンダーMCPサーバーを接続します。
3. このプラグインをインストールします。すべてのスキルとコマンドはすぐに利用できます。

## ユーザーコンテキスト

ユーザーの領域にスコープを付けるすべてのスキルは、Common Roomから`Me`オブジェクトを自動的に取得します。これにより、ユーザーのプロファイル、ロール、および「マイセグメント」が提供され、クエリはデフォルトで領域に確保されます。詳細は、`references/me-context.md`を参照してください。

会社のコンテキストが利用可能になると、ユーザーの製品と ICP に対するスキルの調整をします。詳細は `references/my-company-context.md` を参照してください。

## カスタマイズ

カレンダーコネクターの詳細は`CONNECTORS.md`、ツールの参照が機能する方法を参照してください。

---

<details>
<summary>原文を開く</summary>

````text
# Common Room Plugin

GTM workflows powered by Common Room — account research, contact research, call prep and follow-up, personalized outreach, prospecting, account and champion watchlists, contact actions, manager reporting, ROI attribution, and weekly briefings.

## Overview

This plugin connects Claude to Common Room's MCP server and equips it with ten skills covering the most common rep workflows. Every output is grounded in real Common Room signal data — 1st-party product signals, 2nd-party community signals, 3rd-party intent signals, and research from RoomieAI and Spark.

## Contact Data and Opt-Out

Contact data comes from the tools your workspace connects to Common Room (CRM, product, community, website) and from Common Room's enrichment and Prospector data. Common Room processes data from your connected tools on your company's behalf, under its agreement with your company. The basis for enrichment and Prospector data is Common Room's legitimate interests in providing business contact data, whether it comes from licensed vendor datasets or publicly available sources. See the [Privacy Notice](https://www.commonroom.io/privacy-policy/).

Common Room aggregates data from multiple third-party data vendors and publicly available sources. These vendors provide commercially licensed datasets covering professional contact information.

Individuals whose data appears in Common Room's enrichment database have the right to request deletion from Common Room's enrichment database under applicable privacy laws. Individuals can submit a request to opt out of the sale of their data through this [Zoom Common Room data subject rights request form](https://zoom.us/dsar-form). In California, individuals can use the state's [Delete Request and Opt-Out Platform (DROP)](https://privacy.ca.gov/drop/) to submit a single deletion request that covers all registered companies, including Common Room.

## Requirements

- **Common Room MCP** (`mcp.commonroom.io/mcp`) must be connected and authenticated. This is the primary data source for all plugin functionality.
- **Calendar connector** (optional) — enables automatic meeting lookup in `call-prep` and `weekly-prep-brief`. If not connected, both skills ask the user for meeting details instead.
- **Conversation intelligence connector** (optional) — Zoom or Gong transcripts for logging calls in `call-prep`. Without one, the skill asks for your notes.
- **Allowed actions** — sequence enrollment, call lists and CRM export need a workspace admin to turn them on under Settings → OAuth clients → Allowed actions.
- **Salesforce opportunities** — `roi-attribution` needs opportunities mapped into Common Room.

## Skills

Skills are triggered conversationally. Describe what you want and Claude will load the right skill automatically.

| Skill | Trigger phrases |
|-------|----------------|
| `account-research` | "Research [company]", "tell me about [domain]", "who's on the buying committee at [company]" |
| `contact-research` | "Who is [name]", "look up [email]", "research [contact]", "is [name] a warm lead" |
| `call-prep` | "Prep me for my call with [company]", "log my call with [company]", "what came out of my call" |
| `compose-outreach` | "Draft outreach to [person]", "write an email to [name]", "compose a message for [contact]" |
| `prospect` | "Find companies that match [criteria]", "build a prospect list", "qualify this attendee list" |
| `watchlist` | "What changed on my accounts", "which of our champions changed jobs", "what should I work on today" |
| `contact-actions` | "Put everyone who [signal] into [sequence]", "push [segment] to the call list", "did that go through" |
| `manager-report` | "How's my team doing", "prep me for a 1:1 with [rep]", "which plays did my team work" |
| `roi-attribution` | "How much closed-won have we had since [date]", "did the [play] lead to pipeline" |
| `weekly-prep-brief` | "Weekly prep brief", "prepare my week", "what calls do I have this week" |

## Commands

Two commands for complex workflows that benefit from explicit invocation:

| Command | Usage |
|---------|-------|
| `/generate-account-plan <company>` | Comprehensive strategic account plan with stakeholder mapping, engagement analysis, opportunities, risks, and action items |
| `/weekly-brief [date range]` | Generate a full weekly prep briefing (defaults to next 7 days) |

## What Each Skill Produces

**Account Research** — Handles four patterns: full overviews, targeted field questions, honest sparse-data responses, and combined MCP data + LLM reasoning. Includes web search for recent news. Automatically scopes to "My Segments." Finds companies not yet in Common Room in Prospector and maps the buying committee, with candidates for the gaps.

**Contact Research** — Lookup by email or name+company. Returns identity, CRM fields, scores, website visits, activity history, Spark analyses, and conversation starters. Finds people not yet in Common Room in Prospector by name and company.

**Call Prep** — Company snapshot, per-attendee profiles, signal highlights, tailored talking points, likely objections, and recommended call outcome. Prioritizes Gong/call recording activity. Calendar-aware if connected. After the call, logs activities, an account note and role tags from the transcript or your notes.

**Compose Outreach** — Three personalized formats (email, call script, LinkedIn message) grounded in Common Room signals and web search hooks. Tailored to the user's company positioning when available. Enrolls the contact in the right sequence, with RoomieAI messages you can review and edit first.

**Prospecting** — Distinguishes between net-new companies (ProspectorCompany) and existing accounts (Organization). Supports iterative refinement and lookalike search ("find companies like [X]"). Prospector firmographics fill in net-new results; paste a list to qualify it against your ICP; save the fits to a segment.

**Weekly Prep Brief** — Full briefing covering every external call in the next 7 days: company snapshot, attendee profiles, signals, and recommended objectives per meeting.

**Watchlist** — Sweeps your accounts and champions for what changed since the last check: intent spikes, new people engaging, buyers who left, champions who moved to a new company. Scores each champion's new company against your ICP, ranks what to act on, and hands the follow-up to research, outreach or Contact Actions. Works well as a scheduled run.

**Contact Actions** — Builds an audience from named contacts, a segment, a filter or a signal; adds exclusions; previews the count and a sample; enrolls them in a sequence or campaign, adds them to a call list, or exports them to the CRM with one approval; and reports results per contact, with fixes for failures.

**Manager Report** — Team snapshot with team totals and per-rep activity counts, 1:1 prep with coaching flags, which plays the team worked, and trends. It never scores or ranks reps. Any list in the report can become a segment.

**ROI Attribution** — Agrees your definitions of pipeline, won and "touched" first, then counts Salesforce outcomes and attributes them to rep activity by account or contact, labels correlation honestly, and can save the attributed accounts as a segment.

## Setup

1. Ensure the Common Room MCP server is connected and authenticated in your Cowork settings.
2. (Optional) Connect a calendar MCP server for automatic meeting lookup in call prep and weekly briefings.
3. Install this plugin. All skills and commands are available immediately.

## User Context

All skills that scope to a user's territory automatically fetch the `Me` object from Common Room. This provides the user's profile, role, and "My Segments" — ensuring queries default to their territory. See `references/me-context.md` for details.

When company context is available, skills tailor recommendations to the user's product and ICP. See `references/my-company-context.md` for details.

## Customization

See `CONNECTORS.md` for details on the calendar connector and how tool references work.
````

</details>
