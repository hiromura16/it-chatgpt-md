# ディスカバリー

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-connector/reference/discovery.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-connector/reference/discovery.md`

# ディスカバリー

このファイルは、名前付きツールに接続する方法を発見する方法に関する指示を与えます。セクションが一致をオンにすると、停止します。他のパスをダウンする必要はありません。すでに何かが存在するほとんどの時間、建物の1時間に対して10分かかります。

---

## 1. クラウドのネイティブ・コネクターを検索

**第一次 — ツール検索`。** 既にこのツールに到達できるかチェック:

1. 問い合わせとして正確な製品名で`ToolSearch`を呼び出します。例: `ToolSearch({query: "ServiceTrade", max_results: 5})` .
2. 関係しないものを返す場合、ブランド名ではなくベンダーのカテゴリで一度再試行してください(例: `"field service management"` )。

`ToolSearch` 既に設定されているコネクタのみが見つかったため、まだ追加されていないサーバーを無視しないでください。 所有者のエントリーとプラグインの`small-business:&lt;name>`登録として、ヒットは2回帰ってくるかもしれません。これは1つのコネクタです。どちらのエントリが承認されるか、所有者が両方の場合( `../../../shared/connector-neutrality.md`、ワンコネクター、2つの登録)。

**二次 — MCP レジストリを検索します。** `ToolSearch` 空に現れた場合、開いたエコシステム内のどこにいても MCP サーバーがこのツールに存在するかを確認してください。

1. `ToolSearch` をチェックします。`SearchMcpRegistry` ツール — 一部のホストは、このネイティブを明示しています。利用可能な場合は、製品名で呼びます。
2. それ以外の場合は、`WebFetch` を `https://registry.modelcontextprotocol.io/v0.1/servers?search=&lt;exact product name>` に呼び出します。 パブリック、ノーバース API は同じ基礎データで呼び出します。

上記のいずれかが一致を上回る場合、これは答えです。それは全体の仕事であり、最良の結果を接続することによって所有者を指導します。それ以外の場合は、2セクションに続けてください。

---

## 2. Zapier接続を検索する

**プライマリパス — Zapier MCP が現在存在しています。** このプラグインは `.mcp.json` で宣言します。

1. `ToolSearch` for `discover_zapier_actions` — Zapier 独自のアプリ/アクション検出ツール — で、ステップ 1 から正確な製品名で実行します。
2. リストされている場合、特定のトリガーまたはアクションのチェック このユースケースは、アプリ自体がZapierにあるだけでなく、必要です。 Zapierにあるアプリは、スコープのニーズが一致していない1つのアクションが欠けています。つまり、平らにセクション3を続けてください。

**フォールバック — Zapier MCP はインストールされていないか、到達できません。** パブリックアプリディレクトリを直接確認する:

1. WebFetch `zapier.com/apps/&lt;product-slug>/integrations.md` — マークダウンミラー、HTMLページではなく、アプリがリストされているかどうか、そしてそれが統合しているかを確認できます。
2. MCP パスよりも低い自信としてこれを扱う — Zapier に存在するアプリが確認されますが、特定のトリガーやアクションが利用可能なわけではありません。MCP 接続が利用可能になったら確認してください。
3. どの表面がどの面で使うかまだ不明な場合は、`zapier.com/llms.txt`と`zapier.com/.well-known/ai-catalog.json`は、検索ツール自体ではなく、どこのマップ(MCP、SDK、アプリディレクトリ)のZapier独自の機械読み取り可能なインデックスです。

**適合および費用。** ニーズがルックアップや需要に対するアクションであるとき、Zapierは良いフィット感です。ボリュームは低く、代替手段は壊れやすいカスタムビルドです。 歴史データの大量なボリュームを引っ張るのに悪いフィット感、またはタスクごとのコストがかかる場所は、Zapier の課金が 1 タスクごとに追加されます。 プラン層とタスクがこのパスにコミットする前に請求される方法については、 `zapier.com/pricing.md`を参照してください。 見積もりは所有者の前で行われます( `use-zapier.md` 、 "タスク請求書を見積ります。"

本アプリまたはサービスに接続が見つからない場合、引き続き第3項を続けます。

---

## 3. 文書化された API を検索する

ほとんどの近代的なSaaSには、価格設定ページが言及していない場合でも、APIがあります。これは技術的に可能なもののコンテキストのためです。スキルのルールごとに、手書きをしないようにします。

1. WebFetch `docs.&lt;vendor>.com` または `developer.&lt;vendor>.com` — ほとんどのベンダーは、これらの1つで API ドキュメントを公開します。
2. 解決しない場合は、ベンダーのサポートナレッジベースを「API」で検索し、所有者のアカウント設定を API キーセクションで確認します。重要なセクションはドキュメントが未だに存在している場合でも、そのセクションが正しい状態です。
3. それでも何もない場合は、ベンダーのコミュニティフォーラムで統合質問をチェックしてください。APIの存在は、正式に文書化される前にそこに頻繁に表されます。

一度発見した確立するもの — auth、エンドポイント、および制限; SDK ドキュメント、チュートリアル、およびマーケティングページをスキップします。

| 質問 | 重要な理由 |
|---|---|
| Authメソッド | OAuth とトークンは問題ありません。パスワードのみはフラグが付く価値のある問題です。 |
| レート制限 | 日替りのプルが有効であるかどうかを判断 |
| 必要な特定のエンドポイント | API全体ではなく、ステップ1スコープされたものだけです。 |
| オーナープランにAPIアクセスが含まれているかどうか | 建物の前のチェックで、より高い層に頻繁にゲート |
| 書き込みがサポートされているかどうか | 何ができるか、そしてどのゲートが必要であるかを判断して下さい |
| 変更ログ | API が壊れる頻度 - ツールの全体的な信頼性に関するコンテキスト、何もそれに対して構築されません。 |

**プランを早めにチェックしてください。** 所有者のサブスクリプションが含まなかったAPIに対して構築することは、午後に浪費され、多くの場合起こります。

**ドキュメントされた API ではなく、検索を止めません。次のことを言うと、ビルドパスは決してありません。** セクション4に続けてください。

---

## 4. スケジュールされた輸出のための点検

よく評価され、最も良い回答。

多くのシステムは、毎日、毎週、毎月、スケジュールでCSVをメールで送信したり、CSVをドロップすることができます。 必要性が「仕事の注文を毎日受注」の場合、監視された受信トレイにスケジュールされたエクスポートは、ほぼ何も壊れることはありません。 Claudeの側に接続するものはありません。所有者は独自の設定で設定します。

どこから見ても: レポート設定、スケジュールされたレポート、サブスクリプション、自動配信。

**より少ないオプションではありません。** トークンが期限切れ、レート制限なし、ベンダーAPIの変更なし、およびパータスクの請求書なしのトークンはありません。 1日1回必要は、ライブ統合よりも厳密に優れています。 その弱点はレイテンシーであり、静かな故障モードです - セットアップとstalenessチェックは`paths.md`にあります。

---

## 5. 本当に何も

見た目よりもレアなが、実は、古いオンプレミスや垂直系は、全く外面がありません。

正直に言って、その選択肢を残してほしい。

``````text
ストレート回答: JobBoss オンプレミスは API がなく、Zapier では対応していません。 いいえ
詳しくはこちら

働く2つのこと:
  - 手動でCSVにエクスポートできます。そのファイルを毎週ドロップすると、すべて
    ダウンストリームは、それから動作します。
  - PDFをメールする予定されているレポート機能があります。 Messier は解析します。
    但し自動。

CSV はより信頼性が高い。試してみたい?
``````

作業の不利なことは、壊れやすい画面をスクレイピングするよりも有用ではありません。所有者は維持できません。

---

## 調査結果報告

何かを造る前に、発見されたものや、それが何を意味するのかを時間通りに述べます。

``````text
ServiceTradeはClaudeコネクタディレクトリにはありませんが、Zapierの
必要なものをカバーするワークオーダー検索で。

1つのこと:あなたのボリュームで、ザピアの有料層にこの土地。 知っておく価値
ビルドする前に。

セットアップは、あなたの側で約20分。それで歩いてみたいですか?
``````

発見がきれいな文書化された API を立ち上げる場合でも、コンテクストはビルドパスではなく、ビルドパスは Zapier または Zapier がツールを欠いているときにスケジュールされたエクスポートです。

コスト、労力、ブロッカーを3ラインで。オーナーが決めるのに十分です。

---

<details>
<summary>原文を開く</summary>

````text
# Discovery

This file gives instructions on how to discover ways to connect to the named tool, in a specific order. Once a section turns up a match, stop — no need to go down the other paths. Most of the time something already exists, and finding it takes ten minutes against an hour of building.

---

## 1. Search Claude native connectors

**Primary — `ToolSearch`.** Check whether Claude can already reach this tool:

1. Call `ToolSearch` with the exact product name as the query, e.g. `ToolSearch({query: "ServiceTrade", max_results: 5})`.
2. If that returns nothing relevant, retry once with the vendor's category instead of the brand name (e.g. `"field service management"`).

`ToolSearch` only finds connectors already configured for this session — a miss here doesn't rule out a server existing that just hasn't been added yet. A hit may come back twice, as the owner's own entry and as the plugin's `small-business:<name>` registration; that is one connector: use whichever entry is authorized, the owner's if both (`../../../shared/connector-neutrality.md`, "One connector, two registrations").

**Secondary — search the MCP Registry.** If `ToolSearch` comes up empty, check whether an MCP server exists for this tool anywhere in the open ecosystem:

1. Check `ToolSearch` for a `SearchMcpRegistry` tool — some hosts expose this natively. If it's available, call it with the product name.
2. Otherwise, call `WebFetch` on `https://registry.modelcontextprotocol.io/v0.1/servers?search=<exact product name>` — a public, no-auth API with the same underlying data.

If any of the above turns up a match, this is the answer: guiding the owner through connecting it is the whole job, and the best outcome. Otherwise, continue to section 2.

---

## 2. Search Zapier connections

**Primary path — the Zapier MCP is present.** This plugin declares it in `.mcp.json`, so this is normally the case:

1. Call `ToolSearch` for `discover_zapier_actions` — Zapier's own app/action discovery tool — then run it with the exact product name from Step 1.
2. If it's listed, check for the specific trigger or action this use case needs, not just that the app itself is on Zapier. An app that is on Zapier but lacks the one action the scope needs is not a match — say so plainly and continue to section 3.

**Fallback — the Zapier MCP isn't installed or isn't reachable.** Check the public app directory directly instead:

1. WebFetch `zapier.com/apps/<product-slug>/integrations.md` — the markdown mirror, not the HTML page — to see if the app is listed and what it integrates with.
2. Treat this as lower-confidence than the MCP path — it confirms the app exists on Zapier, but not which specific trigger or action is available. Confirm that once the MCP connection is available.
3. If it's still unclear which surface to use, `zapier.com/llms.txt` and `zapier.com/.well-known/ai-catalog.json` are Zapier's own machine-readable indexes of its discovery surfaces (MCP, SDK, app directory) — a map of where to look, not a search tool themselves.

**Fit and cost.** Zapier is a good fit when the need is a lookup or an action on demand, the volume is low, or the alternative is a fragile custom build. It is a poor fit for pulling large volumes of historical data, or anywhere a per-task cost would add up — Zapier bills per task. See `zapier.com/pricing.md` for plan tiers and how tasks are billed before committing to this path; the estimate goes in front of the owner (`use-zapier.md`, "Estimating the task bill").

If no connection is found for this app or service, continue to section 3.

---

## 3. Search for a documented API

Most modern SaaS has an API, even when the pricing page doesn't mention it. This is for context on what's technically possible — never a path to hand-build against, per the skill's own rule.

1. WebFetch `docs.<vendor>.com` or `developer.<vendor>.com` — most vendors publish API docs at one of these.
2. If neither resolves, search the vendor's support knowledge base for "API," and check the owner's account settings for an API key section — a key section is proof one exists even when undocumented.
3. If still nothing, check the vendor's community forum for integration questions — API existence often surfaces there before it's officially documented.

What to establish once found — auth, endpoints, and limits; skip the SDK docs, tutorials, and marketing pages:

| Question | Why it matters |
|---|---|
| Auth method | OAuth and tokens are fine. Password-only is a problem worth flagging. |
| Rate limits | Determines whether a daily pull is viable |
| The specific endpoints needed | Not the whole API, just what Step 1 scoped |
| Whether the owner's plan includes API access | Frequently gated to higher tiers — check before building |
| Whether writes are supported | Determines what is possible, and what gates are needed |
| The changelog | How often the API breaks — context on the tool's overall reliability, even though nothing gets built against it |

**Check the plan tier early.** Building against an API the owner's subscription doesn't include is a wasted afternoon, and it happens often.

**Documented API or not, this never stops the search — it's context for what you'll say next, never a build path.** Continue to section 4.

---

## 4. Check for a scheduled export

Underrated and often the best answer.

Many systems can email a report or drop a CSV on a schedule — daily, weekly, monthly. If the need is "pull work orders each morning," a scheduled export into a watched inbox does it with almost nothing to break, and nothing to connect on Claude's side — the owner configures it in their own settings.

Where to look: reporting settings, scheduled reports, subscriptions, automated delivery.

**This is not a lesser option.** It has no tokens to expire, no rate limits, no vendor API changes, and no per-task bill. For a once-daily need it is often strictly better than a live integration. Its weakness is latency and a quiet failure mode — the setup and the staleness check are in `paths.md`, section 3.

---

## 5. Genuinely nothing

Rarer than it looks, but real — some older on-premise and vertical systems have no external surface at all.

Say so honestly, and give the options that remain:

```
Straight answer: JobBoss on-premise has no API and isn't on Zapier. Nothing
clean here.

Two things that would work:
  - It can export to CSV manually. If you drop that file weekly, everything
    downstream works from it.
  - There's a scheduled report feature that emails a PDF. Messier to parse,
    but automatic.

The CSV is more reliable. Want to try that?
```

An honest no with a workaround is more useful than a fragile screen-scraping build the owner cannot maintain.

---

## Reporting the finding

Before building anything, state what was found and what it means in time:

```
ServiceTrade isn't in the Claude connector directory, but it's on Zapier
with work-order searches that cover what you need.

One thing: at your volume this lands on Zapier's paid tier. Worth knowing
before we build.

Setup is about twenty minutes on your side. Want me to walk you through it?
```

Remember the rule from the skill: even when the discovery turns up a clean documented API, that is context, not a build path — the build path is Zapier, or a scheduled export when Zapier lacks the tool.

Cost, effort, and blocker in three lines. That is enough for the owner to decide.
````

</details>
