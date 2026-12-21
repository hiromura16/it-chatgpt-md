# Canvaで制作する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/canva-creator/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/canva-creator/SKILL.md`

## 定義情報

- 登録名　`canva-creator`
用途
  承認されたコンテンツを簡単に取り、キャンペーンのエンドツーエンドを実行します。ビルド
  投稿カレンダー、ソーシャル投稿、草案のCanvaデザインを生成します
  注意とメールのコピー、およびHubSpot. ソーシャルステージは、HubSpot. で送信されます。 Canva は使用しています
  ソーシャル投稿のみ(Instagram、Facebook、X、LinkedIn) — コンテンツ
  所有者が送信するプレーンテキストとして草案され、インラインに面した
  自分のツール。すべてのステップは、明示的な所有者の承認を必要とします。これは、
  ワンショットキャンペーンの実行者:完了した短い開始、完全なキャンペーン
  出ます。所有者が承認されたブリーフやポイントを1つから離すときに使用
  — 「この簡単な操作」「キャンペーンを実行」 「この投稿にこの短い時間を入れる」
  「承認したプランからキャンペーンをビルドする」。日帰りで投稿する場合
  簡単なこと — 「私はもっと投稿する必要があります」 "私たちが投稿すべきもの" - 使用
  ソーシャルコンテンツエンジンではなく、立っているカレンダーを所有しています。


# Canvaクリエイター

## 範囲

オーナーがゲートした5つのシーケンシャルステージでキャンペーンを処理します。
承認:

``````text
簡略 → カレンダー → アセット在庫 → Canva デザイン → コピー → HubSpot ステージング
``````

| パス | チャンネル | この技術が生み出すもの |
|------|----------|--------------------------|
| キャンヴァ(社会) | SNS、Facebook、X/Twitter、LinkedIn | Canvaの設計+キャプション+スケジュールされたハブスポットポスト |
| テキストのみ | メール(ニュースレター、マーケティング、ドリップ) | 件名+頭文字+体、所有者が送信するインラインを指示 |

**Canvaは任意の状況下で電子メール行に使用されていません** — テンプレートなし
オートフィル、設計コピー無し、アセットのアップロード無し、輸出無し。電子メール
電子メールテンプレートがメールをテンプレート化しているため、このスキルのスコープからグラフィックスがアウト
オートフィルはイメージ スロットが利用できる超過する時プレースホルダーのグラフィックを作り出します
写真、およびバリエーションのサムネイルはチャットプレビューでレンダリングできません。 もしもし
オーナーはCanvaのメールデザインを依頼し、`reference/gotchas.md`を参照してください。
テキストをリダイレクトする

---

## プレフライト

ステージ1の前に、確認して下さい:

1. **詳しくはこちら** ユーザーが承認された簡略化を提示または貼り付けた。もしそうでなければ:
   「キャンペーンをビルドする前にコンテンツを簡単に必要とします。 ぜひ、
   コンテンツ戦略のスキルから1つ、または書きたい
   ????

2. **キャンバの層。** プロ/チームはマニュアルテンプレートの選定を要求します
   ユーザーのライブラリ(オートフィル API なし)。エンタープライズは、ブランドから自動充填できます
   テンプレート。

3. **HubSpot ティア。** ソーシャルステージングはマーケティングハブプロフェッショナルが必要です。
   始動機か自由→段階5をスキップし、代わりにCSVをエクスポート
   ([reference/hubspot-staging.md](reference/hubspot-staging.md)参照)。

4. **ブランド資産。** ストアフロントが接続されている場合(ShopifyまたはSquare)
   ピアス, `../../shared/connector-neutrality.md` ), 製品リストを読み込みます
   まず:タイトル、イメージURL、およびすべての製品の価格の簡単な名前。
   読み込みのみ — ステージ2ステップ5までカンバにアップロードされていないもの
   承認されたカレンダーのスロットが必要な画像だけ。そのリストは、
   在庫をスタートする。店が持っていない製品だけについて尋ねる
   のイメージ。プルルール — フィールド、価格の要求ルール — は
   [../social-content-engine/reference/shopify-assets.md](../social-content-engine/reference/shopify-assets.md)
   (Shopifyの書き方、Squareのカタログ画像は同じ手順に従います)
   ツールの在庫から)。 ストアフロントなし、
   ディスク上の製品写真へのパスか、ブランドキットが
   Canva に住んでいます。

5. **世代別予算。** キャンペーンのカンバのボリュームと表面を推定
   ステージ1が始まる前に、デフォルトはCanva-bound行ごとに3つの候補です。
   各設計費用〜5 API 呼び出し(オートフィル + エクスポート + ポーリング)。

``````text
   このキャンペーンの予算:
     キャンヴァ(社会)行:8
     行ごとの候補者: 3 (デフォルト — "単一候補" を 1 に使う)
     トータルデザイン: 24
     API 呼び出し(約): ~120 (オートフィル + エクスポート + ポーリング)

   キャンヴァ制限:100リクエスト/分。これで~2分かかります
   世代、あなたの層限度内でよく。 推測?
``````

   計画された合計の設計が30を超えたら、単一候補者を推薦して下さい
   モードの直面 — ヘッドルームから大きなキャンペーンが高速で実行されます。所有者は、
   デフォルトを1行ずつ上書きします。1行目前の1行につき1行ずつ、または3つに優先します。
   開始。選択した値をセッション全体にロックします。

---

## 作業の流れ

### ステージ1 — カレンダー投稿

コンテンツテーマ、チャンネル、アカデミー、ハードデーツから引きます
(ランチ、営業、休日)

カレンダーテーブルをビルドする `Path` 列は各行をいずれかにルーティングする
Canva またはテキストのみのドラフト:

| 日 時 | チャンネル | パス | テーマ: | 資産タイプ | キャプション/サブジェクト角度 |
|------|---------|------|-------|------------|-----------------------|
| 6月2日 | Instagramフィード | キャンヴァ(社会) | リネン発売 | スクエアポスト | 「最後に、ドレス...」 |
| 6月5日 | 電子メール | テキストのみ | リネン発売 | 電子メール本文 | 「実際に呼吸するリネン」 |

提示する前に、すべての電子メールチャネル行を`Text-only`としてタグ付けします。 30でキャップ
簡略化がそうでないと判断しない限り、日。 フラグスケジューリングの競合(2
当日は同日同封してお渡しします。

**チェックポイント1.** カレンダーを提示する。「このマッチを計画にしますか?
シフト、チャンネルの追加、またはテーマの変更の日付は? まで反復
承認され、分割された大声を休止します。 「N行はカンバを通過します。
行はテキストのみのドラフトを通って行きます。
ここに誤って分類することは自由です。 デザインを生成した後にそれをキャッチ
は、

---

### ステージ2 — アセット在庫(Canva行のみ)

電子メール行は、このステージを完全にスキップします。 各`Canva (social)`行のために、ビルド
テンプレートが必要とするものや、既に利用可能なものの現れ。

1. **名称でイメージスロットを全角に列挙します。** 平方Instagramの投稿は通常
   1-2のイメージスロットを持っている;カルーセルおよびプロダクト格子は5+を持つことができます。リスト
   それぞれ ( `Header_Image` , `Product1_Image` , `Product2_Image` ,
   ・・・。—決して「製品イメージ」として転がしません。
   - 企業:ブランドで`dataset[].label`からフィールド名を読みます
     テンプレート (1 `GET /v1/brand-templates/{id}` )
   - プロフェッショナル/チーム:テンプレート内のあらゆる異なるイメージの長方形をカウントします。

2. **在庫あり資産。** 簡略化(製品)のテキストコンテンツ
   名前、提供のコピー、タグライン、価格設定)、プロダクト イメージの URL から読みました
   接続されたストアフロントは、前方(ステップ5でアップロード)のみ
   ギャップテーブルのニーズをスロットし、次いで`asset.id`で記録された)、製品
   すでにアップロードした写真はCanva( `GET /v1/assets`)または所有者の
   ディスク、ブランドのキットの色とフォント(エンタープライズ)。 注意の価格は
   ストアフロントの返された値またはブリーフから来る、決してから
   メモリ。

3. **スロットバイスロットのギャップテーブルをビルドします。** 1 スロットごとの1列 — ない
   設計ごとの。

   | 日 時 | スロット名 | スロットの種類 | 利用可能な資産 | 状態 |
   |------|-----------|-----------|-----------------|--------|
   | 6月2日 | Hero_Image | 映像 | bloom_summer.jpg → asset_id 保留中 | 投稿ナビゲーション |
   | 6月2日 | ヘッドライン | テキスト | 「夏は、いよいよ」 | 準備完了 |
   | 6月9日 | Product1_Image | 映像 | — | **MISSING** |

4. **所有者とスロット/アセットの不一致を解決します。** テンプレートが持っている場合
   短いよりもより多くの画像スロットは、写真、一時停止を提供し、尋ねます:

``````text
   「サマーキャロセル」テンプレートは5つのイメージスロットを持っています。 簡単な説明は私に与えました 1
   写真( bloom_summer.jpg)。他の4を埋めるにはどうすればよいですか?

     1. 5スロットで同じ写真を再利用
     2. 写真を4枚追加(ファイルパス)
     3. よりシンプルなテンプレートを数少ないスロットで選ぶ
``````

   所有者が選ぶまで、世代の呼び出しは不要。空のスロットで生成
   Canvaのデフォルトのランドスケーププレースホルダーをフルにデザインします。

5. **欠落した写真のアップロードと検証済みのアセットIDのキャプチャ。** アップロード
   `POST /v1/asset-uploads` , 投票します。 `GET /v1/asset-uploads/{job_id}`
   まで `status == "success"` . 記録 `asset.id` 応答から — これ
   オートフィルイメージフィールドで動作する唯一の値です。
   空の文字列、URL、ファイルパス、またはステープルIDをサイレントにレンダリングします。
   キャンバスのストックランドスケープグラフィックは、写真ではなく。

6. **確認します。 マニフェスト.** 所有者に完了したスロットをスロットで表示
   スロットごとに解決されたテーブルと、すべてのイメージ `asset.id` 確認済み。
   Canva API 呼び出し前の最後の停止です。

---

### ステージ3 — Canva デザイン生成

Canva API 呼び出しの前に、カレンダーを再読み込みし、その行をドロップします。
`Path` は `Canva (social)` ではありません。メール行がこの行を経由しない
ステージ。

設計を生成します **1つのカレンダー列を一度に**、行ごとの3つの候補
(または、前方で選択した値)。各行は同じループに続きます。
候補者を生成 → 確認 → エクスポート → 視覚的にチェック → 再試行失敗
→ プレゼント→ オーナーピック→次行まで待ちます。30秒間は
行。このキャップは3世代+ 3つの輸出で、よく
Canva の 100 の req/min 率の限界の下。 複数の列を並行しないで;
一度に1列は、所有者がヒットから守る保護です
正真中学期中

**ポーリング・アカデミー。** 3-5秒ごとにジョブステータスがポールします。
間隔をきつく締めれば、完了をスピードアップすることなく、コカを焼く。

**プレビューURL — 1つのタイプのみが埋め込むのに安全です。** オートフィル応答
return `design.canva.ai` 分内に期限切れのサムネイル; 埋め込む
マークダウン画像は、壊れた「イメージを表示」プレースホルダーを生成します。
恒久的なエクスポート URL ( `export-download.canva.com` または `export-design`)
MCP ツール)は期限切れではありません。ネイティブの同僚が自動充填をレンダリングします
コネクターの認証セッションを直接使用して、それらを許可する
自分の上にレンダーし、埋め込む必要はありません。

#### 列ループ

1. **テンプレートを解決します。** (セッションごとに同じテンプレートが列を渡るので)
   カレンダーがアセットタイプをミックスしない限り。)
   - エンタープライズ: `GET /v1/brand-templates` アセットタイプでフィルタリング
   - チーム名: `GET /v1/designs?ownership=any&query={template name}`
     表面上3を所有者に、生成する前に1つ確認します。

2. **行の候補を並列で生成します。** 行の3を消火する
   同時に候補(またはNは前方から)。
   - エンタープライズ: `POST /v1/autofills` テンプレート ID で候補ごとに
     フィールドの値。すべてのジョブを同時実行可能にします。
   - プロフェッショナル/チーム: `POST /v1/designs` コピーを作成する。テキストを記述し、
     所有者がCanvaで適用されるイメージの編集;設計IDを後ろ集めて下さい。

3. **ジョブステータスの確認** 応募者各名について
   `GET /autofills/{job_id}` 返済 `status == "success"`
   `result.design.id` は現物です。設計ごとにエラーを処理します。
   - `JOB_FAILED` → 読みます `job.error.message` フィールド値を修正するか
     アセットID、再試行
   - `RATE_LIMIT_EXCEEDED`(先着順)→60秒待ち、再試行
     一度に1つの候補を扱います。これは一時的なスパイクを処理します。
   - `RATE_LIMIT_EXCEEDED` (このセッションをヒット後) **または** どれも
     `quota_exceeded` / 日数エラー→即刻生成を停止する。
     再試行しないでください。表面進行状況と尋ねます:

``````text
     Canvaはキャンペーンのレート制限です。これまでの状況:
       ✓ 生成:投稿1-4(12デザイン)
       残り:投稿5-8(12は未生成)

     どうすればよいですか?
       1. 残りの行(4デザイン合計)ごとに1つの候補に切り替える — 今終わります
       2. ポーズキャンペーン — クォータ補充時60分に再開
       3. 世代を止めよう — 私たちが持っているものを使って、キャプションに移動
``````

     オーナーの選択肢を待ってください。リトライをループしないでください。

4. **それぞれの成功した候補を永久PNGにエクスポートします。** 火をつけて
   並列のエクスポート。
   - REST: `POST /v1/exports` with `format.type: "png"`, 投票
     `GET /v1/exports/{job_id}` 成功まで, キャプチャ `urls[0]`.
   - Canva MCP: `export-design` 設計 ID で。

   これらの永続的なURLは、プレビューに埋め込まれ、それに付随するものです
   HubSpot は後日投稿します。オートフィル応答サムネイルは使用しません
   ダウンストリーム。

5. **各エクスポートを視覚的に検証します。** 映像を見て、いずれかのものを拒絶する
   これらの — それらはすべて埋め込まれていないスロットまたは間違ったアセットを示しています。
   - 雲と緑の丘(Canvaのデフォルト)で一般的な風景
     プレースホルダー)
   - 写真がすべき固体灰色の長方形
   - Lorem-ipsum または template-default テキスト
   - 簡単な(間違った製品、誤ったブランド)に一致しない主題

   候補者が検証に失敗した場合: のためのマニフェストを再チェック
   影響を受けるスロットは、その1つの候補を再生する`asset.id`を修正し、
   再エクスポート、再検証。

6. **部分的な故障の1カ所あたりの退会。** N候補1名が1名の場合
   ステップ3または5で失敗した行は、その1だけを再生します。 冗談しないでください
   行全体が部分的な壊れたカルーセルを提示しない。 もしもし
   2 番目の試みも失敗します。

``````text
   6月9日の投稿の3番目の候補は失敗し続ける — Canva が返した
   [error/レンダリングされたプレースホルダー]。 どうすればよいですか?

     1. それをスキップ — 他の2を提示し、移動します
     2. この候補のシンプルなテンプレートにスワップ
     3. 別の写真でもう一度試してみてください
``````

7. **行の候補を提示します。** ネイティブコワークカルーセルを作ろう
   autofill ツール結果を表示します。以下にテキストプロンプトを追加します。

``````text
   6月9日 候補者が準備完了です。上からカルーセルをスクロールします。
   6月9日(火)の投稿に使うべきものは何ですか?
``````

   カルーセルがレンダーしない、または1つのポジションが壊れていない場合は、
   代わりにステップ4からPNG URLをエクスポートします。 最終フォールバック:リンク
   デザインのCanva編集URL(`https://www.canva.com/d/{design_id}`)。
   再埋め込むことはありません `design.canva.ai` URL.

8. **30秒間は、次の行に移動します。**

**チェックポイント2** オーナーが1つのデザインを1つずつ選んだら満足
カレンダー行。再生したいなら、その1つだけを再生成します
応募者

---

### ステージ4 — コピードラフト

各カレンダー行のコピーをドラフトします。 ソーシャル行はキャプションを取得します。 メール
行は、完全な電子メールを取得します。

**社会的なキャプション** — インスタグラム、Facebook、X、LinkedIn:

- チャンネル適切な(Instagramの≤ 2,200のchars;Facebookの≤ 500
  推奨; X ≤ 280)。
- 構造:ホックの→ 1つのプロダクト利点の→ CTA → 3-5ハッシュタグ(30ではない)。
- 声:簡単なトーンマーカーにマッチします。もし「カジュアル」と言い、
  フレンドリーで「コーポレートコピーを書いていません。
- フィラーなし。「ニュースを盛り込む」や「発表しよう」などは無用です。
  値を使って。

**電子メールコンテンツ** — クラウデはメール全体を書きます。カンバなし:

- 主題: 特定の50のcharsを、クリックベイトではないです。 「ばねプロジェクトはあります
  予約する」が「見逃せない!」と叫ぶ
- プレヘッダ:90文字を ≤、繰り返しずに対象を補完します。
- 体: プレーンな賛辞、100-250 単語。 読み取り値の行を開く →
  1-2物質の段落→単一の明確なCTA →の印オフ。
- 声:ソーシャルと同じトーンマーカー。所有者は、電子メールが聞こえるのを望む
  テンプレートのニュースレターではなく、それらのようなものです。
- イメージ参照なし。 「上の画像を参照」と書いてはいけない。 所有者が望む場合
  ビジュアル、メールツールにそれらを追加します。
- 1 メールにつき1つのCTA。 最も重要なアクションを選択し、それに対処する。

ソーシャル・ラインの下のプレゼントキャプション。 プレゼントフルメール
各電子メール行の下のインライン:

``````text
対象: `<subject line>`
プレヘッダ: `<preheader text>`

<body text>
``````

作業事例はこちら
[reference/examples/boutique-brief-campaign.md](reference/examples/boutique-brief-campaign.md).

**チェックポイント3.** 「再書き込みするキャプションやメールが悪くない?日付をフラグする」
変更するべきもの。」承認されるまで反復します。

---

### ステージ5 — HubSpot ステージング+メールハンドオフ

HubSpot のソーシャル投稿をステージングします。メールコンテンツはステージングされません。
所有者が電子メールツールにコピーするインラインをセパレートします。 API
フィールド参照, 参照
[reference/hubspot-staging.md](reference/hubspot-staging.md).

1. **キャンペーンを作成します。** `POST /marketing/v3/campaigns` と
   キャンペーン名と開始/終了日をカレンダーから開始します。

2. **ソーシャルメディアでソーシャルメディアをフォローする** `POST` HubSpot ソーシャル API に 1 つずつ
   `Canva (social)` 行:
   - `channel` : 地図カレンダーチャンネルを HubSpot アカウント ID に
   - `scheduledAt` : ISO 8601 の日時 — 先ほどの将来を確かめる
     コール
   - `content.body` : 認定キャプション
   - `attachments` : ステージ3からPNG URLをエクスポートするカンバ
   - `status` : `SCHEDULED` (never `PUBLISHED` )

3. **キューを確認します。** コールセンター
   `GET /marketing/v3/social/posts?status=SCHEDULED` , リストを表します。,
   HubSpotキャンペーンビューに直接リンクします。

4. **表面メールのコンテンツを手渡用します。** 各メール行の行については、
   承認された主題+ preheader +ボディインライン、送信日によってグループ化される。
   所有者は、これらの電子メールツールにコピーします (HubSpot Marketing Email,
   郵送、Gmail、またはM365

**最終チェックポイント。**

``````text
HubSpot: ソーシャルメディア
スケジュール通りに出ます。 HubSpot の投稿をキャンセルまたは編集できます。

メールコンテンツは下書きされます。メールツールにそれぞれコピーします。
送信する準備が整います:

  6月5日 — 「春のプロジェクトは予約済み」
  7月15日 — 「夏のメンテナンス窓がいっぱい」

変更前に何か?
``````

まとめの横に — 決してそれを置き換えることはありません。キャンペーンをキャンペーンとしてレンダリングします
家のスタイルごとのHTMLアーティファクト( `../../shared/artifact-style.md`):
カレンダーをテーブルとして投稿し、各行にチャンネルステータスピル
(スケジューリング/ドラフト/ハンドオフ)、および1列あたりのステージドポストパネル
認可されたキャプションまたは電子メールのコピーおよび輸出PNGリンク。

**定休日 不定休** キャンペーンが含まれているものの1行目、その後
トリガーフレーズで、最も関連性の高い次のステップを1つだけ — 通常は「私の
マーケティングの作業? ( `growth-pulse` ) 投稿が始まると. まで
二人:「コンテンツを作る」(1 `social-content-engine`)
カレンダー、または「私の広告」( `ad-manager`)。最大3つ;何かを再提供しない
オーナーがこのセッションを辞退しました。

---

## 承認ゲート

- **電子メール行のCanva呼び出しはしません。** 前の`Path`列を再確認する
  あらゆる API 呼び出し。
- **出版なし** すべての HubSpot の投稿は、 `SCHEDULED` とおりにステージされます。
  オーナーは、ゴーライブをコントロールします。
- **常に前方で世代の予算を表面に。**所有者は、
  ステージ1が始まる前に設計総数および承認。
- **ステージ3の1列で1列ずつ** 列火内の火の内在する
  並列だが、行は30秒のギャップで連想的である。これはクォータだ
  保護。
- **秒数のカキラエラーで、一時停止して尋ねます。** 再試行をループしない。
- **提示する前に必ず永久PNGにエクスポートしてください。** 職務の成功
  設計が正しくレンダリングされるという意味ではありません。
- **決して `design.canva.ai` の URL をメッセージに埋め込むことはありません。** それらは期限切れです。
- **候補者が失敗したときに、行全体を再生しないでください。**
  期限のみの期間
- **Pro/Teams ユーザーのテンプレートを自動選択しないでください。** 常に確認します。
- **スロットバイスロット在庫をスキップしないでください。** 複数スロットテンプレートレンダー
  任意のスロットが空いているとき、プレースホルダーの風景。
- **チェックポイントをスキップしないでください。** カレンダーが承認される前に生成
  ここのスキルで、最も大きな無駄な仕事のソースです。

---

## 参考資料

- [reference/canva-api.md](reference/canva-api.md) — Canva Connect API の接続
  エンドポイント、アセットのアップロード、エクスポート形式、MCP 等価
- [reference/hubspot-staging.md](reference/hubspot-staging.md) — HubSpot(ハブスポット)
  ソーシャル API と CSV のフォールバックは、非プロティアの
- [reference/gotchas.md](reference/gotchas.md) — グッド/悪いパターン
  一般的な故障モード
- [reference/examples/boutique-brief-campaign.md](reference/examples/boutique-brief-campaign.md)
  — フル作業例(単一スロットソーシャル、マルチスロットテンプレート)

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: canva-creator
description: >
  Takes an approved content brief and executes a campaign end-to-end: builds
  the posting calendar, generates Canva designs for social posts, drafts
  caption and email copy, and stages social sends in HubSpot. Canva is used
  for social posts only (Instagram, Facebook, X, LinkedIn) — email content
  is drafted as plain text and surfaced inline for the owner to send from
  their own tool. Every step requires explicit owner approval. This is the
  one-shot campaign executor: a finished brief goes in, a complete campaign
  comes out. Use when the owner hands off an approved brief or points at one
  — "run this brief," "execute the campaign," "turn this brief into posts,"
  "build the campaign from the plan we approved." For day-to-day posting with
  no brief — "I need to post more," "what should we post" — use
  social-content-engine instead; it owns the standing calendar.
---

# Canva Creator

## Scope

This skill handles a campaign in five sequential stages, each gated by owner
approval:

```
brief → calendar → asset inventory → Canva designs → copy → HubSpot staging
```

| Path | Channels | What this skill produces |
|------|----------|--------------------------|
| Canva (social) | Instagram, Facebook, X/Twitter, LinkedIn | Canva design + caption + scheduled HubSpot post |
| Text-only | Email (newsletter, marketing, drip) | Subject + preheader + body, surfaced inline for the owner to send |

**Canva is not used for email rows under any circumstance** — no templates,
no autofill, no design copies, no asset uploads, no exports. Email
graphics are out of scope for this skill because email-template
autofill produces placeholder graphics when image slots exceed available
photos, and variation thumbnails fail to render in chat previews. If the
owner asks for a Canva email design, see `reference/gotchas.md` for the
redirect language.

---

## Pre-flight

Before Stage 1, confirm:

1. **Brief.** The user has referenced or pasted an approved brief. If not:
   "I'll need the content brief before I can build the campaign. Do you
   have one from the content-strategy skill, or would you like to write
   one now?"

2. **Canva tier.** Pro/Teams require manual template selection from the
   user's library (no autofill API). Enterprise can autofill from brand
   templates.

3. **HubSpot tier.** Social staging requires Marketing Hub Professional.
   Starter or Free → skip Stage 5 and export a CSV instead
   (see [reference/hubspot-staging.md](reference/hubspot-staging.md)).

4. **Brand assets.** If a storefront is connected (Shopify or Square —
   peers, `../../shared/connector-neutrality.md`), read the product list
   first: titles, image URLs, and prices for every product the brief names.
   Read only — nothing is uploaded to Canva until Stage 2 step 5, and then
   only the images the approved calendar's slots need. That list is the
   starting photo inventory; ask only about products the store has no
   image for. The pull rules — which fields, the price-claim rule — are in
   [../social-content-engine/reference/shopify-assets.md](../social-content-engine/reference/shopify-assets.md)
   (written for Shopify; Square's catalog images follow the same steps
   from the tool inventory). With no storefront,
   confirm the path to product photos on disk or that the brand kit is
   live in Canva.

5. **Generation budget.** Estimate the campaign's Canva volume and surface
   it before Stage 1 begins. Default is 3 candidates per Canva-bound row;
   each design costs ~5 API calls (autofill + export + polling).

   ```
   Generation budget for this campaign:
     Canva (social) rows: 8
     Candidates per row:  3   (default — say "single candidate" to use 1)
     Total designs:       24
     API calls (approx):  ~120  (autofill + export + polling)

   Canva limit: 100 requests/minute. This will take ~2-3 minutes of
   generation, well within your tier limits. Proceed?
   ```

   If the projected total designs exceeds 30, recommend single-candidate
   mode upfront — large campaigns run out of headroom fast. The owner can
   override the default to 1, 2, or 3 candidates per row before Stage 1
   starts. Lock the chosen value for the entire session.

---

## Workflow

### Stage 1 — Posting calendar

Pull from the brief: content themes, channels, cadence, hard dates
(launches, sales, holidays).

Build a calendar table with a `Path` column that routes every row to either
Canva or text-only drafting:

| Date | Channel | Path | Theme | Asset type | Caption/Subject angle |
|------|---------|------|-------|------------|-----------------------|
| Jun 2 | Instagram feed | Canva (social) | Linen launch | Square post | "finally, a dress…" |
| Jun 5 | Email | Text-only | Linen launch | Email body | "Linen that actually breathes" |

Tag every email-channel row as `Text-only` before presenting. Cap at 30
days unless the brief specifies otherwise. Flag scheduling conflicts (two
posts same day for the same product) up front.

**Checkpoint 1.** Present the calendar. Ask: "Does this match the plan?
Any dates to shift, channels to add, or themes to swap?" Iterate until
approved, then restate the split out loud — "N rows go through Canva, M
rows go through text-only drafting" — before moving on. Catching a
miscategorization here is free; catching it after generating designs
isn't.

---

### Stage 2 — Asset inventory (Canva rows only)

Email rows skip this stage entirely. For each `Canva (social)` row, build
a manifest of what the template needs and what's already available.

1. **Enumerate every image slot by name.** Square Instagram posts usually
   have 1-2 image slots; carousels and product grids can have 5+. List
   them individually (`Header_Image`, `Product1_Image`, `Product2_Image`,
   …) — never roll them up as "product images."
   - Enterprise: read field names from `dataset[].label` on the brand
     template (`GET /v1/brand-templates/{id}`).
   - Pro/Teams: count every distinct image rectangle in the template.

2. **Inventory available assets.** Text content from the brief (product
   names, offer copy, taglines, pricing), product image URLs read from the
   connected storefront at pre-flight (uploaded in step 5, only for the
   slots the gap table needs, and recorded by `asset.id` then), product
   photos already uploaded to Canva (`GET /v1/assets`) or on the owner's
   disk, brand kit colors and fonts (Enterprise). A price in a caption
   comes from the storefront's returned value or the brief, never from
   memory.

3. **Build the slot-by-slot gap table.** One row per slot per design — not
   per design.

   | Date | Slot name | Slot kind | Available asset | Status |
   |------|-----------|-----------|-----------------|--------|
   | Jun 2 | Hero_Image | image | bloom_summer.jpg → asset_id pending | upload |
   | Jun 2 | Headline | text | "Summer linen, finally" | ready |
   | Jun 9 | Product1_Image | image | — | **MISSING** |

4. **Resolve slot/asset mismatches with the owner.** If the template has
   more image slots than the brief provides photos, pause and ask:

   ```
   The "Summer Carousel" template has 5 image slots. The brief gave me 1
   photo (bloom_summer.jpg). How should I fill the other 4?

     1. Reuse the same photo across all 5 slots
     2. You send me 4 more photos (file paths)
     3. Pick a simpler template with fewer slots
   ```

   No generation calls until the owner picks. Generating with empty slots
   produces designs full of Canva's default landscape placeholders.

5. **Upload missing photos and capture verified asset IDs.** Upload via
   `POST /v1/asset-uploads`, then poll `GET /v1/asset-uploads/{job_id}`
   until `status == "success"`. Record `asset.id` from the response — this
   is the only value that works in an autofill image field. Passing an
   empty string, a URL, a file path, or a stale ID silently renders
   Canva's stock landscape graphic instead of the photo.

6. **Confirm the manifest.** Show the owner the completed slot-by-slot
   table with every slot resolved and every image `asset.id` confirmed.
   This is the last stop before Canva API calls.

---

### Stage 3 — Canva design generation

Before any Canva API call, re-read the calendar and drop any row whose
`Path` is not `Canva (social)`. Email rows do not pass through this
stage.

Generate designs **one calendar row at a time**, with 3 candidates per row
(or the value chosen at pre-flight). Each row follows the same loop:
generate candidates → verify → export → visually check → retry failures
→ present → wait for owner pick → next row. Pause 30 seconds between
rows. This caps the burst at 3 generations + 3 exports per ~30s — well
under Canva's 100 req/min rate limit. Do not parallelize multiple rows;
one row at a time is the protection that keeps the owner from hitting
quota mid-campaign.

**Polling cadence.** Poll job status every 3-5 seconds, not faster.
Tighter intervals burn quota without speeding up completion.

**Preview URLs — only one type is safe to embed.** Autofill responses
return `design.canva.ai` thumbnails that expire within minutes; embedding
them as markdown images produces broken "Show Image" placeholders.
Permanent export URLs (`export-download.canva.com` or the `export-design`
MCP tool) do not expire. Native Cowork carousels render the autofill
result directly using the connector's authenticated session — let them
render on their own, don't re-embed.

#### Row loop

1. **Resolve template.** (Once per session — same template across rows
   unless the calendar mixes asset types.)
   - Enterprise: `GET /v1/brand-templates` filtered by asset type.
   - Pro/Teams: `GET /v1/designs?ownership=any&query={template name}`,
     surface top 3 to the owner, confirm one before generating.

2. **Generate the row's candidates in parallel.** Fire the row's 3
   candidates simultaneously (or N from pre-flight).
   - Enterprise: `POST /v1/autofills` per candidate with the template ID
     and field values. Poll all jobs concurrently.
   - Pro/Teams: `POST /v1/designs` to create copies. Describe the text and
     image edits the owner applies in Canva; collect design IDs back.

3. **Verify job status.** For each candidate, confirm
   `GET /autofills/{job_id}` returned `status == "success"` and
   `result.design.id` is present. Handle errors per-design:
   - `JOB_FAILED` → read `job.error.message`, fix the field values or
     asset IDs, retry once.
   - `RATE_LIMIT_EXCEEDED` (first hit this session) → wait 60s, retry
     that one candidate once. This handles transient spikes.
   - `RATE_LIMIT_EXCEEDED` (second hit this session) **or** any
     `quota_exceeded` / daily-cap error → stop generation immediately.
     Do not retry. Surface progress and ask:

     ```
     Canva is rate-limiting the campaign. Status so far:
       ✓ Generated:  Posts 1-4 (12 designs)
       ⏸ Remaining:  Posts 5-8 (12 designs not yet generated)

     How should I proceed?
       1. Switch to 1 candidate per remaining row (4 designs total) — finishes now
       2. Pause campaign — resume in 60 minutes when quota refills
       3. Stop generation — work with what we have, move to captions
     ```

     Wait for the owner's choice. Do not loop on retry.

4. **Export each successful candidate to a permanent PNG.** Fire the
   row's exports in parallel.
   - REST: `POST /v1/exports` with `format.type: "png"`, poll
     `GET /v1/exports/{job_id}` until success, capture `urls[0]`.
   - Canva MCP: `export-design` with the design ID.

   These permanent URLs are what get embedded in previews and attached to
   the HubSpot post later. The autofill response thumbnail is never used
   downstream.

5. **Visually verify each export.** Look at the image and reject any of
   these — they all indicate an unfilled slot or wrong asset:
   - Generic landscape with clouds and green hills (Canva's default
     placeholder)
   - Solid gray rectangles where a photo should be
   - Lorem-ipsum or template-default text
   - Subject that doesn't match the brief (wrong product, wrong brand)

   If a candidate fails verification: re-check the manifest for the
   affected slot, fix the `asset.id`, regenerate that single candidate,
   re-export, re-verify.

6. **Retry per-candidate on partial failure.** If 1 of N candidates in
   the row failed at Step 3 or 5, regenerate just that one — don't redo
   the whole row and don't present a partial broken carousel. If the
   second attempt also fails:

   ```
   The third candidate for the Jun 9 post keeps failing — Canva returned
   [error / rendered placeholder]. How should I proceed?

     1. Skip it — present the other 2 and move on
     2. Swap to a simpler template for just this candidate
     3. Try once more with a different photo
   ```

7. **Present the row's candidates.** Let the native Cowork carousel
   render the autofill tool result. Below it, add a text prompt:

   ```
   Jun 9 candidates are ready — scroll through the carousel above.
   Which one should I use for the Jun 9 post?
   ```

   If the carousel doesn't render or one position is broken, embed the
   permanent export PNG URLs from Step 4 instead. Final fallback: link to
   the design's Canva edit URL (`https://www.canva.com/d/{design_id}`).
   Never re-embed `design.canva.ai` URLs.

8. **Pause 30 seconds, then move to the next row.**

**Checkpoint 2.** Satisfied once the owner has picked one design per
calendar row. If they want a regenerate, regenerate only that one
candidate.

---

### Stage 4 — Copy drafting

For each calendar row, draft the copy. Social rows get a caption; email
rows get a full email.

**Social captions** — Instagram, Facebook, X, LinkedIn:

- Length: channel-appropriate (Instagram ≤ 2,200 chars; Facebook ≤ 500
  recommended; X ≤ 280).
- Structure: hook → one product benefit → CTA → 3-5 hashtags (not 30).
- Voice: match the brief's tone markers. If the brief says "casual and
  friendly," don't write corporate copy.
- No filler. No "Exciting news!" or "We're thrilled to announce." Open
  with the value.

**Email content** — Claude writes the entire email; no Canva:

- Subject: ≤ 50 chars, specific, no clickbait. "Spring projects are
  booking up" beats "Don't miss out!"
- Preheader: ≤ 90 chars, complements the subject without repeating it.
- Body: plain prose, 100-250 words. Opening line that earns the read →
  1-2 paragraphs of substance → single clear CTA → sign-off.
- Voice: same tone markers as social. Owners want their emails to sound
  like them, not like a templated newsletter.
- No image references. Don't write "see image above." If the owner wants
  visuals, they add them in their email tool.
- One CTA per email. Pick the most important action and lead with it.

Present captions inline below each social row. Present full emails
inline below each email row:

```
Subject: <subject line>
Preheader: <preheader text>

<body text>
```

For worked examples, see
[reference/examples/boutique-brief-campaign.md](reference/examples/boutique-brief-campaign.md).

**Checkpoint 3.** "Any captions or emails to rewrite? Flag the date and
what to change." Iterate until approved.

---

### Stage 5 — HubSpot staging + email handoff

Stage social posts in HubSpot. Email content is not staged — it's
surfaced inline for the owner to copy into their email tool. For API
field reference, see
[reference/hubspot-staging.md](reference/hubspot-staging.md).

1. **Create the campaign.** `POST /marketing/v3/campaigns` with the
   campaign name and start/end dates from the calendar.

2. **Stage each social post.** `POST` to the HubSpot Social API per
   `Canva (social)` row:
   - `channel`: map calendar channel to HubSpot account ID
   - `scheduledAt`: ISO 8601 datetime — confirm it's in the future before
     calling
   - `content.body`: approved caption
   - `attachments`: permanent Canva export PNG URL from Stage 3
   - `status`: `SCHEDULED` (never `PUBLISHED`)

3. **Confirm the queue.** Call
   `GET /marketing/v3/social/posts?status=SCHEDULED`, surface the list,
   provide a direct link to the HubSpot campaign view.

4. **Surface email content for handoff.** For each email row, present the
   approved subject + preheader + body inline, grouped by send date. The
   owner copies these into their email tool (HubSpot Marketing Email,
   Mailchimp, Gmail or M365).

**Final checkpoint.**

```
Your social posts are scheduled in HubSpot: [link]
They'll go out as scheduled — you can cancel or edit any post in HubSpot.

Email content is drafted below — copy each into your email tool when
you're ready to send:

  Jun 5 — "Spring projects are booking up"
  Jul 15 — "Summer maintenance windows are filling"

Anything to change before we're done?
```

Alongside that summary — never replacing it — render the campaign as an
HTML artifact per the house style (`../../shared/artifact-style.md`): the
posting calendar as a table, a per-channel status pill on each row
(scheduled / drafted / handoff), and a staged-post panel per row with the
approved caption or email copy and its export PNG link.

**Closing offer.** One line on what the campaign now contains, then the
single most relevant next step with its trigger phrase — usually "is my
marketing working?" (`growth-pulse`) once posts start going out. Up to
two others: "make the content" (`social-content-engine`) for the standing
calendar, or "my ads" (`ad-manager`). Max three; never re-offer something
the owner declined this session.

---

## Approval gates

- **No Canva calls for email rows.** Re-check the `Path` column before
  every API call.
- **No publishing.** Every HubSpot post is staged as `SCHEDULED`; the
  owner controls go-live.
- **Always surface the generation budget at pre-flight.** Owner sees the
  total design count and approves before Stage 1 begins.
- **One row at a time in Stage 3.** Candidates within a row fire in
  parallel, but rows are sequential with a 30s gap — this is the quota
  protection.
- **On the second quota error, pause and ask.** Never loop on retry.
- **Always export to a permanent PNG before presenting.** Job success
  doesn't mean the design rendered correctly.
- **Never embed `design.canva.ai` URLs in messages.** They expire.
- **Never regenerate the whole row when one candidate fails.**
  Per-candidate retry only.
- **Never auto-select a template for Pro/Teams users.** Always confirm.
- **Never skip slot-by-slot inventory.** Multi-slot templates render
  placeholder landscapes when any slot is empty.
- **Never skip Checkpoint 1.** Generating before the calendar is approved
  is the largest source of wasted work in this skill.

---

## Reference

- [reference/canva-api.md](reference/canva-api.md) — Canva Connect API
  endpoints, asset upload, export formats, MCP equivalents
- [reference/hubspot-staging.md](reference/hubspot-staging.md) — HubSpot
  Social API and CSV fallback for non-Pro tiers
- [reference/gotchas.md](reference/gotchas.md) — Good / Bad patterns for
  common failure modes
- [reference/examples/boutique-brief-campaign.md](reference/examples/boutique-brief-campaign.md)
  — full worked examples (single-slot social, multi-slot template)

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
