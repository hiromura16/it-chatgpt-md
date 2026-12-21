# Me オブジェクト — ユーザーコンテキストガイド

[総合目次](../../../README.md) ｜ [Common Roomによる顧客調査](../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/common-room/references/me-context.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/common-room/references/me-context.md`

# `Me` オブジェクト — ユーザーコンテキストガイド

## 何が `Me` あります

Common Room の `Me` オブジェクトは、現在認証されたユーザーを表しています。セッション開始時にそれをフェッチすると、LM コンテキストが出力とスコープのクエリを正しくパーソナライズできます。

常に`Me`を獲得して、アカウントの研究、見込み客、またはユーザーの領域にスコープ付けされるべきワークフローを実行します。

## 新着情報 `Me` 返品について

### ユーザープロフィール
- ログイン識別子(メールまたはユーザー名)
- お名前と表示名
- 役職・役職
- 担当者(AE、SDR、CSM、マネージャー)
- リンク先のプロファイル(例、Salesforce ユーザーID、LinkedInハンドル)

### ユーザーセグメント(「マイセグメント」)
- 利用者に属する全てのセグメントのリスト(各名前とセグメントID)
- コモンズルーム製品**「マイセグメント」タブ**に相当

## 使い方 `Me` コンテキスト

### 1. 範囲の問い合わせと領土の境界を尊重します
会計調査、見込み客、またはブリーフィングを生成するときは、より広い視野を求めない限り、ユーザーの自身のセグメントに結果をフィルタリングします。

> デフォルト: "購入シグナルを表示するアカウントを表示" -> マイセグメントへのスコープ
> オーバーライド: "購入信号を表示するワークスペースのすべてのアカウントを表示" -> セグメントスコープを削除します。

ユーザーが自分のセグメントにないアカウントについて尋ねた場合、注意:「このアカウントはセグメントに表示されません。まだ調べたいですか?

### 2. アウトリーチとブリーフィングをパーソナライズ
ユーザーの氏名、タイトル、ロールを使用して、出力をパーソナライズします。例えば、週単位の領域を参照し、名前をドラフトしたメールに使用してください。

### 3. 推論のためのコンテキストを推論する
CR のユーザの Persona は、出力がフレームされる方法に影響します。
- **AE / AM / 会計執行者 / 経理マネージャー** — パイプライン、取引、拡張、クローズタイムラインに焦点を当てる
- **SDR/BDR/営業開発担当/事業開発担当** — 探査、暖かい信号、ファーストタッチアウトリーチに焦点を当てる
- **CSM / 顧客成功マネージャー** — 健康、保持、拡張、チャンピオンのエンゲージメントに重点を置いています
- **取締役/取締役/執行役員** — チームレベルのトレンドに焦点を当て、個々のアウトリーチではなく

---

<details>
<summary>原文を開く</summary>

````text
# The `Me` Object — User Context Guide

## What `Me` Is

The `Me` object in Common Room represents the currently authenticated user. Fetching it at the start of a session gives the LLM context to personalize outputs and scope queries correctly.

Always fetch `Me` before running account research, prospecting, or any workflow that should be scoped to the user's territory.

## What `Me` Returns

### User Profile
- Login identifier (email or username)
- Full name and display name
- Job title and role
- Persona in CR (e.g., AE, SDR, CSM, Manager)
- All linked profiles (e.g., Salesforce user ID, LinkedIn handle)

### User Segments ("My Segments")
- A list of all segments that belong to this user (name and segment ID each)
- Corresponds to the **"My Segments" tab** in the Common Room product

## How to Use `Me` Context

### 1. Scope queries and respect territory boundaries
When running account research, prospecting, or generating briefings, filter results to the user's own segments unless they ask for a broader view.

> Default: "Show me accounts showing buying signals" -> scope to My Segments
> Override: "Show me all accounts in the workspace showing buying signals" -> remove segment scope

If a user asks about an account not in their segments, note: "This account doesn't appear to be in your segments — would you still like me to research it?"

### 2. Personalize outreach and briefings
Use the user's name, title, and role to personalize outputs — e.g., reference their territory in a weekly brief, use their name in drafted emails.

### 3. Infer context for reasoning
The user's Persona in CR influences how outputs should be framed:
- **AE / AM / Account Executive / Account Manager** — focus on pipeline, deals, expansion, close timelines
- **SDR / BDR / Sales Development Representative / Business Development Representative** — focus on prospecting, warm signals, first-touch outreach
- **CSM / Customer Success Manager** — focus on health, retention, expansion, champion engagement
- **Manager / Director / VP** — focus on team-level trends, not individual outreach
````

</details>
