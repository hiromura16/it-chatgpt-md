# 監査チェックリスト

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/seo-ai-visibility/reference/audit_checklist.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/seo-ai-visibility/reference/audit_checklist.md`

# 監査チェックリスト

全てがクロールをチェックし、どのように戻って来るかをランク付けする方法。

これは、任意のパブリックウェブサイト上で動作するコネクタなし。ページをフェッチし、HTMLを読み、そこにあるものを記録します。

---

## 何がフェッチする

| ターゲット | おすすめの理由 |
|---|---|
| 会員ページ | タイトル、主な主張、構造化されたデータ、ナビゲーション |
| 各サービス・カテゴリページ | 顧客が検索する際のランクを付けるべきページ |
| 所在地ページ | ローカル検索は、これらの既存のものに依存し、明確である |
| コンタクト・お問い合わせ | 勤務時間、住所、サービスエリア、資格情報など |
| ブログやリソース、最近のアイテム | コンテンツが現在であるか、実際の質問に答えるかどうか |
| `/robots.txt` | クローラールール、AIクローラーを含む |
| `/sitemap.xml` | どのページもすべてで発見できるか |
| `/llms.txt` | 通常は不在 — 発見 |

何も到達できない名前。メインメニューからリンクされたページで404は、それ自体が発見されています。

---

## テクニカルチェック

| チェック | パスは一見のように見えます |
|---|---|
| ロボットルール | 事故による検索やAIクローラーをブロックする毛布が不使用 |
| 交通アクセス | 現行、現在のところ、実際のURLをリストし、robots.txtで参照 |
| HTTPS | 全体サイト、混合コンテンツなし |
| JavaScript なしのレンダリング | 生のHTML応答に存在する主なコンテンツ |
| キヤノンタグ | 意図的に統合しない限り、ページごとに1つ、それ自体を指す |
| モバイルレイアウト | 読みやすく、電話幅でタップ可能 |
| ページの速度 | 通常の接続で秒数秒で表示されているメインコンテンツ |
| 壊れたリンク | メインナビゲーションまたはマネーページでどれも |
| コンテンツの重複 | 町のスワップで10箇所のページを渡る同じ段落ではなく |

---

## オンページチェック、1ページあたりの

| チェック | パスは一見のように見えます |
|---|---|
| タイトルタグ | 現時点では、60文字程度で、ページが何であるかを言う |
| メタの説明 | プレゼン、ユニークで約155文字で、人のように読み込んで書いています。 |
| H1 | 正確には、ページが何であるかを一致する |
| 見出しの順序 | H2sとH3sは、センシブルネスティングで、それらがどのように見えるか選択されていない |
| 画像altテキスト | キーワードリストではなく、画像の記述 |
| 内部リンク | お金のページは、ホームページから2つのクリックで到達可能 |
| ワードカウント | 質問に答えるのに十分。ターゲット番号なし - 薄く症状、病気ではありません |
| コンタクト | 一貫した名前、住所、各ページを横断する電話 |

---

## コンテンツチェック

- 各ページは、実際に入力するか、または大声を尋ねる質問に答えますか?
- 事実は、顧客のニーズです。 — 価格の範囲、サービスエリア、時間、含まれているもの - 明らかに述べた、またはマーケティングの賛成で埋められますか?
- 現場で他の場所で矛盾するものは何か? 2つの異なる電話番号は一般的で費用がかかる。
- どんな日付ですか? 価格、スタッフ、サービスエリア、著作権の年。
- 各サービスのページ、または1ページのリストは?

---

## オフサイトチェック

| 出典 | 重要な理由 |
|---|---|
| Googleビジネスプロフィール | 請求, 完了, 時間修正, 右のカテゴリ |
| 業界関係者 | アシスタントと検索の両方が読み取るトレード固有のリスト |
| プラットフォームのレビュー | プレゼンスとレジデンシ、スターカウントだけでなく |
| 地域引用 | 名前、住所、正確にサイトを一致させる電話 |

リスト全体で見合った詳細は、検索とアシスタントの両方で誤って説明されているビジネスの最も一般的な原因の一つです。

---

## ラインナップ

あらゆる結果を2軸にスコアします。 最初にインパクトを伴ってランク付けします。

| ソリューション | 意味する |
|---|---|
| グレード | 発見を完全にブロックするか、またはビジネスについて何か偽りを述べる |
| メディス | ページの実行回数や理解度を削減 |
| 低いです | 実質の改善、緊急性無し |

| 活動内容 | 意味する |
|---|---|
| 小さい | 1つのファイル、1つのフィールド、1時間未満 |
| メディス | ページをリライトするか、編集のバッチ |
| 大型 | 構造 — 新しいページ、テンプレートの変更、開発者 |

ほとんどの小さなサイトのために保持される通常の注文:

1. 誤って禁止されているクロールをブロックする — 高衝撃、小労
2. JavaScriptでレンダリングするコンテンツの修正 — 影響が高い、変化
3. 誤った事実や矛盾する事実を修正 — 高衝撃、小さな努力
4. 構造データschema.orgを追加 — 高衝撃、小ロットの労力
5. llms.txt を発行 — 中の影響, 小さな努力
6. クレームと完全なビジネスリスト — 高インパクト、中程度の努力
7. タイトルとメタの説明を修正 — 中の影響、小さな努力
8. 薄く、または不必要なコンテンツを書き換える - 高衝撃、大きな努力

---

## 監査報告

体内の5つの発見。他のすべてが付録に含まれています。

``````text
Okonkwo 機械的 — サーチとAIの可視性監査
引っ越し 2026-07-27 · 14 ページ · okonkwomechanical.com

ワンライン版:サイトは人にとっては細く読みますが、AIクローラーは
robots.txt の行でブロックされ、どこにも構造化されたデータがないため、
アシスタントは、ビジネスに関する基本的な事実を確認することはできません。

これら5を修正しました。

1. robots.txt ブロック GPTBot と ClaudeBot 高衝撃・10分
2. どのページでもschema.orgマークアップが高衝撃・1時間
3. サービスエリアは「tri-state」と言っています。町の衝撃なし・30分
4. Googleビジネスプロファイルの時間は間違っています 影響が悪い · 15 分
5. llms.txt 中の影響なし・20分

付録のNineより多くの発見、緊急なし。

確認できないもの: /account のカスタマーポータルはログイン後です。
``````

**スコアは全得点無し。** 単一番号は、問題が修正されていない競合者の数字と非表示の比較を招待します。

---

<details>
<summary>原文を開く</summary>

````text
# Audit Checklist

Everything to check on a crawl, and how to rank what comes back.

This runs on any public website with no connector. Fetch the pages, read the HTML, and record what is there.

---

## What to fetch

| Target | Why |
|---|---|
| Homepage | Titles, main claims, structured data, navigation |
| Each service or category page | The pages that should rank for what customers search |
| Location pages | Local search depends on these existing and being distinct |
| Contact and about | Where hours, address, service area, and credentials live |
| Blog or resources, recent items | Whether content is current and whether it answers real questions |
| `/robots.txt` | Crawler rules, including AI crawlers |
| `/sitemap.xml` | Whether pages are discoverable at all |
| `/llms.txt` | Usually absent — that is a finding |

Name anything unreachable. A 404 on a page linked from the main menu is itself a finding.

---

## Technical checks

| Check | Pass looks like |
|---|---|
| Robots rules | No blanket disallow blocking search or AI crawlers by accident |
| Sitemap | Present, current, listing real URLs, referenced in robots.txt |
| HTTPS | Whole site, no mixed content |
| Renders without JavaScript | Main content present in the raw HTML response |
| Canonical tags | One per page, pointing at itself unless deliberately consolidating |
| Mobile layout | Readable and tappable at phone width |
| Page speed | Main content visible in a couple of seconds on a normal connection |
| Broken links | None in the main navigation or on money pages |
| Duplicate content | Not the same paragraph across ten location pages with the town swapped |

---

## On-page checks, per page

| Check | Pass looks like |
|---|---|
| Title tag | Present, unique, under about 60 characters, says what the page is |
| Meta description | Present, unique, under about 155 characters, reads like a person wrote it |
| H1 | Exactly one, matching what the page is about |
| Heading order | H2s and H3s in a sensible nesting, not chosen for how they look |
| Image alt text | Descriptive of the image, not a keyword list |
| Internal links | Money pages reachable in two clicks from the homepage |
| Word count | Enough to answer the question. No target number — thin is a symptom, not the disease |
| Contact info | Consistent name, address, phone across every page |

---

## Content checks

- Does each page answer a question a customer would actually type or ask out loud?
- Are the facts a customer needs — price range, service area, hours, what is included — stated plainly, or buried in marketing prose?
- Is anything contradicted elsewhere on the site? Two different phone numbers is common and costly.
- Is anything out of date? Prices, staff, service areas, copyright year.
- Is there a page for each real service, or one page listing everything?

---

## Off-site checks

| Source | Why it matters |
|---|---|
| Google Business Profile | Claimed, complete, hours correct, categories right |
| Industry directories | Trade-specific listings that assistants and search both read |
| Review platforms | Presence and recency, not just star count |
| Local citations | Name, address, phone matching the site exactly |

Mismatched details across listings are one of the most common causes of a business being described wrong by both search and assistants.

---

## Scoring

Score every finding on two axes. Rank by impact first.

| Impact | Meaning |
|---|---|
| High | Blocks discovery entirely, or states something false about the business |
| Medium | Reduces how well a page performs or how accurately it is understood |
| Low | Real improvement, no urgency |

| Effort | Meaning |
|---|---|
| Small | One file, one field, under an hour |
| Medium | A page rewrite or a batch of edits |
| Large | Structural — new pages, a template change, a developer |

The usual order, which holds for most small sites:

1. Unblock crawlers that are accidentally disallowed — high impact, small effort
2. Fix content that only renders in JavaScript — high impact, varies
3. Correct wrong or contradictory facts — high impact, small effort
4. Add schema.org structured data — high impact, small effort
5. Publish llms.txt — medium impact, small effort
6. Claim and complete business listings — high impact, medium effort
7. Fix titles and meta descriptions — medium impact, small effort
8. Rewrite thin or unanswering content — high impact, large effort

---

## Reporting the audit

Five findings in the body. Everything else in an appendix.

```
Okonkwo Mechanical — Search and AI Visibility Audit
Crawled 2026-07-27 · 14 pages · okonkwomechanical.com

The one-line version: the site reads fine to people, but AI crawlers are
blocked by a line in robots.txt and there's no structured data anywhere, so
assistants can't confirm basic facts about the business.

Fix these five, in order:

1. robots.txt blocks GPTBot and ClaudeBot        High impact · 10 minutes
2. No schema.org markup on any page              High impact · 1 hour
3. Service area says "tri-state" — no towns      High impact · 30 minutes
4. Google Business Profile hours are wrong       High impact · 15 minutes
5. No llms.txt                                   Medium impact · 20 minutes

Nine more findings in the appendix, none urgent.

What I could not check: the customer portal at /account is behind a login.
```

**No overall score.** A single number invites comparison to a competitor's number that does not exist and hides which fix matters.
````

</details>
