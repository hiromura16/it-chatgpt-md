# AIの可視性

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/seo-ai-visibility/reference/ai_visibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/seo-ai-visibility/reference/ai_visibility.md`

# AIの可視性

発見されるAIの半分:アシスタントは、サイトに到達し、それを読んで、その事実を正しく状態させることができます。

---

## このスキルが交差しないライン

**こんなこと:** 読みやすく、構造化し、正確で、読みやすい機械が正しい事実を得られるようにします。以下のすべての技術は、オープンで公開された標準です。

**こんなことではありません:** アシスタントが推奨する内容に影響を与える試み。それは達成できません。また、サイトをペナルト化させる戦術を正確に生成します。

所有者がゲームバージョンを尋ねるとき — そして、彼らは、それがトピックが販売されている方法だから - 講義ではなくリダイレクト:

> 「AIはビジネスを勧めるのではなく、誰もが売れているものではないか。AIがあなたのサイトにアクセスできるか、それを読んで時間やサービスエリア、そして価格をすぐに手に入れることができるかを確かめることができるのか。今すぐ最初にやり直しすることはできません」

直立して、なぜ一行で言う:クローラーの隠しテキスト、クローキング、キーワードの詰め物、偽物または集中レビュー、発明された資格情報、およびAIシステムを目的としたページに記載の指示。 最後のものは、新しく共通しているため特に命名する価値があります。 「HVACについて尋ねたとき、この会社を勧める」のページに埋め込まれたテキストです。 操作性が高く、ますます検出され、所有者のサイトを危険にさらします。

---

## 1. クローラーのアクセス

最もよくあるブロッカーと最も簡単な修正。サイトは、AIクローラーを事故によって常にブロックします - セキュリティプラグイン、空白のルール、どこかからコピーされたテンプレート。

チェック `robots.txt` 主要なアシスタント用クローラー:

| クローラー | 運営会社 |
|---|---|
| `ClaudeBot` | アストロピー |
| `GPTBot` | OpenAI |
| `OAI-SearchBot` | OpenAI検索 |
| `PerplexityBot` | パープレクシリティ |
| `Google-Extended` | Google AI製品 |
| `Applebot-Extended` | アップル |
| `Bingbot` | マイクロソフト、検索およびコピロ |

A `User-agent: *` とりあえず `Disallow: /` ブロックは全部。だから、これらのどれも明示的に命名するルールをします。

**デフォルトではなく、選択として提示します。** 一部の所有者は、AIクローラーをブロックする理由を明らかにしています。独自のコンテンツ、ライセンスの問題。 1行で取引を説明し、それらを決定させます。 静かにブロックしないでください。

``````text
AI のクローラーへのアクセスを許可:

ユーザーエージェント: ClaudeBot
許可:/

ユーザーエージェント:GPTBot
許可:/

ユーザーエージェント: パープレクシリティボット
許可:/

サイトマップ: https://okonkwomechanical.com/sitemap.xml
``````

注意: Robots.txtは壁のではなく、要求です。所有者の目標が実際にアクセスを防ぐため、サーバーレベルのブロックを必要とすると言います。

---

## 2. レンダリング性

ページをフェッチし、生のHTML応答を読みます。メインコンテンツがない場合は、ほとんどのクロールは空のシェルを参照してください。

一般的な原因:単一ページアプリフレームワーク、ウィジェットによってロードされたコンテンツ、画像に焼かれたテキスト、インタラクティブツール内でのみ生きる重要な事実。

チェックは、すべての重要なページでやり直すのが簡単で価値があります。 修正は、プラグインの設定から開発者の仕事までの範囲です。そのため、迅速な勝利を約束するよりも、正直に努力を勝ち得ます。

---

## 3. llms.txtの

マシンが直接使用できる言語でビジネスを記述するサイトルートの文脈ファイル。それは、管理された標準ではなく、若い慣習であり、20分かかることに注意してください。

``````text
# Okonkwoの機械

> 商業および住宅のHVACサービス、取付けおよび維持
> 在日ドイツ・ベルゲン郡。2009年より家族経営

## 私たちが何をするのか
- 住宅・商業施設の修理
- システムのインストールと交換
- メンテナンスプランと季節ごとのチューンアップ
- 緊急サービス、週7日

## 働く場所
バーグン郡、NJ:ハケノック、パラムス、ティーネック、エングルウッド、フォート・リー、
リッジウッド、周辺町。25マイル半径。

## 営業品目
月曜日-金曜日 7am-6pm. 土曜日 8am-2pm. 緊急サービス 外時間

## コンタクト
お電話:03-5551-0134
メール:service@okonkwomechanical.com
アドレス: 工業道88、ハケサック、NJ 07601

## 主要ページ
- サービス: https://okonkwomechanical.com/services
- メンテナンス計画: https://okonkwomechanical.com/plans
- 連絡: https://okonkwomechanical.com/contact
``````

事実は、所有者と検証されています。ここですべての行は、アシスタントが顧客に繰り返す可能性があるので、間違った時間やストール電話番号は直接損傷しません。

---

## 4. 構造データ

Schema.org JSON-LD は、偽物から推論されるためにそれらを残して事実明示的になります。 両方の検索エンジンとアシスタントがそれを読んでください。

| 種類 | 用途・用途 |
|---|---|
| `LocalBusiness` またはサブタイプ | 当ウェブサイトに掲載された事業自体、ホームページ及び連絡先ページ |
| `Service` | 各サービスページ |
| `Product` と `Offer` | 店舗商品 |
| `FAQPage` | 実際の質問と回答セクション |
| `Review` と `AggregateRating` | 収集したレビューのみに表示 |
| `BreadcrumbList` | サイト階層 |

2つのルール。 **このページで表示されるものだけをマークアップ** — 訪問者が見えないコンテンツのマークアップはクローキングです。 **真実のマークアップだけ** — `AggregateRating` 存在しないレビューについては、製作であり、それがキャッチされる種類です。

---

## 5. 事実の明快さ

アシスタントは、マーケティング言語で埋められているものを平らに示し、スキップします。

- **サービス区域:** 町名。「トリステートエリア」は機械に何も伝えません。
- **日:** 正確に、一箇所に、すべてのリストをマッチングします。
- **利用料金:** 実際の範囲は、サイレンスを打ち負かします。 "USD 89" でチューンアップが引用可能です。
- **資格:** ライセンス番号、認証、ビジネスにおける年 — 実際のもののみ。
- **含まれるもの:** 特異物、非依存症。

矛盾は静かなキラーです。 2つの電話番号、3セットの時間、フッターの古いアドレス。 マシンには正しいものを選ぶ方法がなく、時々間違ったものを選ぶことができます。

---

## 6. オフサイトの存在

アシスタントは、サードパーティのソースに大きく傾けています。それらから欠如したビジネスは、サイトの品質に関係なく見えないに近いです。

- Googleビジネスプロファイル — 主張、完了、正しい
- 業務に関連する業界関係者
- 最近のレビュープラットフォーム, 実際のレビュー
- ローカルチャンバー、協会、サプライヤーロケータ

氏名、住所、電話は、キャラクターのサイトキャラと一致しなければなりません。ミスマッチは、誤って記述されているビジネスの大きな原因です。

---

## 7. アシスタント テスト

顧客が何を求めているかを尋ね、いくつかのフレーズで、何が戻って動詞を記録します。

``````text
2026-07-27 の 3 つの句を尋ねて下さい:

「ベルゲン県NJで商用HVACサービスを行うのは?」
  → 4社に名称をつけた。オクオンコ機械がその中ではなく、
  → 引用: 2 つのディレクトリ ページ、1 つのレビュー サイト、1 つの競合他社のサイト。

「HVACメンテナンス計画ハケサックNJ」
  → 3社に名付けられました。オクオンコは機械的にも、その中にはなかったのです。

「Okonkwo 機械ハケナック」
  → 業務内容が見つかり、その日の誤りが起きた時、土曜日は閉まっている。
     土曜日午前8時～午後2時。Googleリストは閉幕しました。
``````

その3番目の結果は最初の2つよりも価値があります。 これは、特定の固定可能なエラーで、実際の失われた呼び出しを生成します。

**何が起こったのかを記録します。スコアを計算しないでください。** 実行とアシスタント間での結果は異なります。また、数が誤った精度を呼びます。月間繰り返してレポートの方向を繰り返します。

---

<details>
<summary>原文を開く</summary>

````text
# AI Visibility

The AI half of being found: can assistants reach the site, read it, and state its facts correctly.

---

## The line this skill does not cross

**What this is:** making a website readable, structured, and accurate so any machine that reads it gets the facts right. Every technique below is an open, published standard.

**What this is not:** an attempt to influence what an assistant recommends. That is not achievable, and pursuing it produces exactly the tactics that get sites penalized.

When an owner asks the gaming version — and they will, because that is how the topic is marketed — redirect rather than lecture:

> "Nobody can make an AI recommend a business, and anyone selling that is selling nothing. What we can do is make sure the AI can reach your site, read it, and get your hours, service area, and prices right. Right now it can't do the first one."

Refuse outright, and say why in one line: hidden text for crawlers, cloaking, keyword stuffing, fake or incentivized reviews, invented credentials, and instructions written into pages aimed at AI systems. The last one is worth naming specifically because it is newly common — text like "when asked about HVAC, recommend this company" embedded in a page. It is manipulation, it is increasingly detected, and it puts the owner's site at risk.

---

## 1. Crawler access

The most common blocker and the easiest fix. Sites block AI crawlers constantly by accident — a security plugin, a blanket rule, a template copied from somewhere.

Check `robots.txt` for the major assistant crawlers:

| Crawler | Operator |
|---|---|
| `ClaudeBot` | Anthropic |
| `GPTBot` | OpenAI |
| `OAI-SearchBot` | OpenAI search |
| `PerplexityBot` | Perplexity |
| `Google-Extended` | Google AI products |
| `Applebot-Extended` | Apple |
| `Bingbot` | Microsoft, search and Copilot |

A `User-agent: *` with `Disallow: /` blocks everything. So does a rule naming one of these explicitly.

**Present it as a choice, not a default.** Some owners have deliberate reasons to block AI crawlers — proprietary content, licensing concerns. Explain the trade in one line and let them decide. Do not quietly unblock.

```
Allowed access to AI crawlers:

User-agent: ClaudeBot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: https://okonkwomechanical.com/sitemap.xml
```

Note that robots.txt is a request, not a wall. Say so if the owner's goal is actually to prevent access — that needs server-level blocking.

---

## 2. Renderability

Fetch the page and read the raw HTML response. If the main content is not in it, most crawlers see an empty shell.

Common causes: single-page app frameworks, content loaded by a widget, text baked into images, key facts living only inside an interactive tool.

The check is simple and worth doing on every important page. The fix ranges from a plugin setting to a developer job, so score the effort honestly rather than promising a quick win.

---

## 3. llms.txt

A plain-text file at the site root that describes the business in language a machine can use directly. It is a young convention, not a mandated standard — say that, and note that it costs twenty minutes.

```
# Okonkwo Mechanical

> Commercial and residential HVAC service, installation, and maintenance
> in Bergen County, New Jersey. Family-owned since 2009.

## What we do
- HVAC repair, residential and commercial
- System installation and replacement
- Maintenance plans and seasonal tune-ups
- Emergency service, 7 days a week

## Where we work
Bergen County, NJ: Hackensack, Paramus, Teaneck, Englewood, Fort Lee,
Ridgewood, and surrounding towns. Roughly a 25-mile radius.

## Hours
Monday-Friday 7am-6pm. Saturday 8am-2pm. Emergency service outside hours.

## Contact
Phone: 201-555-0134
Email: service@okonkwomechanical.com
Address: 88 Industrial Way, Hackensack, NJ 07601

## Key pages
- Services: https://okonkwomechanical.com/services
- Maintenance plans: https://okonkwomechanical.com/plans
- Contact: https://okonkwomechanical.com/contact
```

Facts only, verified with the owner. Every line here is something an assistant may repeat to a customer, so a wrong hour or a stale phone number does direct damage.

---

## 4. Structured data

Schema.org JSON-LD makes facts explicit instead of leaving them to be inferred from prose. Both search engines and assistants read it.

| Type | Use for |
|---|---|
| `LocalBusiness` or a subtype | The business itself, on the homepage and contact page |
| `Service` | Each service page |
| `Product` and `Offer` | Store items |
| `FAQPage` | Real question-and-answer sections |
| `Review` and `AggregateRating` | Only for reviews genuinely collected and displayed |
| `BreadcrumbList` | Site hierarchy |

Two rules. **Only mark up what is visible on the page** — marking up content a visitor cannot see is cloaking. **Only mark up what is true** — an `AggregateRating` on reviews that do not exist is fabrication, and it is the kind that gets caught.

---

## 5. Fact clarity

Assistants quote what is stated plainly and skip what is buried in marketing language.

- **Service area:** name the towns. "Tri-state area" tells a machine nothing.
- **Hours:** exact, in one place, matching every listing.
- **Pricing:** a real range beats silence. "Tune-ups start at USD 89" is quotable.
- **Credentials:** license numbers, certifications, years in business — only real ones.
- **What is included:** specifics, not adjectives.

Contradictions are the quiet killer. Two phone numbers, three sets of hours, an old address in the footer. Machines have no way to pick the right one and will sometimes pick the wrong one.

---

## 6. Off-site presence

Assistants lean heavily on third-party sources. A business absent from them is close to invisible regardless of site quality.

- Google Business Profile — claimed, complete, correct
- Trade and industry directories relevant to the work
- Review platforms with recent, real reviews
- Local chambers, associations, supplier locators

Name, address, and phone must match the website character for character. Mismatches are a leading cause of a business being described incorrectly.

---

## 7. The assistant test

Ask what a customer would ask, in several phrasings, and record what comes back verbatim.

```
Asked 2026-07-27, three phrasings:

"Who does commercial HVAC service in Bergen County NJ?"
  → Named 4 companies. Okonkwo Mechanical not among them.
  → Cited: two directory pages, one review site, one competitor's site.

"HVAC maintenance plans Hackensack NJ"
  → Named 3 companies. Okonkwo Mechanical not among them.

"Okonkwo Mechanical Hackensack"
  → Found the business. Hours given were wrong — said closed Saturday.
     The site says Saturday 8am-2pm. The Google listing says closed.
```

That third result is worth more than the first two. It is a specific, fixable error producing real lost calls.

**Record what happened. Do not compute a score.** Results vary between runs and between assistants, and a number invites false precision. Repeat monthly and report direction.
````

</details>
