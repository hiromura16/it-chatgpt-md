# Zapierを使う

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-connector/reference/use-zapier.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-connector/reference/use-zapier.md`

# Zapierを使う

発見がネイティブのClaudeコネクタを上回らないときのビルドパス。このファイルは、Zapier MCPサーバー自体を使用してカバーします。アプリやアクションが存在するかどうかを認証し、アプリのアカウントを接続し、名前付きスコープを正確に操作することができます。所有者の実際の使用例からステップ1、およびタスク請求書からテストします。

---

## 2つのモード — 誰が、大声で言う

**オンデマンドアクション(デフォルト)。** ZapierのMCPサーバーは、ツールのアクションを明示し、Claudeはスキルが実行されるときのみ呼び出します。何も予定されていない、polls、Zapは所有者のダッシュボードに存在せず、実際の使用時にのみタスクが焼く。これはほとんどのスコープが必要である - 朝の短い実行時にリードプル、所有者が尋ねるときにレコードの検索結果。以下のすべてのステップは、このモードです。

**Zap(例外)** クラウドなしで実行されるZapierの側面の立った自動化 — イベントの火災、Zapは、クロックの周りに行動します。 誰もがClaudeに話している間に、所有者が何かを起こる必要があるときだけビルドします。 実行し、自分自身で請求し続けるので、それは明示的に同意のステップに名前付けられます。つまり、今から6か月の所有者のダッシュボードで識別できます(「Claude:ServiceTradeオープンワークオーダー」ではなく、「Zap 47」)。テストランパスの後にのみオンにします。

所有者は「Zapier」とZappsを聞いています。ビルドがオンデマンドアクションである場合は、「ザップなし、背景には何も実行されません。 Zapierはただパイプです」と、所有者は見えない機械がインストールされていることを疑問に思います。

---

## ステップ1 — Zapierに認証

何もしない前に、これは既に接続されているかどうかを確認してください。`ToolSearch` for `discover_zapier_actions` 呼び出します。解決しない場合は、`authenticate` / `complete_authentication`のペアのみが現れます。 Zapierはまだ接続されていません。

**接続されていない場合:** プラットフォームの Zapier 認証ツールを呼び出します。 認可URLを返し、所有者と共有して、ブラウザで完了するように依頼します。 工具セットの残りは、終了したら自動的に使用可能になります。 リダイレクトページエラーが発生した場合は、所有者が自分の設定ページから再試行します。コールバックURLや認証コードをチャットに貼り付けるように依頼しないでください。これは、Transcriptでクレデンシャルを置き、そのスキル禁止のステップ3です。

これはZapierプラットフォーム接続のみを認証します。 **なし** 特定のアプリ (ServiceTrade, QuickBooks) です。これはステップ 3 です。以下、アプリごとに別のステップです。

---

## ステップ2 — アプリとアクションが存在するかどうかを確認します

コール `discover_zapier_actions` スキルのステップ1から正確な製品名で、カウントを読んでください: read/write/search アクション合計とカテゴリ。 何も戻らないと、アプリはZapierにはありません - `discovery.md`セクション3を続けてください。 **`selected_api` はこの呼び出しから動詞を来る必要があります。決して推測するか、それを組み立てることはありません。** Zapierの独自の例: Gmailは`GoogleMailV2CLIAPI`であり、`GmailCLIAPI`ではありません。

次に、スコープからアクションを選択し、アプリページからではなく、検索または読み取りアクションを見つけ、最も少ない書き込み操作で、ステップ1を定義したものを正確に配信し、他のすべてのアプリが提供することを無視します。 所有者のスコープがアクションが返らないフィールドを必要とする場合、そのアクションが何かを調達する前に各フィールドをチェックしてください。それは、ビルド前の表面に偏差です。 Zapierにあるアプリは、スコープのニーズが一致していない特定のアクションを欠いている。なぜ、普通に、そして続行するのかを言う`discovery.md`セクション3。

---

## ステップ3 — アプリのアカウントを自分で接続する

コールセンター `manage_zapier_connections` とりあえず `selected_api` ステップ2から接続の確認まで それでも存在しなかった場合、auth URL (Zapier はそれを呼び出す `connectAuthUrl` 独自のエラーテキスト) を返します。所有者と共有し、Zapier のページに接続したか確認するように依頼します。 所有者は、Zapierのページに自分のツールに署名します。, チャットでは決してありません; 彼らは行うまで実行することはできません。, 自然な同意の瞬間をクリック. それから:

1. コールセンター `list_zapier_connections` 新規登録 `connection_id` .
2. コール `manage_zapier_connections` 再びそれで `connection_id` `default_connection_id` . **アプリは、アクションが実行できる前にデフォルト接続が必要です。1つの接続のみで動作します。** これは、設計: Zapier は、複数のアカウントが存在するとき、所有者が無声に 1 つを選ぶよりもむしろ意識的に選択します。.
3. **所有者が同じアプリの複数のアカウントを持っている場合** (2 Slack のワークスペース、個人的および仕事 Gmail)、その1つがデフォルトであると戦うことはありません。接続の特定の `connection_id`をそれぞれ `execute_zapier_read_action`/ `execute_zapier_write_action` に渡します。

---

## ステップ4 — アクションを有効にし、スコープにトリムします

`enable_zapier_action` と `selected_api` の特定のアクションステップ 2 が選択された、`app_display_name` でコールします。したがって、「Gmail」 として読み込まれた確認は、未加工 API ID を決してありません。

**メニューのようにエンアブリングは動作しません。** 削除、送信メール、および未加工 API リクエストを含むすべてのアクションで名前付きアクションがオンにされず、 1 つのアクションが関連するバンドル(「検索」アクションの呼び出しを 4 つ有効にする)に切り替えることができることが可能。 そのため、毎回:有効にし、`inspect_zapier_actions`を呼び出して、実際に何をしているのかを読んで、`disable_zapier_action` とすべてのスコープの名前がなかった。 出荷リストは、承認されたスコープに正確にマッチします。読み取り専用リードプルを承認した所有者は、聞いたことがないライブ削除アクションで終わる必要はありません。

呼び出しがメッセージに失敗した場合:

``````text
デフォルト接続は、Outreach に設定されていません。実行前に必須です
アクション。
``````

ステップ3は完了していませんでした。エラーメッセージ自体は修正の名前です。デッドエンドとして扱うのではなく、それに従ってください。

---

## ステップ5 — オーナーの実際のユースケースからテストする

1. コールセンター `inspect_zapier_actions` とりあえず `tool_name` 読み取りアクションステップ2を選択した場合は、そのパラメータのスキーマを取得します。
2. **あいまいなマッチを慎重に解決します。** 所有者が部分的または曖昧な情報を与えた場合 — 姓、いくつかのクローズマッチの検索用語 — 返された1つの結果は正しいものではない。 候補者を列挙し、所有者が推測するのではなくピックをするようにしましょう。
3. コール `execute_zapier_read_action` 、 引き出された実際のデータを表示し、正しいかどうかを尋ねます。 接続を確認する唯一の方法は、実際のデータを読み込み、静かにマップされていないものはありません。

**アクションを書くと、同じスクラッチニーと確認ゲートが得られる。** それらは現実的、しばしば不可逆的な副作用を持っている - 疑わしいときはいつでもターゲットを確認し、すべての書き込みは所有者が尋ねたものに関係なく承認ゲートを取得します。

---

## タスク請求書の見積もり

タスクごとのZapierの請求書 — ほぼ全ての`execute_zapier_*_action`呼び出しが実行されます。 見積もりは、ビルド前に所有者の前で行われます。

1. **ボリューム:** 月々の呼び出し数が、オーナーの自数字から1ヶ月ほどかかります。40件の作業注文は1か月約1,200です。
2. **層:** 参照します。 `zapier.com/pricing.md` 現在の計画とタスクの許容. **メモリからの価格を引用しない** — Zapier 変更層および許容定期的に.
3. **過度:** 限界を過ぎたとおり、呼び出し停止や請求が過度に変化するかどうかは計画が異なります。 未使用の計画は無声です。 「この休憩方法」を参照してください。

**もしZapなら、** 算術の変更: タスクを経由するすべてのレコードで実行されるすべてのアクションステップは、タスクが最も狭い条件で、スコープが定義するZapierのステップをすぐに配置し、イベントごとにステップをカウントします。 フィルタアウトは、フルランよりも安く、ほとんどのスコープはサブセット(ワーク注文を開く、すべての作業注文ではなく)のみを望む。 月札の一番大きいレバーはフィルターです。

ボリュームが一枚の請求をabsurdにした場合 — 2千レコードの毎晩プル — ストップして言うと、唯一のオプションとして悪いZapier法案を提示するのではなく、明らかに。 これは、アプリの生APIに対して手書きする理由ではありません。 スケジュールされたエクスポート( `discovery.md` , セクション 4)は通常、そのボリュームで正しい答えです。

---

## こんなことが壊れる

- **所有者は、Zapier内のアプリアカウントを切断します** 一度にその接続を使用してすべての呼び出しを破る。
- **Zapierはトリガーやアクションバージョンを非推奨に** , 通常、彼らの変更履歴に通知し、所有者が見える場所なし.
- **タスクの制限が到達される** 所有者の計画設定に応じて静かに呼び出しをブロックすることができます。

失敗のシグネチャは、エラーが全くない3つと同じです。**証明された空までZapierの行為からの空の出力は壊れます** — `inspect_zapier_actions` (または、Zap、その実行履歴) を「レコードなし」と報告する前にチェックします。

---

## ツールセット

| ツール | は、 |
|---|---|
| `discover_zapier_actions` | Zapierのアプリカタログを検索する — `app` は、無料のテキストクエリです。 |
| `inspect_zapier_actions` | 現在、アプリ/アクションを有効にし、実行前に正確なスキーマを解決するという点を調べます。実行中の呼び出しの前にこれを呼び出してください。アクション名は決して推測しません。直観的ではなく、失敗します |
| `enable_zapier_action` | アプリのアクションを有効にします。, 使用します。 `selected_api` から `discover_zapier_actions` |
| `disable_zapier_action` | アクションを解除 — 有効化後、トリムステップ |
| `list_zapier_connections`* | 所有者の接続されたアカウントをアプリにリストする |
| `manage_zapier_connections`* | 新しいアカウントと/またはアプリのデフォルト接続を設定する |
| `execute_zapier_read_action` | 検索/読み取りアクションを実行 |
| `execute_zapier_write_action` | 書き込み/作成アクションを実行します。 — リアルで、しばしば不可逆な副作用 |

\* ドキュメントは未だ `docs.zapier.com/mcp/how-tools-work.md` (下記参照)、手順3はどのステップに依存するか。

Zapier独自のツールの説明は、古い名前を言及する場合があります。 `list_enabled_zapier_actions` — もはや存在しません。代わりに`inspect_zapier_actions`を使用してください。

---

## 参考資料

**ザーバー:**

- `zapier.com/apps/&lt;slug>/integrations.md` — アプリごとのトリガーとアクション
- `zapier.com/pricing.md` — 現在の計画の入札とタスク請求
- `zapier.com/llms.txt` — Zapierの機械読みやすいドキュメントインデックス
- `zapier.com/.well-known/ai-catalog.json` — ZapierのMCPサーバー、SDK、アプリディレクトリのディスカバリーマニフェスト
- `docs.zapier.com/mcp/how-tools-work.md` — 上記、マークダウンミラーのメタツール

**クラウデ:**

- `code.claude.com/docs/en/mcp.md` — Claude Code が MCP サーバー、マークダウンミラーに接続し、管理する方法
- `support.claude.com/en/articles/13837440-use-plugins-in-claude` — プラグインのバンドルコネクタを含む、Claude Coworkで具体的に動作する

---

<details>
<summary>原文を開く</summary>

````text
# Use Zapier

The build path when discovery turned up no native Claude connector. This file covers using the Zapier MCP server itself: authenticating, checking whether an app or action exists, connecting the app's account, enabling exactly the actions the scope named, testing against the owner's actual use case from Step 1 of the skill, and the task bill.

---

## Two modes — say which one, out loud

**On-demand actions (the default).** Zapier's MCP server exposes the tool's actions and Claude calls them only when a skill runs. Nothing is scheduled, nothing polls, no Zap exists in the owner's dashboard, and tasks burn only on actual use. This is what most scopes need — a lead pull when the morning brief runs, a record lookup when the owner asks. Every step below is this mode.

**A Zap (the exception).** A standing automation on Zapier's side that runs without Claude — event fires, Zap acts, around the clock. Build one only when the owner needs something to happen while nobody is talking to Claude. It keeps running and billing on its own, so it gets named in the consent step explicitly, named so it is identifiable in the owner's dashboard six months from now ("Claude: ServiceTrade open work orders," not "Zap 47"), and turned on only after a test run passes.

Owners hear "Zapier" and picture Zaps. If the build is on-demand actions, say so — "no Zaps, nothing runs in the background, Zapier is just the pipe" — or the owner will wonder what invisible machinery got installed.

---

## Step 1 — Authenticate to Zapier

Check whether this is already connected before doing anything else: call `ToolSearch` for `discover_zapier_actions`. If it doesn't resolve — only an `authenticate` / `complete_authentication` pair of tools show up — Zapier isn't connected yet.

**If not connected:** call the platform's Zapier authentication tool. It returns an authorization URL — share it with the owner and ask them to complete it in their browser. The rest of the tool set becomes available automatically once they finish. If the redirect page errors out, have the owner retry from the connector's own settings page; never ask them to paste the callback URL or an authorization code into chat — that puts a credential in the transcript, which Step 3 of the skill forbids.

This authenticates the Zapier platform connection only — it is **not** yet the specific app (ServiceTrade, QuickBooks, whatever). That's Step 3, below, and it's a separate step per app.

---

## Step 2 — Check whether the app and action exist

Call `discover_zapier_actions` with the exact product name from Step 1 of the skill, and read back the counts: read/write/search action totals and category. If nothing comes back, the app isn't on Zapier — continue with `discovery.md`, section 3. **`selected_api` must come verbatim from this call — never guess or construct it.** Zapier's own example: Gmail is `GoogleMailV2CLIAPI`, not `GmailCLIAPI`.

Then pick the actions from the scope, not from the app page: find the one search or read action, and the fewest write actions, that deliver exactly what Step 1 defined, and ignore everything else the app offers. Check each action's fields before promising anything — if the owner's scope needs a field the action doesn't return, that is a deviation to surface before building, not after. An app that is on Zapier but lacks the specific action the scope needs is not a match; say why, plainly, and continue with `discovery.md`, section 3.

---

## Step 3 — Connect the app's own account

Call `manage_zapier_connections` with the `selected_api` from Step 2 to check the connection. If none exists yet, it returns an auth URL (Zapier calls it `connectAuthUrl` in its own error text) — share it with the owner and ask them to confirm once they've connected on Zapier's page. The owner signs into their tool on Zapier's page, never in chat; nothing can run until they do, which makes the click the natural consent moment. Then:

1. Call `list_zapier_connections` to find the new `connection_id`.
2. Call `manage_zapier_connections` again with that `connection_id` as `default_connection_id`. **An app requires a default connection before any of its actions can run — even with only one connection.** This is by design: Zapier makes the owner choose consciously rather than picking one silently when multiple accounts exist.
3. **If the owner has multiple accounts for the same app** (two Slack workspaces, a personal and a work Gmail), don't fight over which one is default — pass that connection's specific `connection_id` on each `execute_zapier_read_action` / `execute_zapier_write_action` call instead.

---

## Step 4 — Enable the action, then trim to the scope

Call `enable_zapier_action` with the `selected_api` and the specific action Step 2 chose, plus `app_display_name` so confirmations read as "Gmail," never a raw API ID.

**Enabling does not behave like a menu.** An enable call with no action named turns on every action the app has — including delete, send-email, and raw API request — and enabling one action can switch on a related bundle (asking for one "find" action may enable four). So, every time: enable, then call `inspect_zapier_actions` to read back what is actually on, then `disable_zapier_action` for everything the scope didn't name. The shipped list matches the approved scope exactly — an owner who approved read-only lead pulls must not end up with a live delete action they never heard about.

If a call still fails with a message like:

```
No default connection is set for Outreach, which is required before running
its actions.
```

Step 3 above wasn't completed — the error message itself names the fix; follow it rather than treating it as a dead end.

---

## Step 5 — Test against the owner's actual use case

1. Call `inspect_zapier_actions` with the `tool_name` for the read action Step 2 chose, to get its exact parameter schema.
2. **Resolve ambiguous matches carefully.** If the owner gave partial or ambiguous information — a first name, a search term with several close matches — a lookup returning one result is not proof it's the right one. Enumerate the candidates and let the owner pick rather than guessing.
3. Call `execute_zapier_read_action`, show the real data it pulled, and ask if it's correct. That's the only way to confirm the connection is reading their actual data and nothing quietly wasn't mapped.

**Write actions get the same scrutiny plus a confirmation gate.** They have real, often irreversible side effects — confirm the target whenever there's any doubt, and every write gets an approval gate regardless of what the owner asked for.

---

## Estimating the task bill

Zapier bills per task — roughly, every `execute_zapier_*_action` call that runs. The estimate goes in front of the owner before any build.

1. **Volume:** how many calls per month, from the owner's own numbers in Step 1. 40 work orders a day is about 1,200 a month.
2. **Tier:** see `zapier.com/pricing.md` for current plans and task allowances. **Never quote pricing from memory** — Zapier changes tiers and allowances regularly.
3. **Overage:** say what happens past the limit — plans differ on whether calls pause or bill as overage. A paused plan is silent; see "How this breaks."

**If it is a Zap,** the arithmetic changes: every action step that runs on every record that gets through is a task, so count steps per event, and put a Filter by Zapier step immediately after the trigger, before any action that costs a task, on the narrowest condition the scope defines. Filtered-out runs are cheaper than full runs, and most scopes only want a subset (open work orders, not all work orders). That filter is the single biggest lever on the monthly bill.

If the volume makes per-task billing absurd — a nightly pull of two thousand records — stop and say so plainly rather than presenting a bad Zapier bill as the only option. This is still not a reason to hand-build against the app's raw API; a scheduled export (`discovery.md`, section 4) is usually the right answer at that volume.

---

## How this breaks

- **The owner disconnects the app account inside Zapier**, which breaks every call using that connection at once.
- **Zapier deprecates a trigger or action version**, usually with notice in their changelog and nowhere the owner looks.
- **The task limit is reached**, which can block calls silently depending on the owner's plan settings.

The failure signature is the same for all three: nothing errors, it just produces nothing. **Empty output from a Zapier action is broken until proven empty** — check `inspect_zapier_actions` (or, for a Zap, its run history) before reporting "no records."

---

## The tool set

| Tool | Does |
|---|---|
| `discover_zapier_actions` | Searches Zapier's app catalog — `app` is a free-text query |
| `inspect_zapier_actions` | Inspects currently enabled apps/actions and resolves the exact schema before executing. Call this before every execute call — never guess action names, they aren't intuitive and will fail |
| `enable_zapier_action` | Enables an action for an app, using the `selected_api` from `discover_zapier_actions` |
| `disable_zapier_action` | Removes an action — the trim step after every enable |
| `list_zapier_connections`* | Lists the owner's connected accounts for an app |
| `manage_zapier_connections`* | Connects a new account and/or sets the app's default connection |
| `execute_zapier_read_action` | Runs a search/read action |
| `execute_zapier_write_action` | Runs a write/create action — real, often irreversible side effects |

\* Not documented in `docs.zapier.com/mcp/how-tools-work.md` (see References below), and what Step 3 depends on.

Zapier's own tool descriptions sometimes reference an old name, `list_enabled_zapier_actions` — that tool no longer exists; use `inspect_zapier_actions` instead.

---

## References

**Zapier:**

- `zapier.com/apps/<slug>/integrations.md` — per-app triggers and actions
- `zapier.com/pricing.md` — current plan tiers and task billing
- `zapier.com/llms.txt` — Zapier's machine-readable documentation index
- `zapier.com/.well-known/ai-catalog.json` — Zapier's discovery manifest for its MCP server, SDK, and app directory
- `docs.zapier.com/mcp/how-tools-work.md` — the meta-tools referenced above, markdown mirror

**Claude:**

- `code.claude.com/docs/en/mcp.md` — how Claude Code connects to and manages MCP servers, markdown mirror
- `support.claude.com/en/articles/13837440-use-plugins-in-claude` — how plugins, including bundled connectors, work in Claude Cowork specifically
````

</details>
