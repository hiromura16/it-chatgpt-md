# 作業例 — Okonkwo 機械的、7月

[総合目次](../../../../../README.md) ｜ [小規模事業の実務](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/social-content-engine/reference/examples/okonkwo-campaign.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/social-content-engine/reference/examples/okonkwo-campaign.md`

# 作業例 — Okonkwo 機械的、7月

レイ・オクオンkwo は 4 つの技術が付いている Okonkwo 機械的、HVAC の会社を動きます。 Canva
Pro は接続されていません。 Shopify はありません(彼はサービス業で、小売ではありません)。 HubSpot
スタートは、社会的なステージングが利用できず、CSVパスが使われています。

既に作成されている音声プロファイルは、 `../../../../shared/voice-profile.md` で 1 つあります。
短い文章、契約、「仕事」ではなく「解決」ではなく、「到達」。

---

## 1を実行 — 立っているカレンダー

``````text
オーナー:「Facebookで静かに行ってきました。また投稿できますか?
``````

既存のカレンダーを開きます。まだ1つはありませんので、そう言っていて10年を設定してください
何かを草案する前に:

``````text
ファイルがまだないので、これが最初のカレンダーです。

事務管理者が4つの技術ショップなので週3回の投稿は
リアルで2つが快適です。2つで始めて3つを一度追加します
まつげです。 正しい音ですか?
``````

レイは30日間、FacebookやInstagramの2週間をピックアップします。 8つの投稿に加えて、
サービスプランの更新のための1つのメール。

カレンダーは、Path 列がジョブをやっているように提示しました。

| 日 時 | チャンネル | パス | テーマ: | 資産タイプ | アングル |
|---|---|---|---|---|---|
| 7月8日 | Instagramフィード | キャンヴァ(社会) | おすすめ | スクエアポスト | 「音を鳴らす」とは |
| 7月8日 | フェイスブック | 7月8日 IGの目的 | おすすめ | 1200×630 | 同じ |
| 7月11日 | 電子メール | テキストのみ | オファー | 電子メール本文 | 「8月1日更新予定」 |
| 7月15日 | Instagramフィード | キャンヴァ(社会) | 証拠の証拠 | スクエアポスト | Kirby Street は、前後にインストールします。 |
| 7月18日 | Instagramフィード | キャンヴァ(社会) | オファー | スクエアポスト | 「7月チューンアップスロットが開いている」 |
| 7月22日 | Instagramフィード | キャンヴァ(社会) | スタッフ | スクエアポスト | マルカスが乗組員に加わりました |
| 7月25日 | Instagramフィード | キャンヴァ(社会) | おすすめ | スクエアポスト | 「なぜ、上階はいつも熱い」 |
| 7月29日 | Instagramフィード | キャンヴァ(社会) | 証拠の証拠 | スクエアポスト | 6棟商業計画 |

移動前の分割を直します。

``````text
6列はカンバを経由します。 1列は7月8の設計の再利用です、
生成費用は発生しません。 1行はテキストのみのメールです。 これをロックするのは良いですか?
``````

---

## 世代別予算

``````text
このバッチの生成予算:
  キャンバスの列: 6
  行ごとの候補者: 3
  トータルデザイン: 18
  API 呼び出し(約):~90

Canvaの上限は100リクエスト分です。1列を一度に実行して、
30秒のギャップで約2分かかります。 推測?
``````

レイはデフォルトではいと言います。セッションの3でロックされています。

---

## スロット在庫 — 最初の問題が現れた場所

7月15日 証拠のポストは2枚の画像の前後にテンプレートを使用します。 Rayは1つを送信します
撮影

``````text
テンプレートの前後に2つのイメージスロットがあります。 Before_Image そして
After_Image . 1枚の写真を送ってくれました( kirby_after.jpg )。 どうやって記入すればいいですか?
Before_Image?

  1. 写真を撮る前に、
  2. 投稿用の単一画像テンプレートに切り替える
``````

ショットの前の発見。両方とも、アセットIDを成功に投票をアップロードする
録音し、生成が始まります。これなしでは2つのスロットは
在庫の風景をレンダリングし、投稿が終了した。

---

## 生成、時間に列

列1は3つの候補を並列に発射し、すべての3を永久PNGにエクスポートします。
それぞれの人が見つかります。 候補者2は見出しを後ろに来ます
template-default lorem テキスト — 1 つの候補が再生されると、行ではなく。
一つのカルーセルとして3つの良いオプションが提示され、レイは1つを選び、その後、
行2の前に30秒のポーズ。

行 4 で Canva は率制限エラーを返します。このセッションを最初にヒットして、待ちます
60秒で1つの候補をリトライ。成功。何も発表されていない
過渡的なスパイクのためにレイ; それは分と決定なしの費用がかかります。

秒間経過すると、実行が停止し、尋ねられた:

``````text
Canvaは、私たちの率制限です。 物事が立ち並ぶ場所:
  生成:投稿 1-4 (12 デザイン)
  残り:投稿数 5-6(6未生成)

  1. 最後の2人で1人の候補にドロップ — 今終わります
  2. クォータの補充時に一時間に再利用して再開
  3. ここに止まり、私たちが持っているものを使ってキャプションに移動します
``````

---

## レイの声でコピー

プロファイルに固定された、キャプションの前に、最初のものではなく、。

7月8日Instagram:

``````text
AC が蹴るときのそれ ラストリングは通常送風機車輪、ないです
圧縮機。あなたがそれをつかむ場合の安い修正。あなたがそうでなければ安くない。

自分のことをやっているなら、ビデオを送ってください。通常は音から伝えることができます。

#hvac #okonkwomechanical #homemaintenance #ww #www #wwww#w#w###
``````

短い文章、契約、行2でポイントに取得します。
言うまでもなく、「手を抜く」と「喜び」、「決意」。その人は決してそうしない
リスト、そして、フラグが付けられた最初のもの。

7月11日、メール、テキストのみ、カンバはそれの近くでもありません。

``````text
対象:サービスプランの更新 8月1日
プレヘッダ:変更したくないとしない

ヒ・ダナ,

正解: 昨年と同じレートで計画の更新 8月1日。
必要なことは何もない。

ユニットを追加したり、商用プランに移動させたい場合は、私に教えてください。
先日25日前まで調整します。

感謝, レイ
``````

---

## ステージング

HubSpot Starterは、社会的ステージングを意味しないので、CSVパスが実行されます。

``````text
HubSpotプランにはソーシャルスケジューリングは含まれていません。そのため、CSVを使用できます
バッファまたは後でにインポート — 同じ日付、キャプション、画像:

  コンテンツカレンダー - ジュリー.csv

インポートする前に知っておくべき2つのこと:
  - Facebook 行は Instagram イメージを再利用し、1200×630 に切り込みます。
  - インポートしてスケジュールをヒットするまで公開しない

7月11日のメールは上記です。メールツールに貼り付けて、
準備完了 — どこにもキューに入れない。
``````

---

## 実行2 — 3週間後

カレンダーは最初に開いています。再構築されていない:

``````text
先日、お話を伺ったので
  公表: 6 投稿 (Jul 8 – 7月 25)
  それでもキューに入れられた: 2 投稿 (7月29日まで)
  ギャップ開始: 7月30日

キルビー・ストリートの前後は、距離で最もコメントを寄せました。
証拠の投稿の多くで7月30日から拡張したい、同じ2から
週???
``````

キャンペーン発生器とコンテンツ運用の違いです。

---

<details>
<summary>原文を開く</summary>

````text
# Worked example — Okonkwo Mechanical, July

Ray Okonkwo runs Okonkwo Mechanical, an HVAC company with four techs. Canva
Pro is connected. No Shopify (he is a service business, not retail). HubSpot
is on Starter, so social staging is not available and the CSV path is used.

Voice profile is already built and is the one in `../../../../shared/voice-profile.md`:
short sentences, contractions, "the work" not "solutions," never "reach out."

---

## Run 1 — the standing calendar

```
Owner: "We've gone quiet on Facebook. Can you get us posting again?"
```

Open the existing calendar. There isn't one yet, so say so and set a cadence
before drafting anything:

```
Nothing on file yet, so this is the first calendar.

You're a four-tech shop with an office manager, so three posts a week is
realistic and two is comfortable. I'd start at two and add the third once
it's sticking. Sound right?
```

Ray picks two a week for 30 days, Facebook and Instagram. Eight posts, plus
one email for service-plan renewals.

Calendar presented, with the Path column doing its job:

| Date | Channel | Path | Theme | Asset type | Angle |
|---|---|---|---|---|---|
| Jul 8 | Instagram feed | Canva (social) | Useful | Square post | "what that rattling noise means" |
| Jul 8 | Facebook | Repurpose of Jul 8 IG | Useful | 1200×630 | same |
| Jul 11 | Email | Text-only | Offer | Email body | "your plan renews Aug 1" |
| Jul 15 | Instagram feed | Canva (social) | Proof | Square post | Kirby Street install, before and after |
| Jul 18 | Instagram feed | Canva (social) | Offer | Square post | "July tune-up slots are open" |
| Jul 22 | Instagram feed | Canva (social) | People | Square post | Marcus joining the crew |
| Jul 25 | Instagram feed | Canva (social) | Useful | Square post | "why the upstairs is always hotter" |
| Jul 29 | Instagram feed | Canva (social) | Proof | Square post | Six-building commercial plan |

Restate the split before moving on:

```
Six rows go through Canva. One row is a repurpose of the Jul 8 design, so
it costs no generation. One row is text-only email. Good to lock this?
```

---

## The generation budget

```
Generation budget for this batch:
  Canva rows:          6
  Candidates per row:  3
  Total designs:       18
  API calls (approx):  ~90

Canva's limit is 100 requests a minute. Running one row at a time with a
30-second gap, this takes about 2 minutes. Proceed?
```

Ray says yes at the default. Locked at 3 for the session.

---

## Slot inventory — where the first problem showed up

The Jul 15 proof post uses a two-image before-and-after template. Ray sent one
photo.

```
The before-and-after template has 2 image slots — Before_Image and
After_Image. You sent me one photo (kirby_after.jpg). How should I fill
Before_Image?

  1. You send me the before photo
  2. Switch to a single-image template for this post
```

He finds the before shot. Both uploads poll to success, both asset IDs
recorded, and only then does generation start. Without this, slot two would
have rendered a stock landscape and the post would have looked finished.

---

## Generation, row at a time

Row 1 fires three candidates in parallel, exports all three to permanent PNGs,
and each one gets looked at. Candidate 2 comes back with the headline in
template-default lorem text — that one candidate is regenerated, not the row.
Three good options are presented as a single carousel, Ray picks one, then a
30-second pause before row 2.

At row 4, Canva returns a rate-limit error. First hit this session, so wait
60 seconds and retry that one candidate. It succeeds. Nothing is announced to
Ray for a transient spike; it costs a minute and no decision.

Had it hit a second time, the run would have stopped and asked:

```
Canva is rate-limiting us. Where things stand:
  Generated:  posts 1-4 (12 designs)
  Remaining:  posts 5-6 (6 designs not yet generated)

  1. Drop to one candidate each for the last two — finishes now
  2. Pause and resume in an hour when quota refills
  3. Stop here and move to captions with what we have
```

---

## Copy, in Ray's voice

Anchored on the profile before each caption, not just the first.

Jul 8, Instagram:

```
That rattling when the AC kicks on is usually the blower wheel, not the
compressor. Cheap fix if you catch it. Not cheap if you don't.

If yours is doing it, send us a video — we can usually tell from the sound.

#hvac #okonkwomechanical #homemaintenance
```

Short sentences, contractions, gets to the point in line two. What it does
not say: "reach out," "we're excited," "solutions." Those are on his never-do
list, and they are the first thing he would have flagged.

Jul 11, email, text only, no Canva anywhere near it:

```
Subject: Your service plan renews Aug 1
Preheader: Nothing to do unless you want to change it

Hi Dana,

Straight answer: your plan renews Aug 1 at the same rate as last year.
Nothing you need to do.

If you've added a unit or want to move to the commercial plan, tell me
before the 25th and I'll adjust it.

Thanks, Ray
```

---

## Staging

HubSpot Starter means no social staging, so the CSV path runs:

```
Your HubSpot plan doesn't include social scheduling, so here's a CSV you can
import into Buffer or Later — same dates, captions, and images:

  content-calendar-july.csv

Two things to know before you import:
  - The Jul 8 Facebook row reuses the Instagram image, cropped to 1200×630
  - Nothing publishes until you import it and hit schedule

The email for Jul 11 is above. Paste it into your email tool when you're
ready — I haven't queued it anywhere.
```

---

## Run 2 — three weeks later

The calendar is opened first, not rebuilt:

```
Since we last talked:
  Published:      6 posts (Jul 8 – Jul 25)
  Still queued:   2 posts (through Jul 29)
  Gap starting:   Jul 30

The Kirby Street before-and-after got the most comments by a distance.
Want me to extend from Jul 30 with more of the proof posts, same two a
week?
```

That is the difference between a campaign generator and a content operation.
````

</details>
