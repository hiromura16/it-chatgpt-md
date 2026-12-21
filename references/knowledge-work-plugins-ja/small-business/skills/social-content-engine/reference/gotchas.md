# ゴッチャ

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/social-content-engine/reference/gotchas.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/social-content-engine/reference/gotchas.md`

# ゴッチャ

社会的コンテンツエンジンのスキルのための一般的な障害モード。

---

## Gotcha: カレンダーを拡張する代わりに再構築

**重要な理由** カレンダーは耐久性のあるアーティファクトです。
コンテンツの動作とキャンペーンジェネレータではありません。各実行が始まるとき
空白のカレンダーから、所有者はすでに承認した日付を再承認し、
去月予定の投稿は、静かに重複または削除された状態に陥ります。

### ✗ Bad

``````text
オーナー:「もう1ヶ月の投稿を導きます」
→ ゼロから30日カレンダーを新たに作成する。
→ HubSpot で既にスケジュールされている投稿と 2 つの行が衝突します。
``````

### ✓ グッド

``````text
既存のカレンダーを最初に開いたら、次のレポートを報告します。
  最後の実行以来の公開: 6 投稿 (Jun 2 – 6月 24)
  予定: 4 投稿 (7 月 6 日まで)
  ギャップ開始: 7月7日

「7月7日(土)から1週間3回、同じ10年を延長しますか?
``````

---

## Gotcha: 音声プロファイルを読んだ前にキャプションを書く

**重要な理由** 音声忠実度は、このために言及された採用障壁です
スキル。 所有者は、グラフィックスが間違っているので、それを放棄しません。 彼らは放棄します
注意はブランドアカウントのように聞こえ、そうではありません。
共有プロファイルは、すべてのスキルを同時に保持する上で行われた修正として存在します。

### ✗ Bad

所有者の一般産業登録簿に12キャプションをドラフトし、それらを提示し、
オーナーが「こんな感じで聞こえない」と言ったら、全12を書き換える。

### ✓ グッド

読む `../../../shared/voice-profile.md` 最初に. 前の決してない道でアンカー
それぞれのキャプションは、最初ではなく、最初に存在します。プロファイルが存在しない場合、そのディレクトリから1つをビルドします。
投稿を自分で確認して、ボリュームで草案する前に確認します。

---

## Gotcha: 記憶からShopify価格を回復する

**重要な理由** 公的な投稿の誤った価格が静かに固定できません
百人以上が見た。セッションと価格が変化し、
カレンダーは長生きしているので、先ほどの走行から運ばれる数が
定期的に階段を。

### ✗ Bad

「ミニスプリットは、投稿した最後のUSD 2,400だったので、もう使用してみる」

### ✓ グッド

読む `variants[].price` 数字の名前を付けるすべての投稿のために新鮮です。 もし
コネクタは1つを返さない、価格は利用できず、尋ねると言う。唯一の主張
`compare_at_price` が存在し、本物的に高いとき「X,今 Y」を「was X, Now Y」とする。

---

## Gotcha:メール行のCanvaデザインを生成

**重要な理由** Canvaは、メールパスのスコープから完全に出ています。
Canva 電子メールテンプレートオートフィルはプレースホルダーグラフィックス(在庫)を生成します
サービス格子タイルの風景、空白の長方形)、および変化
thumbnails はチャットでレンダリングできません。メールはテキストのみです。
このスキルから、期間。 Canva 電子メール デザインを生成します。 — ひとつでも —
ルールを破る。

### ✗ Bad

``````text
カレンダーには6つのソーシャル列+ 2のメール行があります。
→ ステップ6は、6つのソーシャルデザイン+ 2のメールデザインを生成します。
→ 郵便はプレースホルダーサービスタイルが付いている船を設計します。
``````

または任意のバリエーション: "私は、あなたの与えるためにちょうど電子メールテンプレートを生成します
ビジュアル参照 "私は、動作するかもしれないメールテンプレートを見つけました, したいです
プレビューする? 「6月5日メールのCanvaデザインは...」 — 全て
禁止事項

### ✓ グッド

``````text
ステップ2:Pathカラムで構築されたカレンダー。
  - キャンヴァ(社会)にタグ付けされた6行
  - テキストのみにタグ付けされた2列(カンバなし)
ステップ6:正確に6 Canvaのデザインを生成します。 メール行は渡されません
        あらゆるカンヴァエンドポイントへ。
ステップ8:Drafts 6ソーシャルキャプション+ 2フルメール(サブジェクト+プレヘッダ+)
        本文) 文句として。
ステップ9:ステージ6ソーシャル投稿。 所有者のための2メールインラインを表面化
        電子メールツールにコピーします。
``````

所有者がカンバメールのデザインを明示的に依頼する場合(「あなたは私を作ることができます
6月5日(水)のCanvaバージョンをリダイレクトする:「このスキルはメールを保ち続ける」
Canvaメールパスがプレースホルダーグラフィックを生成するため、テキストのみとして。
Canva でデザインされたメールが必要な場合は、Canva で直接ビルドして、Canva でビルドします。
コピーを書いておくのに役立ちます。

---

## Gotcha:予算の計画なしで発生

**重要な理由** Canvaはトークンあたり100リクエスト/分でAPIの使用量をキャプチャします。
それぞれの設計コスト〜5コール(オートフィル+エクスポート+ポーリング)。 10列
行ごとに4つの候補を持つキャンペーンは40のデザインと200 APIを生成します
呼び出し — 数学は並列主義で悪化します。予備フライトなしで
予算、所有者は明確な回復道無しのクォータの中間campaignに当たる
未使用の投稿を4つ作成しました。

### ✗ Bad

``````text
カレンダー承認 → すぐに火4人参×8列並列
→ #90秒→RATE_LIMIT_EXCEEDEDの~160 APIは5を投稿 → ループで呼び出します
再試行 → 所有者ブロック.
``````

### ✓ グッド

``````text
ステップ4: "8 Canva rows × 3候補 = 24デザイン、〜120 API呼び出し。
デフォルトで3つの候補を列ごとに受け継がれているか?

ステップ6: 行1の3候補は、並列→30秒の停止→行2 →
30秒のポーズ→列3 →...~12の設計/分、井戸の下の終わり
クォータ。

クォータがとにかくヒットしたら: 停止, 表面進行, 所有者に尋ねる
単一候補にドロップするか、一時停止するか、または移動するか
何をやったのかをキャプションします。
``````

---

## Gotcha: アセットを生成する前にチェックポイント1(カレンダー承認)をスキッピング

**重要な理由** 10+ Canva の設計の生成は、API 呼び出し、時間、および
ユーザーの注意。カレンダーに間違った日付、間違ったチャネル、または
オーナーはテーマについて心を変え、そのすべてが廃棄されます。
カレンダーチェックポイントは、不正な位置をキャッチする最も安い場所です。

### ✗ Bad

簡単な→すぐにコールを開始を受け取る `POST /autofills` 全部で 12
所有者がスケジュールに同意した前に投稿 → 提示のデザイン.

オーナー:「待ちに、15週の投稿は気にせず、旅行中」

### ✓ グッド

カレンダーテーブルを最初に提示します。 開口する前に明示的な「良い」の待ち
単一の Canva API 呼び出し。

---

## Gotcha: テンプレートは、簡単なよりもより多くの画像スロットが写真を提供

**重要な理由** 多画像ソーシャルテンプレート(Instagramのカルーセル、
製品グリッド)は3 +画像スロットを使用できます。 簡略化すると1写真
テンプレートは3つの未充填スロットをサイレントにレンダーするCanvaの要求
ストックランドスケープグラフィック — ジェネリッククラウドとグリーンヒルズ製品
オーナーが開くまで、デザインは「完成」に見えるはずです。

(注:このスキルでCanvaを完全にスキップするメール行 — SKILL.md Step 2. を参照してください。
複数の画像スロットでソーシャルテンプレートのみにのみ適用されます。)

### ✗ Bad

設計1列(「キャロセル — ニーズ Hero_Image」)でマニフェストをビルドします。
1枚の写真をアップロード。 生成します。 スライド1でキャロセル船がポップアップ
同じ一般的な風景を示す2〜3〜2のスライド。

### ✓ グッド

スロットバイスロットをマニフェストにビルドします。 ギャップを明示的に表面化します:

``````text
「3-product carousel」テンプレートは3つのイメージスロットを持っています。 簡単な説明は私に与えました
1 写真。 どうやって他の2を記入すればいいですか?

1. 3スロットで同じ写真を再利用
2. 写真を2枚送る
3. 単一画像テンプレートを選ぶ
``````

所有者の選定をお待ちください。プレースホルダーはお持ちください
グラフィック船。

---

## Gotcha: 輸出と視覚的に検証することなく、信頼する `status: success`

**重要な理由** 成功するオートフィルの仕事は、Canvaが受け入れられることを意味します
デザインが正しいものを含んでいることではない設計を要求し、作り出しました
場合 `asset_id` が空の場合、ストール、または誤ったタイプをした場合は、ジョブはまだ
デフォルトプレースホルダーで`status: success`とデザインレンダリングを返します。
グラフィック。 知る唯一の方法は、レンダリングされた出力を見ることです。

### ✗ Bad

``````text
ジョブの状態: 成功 ✓
result.design.id: プレゼント ✓
→ オーナーにプレゼント
``````

その結果:所有者はカルーセルを開き、在庫の風景グラフィックを3つで見ます
4つの設計。

### ✓ グッド

ジョブが成功した後、各デザインを永続的なPNGにエクスポートします
`POST /exports`(または `export-design` MCP)。各PNGを見て、確認します
実際のアセットを含ま — Canva のデフォルトの風景ではなく、灰色の長方形ではなく、
lorem-ipsum テキストではありません。視覚検証後に所有者にのみ存在します
パス。

---

## Gotcha: バッチの1つの設計はレンダリングに失敗します

**重要な理由** バッチで4つのデザインが失敗した場合(ジョブエラー、有効期限切れ)
プレビューURL、プレースホルダーレンダリング)と部分的なカルーセルを提示します
とにかく、所有者は3つの実際のデザインと1つの「画像を表示する」グレーを見ています
長方形。彼らはそれがであるにもかかわらず、カルーセルの残りの部分で信頼を失う
す。

### ✗ Bad

``````text
週1のデザインは準備が整います。
[オプションA — 実際のプレビュー]
[オプションB — 実際のプレビュー]
[オプションC — 実際のプレビュー]
[オプションD — 画像のプレースホルダーを表示]
どのものが使うべきか?
``````

### ✓ グッド

ステップ6検証中に壊れた設計を検出すると、再生するだけです
正しい設計を1つ asset_id .再輸出、再検証。のみ
バッチのすべての4つの設計が永久的な、確認されたら現われて下さい
プレビュー。2番目の試みも失敗した場合は、所有者にスキップするかどうかを尋ねます。
テンプレートを交換したり、別の写真を試してみる。

---

## Gotcha: アセットを自動入力フィールドに確認せずに生成する価値

**重要な理由** Canvaは、サイレントに空のプレースホルダを自動でレンダリングします
フィールド値が欠落しているか、参照された `asset_id` が存在していない。結果
空白の白い長方形が付いている専門の一見の型板はどこにあります
製品写真と見出しは、あるべきです。

### ✗ Bad

カレンダー → すぐに火をつける `POST /autofills` 並列→半径
製品写真が空画像のプレースホルダーに戻ってくるので、デザインは
最初にアップロードされていない

### ✓ グッド

カレンダー → 在庫をビルドする すべてのオートフィルフィールドスロットバイスロット → アップロード不足分
製品イメージ → 所有者ですべてのフィールド値を確認 → それから設計を生成します
並列で、すべてのフィールドが事前に入力した。

---

## Gotcha: イメージの自動入力フィールドに無効な値を渡します

**重要な理由** オートフィル画像フィールドが空の文字列を受け取ると、
file パス、URL、または stale/invalid `asset_id` 、 Canva はエラーではありません —
テンプレートのデフォルトプレースホルダーグラフィック(例:ジェネリック)をサイレントにレンダリングします。
雲と丘の風景。デザインは「仕上げ」に見えるが、英雄
オーナーの商品写真ではなく、ストックアートです。

### ✗ Bad

アップロード製品写真 → アップロードジョブが完了するまで待ちません → パス
`job_id` (`asset.id`ではなく) オートフィルデータ→デザインレンダリング
製品の写真ではなく、プレースホルダーの風景。

### ✓ グッド

製品をアップロードする `POST /v1/asset-uploads` → poll
`GET /v1/asset-uploads/{job_id}` まで `status == "success"` → 抽出
`asset.id` 応答→ 正確に ID をオートフィル画像に渡します
フィールド。 呼び出し前に、すべての画像フィールドが確認されている`asset.id`を確認します
`POST /autofills`.

---

## Gotcha: マークダウンのカンバCDNサムネイルURLを埋め込む

**重要な理由** Canvaのオートフィル応答は、ショートリブされたを返します。
認証されたCDN URLは`design.canva.ai`から。これらは数分で期限が切れます。
クラウドがマークダウン画像として埋め込まれた場合 ( `（`design.canva.ai/...`）` ), 彼らは
メッセージが表示された時点で「画像を表示する」プレースホルダを壊れたようにレンダリングします。

### ✗ Bad

応答で各CDNサムネイルURLを手動で埋め込む8のデザインを生成する
として `[Hero 1](https://design.canva.ai/xxx)` → 壊れたすべての画像が表示
レンダリング前に URL が期限切れになるため、グレーのプレースホルダー。

### ✓ グッド

ネイティブのコワークカルーセルが自動的にツール結果をレンダリングするかどうか、
または、各設計を`POST /exports`にエクスポートし、**パーマ**エクスポートを埋め込む
URL。最終フォールバックとして、デザインのパーマチックな編集URLへのリンク
( `https://www.canva.com/d/{design_id}` ). 決して埋め込むこと `design.canva.ai`
ページの先頭へ

---

## Gotcha: 個々のイメージブロックとして1対1のデザインをリストする

**重要な理由** クローデが各デザインを別々のブロックとしてリストする場合
(「ヘロ1/[画像]/ヒーロー2/[画像])」)、画像は壊れたようにレンダリングします
グレー "画像を表示する"プレースホルダー。すべてのデザインを一緒に提示する
単一のグループ化されたバッチは、コワークのサイドバイサイドカルーセルをトリガーします。
正しくレンダリングします。

### ✗ Bad

``````text
ヒーロー1 — 多プロパティーポートフォリオ
[画像を表示]
キャンヴァで見る: https://canva.com/d/xxx

ヒーロー2 — 沿岸市場事例研究
[画像を表示]
キャンヴァで見る: https://canva.com/d/yyy
``````

### ✓ グッド

グループの応答ですべてのデザインを提示して、
サイドバイサイドカルーセル。カルーセルの下、単一のプロンプトを追加します:

``````text
今週の4つのヒーローデザインです。カルーセルをスクロール
上記で、誰が守るべきかを知らせてください。
``````

---

## Gotcha: 並列ではなく、デザインを順次生成

**重要な理由** 設計を一度に生成すると、所有者が待ちます
一方の代わりにNラウンドトリップを経由して。すべての世代の要求を内部に防いでください
一括で一括して、ジョブが完了した後に選択を提示します。

### ✗ Bad

デザインを生成します 1 → 待ち時間 → それを表示 → デザインを生成する → 2 → 待ち時間 → それを表示 →
・・・×8デザイン。10分弱のドリップを時計で見ます。

### ✓ グッド

一度に現在のバッチのすべてのデザインを発射 → ジョブを同時ポーリング →
一度に完了したら、各→を視覚的に→の提示確認して下さい輸出して下さい。

---

## Gotcha: Pro/Teams ユーザー向けのブランドテンプレートの自動選択

**重要な理由** Pro/Teams のユーザーは、ブランドテンプレート API アクセスが全くありません。もしあれば
クラウデは、名前でテンプレートを推測し、間違ったもので生成します。
間違った色/フォントでデザインを受け取り、カンバ州の作業をやり直しする必要があり
手動で。

### ✗ Bad

``````text
テンプレート "スクエアポスト - ブルー" を見つけました。すべてのフィード投稿のためにこれを使用します。
``````
...ブランドが緑色であるとき、青色で8デザインに従う。

### ✓ グッド

``````text
フィード投稿のために使用できるCanvaライブラリの3つのテンプレートを見つけました。
1. スクエアポスト - ブルー(最終編集月2026)
2. 夏のプロモーション - グリーン(最終編集 4月2026)
3. 製品の機能カード(最終編集 1月2026)

どのものが使うべきか?
``````

---

## Gotcha: 長カレンダーを横切るキャプションボイスドリフト

**重要な理由** 1パスで12～20キャプションをドラフトすると、トーンがちな
ドリフト — 初期のキャプションは、簡単なボイスマーカーに従うこと、後者のもののスリップ
ジェネリックマーケティングコピーに。所有者はすぐに通知します。

### ✗ Bad

投稿1:「手作りキャンドルは、完璧な夏のギフトです」(マッチズブリーフ:「ワーム、会話」) 
10 投稿: 「職人の香りコレクションで、周囲を高くする」 (漂流を組み込む)

### ✓ グッド

ドラフトする前に、2〜3のボイスマーカーを簡単なから固定します(例:「カジュアル」、
フレンドリーで、軽いユーモアを使用して下さい。 記述する前に最初の草案のキャプションを元通りにして下さい
それぞれの新しいもの。所有者が、いかなるキャプションに対してもボイスの不一致をフラグしている場合、その再読み込み
注意を払って、残りの草案のリキャリブレーションポイントとしてフラグを付けます。

---

## Gotcha: HubSpot の投稿を検証せずに保護する `scheduledAt` は、将来的に

**重要な理由** HubSpotは投稿を拒否します `scheduledAt` 過去に
バリデーションエラー。以前の日付とカレンダーが作成された場合
オーナーは今、ステージングで、日付が過ぎることもあります。

### ✗ Bad

月1日カレンダーをビルドする 6月の記事 → 所有者は5月15th承認 → 試してみる
ステージは「4月30日10:00」の「4月30日10:00」の「400」の「0」の「10」」の「10」の「10」」の「10」の「10」の「10」」を「10」の「10」」の「10」の「10」の「10」の「400」の「4月30」の「10」の「10」の「10」の」の「4月の」の」の「

### ✓ グッド

呼び出し前 `POST /social/posts` , 各比較 `scheduledAt` 対
現在のUTC時間。 ポストの日付が渡されたら、それを表面して下さい:「スケジュールされるポスト
既に4月30日が過ぎました。 これをスキップするか、次へ再スケジュールしてみる
週???

---

<details>
<summary>原文を開く</summary>

````text
# Gotchas

Common failure modes for the social-content-engine skill.

---

## Gotcha: Rebuilding the calendar instead of extending it

**Why it matters:** The calendar is the durable artifact — it is the reason
this is a content operation and not a campaign generator. When each run starts
from a blank calendar, the owner re-approves dates they already approved, and
posts that were scheduled last month quietly get duplicated or dropped.

### ✗ Bad

```
Owner: "Give me another month of posts."
→ Build a fresh 30-day calendar from scratch.
→ Two rows collide with posts already scheduled in HubSpot.
```

### ✓ Good

```
Open the existing calendar first, then report:
  Published since last run: 6 posts (Jun 2 – Jun 24)
  Still scheduled:          4 posts (through Jul 6)
  Gap starting:             Jul 7

"I'll extend from Jul 7. Same cadence, three a week?"
```

---

## Gotcha: Writing a caption before reading the voice profile

**Why it matters:** Voice fidelity is the stated adoption barrier for this
skill. Owners do not abandon it because the graphics are wrong; they abandon
it because the caption sounds like a brand account and not like them. The
shared profile exists so a correction made once holds across every skill.

### ✗ Bad

Draft 12 captions in the owner's general industry register, present them, and
rewrite all 12 after the owner says "this doesn't sound like me."

### ✓ Good

Read `../../../shared/voice-profile.md` first. Anchor on the never-dos before
each caption, not just the first. If no profile exists, build one from their
own posts and confirm it before drafting at volume.

---

## Gotcha: Restating a Shopify price from memory

**Why it matters:** A wrong price in a public post cannot be quietly fixed
after a hundred people have seen it. Prices change between sessions, and the
calendar is long-lived, so a number carried over from an earlier run is
routinely stale.

### ✗ Bad

"The mini-split was USD 2,400 last time we posted — I'll use that again."

### ✓ Good

Read `variants[].price` fresh for every post that names a number. If the
connector did not return one, say the price is unavailable and ask. Only claim
"was X, now Y" when `compare_at_price` exists and is genuinely higher.

---

## Gotcha: Generating ANY Canva design for an email row

**Why it matters:** Canva is out of scope for the email path entirely.
Canva email-template autofill produces placeholder graphics (stock
landscapes, blank rectangles) in service-grid tiles, and variation
thumbnails fail to render in chat. Emails are text-only
from this skill, period. Generating a Canva email design — even one —
breaks that rule.

### ✗ Bad

```
Calendar has 6 social rows + 2 email rows.
→ Step 6 generates 6 social designs + 2 email designs.
→ Email designs ship with placeholder service tiles.
```

Or any variation: "I'll generate the email template just to give you a
visual reference," "I found an email template that might work, want to
preview it?", "Here's a Canva design for the Jun 5 email…" — all
forbidden.

### ✓ Good

```
Step 2: Calendar built with Path column.
  - 6 rows tagged Canva (social)
  - 2 rows tagged Text-only (no Canva)
Step 6: Generates exactly 6 Canva designs. Email rows are not passed
        to any Canva endpoint.
Step 8: Drafts 6 social captions + 2 full emails (subject + preheader +
        body) as plain text.
Step 9: Stages 6 social posts. Surfaces 2 emails inline for the owner
        to copy into their email tool.
```

If the owner explicitly asks for a Canva email design ("can you make me
a Canva version of the Jun 5 email?"), redirect: "This skill keeps emails
as text-only because the Canva email path produces placeholder graphics.
If you want a Canva-designed email, build it directly in Canva and I can
help you write the copy here."

---

## Gotcha: Generating without a budget plan

**Why it matters:** Canva caps API usage at 100 requests/minute per token,
and each design costs ~5 calls (autofill + export + polling). A 10-row
campaign with 4 candidates per row generates 40 designs and ~200 API
calls — and the math gets worse with parallelism. Without a pre-flight
budget, the owner hits quota mid-campaign with no clear recovery path
and four already-generated posts sitting unused.

### ✗ Bad

```
Calendar approved → immediately fire 4 candidates × 8 rows in parallel
→ ~160 API calls in 90 seconds → RATE_LIMIT_EXCEEDED on post 5 → loop
on retry → owner blocked.
```

### ✓ Good

```
Step 4: "8 Canva rows × 3 candidates = 24 designs, ~120 API calls.
Proceed at default 3 candidates per row?"

Step 6: row 1's 3 candidates fire in parallel → 30s pause → row 2 →
30s pause → row 3 → … finishes at ~12 designs/minute, well under the
quota.

If quota does hit anyway: stop, surface progress, ask the owner
whether to drop to single candidates, pause an hour, or move to
captions with what's done.
```

---

## Gotcha: Skipping Checkpoint 1 (calendar approval) before generating assets

**Why it matters:** Generating 10+ Canva designs takes API calls, time, and
user attention. If the calendar has the wrong dates, wrong channels, or the
owner changes their mind about a theme, all that work is discarded. The
calendar checkpoint is the cheapest place to catch misalignment.

### ✗ Bad

Receive the brief → immediately start calling `POST /autofills` for all 12
posts → present designs before the owner has agreed on the schedule.

Owner: "Oh wait, I didn't want any posts the week of the 15th, I'm traveling."

### ✓ Good

Present the calendar table first. Wait for explicit "looks good" before opening
a single Canva API call.

---

## Gotcha: Template has more image slots than the brief provides photos for

**Why it matters:** Multi-image social templates (Instagram carousels,
product grids) can have 3+ image slots. When the brief gives you 1 photo
and the template demands 3, the unfilled slots silently render Canva's
stock landscape graphic — generic clouds and green hills where product
photos should be. The design looks "complete" until the owner opens it.

(Note: email rows skip Canva entirely in this skill — see SKILL.md Step 2.
This gotcha applies only to social templates with multiple image slots.)

### ✗ Bad

Build manifest with one row per design ("Carousel — needs Hero_Image").
Upload the one photo. Generate. Carousel ships with slide 1 populated
and slides 2-3 both showing identical generic landscapes.

### ✓ Good

Build manifest slot-by-slot. Surface the gap explicitly:

```
The "3-product carousel" template has 3 image slots. The brief gave me
1 photo. How should I fill the other 2?

1. Reuse the same photo across all 3 slots
2. I'll send you 2 more photos
3. Pick a single-image template
```

Wait for the owner's choice before generating. Don't let placeholder
graphics ship.

---

## Gotcha: Trusting `status: success` without exporting and visually verifying

**Why it matters:** A successful autofill job means Canva accepted the
request and produced a design — not that the design contains the right
images. If an `asset_id` was empty, stale, or wrong-typed, the job still
returns `status: success` and the design renders with default placeholder
graphics. The only way to know is to look at the rendered output.

### ✗ Bad

```
Job status: success ✓
result.design.id: present ✓
→ Present to owner
```

Result: owner opens the carousel and sees stock landscape graphics in 3 of
4 designs.

### ✓ Good

After the job succeeds, export each design to a permanent PNG via
`POST /exports` (or `export-design` MCP). Look at each PNG and confirm it
contains real assets — not Canva's default landscape, not gray rectangles,
not lorem-ipsum text. Only present to the owner after visual verification
passes.

---

## Gotcha: One design in a batch fails to render

**Why it matters:** When 1 of 4 designs in a batch fails (job error, expired
preview URL, placeholder rendered) and you present the partial carousel
anyway, the owner sees three real designs and one "Show Image" gray
rectangle. They lose trust in the rest of the carousel even though it's
fine.

### ✗ Bad

```
Week 1 designs are ready:
[Option A — real preview]
[Option B — real preview]
[Option C — real preview]
[Option D — Show Image placeholder]
Which one should I use?
```

### ✓ Good

When you detect the broken design during Step 6 verification, regenerate just
that one design with the correct asset_id. Re-export, re-verify. Only
present once all four designs in the batch have permanent, verified
previews. If the second attempt also fails, ask the owner whether to skip,
swap template, or try a different photo.

---

## Gotcha: Generating assets without confirming all autofill fields have values

**Why it matters:** Canva autofill silently renders empty placeholders when a
field value is missing or the referenced `asset_id` doesn't exist. The result
is a professional-looking template with blank white rectangles where the
product photo and headline should be.

### ✗ Bad

Build calendar → immediately fire all `POST /autofills` in parallel → half
the designs come back with empty image placeholders because product photos
weren't uploaded first.

### ✓ Good

Build calendar → inventory every autofill field slot-by-slot → upload missing
product images → confirm all field values with owner → then generate designs
in parallel, with every field pre-populated.

---

## Gotcha: Passing invalid values to image autofill fields

**Why it matters:** When an autofill image field receives an empty string, a
file path, a URL, or a stale/invalid `asset_id`, Canva does not error — it
silently renders the template's default placeholder graphic (e.g., a generic
landscape with clouds and hills). The design looks "finished" but the hero
image is stock art, not the owner's product photo.

### ✗ Bad

Upload product photo → don't wait for the upload job to complete → pass the
`job_id` (not the `asset.id`) into the autofill data → design renders with
a placeholder landscape instead of the product photo.

### ✓ Good

Upload product photo via `POST /v1/asset-uploads` → poll
`GET /v1/asset-uploads/{job_id}` until `status == "success"` → extract
`asset.id` from the response → pass that exact ID into the autofill image
field. Verify every image field has a confirmed `asset.id` before calling
`POST /autofills`.

---

## Gotcha: Embedding Canva CDN thumbnail URLs in markdown

**Why it matters:** Canva's autofill response returns short-lived,
authenticated CDN URLs from `design.canva.ai`. These expire within minutes.
If Claude embeds them as markdown images (`![](design.canva.ai/...)`), they
render as broken "Show Image" placeholders by the time the message is shown.

### ✗ Bad

Generate 8 designs → manually embed each CDN thumbnail URL in the response
as `![Hero 1](https://design.canva.ai/xxx)` → all images show as broken
gray placeholders because the URLs expired before render.

### ✓ Good

Either let the native Cowork carousel render the tool result automatically,
or export each design via `POST /exports` and embed the **permanent** export
URL. As a final fallback, link to the design's permanent edit URL
(`https://www.canva.com/d/{design_id}`). Never re-embed `design.canva.ai`
URLs.

---

## Gotcha: Listing designs one-by-one as individual image blocks

**Why it matters:** When Claude lists each design as a separate block
("Hero 1 / [image] / Hero 2 / [image]"), the images render as broken
gray "Show Image" placeholders. Presenting all designs together in a
single grouped batch triggers Cowork's side-by-side carousel, which
renders correctly.

### ✗ Bad

```
Hero 1 — Multi-property portfolio
[Show Image]
View in Canva: https://canva.com/d/xxx

Hero 2 — Coastal market case study
[Show Image]
View in Canva: https://canva.com/d/yyy
```

### ✓ Good

Present all designs in one grouped response so they render as a
side-by-side carousel. Below the carousel, add a single prompt:

```
Here are 4 hero designs for Week 1. Scroll through the carousel
above and let me know which one to keep.
```

---

## Gotcha: Generating designs sequentially instead of in parallel

**Why it matters:** Generating designs one at a time means the owner waits
through N round trips instead of one. Fire all generation requests within a
batch at once and present selection after all jobs complete.

### ✗ Bad

Generate design 1 → wait → show it → generate design 2 → wait → show it →
… × 8 designs. Owner watches a slow drip for 10 minutes.

### ✓ Good

Fire all designs in the current batch at once → poll all jobs concurrently →
once all complete, export each → verify visually → then present.

---

## Gotcha: Auto-selecting a brand template for Pro/Teams users

**Why it matters:** Pro/Teams users have no brand-template API access. If
Claude guesses a template by name and generates with the wrong one, the owner
gets designs in the wrong colors/fonts and has to redo the work in Canva
manually.

### ✗ Bad

```
Found template "Square Post - Blue". Using this for all feed posts.
```
…followed by 8 designs in blue when the brand is green.

### ✓ Good

```
I found 3 templates in your Canva library that could work for feed posts:
1. Square Post - Blue  (last edited March 2026)
2. Summer Promo - Green  (last edited April 2026)
3. Product Feature Card  (last edited Jan 2026)

Which one should I use?
```

---

## Gotcha: Caption voice drift across a long calendar

**Why it matters:** When drafting 12–20 captions in one pass, the tone tends
to drift — early captions follow the brief's voice markers, later ones slip
into generic marketing copy. Owners notice immediately.

### ✗ Bad

Post 1: "Our handmade candles are the perfect summer gift 🌿" (matches brief: "warm, conversational")  
Post 10: "Elevate your ambiance with our artisanal fragrance collection." (corporate drift)

### ✓ Good

Before drafting, anchor on 2–3 voice markers from the brief (e.g., "casual,
friendly, uses light humor"). Re-read the first draft caption before writing
each new one. If the owner flags a voice mismatch on any caption, re-read that
caption and flag it as the recalibration point for the remaining drafts.

---

## Gotcha: Staging HubSpot posts without verifying `scheduledAt` is in the future

**Why it matters:** HubSpot rejects posts with `scheduledAt` in the past with
a validation error. If the calendar was built on an earlier date and the
owner is only now staging, some dates may have passed.

### ✗ Bad

Build calendar on April 1st for June posts → owner approves May 15th → try to
stage without checking → post for "April 30th 10:00 AM" returns 400.

### ✓ Good

Before calling `POST /social/posts`, compare each `scheduledAt` against the
current UTC time. If any post date has passed, surface it: "The post scheduled
for April 30th has already passed. Should I skip it, or reschedule it to next
week?"
````

</details>
