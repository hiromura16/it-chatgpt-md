# 出力ひな型

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-finder/reference/output_template.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-finder/reference/output_template.md`

# 出力ひな型

チャットの要約まず、XLSX秒、承認後のみCRM書き込み。

---

## チャットの要約

``````text
## 見通しリスト — `<count>` 企業

<One sentence on what the profile turned out to be.>

### これらを始めましょう

1. **<Company>** — `<size, location>` · `<the signal, with date and source>`
   <Contact name, title, how to reach them>
2. ...

<Through 10.>

### このページのトップへ

から造られる `<n>` 顧客のプロフィール: `<one line>` .
出典: `<Apollo | web research>` . `<count>` 企業はバーを満たしています。 `<n>` より多くの
弱点のフィット感をカット。

<Full list attached as XLSX with all columns.>
``````

チャットで10は正しい番号です。リストがどれが良いかを決定する前に、所有者が実際に読み取るものです。

---

## 作業例

``````text
## 専門メーカーリスト — 47社

お客様が一番の顧客は、商業用不動産管理者が3～15棟のビル
住宅の緊急事態ではなく、紹介を通して来た25マイル以内
ボリュームを最大限に活用するコール。

### これらを始めましょう

1. **リッジライン不動産グループ** — 6棟18組・7位許可
   3月14日(county record)。 現在のHVACベンダーは3つ星レビューを持っています
   こちらの四半期。
   ダイアナ・ウィットフィールド、施設ディレクター・直行検証

2. **コルウィン&ベイ管理** — 9棟、11 mi・設備を借りる
   マネージャー、投稿 4月 2. 顧客アダーダストリートとテナントを共有
   パートナー — 温暖なイントロ。
   マークス・イロ、オペレーションディレクター、メールの不当、検証されていない

3. **公正な商業** — 4棟23組・2階オープン
   2月の場所。
   連絡方法:一般オフィスラインのみ

### このページのトップへ

340名からお客様の顧客を築き上げ、プロフィール:商用物件管理者
3～15棟25マイル以内、紹介資料、メンテナンス契約を第一審に実施
ウェブリサーチ(Apolloが接続されていない)でソース — 郡許可申請書
プロパティ協会のロスター、およびレビュープラットフォーム。
47社がバーに会った。61社以上が発見され、弱点でカットされた。

XLSX に付属している全リスト
``````

注意 3。不明な連絡、とにかく保たれ、正直にマークされています。所有者はすでにそれらを知っているかもしれません。

---

## XLSX カラム

この順序で。最初の6は、使用したものである。残りは証拠である。

| コラム | 補足 |
|---|---|
| ランキング | 1 から n |
| 営業品目 | |
| ここまで | シグナルは、その日付で1文で |
| コンタクト | 氏名、タイトル、または「不明」 |
| コンタクトルート | 電子メール、電話、または1つを見つけるためのパス |
| 自信を持って連絡 | 検証・推論・未知 |
| フィットスコア | 0–10 |
| 信号のスコア | 0–10 |
| 到達性スコア | 0–10 |
| 総合スコア | |
| 寸法: | 従業員、場所、または収益バンド |
| 所在地:東京都 | オーナーから都市と距離 |
| 信号の源 | トリガーがどこから来たのか、あるリンク |
| 暖かい道 | 顧客または接続を、もしあれば共有して下さい |
| 補足 | 上記に合わないもの |

ヘッダー行を凍結します。合計のスコア降下でソートします。 テキストではなく、数字としてスコアをフォーマットします。

---

## CRMは、書き込み

明示的な後だけ、そして正確に何が起こるかを言うと、:

``````text
HubSpot: 47 社、39 社の連絡先を追加するための準備ができました。
"prospect-list-2026-07" 何も変更されません。 行くと、私はそれらを作成します。
``````

名札をつけて下さい。 既存のものは何に触れても確認して下さい。 悪いバルク輸入は取り戻す時間がかかります、そして所有者はそれを自身をプレビューする方法がありません。

XLSX が引き下げると、XLSX は成果物です。これは完全な結果であり、部分的なものではありません。

---

## 接触の信任は任意ではないです

コンタクトラインは、自信を持って対応しています。

- **認証** — アドレスや番号は、その確認のソースから来た
- **不燃性** —標準のメール形式などパターンから
- **インフォメーション** — ルートが見つかりません

ボリュームで不確定なアドレスに送信すると、ドメインがスパムとしてフラグを立てる方法です。そのダメージは数か月持続し、所有者の実際の顧客のメールもヒットします。それでマークしてください。アウトリーチのステップは異なる処理することができます。

---

<details>
<summary>原文を開く</summary>

````text
# Output Template

Chat summary first, XLSX second, CRM write only after approval.

---

## Chat summary

```
## Prospect list — <count> companies

<One sentence on what the profile turned out to be.>

### Start with these

1. **<Company>** — <size, location> · <the signal, with date and source>
   <Contact name, title, how to reach them>
2. ...

<Through 10.>

### About this list

Built from <n> of your customers. Profile: <one line>.
Sourced via <Apollo | web research>. <count> companies met the bar; <n> more
were found and cut for weak fit.

<Full list attached as XLSX with all columns.>
```

Ten in chat is the right number. It is what an owner will actually read before deciding whether the list is any good.

---

## Worked example

```
## Prospect list — 47 companies

Your best customers are commercial property managers with 3 to 15 buildings
inside 25 miles who came in through referrals — not the residential emergency
calls that make up most of your volume.

### Start with these

1. **Ridgeline Property Group** — 6 buildings, 18 mi · Filed a permit for a 7th
   on Mar 14 (county records). Current HVAC vendor has three 2-star reviews
   this quarter.
   Dana Whitfield, Facilities Director · direct line verified

2. **Corwin & Bay Management** — 9 buildings, 11 mi · Hired a Facilities
   Manager, posted Apr 2. Shares a tenant with your customer Alder Street
   Partners — possible warm intro.
   Marcus Ilo, Operations Director · email inferred, not verified

3. **Fairmount Commercial** — 4 buildings, 23 mi · Opened their second
   location in February.
   Contact unknown — general office line only

### About this list

Built from 340 of your customers. Profile: commercial property managers,
3–15 buildings, within 25 miles, referral-sourced, maintenance contract first.
Sourced via web research (Apollo not connected) — county permit filings,
property association roster, and review platforms.
47 companies met the bar; 61 more were found and cut for weak fit.

Full list attached as XLSX.
```

Note row 3. Contact unknown, kept anyway, marked honestly. The owner may already know them.

---

## XLSX columns

In this order. The first six are what gets used; the rest is evidence.

| Column | Notes |
|---|---|
| Rank | 1 to n |
| Company | |
| Why now | The signal, in one sentence, with its date |
| Contact | Name and title, or "unknown" |
| Contact route | Email, phone, or the path to find one |
| Contact confidence | verified · inferred · unknown |
| Fit score | 0–10 |
| Signal score | 0–10 |
| Reachability score | 0–10 |
| Total score | |
| Size | Employees, locations, or revenue band |
| Location | City and distance from the owner |
| Signal source | Where the trigger came from, with a link where one exists |
| Warm path | Shared customer or connection, if any |
| Notes | Anything that didn't fit above |

Freeze the header row. Sort by total score descending. Format scores as numbers, not text.

---

## The CRM write

Only after an explicit yes, and only after saying exactly what will happen:

```
Ready to add to HubSpot: 47 companies and 39 contacts, tagged
"prospect-list-2026-07". Nothing existing gets modified. Say go and I'll create them.
```

Name the tag. Confirm nothing existing is touched. A bad bulk import takes hours to unwind, and the owner has no way to preview it themselves.

If they decline, the XLSX is the deliverable. That is a complete outcome, not a partial one.

---

## Contact confidence is not optional

Every contact row carries its confidence level.

- **verified** — the address or number came from a source that confirms it
- **inferred** — constructed from a pattern, such as a standard email format
- **unknown** — no route found

Sending to inferred addresses at volume is how a domain gets flagged as spam. That damage lasts months and it hits the owner's real customer email too. Mark it so the outreach step can treat it differently.
````

</details>
