# リースルックアライズ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/lead-finder/reference/sourcing.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/lead-finder/reference/sourcing.md`

# リースルックアライズ

2つのパス。接続時にアポロ、それがない場合のWebリサーチ。 両方とも実際のリストを生成します。

---

## アポロ付き

主パス。 プロファイルの寸法をフィルタリングし、連絡先と信号を同じパスで引きます。

このセグメントの値の粗い順に、便利なフィルタ:

- 業界・サブ産業
- 従業員数バンド
- オーナーからの位置の半径
- フィット感を示す技術
- 最近の採用活動
- 資金調達または所有権変更

名前ではなくタイトルで連絡先を引っ張ります。 SMB では、検索する価値のある意思決定者タイトルを目標としています。 所有者、社長、総務部長、運用マネージャー、および施設管理者。 タイトルは取引によって大きく異なります。 所有者の既存の連絡先が呼び出され、それらを検索するかを確認してください。

**クレイ**は、Apolloの仲間です( `../../../shared/connector-neutrality.md` ): 接続されていることが検索を実行しています。同じアプローチ、異なるツール - `find-and-enrich-company` 外観企業の場合、人々のために `find-and-enrich-contacts-at-company`. 両方がメーターで計られます; 検索する前に推定クレジットの名前.

---

## Apollo なし — ウェブリサーチ

それぞれの会社が実際に見られたので、スローアー、より小さく、そして頻繁により高い品質。劣化した出力としてこれを処理しないで下さい。

### 一般的なソース

- 業界団体の取締役 — 通常、最高のソース
- 州・郡のビジネス規制とライセンス検索
- 商工会議所会員リスト
- プラットフォームのレビュー、カテゴリと地理によってフィルタリング
- リンク集
- 拡大、開口部、表彰のためのローカルニュース

### 業界別

| 業界トップ | リストが住んでいる場所 |
|---|---|
| 貿易・建設 | 受託者のライセンスデータベース、フィリング、ビルダー協会のロスターを許可します |
| ヘルスケア | 州のプロバイダディレクトリ、練習会リスト、施設ライセンスレコード |
| レストラン・小売 | 健康検査データベース、配送プラットフォームのリスト、モールおよび地区のディレクトリ |
| プロフェッショナルサービス | 弁護士・弁理士、業界賞リスト |
| 製造・加工 | サプライヤーディレクトリ、展示会出展者リスト、業界登録 |
| 非営利団体 | 助成金・定評のあるデータベース、財団990号のファイリング |
| プロパティ管理 | 物件の記録、アパート協会のロスター、リストサイト |

**許可証とライセンス申請書は、取引の最も下位されたソースです。** 彼らは公然と、デートされ、そしてファイリングはそれ自体が売買シグナルです。

### データプロバイダなしでの問い合わせ

- 会社のホームページチームとページについて
- 役員名を指す公序良俗
- 協会会員リストは、多くの場合、名前付き連絡先を含む
- オーナーが頻繁に署名した応答を見直します。

連絡が見つからない場合は、会社を守って、不明な連絡先をマークしてください。名前が欠落しているため、適切な会社をドロップしないでください。所有者はすでにそれらを知っているかもしれません。

---

## 行数

対象40社～60社

オーナーが20から始まると、元のマニュアルプロセスの努力が上回る結果を得ることができないので、5人のハンデ・ロー・スクレイプは印象的で無視されるように見えます。 フォアティは、各取得が働いた理由で行を研究しました。

プロファイルが本物的に狭く、わずか12社しか存在していない場合は、12を配信して言う。 正直なリストは良いです。 少数のフィットでそれをパディングすると、数が順位を破壊し、それが成果物の全体価値です。

---

## 認証

行がリストに進む前に、会社はまだ存在して確認し、まだマッチします。 ディレクトリは、企業を閉じて、死んだ企業がリストを3番目のバウンス後に放棄します。

ウェブサイトの解決をチェックし、ビジネスがアクティブに見えます。 これは迅速で、作業したリストと削除されるリストの違いです。

---

<details>
<summary>原文を開く</summary>

````text
# Sourcing Look-alikes

Two paths. Apollo when it's connected, web research when it isn't. Both produce a real list.

---

## With Apollo

The primary path. Filter on the profile dimensions, then pull contacts and signals in the same pass.

Useful filters, in rough order of value for this segment:

- Industry and sub-industry
- Employee count band
- Location radius from the owner
- Technologies in use, where it indicates fit
- Recent hiring activity
- Funding or ownership change

Pull contacts by title rather than by name. For SMB targets the decision-maker titles worth searching are owner, president, general manager, operations manager, and facilities manager. Titles vary enormously by trade — check what the owner's existing contacts are called and search for those.

**Clay** is a peer of Apollo (`../../../shared/connector-neutrality.md`): whichever is connected runs the search. Same approach, different tool — `find-and-enrich-company` for the look-alike companies, `find-and-enrich-contacts-at-company` for the people. Both are metered; name the estimated credits before searching.

---

## Without Apollo — web research

Slower, smaller, and often higher quality per row because each company was actually looked at. Do not treat this as degraded output.

### General sources

- Industry association member directories — usually the single best source
- State and county business registries and license lookups
- Chamber of commerce member lists
- Review platforms, filtered by category and geography
- LinkedIn company search
- Local news for expansions, openings, and awards

### By industry

| Industry | Where the list lives |
|---|---|
| Trades and construction | Contractor license databases, permit filings, builder association rosters |
| Healthcare | State provider directories, practice association lists, facility licensing records |
| Restaurants and retail | Health inspection databases, delivery platform listings, mall and district directories |
| Professional services | Bar and CPA association directories, industry award lists |
| Manufacturing | Supplier directories, trade show exhibitor lists, industry registries |
| Nonprofits | Grantmaker databases, state charity registries, foundation 990 filings |
| Property management | Property records, apartment association rosters, listing sites |

**Permit and license filings are the most underrated source for trades.** They are public, dated, and a filing is itself a buying signal.

### Contact discovery without a data provider

- Company website team and about pages
- Public filings that name officers
- Association member listings, which often include a named contact
- Review responses, which are frequently signed by the owner

When a contact cannot be found, keep the company and mark the contact unknown. Do not drop a good-fit company because the name is missing — the owner may already know them.

---

## How many rows

Target 40 to 60 companies.

A five-hundred-row scrape looks impressive and gets ignored, because the owner cannot tell which twenty to start with and the effort of finding out exceeds the effort of the original manual process. Forty researched rows with a reason attached each get worked.

If the profile is genuinely narrow and only 12 companies exist, deliver 12 and say so. A short honest list is fine. Padding it with poor fits to hit a number destroys the ranking, which is the entire value of the deliverable.

---

## Verification

Before a row goes on the list, confirm the company still exists and still matches. Directories go stale, businesses close, and a list with dead companies on it gets abandoned after the third bounce.

Check the website resolves and the business looks active. This is quick and it is the difference between a list that gets worked and one that gets deleted.
````

</details>
