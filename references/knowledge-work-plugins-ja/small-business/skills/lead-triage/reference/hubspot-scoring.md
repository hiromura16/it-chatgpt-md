# HubSpot のスコアリング — リードトリアージ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-triage/reference/hubspot-scoring.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-triage/reference/hubspot-scoring.md`

# HubSpot のスコアリング — リードトリアージ

フィールド名、スキャリング重量、および ICP のデフォルト。

---

## プルするフィールド

| HubSpot フィールド | 用途 |
|---|---|
| `firstname`, `lastname` | ディスプレイ |
| `company` | ディスプレイ。通常、空 - 関連する会社の`name`を好む、以下。 |
| `email` | フォローアップドラフト受取人 |
| `lifecyclestage` | フィルター(キープリード、MQL) |
| `hs_lead_status` | フィルター(非修飾される除外して下さい) + tie壊れ目 |
| `jobtitle` | 権限タイブレイク |
| `hs_buying_role` | 権限タイブレイク |
| `num_associated_deals` | 結束 — パイプラインを取り付けたアウトランクを無しに |
| `hs_is_unworked` | テイブレイク — `true` は、誰もまだ触れていないという意味です。 |
| `createdate` | 緊急性 — リードエイジ |
| `notes_last_updated` | レイテンシのペナルティ。 HubSpot はこの "Last Activity Date" をラベル付けします。 いいえ `hs_last_activity_date` コンタクトオブジェクトでは、一つは見ていません。 |
| `num_notes` | メモボディのフェッチを以下にフィルターする - カウントだけでキーワード信号を発射できません |
| `hs_sales_email_last_replied` | エンゲージメント — 返信信号 |
| `hs_email_open` | エンゲージメント — オープンカウント(30日以内にのみ使用) |
| `hs_analytics_last_visit_timestamp` | エンゲージメント — サイト訪問 |
| `num_contacted_notes` | エンゲージメント — アウトリーチボリューム |

### コンタクトではなく、当社レコードに住んでいる会社に適したフィールド

`industry` と `numemployees` はコンタクトオブジェクトに存在しますが、ほとんど決してありません
記入。 ポップアップされたコピーは、連絡先に関連する会社に住んでいます。
代わりにそれらを引きます:

| 営業品目 | 用途 |
|---|---|
| `name` | ディスプレイ — 実際の会社名 |
| `industry` | 会社の適合 |
| `numberofemployees` | 会社のフィット — 正確なヘッドカウント |
| `hs_employee_range` | 会社のフィット — フォールバック時 `numberofemployees` 空 |

それぞれのリードに関連した会社をフェッチし、そこからフィットする読み込みます。 唯一の落下
コンタクトレベルに戻る `industry` / `numemployees` 関係がない場合
社内全社

### 濃縮脚:関係会社がないとき

ポータル内のすべてのリードが会社を持たないとき
協会、会社は板および次元を渡るスコア5に合います
何も貢献しません。 接続された鉛データコネクタで、ApolloまたはClay、
ピア/ `../../../shared/connector-neutrality.md` — ギャップを埋める
代わりに、リードのメールドメインが平らにスコアリング:

1. 関連する会社やビジネスメールドメインなしでリードを集める
   (スキプ・ギム、アウトルック、ヤフー、icloudなど)。
2. **カウントを言い、一度に尋ねる。** 充実度は計測されます。各行が消費する
   クレジット。 *「32 リードは、ファイルには会社がありません。それらに彼らのからそれらを豊かに
   ドメインがClayで約32クレジットを消費します。先に進むか?* 実行するだけ
   はい、この実行の場合。 つまり、下のフラット梯子はそれらの行に適用されます。
3. ドメインでエンリッチ:
   - **クレイ:** `find-and-enrich-company` ドメイン、業界を読み取り、
     返された会社データポイントから従業員数。 バッチスルー
     `find-and-enrich-list-of-contacts` コネクターがそれをのために提供するとき
     全体セット。
   - **アポロ:** `apollo_organizations_enrich` ドメインごとの読み込み
     `industry` と `estimated_num_employees`
4. スコア会社は同じテーブルを使用して、豊富な値から一致します
   関連する会社。それらの行をマークします。 洞窟内の「豊かさからフィット」。
5. **決してこのスキルからCRMに戻って、強化されたフィールドを書き留めないでください。**
   書記の後ろに、 `crm-autopilot` 衛生的な実行として提供
   所有者が会社のレコードを作成したいと望むなら、ゲート。

鉛データコネクターがなければ、またはいいえ、フラット スコアの梯子は立ちます。

### 緊急スキャンのためのノートボディをフェッチ

緊急キーワードは、メモ*bodies*に住んでいるし、メモの本文はエンゲージメントです。
連絡プロパティプルに到着しません。 `num_notes` メモだけ
存在; +15 キーワード信号は、実際に身体が読み込まれなければ火をつけません。

APIをフラッシングすることなく、どのようにして行うか:

1. リードを全て取得します。 *with* は、メモキードシグナル(暫定スコア)です。
2. 関連するノートをトップのためにのみフェッチ ~25 暫定スコアによってリード — または
   あらゆるリードに `num_notes` > 25 より少しの場合には 0 はノートを持って下さい。
3. コンタクト→ノート会を経由して、メモボディを読みます
   ( `hs_note_body` ). 1つのリードあたりのノートの1ページ, 最新は十分です.
4. 緊急キーワードのボディをスキャンし、+15で再スコアをスキャンします。
   キーワードがヒット。メモが存在していたときに洞窟で言うが、フェッチされていない
   (キャップを裏切る) 主張するのではなく、何も含まれていません。

---

## スコアリングモデル(0～100コンポジット)

四次元、それぞれ0〜25。複合材のサム。

### エンゲージメント (0–25)
過去30日間に信号をカウントするだけです。 古い信号は0をスコアします。

| 信号信号 | 会員特典 |
|---|---|
| 返信メール: 返信メールアドレス: 返信メール: 返信 | +15 |
| お電話にてのご予約は、7日前までに承っております。 | +8 |
| 過去7日間のサイト訪問 | +5 |
| >3 アウトリーチの試み、応答なし | −5 |

### 会社の適合(0〜25)
所有者が1つを述べていない場合、デフォルトIPC:業界、従業員1〜50人。

| マッチ | 会員特典 |
|---|---|
| 業界別+サイズ 両試合 ICP | 25 |
| サイズマッチ、業界不明 | 15 |
| 業界マッチ、サイズ不明 | 12 |
| ネザーの試合または未知の両方 | 5 |

### 緊急事態(0–25)

| 信号信号 | 会員特典 |
|---|---|
| 注意には、上記のメモを必ず読み込む必要があります。 `num_notes` 単独でこのことを防げることはできません。 | +15 |
| リードエイジ7〜21日(プライムフォローアップウィンドウ) | +10 |
| リード年齢 &lt;7日 | +5 |
| リード年齢 >60日 | −5 |

### レジテンシーペナルティ(コンポジットから引き寄せ)

| 最終アクティビティ | サブトラクト |
|---|---|
| &lt;24時間前 | −25 |
| 1〜3日前 | −10 |
| 4〜7日前 | −5 |
| >7日前 | 0 |

---

## カスタム ICP (ランタイムオーバーライド)

実行時にICPをステータス(「SaaS、10～100人の従業員に焦点を合わせる」)場合は、そのセッションのみに適用されます。

---

## スコアが平らに出てくるとき

記録されたエンゲージメントスコアのないCRMは、すべてのリードが同じです: 10 リード, 10
0の同一の複合体。 ソート
同一のスコアは任意順序を作り出し、優先としてそれを示す
何も言わないよりもリストが悪いです。

**ランクリストを表示する前に、このチェックをしてください。** 上部と下部の合成物がない場合
10点未満でモデルが分かれていないので、そう言ってください。
普通:

> *「これらのリードスコアはほぼ同じです。あなたのCRMは、ログされたメール、呼び出しはありません、
> またはサイト訪問のために、エンゲージメントと適合信号はすべて空です。 ここでは
> 彼らがCRMが知っているかによって注文されます。*

それから合成ではなくこの梯子によって発注し、のようなラベルをして下さい:

1. `hs_lead_status` — `NEW` 空前に `IN_PROGRESS`
2. `hs_is_unworked` = `true` 誰もまだ触れていない
3. `hs_buying_role` — 含まれる `DECISION_MAKER` , その後 `CHAMPION` , 残りの部分
4. `jobtitle` — 上級者の言葉 (部長、取締役、部長)
5. `num_associated_deals` 既に接続されているプロテクション1
6. `createdate` 最新記事

**決してスコアとして梯子の発注を提示しません。** 「CRM信号で注文」として表示
数値のスコア欄を完全にドロップすると、所有者は読み込まれません
存在しない精度。

---

<details>
<summary>原文を開く</summary>

````text
# HubSpot Scoring — lead-triage

Field names, scoring weights, and ICP defaults.

---

## Fields to pull

| HubSpot field | Used for |
|---|---|
| `firstname`, `lastname` | Display |
| `company` | Display. Usually empty — prefer the associated company's `name`, below. |
| `email` | Follow-up draft recipient |
| `lifecyclestage` | Filter (keep Lead, MQL) |
| `hs_lead_status` | Filter (exclude Unqualified) + tie-break |
| `jobtitle` | Authority tie-break |
| `hs_buying_role` | Authority tie-break |
| `num_associated_deals` | Tie-break — a lead with pipeline attached outranks one without |
| `hs_is_unworked` | Tie-break — `true` means nobody has touched it yet |
| `createdate` | Urgency — lead age |
| `notes_last_updated` | Recency penalty. HubSpot labels this "Last Activity Date". There is no `hs_last_activity_date` on the contact object — do not look for one. |
| `num_notes` | Pre-filter for the note-body fetch below — a count alone cannot fire the keyword signal |
| `hs_sales_email_last_replied` | Engagement — reply signal |
| `hs_email_open` | Engagement — open count (use only if within 30 days) |
| `hs_analytics_last_visit_timestamp` | Engagement — site visit |
| `num_contacted_notes` | Engagement — outreach volume |

### Company fit fields live on the COMPANY record, not the contact

`industry` and `numemployees` exist on the contact object but are almost never
filled in. The populated copies live on the company associated with the contact.
Pull those instead:

| COMPANY field | Used for |
|---|---|
| `name` | Display — the real company name |
| `industry` | Company fit |
| `numberofemployees` | Company fit — exact headcount |
| `hs_employee_range` | Company fit — fallback when `numberofemployees` is empty |

Fetch the associated company for each lead, then read fit from there. Only fall
back to the contact-level `industry` / `numemployees` if there is no associated
company at all.

### The enrichment leg: when there is no associated company

When every lead in a portal has no company
association, company fit scores 5 across the board and the dimension
contributes nothing. With a lead-data connector connected — Apollo or Clay,
peers per `../../../shared/connector-neutrality.md` — fill the gap from the
lead's email domain instead of scoring it flat:

1. Collect the leads with no associated company and a business email domain
   (skip gmail, outlook, yahoo, icloud and the like — nothing to enrich).
2. **Say the count and ask once.** Enrichment is metered: each row spends
   credits. *"32 leads have no company on file. Enriching them from their
   email domains costs roughly 32 credits in Clay. Go ahead?"* Run only on a
   yes for this run; a no means the flat ladder below applies to those rows.
3. Enrich by domain:
   - **Clay:** `find-and-enrich-company` per domain, reading industry and
     employee count from the returned company data points. Batch through
     `find-and-enrich-list-of-contacts` when the connector offers it for the
     whole set.
   - **Apollo:** `apollo_organizations_enrich` per domain, reading
     `industry` and `estimated_num_employees`.
4. Score company fit from the enriched values using the same table as an
   associated company. Mark those rows "fit from enrichment" in the caveats.
5. **Never write the enriched fields back to the CRM from this skill.**
   Offer it as a `crm-autopilot` hygiene run afterward, behind its write
   gate, if the owner wants the company records created.

Without a lead-data connector, or on a no, the flat-score ladder stands.

### Fetch note bodies for the urgency scan

The urgency keywords live in note *bodies*, and note bodies are engagements —
they never arrive with the contact property pull. `num_notes` only says a note
exists; the +15 keyword signal cannot fire unless the bodies are actually read.

How to do it without flooding the API:

1. Score every lead first *without* the note-keyword signal (provisional score).
2. Fetch associated notes only for the top ~25 leads by provisional score — or
   for every lead with `num_notes` > 0 when fewer than 25 have notes.
3. Pull via the contact → notes association and read the note body
   (`hs_note_body`). One page of notes per lead, most recent first, is enough.
4. Scan the bodies for the urgency keywords and re-score with the +15 where a
   keyword hits. Say in the caveats when notes existed but were not fetched
   (beyond the cap) rather than claiming they contained nothing.

---

## Scoring model (0–100 composite)

Four dimensions, each 0–25. Sum for composite.

### Engagement (0–25)
Only count signals from the last 30 days. Older signals score 0.

| Signal | Points |
|---|---|
| Email reply in last 14 days | +15 |
| Email open in last 7 days (no reply) | +8 |
| Site visit in last 7 days | +5 |
| >3 outreach attempts, no reply | −5 |

### Company fit (0–25)
Default ICP if owner hasn't stated one: any industry, 1–50 employees.

| Match | Points |
|---|---|
| Industry + size both match ICP | 25 |
| Size matches, industry unknown | 15 |
| Industry matches, size unknown | 12 |
| Neither matches or both unknown | 5 |

### Urgency (0–25)

| Signal | Points |
|---|---|
| Note contains "urgent," "ASAP," "deadline," "budget approved" — requires the note-body fetch above; `num_notes` alone cannot fire this | +15 |
| Lead age 7–21 days (prime follow-up window) | +10 |
| Lead age <7 days | +5 |
| Lead age >60 days | −5 |

### Recency penalty (subtracted from composite)

| Last activity | Subtract |
|---|---|
| <24 hours ago | −25 |
| 1–3 days ago | −10 |
| 4–7 days ago | −5 |
| >7 days ago | 0 |

---

## Custom ICP (runtime override)

If the owner states an ICP at runtime ("focus on SaaS, 10–100 employees"), apply it for that session only.

---

## When the scores come out flat

A CRM with no logged engagement scores every lead the same: ten leads, ten
identical composites of 0. Sorting
identical scores produces arbitrary order, and presenting that as a priority
list is worse than saying nothing.

**Check for this before showing a ranked list.** If the top and bottom composite
differ by less than 10 points, the model has not separated anything. Say so
plainly:

> *"These leads score almost identically — your CRM has no logged emails, calls,
> or site visits for them, so the engagement and fit signals are all empty. Here
> they are ordered by what the CRM does know."*

Then order by this ladder instead of by composite, and label it as such:

1. `hs_lead_status` — `NEW` before `IN_PROGRESS` before empty
2. `hs_is_unworked` = `true` — nobody has touched it yet
3. `hs_buying_role` — contains `DECISION_MAKER`, then `CHAMPION`, then the rest
4. `jobtitle` — seniority words (VP, Director, Head, Chief, Owner, Manager)
5. `num_associated_deals` ≥ 1 — pipeline already attached
6. `createdate` — newest first

**Never present ladder order as a score.** Show it as "ordered by CRM signal"
and drop the numeric score column entirely, so the owner is not reading
precision that does not exist.
````

</details>
