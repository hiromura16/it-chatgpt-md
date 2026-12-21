# 軽量なCRM

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/crm-autopilot/reference/lightweight_crm.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/crm-autopilot/reference/lightweight_crm.md`

# 軽量なCRM

全くCRMのない所有者のために — このセグメントの大きなシェア. HubSpotを購入することを彼らに伝えることは答えではありません, そして、それはスキルがそうでなければ有用であることを停止するポイントです.

スプレッドシートやノクションでそれらを1つ作り、それをまったく同じように維持します。

---

## どこに住んでいるのか

**Google スプレッドシートまたは Excel** — デフォルト。すべての所有者はそれを開いたり、共有したり、それらを取り込むことができます。

**Notion** — 既に使用しているとき。メモが良くなると、数値が悪くなる。

**Monday.com** — 既に使用していた場合、その3つのうち最も強い。 ボードアイテムは動作する
レコード、パーカラムの更新作業、および連絡先のタイムラインは既に電子メール、呼び出しを保持しています。
会議とメモ。 両方を読み書きします。 所有者が月曜日に毎日ある場合、維持
ボードはシートを打ち負かします。

**ローカルファイル** — 何も接続されていないとき。まだ動作する。

一度に尋ねると、尋ねるのを止めます。

---

## 構造:

4つのタブ。 より多くの追加を抵抗する - すべての余分なフィールドは、階段を行くとシートが宿題のように感じさせる1つです。

### コンタクト

| コラム | 補足 |
|---|---|
| 名称 | |
| 営業品目 | |
| 電子メール | |
| 電話 | |
| 役割 | |
| 初めて見た | 日 時 |
| 最終連絡先 | ログされたすべてのアクティビティで自動更新 |
| 補足 | |

### お得な情報

| コラム | 補足 |
|---|---|
| ディール | 所有者が認識するショートネーム |
| 営業品目 | |
| コンタクト | |
| バリュー | |
| ステージ | それを4に保ちます:新しい、引用された、ウォン、失われた |
| 次のステップ | 最も重要な列は、単一の列 |
| 次のステップ日付 | |
| 最終アクティビティ | 自動更新 |
| 出典 | 創業から生まれたビジネス |
| 補足 | |

**四段、8段ではなく。**CRMのない所有者は、パイプラインの課税を必要としません。, 彼らは次を行うために何を知っている必要があります. より多くのステージは、間違った1に座ってより多くのレコードを意味します.

### 活動内容

| コラム | 補足 |
|---|---|
| 日 時 | ときには、ログが記録されたときではなく、 |
| 種類 | Email, call, meeting, note |
| コンタクト | |
| ディール | |
| 要点 | 3～5行 |
| 次のステップセット | ありかえなし |

のみ追加します。履歴を編集しないでください。このタブは、同意したことを記憶できないときに所有者が信頼する記録です。

### キュー

フィルタリングされたビューは、4つのデータセットではありません。次のステップ無しで開くすべてのオープン契約、または過去に次のステップ日付を持ちます。 これは、所有者が実際に開くタブです。

---

## 維持する

HubSpotパスへのイデニティカル。同じモード、同じ承認ゲート、同じルール。

- 電子メール、カレンダー、およびトランスクリプトからのログアクティビティ
- 最終連絡先と最終アクティビティを自動的に更新する
- フィールドの変更を提起し、承認なしでステージや値を書き留めることはありません
- 静かな取引に関するドラフトフォローアップ
- キューの現在の状態を保ちましょう

唯一の本当の違いは、連絡先を解決するということは、APIを検索するのではなく、行に一致することを意味しています。 最初にメールアドレスにマッチし、名前と会社で - それはあいまいですとき、推測するのではなく尋ねます。 間違った合併された列は、CRMよりもスプレッドシートで選ぶことは困難です。

---

## 導入事例

ダウングレードとしてこれを提示しないでください。これらの所有者のほとんどは、パイプラインがどこにも存在していたが、その頭です。

``````text
接続しているCRMを持っていないので、私はシートで1つを構築します。 4タブ —
コンタクト、取引、アクティビティ、および次のステップが必要なキュー。

おもちゃではありません。 HubSpot と同じ方法で現在保持します: ログをオンにします
コールとメールが自動的に、契約が静かになればフォローアップを起草し、
次のステップなしで何かをフラグします。 そして、あなたが今までに動かすときれいにエクスポートします
実際のCRM。
``````

最後の文は問題です。所有者はスプレッドシートシステムを避けます。なぜなら、彼らは1つに立ち往生しているのを恐れているからです。

---

## アップグレードを提案するタイミング

データを言うと、データが一度だけしか言いません。

- 取引開始件数が約150件以上
- 同時に編集する必要がある人以上
- シートの報告依頼は行いません

``````text
180 個の取引と、Teri の編集も同時に行っている。
スプレッドシートは、保存するよりもコストを削減します。 HubSpot を見て価値があります。
ここからエクスポートは簡単です。
``````

一度は言いなさい。それを繰り返さない。CRMに決定した所有者は、通常理由のために決められた、そして吐き気は有用なスキルが迷惑になる方法である。

---

<details>
<summary>原文を開く</summary>

````text
# The Lightweight CRM

For owners with no CRM at all — a large share of this segment. Telling them to go buy HubSpot is not an answer, and it is the point where the skill would otherwise stop being useful.

Build them one in a spreadsheet or Notion and maintain it exactly the same way.

---

## Where it lives

**Google Sheets or Excel** — the default. Every owner can open it, share it, and take it with them.

**Notion** — when they already use it. Better for notes, worse for anything numeric.

**Monday.com** — when they already use it, and the strongest of these three. Board items act
as records, per-column updates work, and the contact timeline already holds emails, calls,
meetings and notes. Read and write both. If the owner is in Monday.com daily, maintaining
their boards beats building a sheet they will forget to open.

**A local file** — when nothing is connected. Still works.

Ask once, then stop asking.

---

## Structure

Four tabs. Resist adding more — every extra field is one that goes stale and makes the sheet feel like homework.

### Contacts

| Column | Notes |
|---|---|
| Name | |
| Company | |
| Email | |
| Phone | |
| Role | |
| First seen | Date |
| Last contact | Auto-updated on every logged activity |
| Notes | |

### Deals

| Column | Notes |
|---|---|
| Deal | Short name the owner recognizes |
| Company | |
| Contact | |
| Value | |
| Stage | Keep it to four: New, Quoted, Won, Lost |
| Next step | The single most important column |
| Next step date | |
| Last activity | Auto-updated |
| Source | How they found the business |
| Notes | |

**Four stages, not eight.** Owners without a CRM do not need a pipeline taxonomy; they need to know what to do next. More stages means more records sitting in the wrong one.

### Activity

| Column | Notes |
|---|---|
| Date | When it happened, not when it was logged |
| Type | Email, call, meeting, note |
| Contact | |
| Deal | |
| Summary | Three to five lines |
| Next step set | Yes or no |

Append only. Never edit history — this tab is the record the owner relies on when they cannot remember what was agreed.

### Queue

A filtered view, not a fourth data set: every open deal with no next step, or with a next-step date in the past. This is the tab the owner actually opens.

---

## Maintaining it

Identical to the HubSpot path. Same modes, same approval gates, same rules.

- Log activity from email, calendar, and transcripts
- Update Last contact and Last activity automatically
- Propose field changes, never write stage or value without approval
- Draft follow-ups on quiet deals
- Keep the queue current

The only real difference is that resolving a contact means matching a row rather than searching an API. Match on email address first, then on name and company — and when it's ambiguous, ask rather than guessing. A wrongly merged row is harder to unpick in a spreadsheet than in a CRM.

---

## Introducing it

Do not present this as a downgrade. For most of these owners it is the first time their pipeline has existed anywhere but their head.

```
You don't have a CRM connected, so I'll build you one in Sheets. Four tabs —
contacts, deals, activity, and a queue of what needs a next step.

It's not a toy. I'll keep it current the same way I would HubSpot: log your
calls and emails automatically, draft follow-ups when a deal goes quiet, and
flag anything with no next step. And it exports cleanly if you ever move to
a real CRM.
```

The last sentence matters. Owners avoid spreadsheet systems because they fear being stuck in one.

---

## When to suggest they upgrade

Only when the data says so, and only once:

- More than about 150 open deals
- More than one person needing to edit at the same time
- They start asking for reporting the sheet cannot do

```
You're at 180 open deals and Teri's editing this too. That's about where a
spreadsheet starts costing you more than it saves. Worth a look at HubSpot —
everything here exports straight in.
```

Say it once. Do not repeat it. An owner who has decided against a CRM has usually decided for a reason, and nagging is how a useful skill becomes an annoying one.
````

</details>
