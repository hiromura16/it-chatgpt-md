# 施策の成果を報告する

[総合目次](../../../README.md) ｜ [マーケティング](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/performance-report/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`marketing/skills/performance-report/SKILL.md`

## 定義情報

- 登録名　`performance-report`
- 用途　マーケティングパフォーマンスレポートをキーメトリック、トレンド分析、ウィンズとミスで作成し、最適化の優先推奨事項を優先します。キャンペーンをラップするときに、毎週、月間、または四半期ごとのリーシングの準備をする際、または次の優先順位を持つエグゼクティブサマリーにデータが必要な場合。
- 引数の例　"<time period or campaign>"


# パフォーマンスレポート

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

マーケティングパフォーマンスレポートをキーメトリック、トレンド分析、インサイト、最適化の推奨事項で生成します。

## トリガー

ユーザが実行する `/performance-report` マーケティングレポート、パフォーマンス分析、キャンペーン結果、メトリックス集計を依頼する

## 入力項目

1. **レポートの種類** — ユーザーが必要とするレポートの種類を決定:
   - **キャンペーンレポート** — 特定のキャンペーンのパフォーマンス
   - **チャネルレポート** — 特定のチャネル(メール、ソーシャル、有料、SEOなど)でのパフォーマンス
   - **コンテンツのパフォーマンス** — コンテンツのどの部分が実行されているか
   - **総合マーケティングレポート** — チャンネルのまとめ(週、月、四半期)
   - **注文方法** — ユーザ定義スコープ

2. **期間** — 報告ウィンドウ(先週、先月、最終四半期、カスタム日付範囲)

3. **データソース**:
   - ~~marketing アナリティクスが接続されている場合、アカウントとプラットフォームが利用可能なものを発見し、パフォーマンスデータを自動的に引き出す
   - ~~product 解析が接続されている場合: パフォーマンスデータを自動でプルする
   - 接続されていない場合: ユーザにメトリックを提供してください。 プロンプト: "パフォーマンスデータを貼り付けたり共有したりしてください。 スプレッドシート、CSVデータ、テキストに記載されているダッシュボードスクリーンショット、またはキー番号で動作させることができます。"

4. **比較期間**(オプション) トレンドコンテキストの前の期間または年上期

5. **ステークホルダーの皆さま** (オプション) — レポートを読んでいる人(実行要約スタイルと詳細なアナリストビュー)

## レポート構成

### 1. 役員概要
- 2-3 期間におけるパフォーマンスの概観
- トレンド方向の見出しメトリック() up/down/flat 事前の期間
- 重要な勝利と懸念の1つの領域

### 2. 主要なメートルのダッシュボード

概要のテーブルの現在の中心メトリック:

| メトリック | 期間 | 期間の期間 | 変更点 | ターゲット | 状態 |
|--------|------------|--------------|--------|--------|--------|

ステータスインジケータ:
- 追跡(ターゲットを前回または上回る)
- リスク(目標値が低いが許容範囲内)
- オフトラック(ターゲットを下回る)

#### レポートタイプによるメトリック

**キャンペーンレポート:**
- 印象と到達
- クリックスルー率(CTR)
- 転換率
- 取得あたりのコスト(CPA)
- 広告費(ROAS)やROI(ROIS)の返還
- 合計 conversions/signups/leads

**チャネルレポート(Email):**
- 送信された電子メール、配信、バウンス
- 営業料金
- クリックスルー率
- 退会率
- 転換率

**チャンネルレポート(ソーシャル):**
- 印象と到達
- エンゲージメント率(コメント、株式など)
- フォロワーの成長
- クリックスルー率
- 投稿のトップ

**チャネルレポート(有料):**
- おすすめ
- 印象とクリック
- CTR
- CPCおよびCPM
- 変換とCPA
- ROAS

**チャネルのレポート(SEO/有機性):**
- オーガニックセッション
- キーワードランキング(収益)
- インデックスページ
- 取得バックリンク
- ページのトップへ

**コンテンツパフォーマンス:**
- ページのビューとユニークビジター
- ページの先頭へ戻る
- オンスレート
- 社会株式
- コンテンツに属性づけられた変換
- トップとボトムパフォーマー

**全体的なマーケティングのレポート:**
- 生成された総リード
- マーケティングの有資格リード(MQL)
- パイプラインの貢献
- 顧客獲得コスト(CAC)
- チャネル別チャンネルまとめ

### 3. トレンド分析
- 期間にわたるパフォーマンス傾向(週1回以上、月間平均)
- 注目すべきポイントとそれらを引き起こしたもの
- 季節や循環パターンが観察される
- ベンチマークやターゲットとの比較

### 4. どのような作業をしたか
- 特定のデータで上位3-5が勝ち
- これらがうまくいくのはなぜ(仮説)
- 複製・スケールの仕組み

### 5. 改善が必要なこと
- 特定データを含む最下3-5のパフォーマー
- アンダーパフォーマンスのためのハイポテス
- 推奨の修正

### 6. 洞察と観察
- メトリックだけで明らかでないデータ内のパターン
- オーディエンスの行動インサイト
- 共鳴するコンテンツやクリエイティブなテーマ
- パフォーマンスに影響を与える可能性のある外部要因(季節性、ニュース、競争的動き)

### 7. 推薦
それぞれの推奨事項について:
- 対応方法
- なぜ(データから特定のインサイトにリンク)
- 期待される影響(高い、中型、低い)
- 実装する努力(ハイ、中低)
- 優先度(即刻、次期)

2x2 行列のフォーマットで推奨事項を優先します。

| | 低い努力 | 高い努力 |
|---|---|---|
| **高衝撃** | まずは | 次回のスプリントの計画 |
| **低い影響** | 時間が許せば | デリオライズ |

### 8. 次の期間の焦点
- 今後の期間の3つの優先順位
- 実行するテストや実験
- 主要なメトリックのターゲット

## メトリック定義とベンチマーク

### 電子メールマーケティング

| メトリック | 定義定義 | ベンチマークの範囲 | あなたに言うこと |
|--------|-----------|----------------|-------------------|
| 配達率 | 電子メールの配信/メール送信 | 95-99% | リスト健康と送信者の評判 |
| 営業料金 | ユニークオープン/メール配信 | 15-30% | サブラインと送信者効果 |
| クリックスルー率(CTR) | 配信されるユニークなクリック/メール | 2-5% | コンテンツの関連性およびCTAの有効性 |
| クリック・ツー・オープン率(CTOR) | ユニークなクリック/ユニークオープン | 10-20% | 電子メールコンテンツの品質(開いた人のために) |
| 退会率 | 配信解除/メール | &lt;0.5% | コンテンツオーディエンスフィットと周波数許容 |
| オンスレート | 送信されたバウンス/電子メール | &lt;2% | リスト品質とデータ衛生 |
| 転換率 | 変換/メール配信 | 1-5% | エンドツーエンドのメールの有効性 |
| メールでの返信 | 売上総数/メール送信 | クーポン | 直接収益アトリビューション |
| 成長率をリスト | (新規加入者 - 退会) / 合計リスト | 月2～5% | 聴衆の建物の健康 |

### ソーシャルメディア

| メトリック | 定義定義 | あなたに言うこと |
|--------|-----------|-------------------|
| 印象的 | 回数のコンテンツが表示されます | コンテンツの配布とリーチ |
| リーチ | コンテンツを見たユニークユーザー数 | オーディエンスのパンス |
| エンゲージメント率 | (講演+コメント+株式)/リーチ | コンテンツ共鳴 |
| クリックスルー率 | リンククリック・インプレッション | 交通運転の有効性 |
| フォロワー成長率 | ネット新規フォロワー/総フォロワー数 | オーディエンスビル |
| 株式・残留率 | 株式・リーチ | コンテンツの実性と支持 |
| ビデオビューレート | ビュー / 感想 | ビデオコンテンツのホックの有効性 |
| ビデオ完了率 | 完成した景色/全景 | ビデオコンテンツの品質と長さのフィット |
| 音声の社会的なシェア | あなたの言及/カテゴリの総コメント | ブランド可視性対競合他社 |

### 有料広告(検索・ソーシャル)

| メトリック | 定義定義 | あなたに言うこと |
|--------|-----------|-------------------|
| 印象的 | タイムズ広告が紹介されました | 予算利用とパントのターゲティング |
| クリックスルー率(CTR) | クリック / 感想 | 広告クリエイティブとターゲティング関連 |
| クリックあたりのコスト(CPC) | トータル・支出/クリック | 交通の発生コスト効率 |
| ミーレあたりのコスト(CPM) | コスト/1,000の印象 | 耐摩耗性コスト効率 |
| 転換率 | 変換/クリック | ランディングページと効果的なオファー |
| 取得あたりのコスト(CPA) | トータル・支出/変換 | 完全な漏斗の費用効率 |
| 広告費(ROAS)を返還 | 収益/広告費 | 収益の生成効率 |
| 品質スコア(研究) | Googleの関連性の評価 (10) | アドキーワードランディングページアライメント |
| 頻度: | ユーザが広告を見る平均時間 | 疲労リスクの確保 |
| 対面変換 | 見ましたが、クリックしませんでしたユーザーからの変換 | ディスプレイ/認知キャンペーンの影響 |

### SEO/オーガニック検索

| メトリック | 定義定義 | あなたに言うこと |
|--------|-----------|-------------------|
| オーガニックセッション | オーガニック検索から訪問 | SEOの有効性とコンテンツリーチ |
| キーワードランキング | ターゲットキーワードのポジション | 可視性を調べる |
| 有機CTR | クリック / 感想 で 検索結果 | タイトルとメタの説明の有効性 |
| インデックスページ | 検索インデックスのページ数 | 治療性・部位の健康 |
| ドメイン権限 | 第三者の権限スコア | 全体的な場所の強さ |
| バックリンク | お客さまにリンクする外部サイトの数 | コンテンツ権限とオフページSEO |
| ページの読み込み速度 | インタラクティブな時間 | ユーザーエクスペリエンスとランキング要因 |
| 有機換算率 | 有機コンバージョン/有機セッション | コンテンツの品質と意図的なアライメント |
| エントリーページトップ | オーガニック検索からほとんどのページを閲覧 | オーガニックトラフィックを最も多く運転するコンテンツ |

### コンテンツマーケティング

| メトリック | 定義定義 | あなたに言うこと |
|--------|-----------|-------------------|
| ページのビュー | コンテンツページの総閲覧 | コンテンツリーチと配布 |
| ユニークビジター | コンテンツを表示しているユーザーを識別する | 聴衆のサイズ |
| ページの平均時間 | コンテンツページで過ごした時間 | コンテンツのエンゲージメントと深さ |
| オンスレート | シングルページセッション/トータルセッション | コンテンツオーディエンスフィットとUX |
| スクロール深さ | ユーザーがページをスクロールする距離 | 作品を通じたコンテンツのエンゲージメント |
| 社会株式 | タイムズコンテンツは社会に共有されました | コンテンツ共鳴と死亡率 |
| バックリンク獲得 | コンテンツへの外部リンク | コンテンツ権限とSEO値 |
| リード生成 | コンテンツに属性を付与する | コンテンツ変換の有効性 |
| コンテンツROI | 収益属性/コンテンツ制作コスト | 全体的なコンテンツ投資収益 |

### 総合マーケティング/パイプライン

| メトリック | 定義定義 | あなたに言うこと |
|--------|-----------|-------------------|
| マーケティングの有資格リード(MQL) | リード会議マーケティング資格基準 | 優れたファンネル効果 |
| セールス資格のあるリード(SQL) | 売上で受け入れられるMQL | 鉛の質 |
| MQLからSQL変換速度 | SQL/MQLs | マーケティングセールスアライメントとリード品質 |
| 生成されるパイプライン | 作成機会のドル値 | 収益に対するマーケティングの影響 |
| パイプライン速度 | パイプラインを移動する高速取引 | キャンペーンの緊急性と品質 |
| 顧客獲得コスト(CAC) | トータルマーケティング+販売コスト/新規顧客 | 顧客獲得の効率 |
| CACの返金期間 | 収益からCACを回復する月 | 単位経済健康 |
| マーケティング・ソースの収益 | マーケティングから始めるお得な情報 | ダイレクトマーケティングの貢献 |
| マーケティングインフルエンサード収益 | マーケティングのタッチで取引から収益 | マーケティングのインパクトを増大 |

## ケイデンスによるテンプレートの報告

### 週刊マーケティングレポート
チームスタンドアップのためのクイックスキャンフォーマット:
- **トップ3メトリック** 週単位変更あり
- **どんな仕事が?** 今週 (データ付き1～2箇条書き)
- **注意が必要なこと**(データ1～2箇条書き)
- **今週の優先順位** (3-5 アクション項目)

### 月次マーケティングレポート
標準的なstakeholderのレポート:
1. エグゼクティブサマリー(3-5文)
2. 主要メトリックダッシュボード(MoMとターゲット比較で表)
3. チャネル別パフォーマンスの概要
4. キャンペーンのハイライトと結果
5. 何が働いたのか、何をしなかったか(仮説で)
6. 推奨事項と翌月の優先事項
7. 予算の支出対計画

### 四半期別事業見直し(QBR)
リーダーシップのための戦略的レビュー:
1. 四半期のパフォーマンス対ゴール
2. 年-日付の軌跡
3. チャネルROI分析
4. キャンペーンのパフォーマンス概要
5. 競争的および市場の観察
6. 次回四半期の戦略的推奨事項
7. 予算と割賦計画
8. 主実験と学習

### ダッシュボードデザイン原則
- 業務目標にマップするメトリック(虚栄心指標ではない)
- トレンドを時間をかけて表示するだけでなく、ポイントインタイムスナップショット
- 比較文を含む:事前の期間、ターゲット、ベンチマーク
- 一貫したカラーコーディング:緑色(トラック上)、イエロー(リスク時)、レッド(オフトラック)
- 漏斗段階やビジネス質問によるグループメトリック
- ダッシュボードを1ページ/画面に保つ — 詳細は、付録に移動します
- 年賀状を更新するには、決定書の年鑑に一致する必要があります(有料のリアルタイム, 週刊コンテンツ)

## トレンド分析と予測

### トレンド識別
パフォーマンスデータを分析するときは、次のことを参照してください。

1. **方向トレンド** : メトリックは、一貫して4〜4回以上で上下に、または平らに上る?
2. **インフレクションポイント** : パフォーマンス変更の方向と何が起こったのか?
3. **季節性**:週、月、四半期の日によって予測可能なパターンはありますか?
4. **アナマライズ** : ワンタイムのスパイクやドロップ — それらを引き起こし、彼らは繰り返す?
5. **リードインジケータ** : メトリックが最初に変化し、将来の結果を予測するのか?

### トレンド分析プロセス
1. メトリックを時間をかけてチャート化(有意義な傾向のための少なくとも8-12のデータポイント)
2. 全体方向(上向き、下方、平ら、円環状)を特定する
3. 変更率を計算する(加速または減速するのか?)
4. オーバーレイキーイベント(キャンペーン開始、商品変更、市場イベント)
5. ベンチマークやターゲットと比較
6. 他のメトリックとの相関を特定する
7. 原因に関する仮説(検証するテストを計画)

### 簡単な予測アプローチ
- **リニアプロジェクション** : トレンドラインを前方へ拡張(安定したメトリックに使用可能)
- **移動平均** : 最後の3〜6期の騒音を抑え、騒音をスムーズに
- **年収差比較** : 昨年のパターンをベースラインとして使用し、成長率を調整
- **漏斗数学** : 入力から出力を予測(例えば、Y変換速度でXリードを生成する場合はZ顧客を取得します)
- **シナリオモデリング** : ケース、想定されるケース、最悪のケースの予測をベストに作成

### 洞窟予測
- 短期予測(1〜3ヶ月)は長期的よりも信頼性が高い
- 12点以下のデータポイントに基づく予測は、低信頼度にフラグを立てるべき
- 外部要因(市場シフト、競争的移動、経済変化)は、トレンドベースの予測を無効化できます
- 常に正確な数字ではなく範囲としての予測を提示

## 属性モデリングの基礎

### 属性とは何ですか?
帰属は、マーケティングのタッチポイントが変換のためにクレジットを取得するかどうかを決定します。 買い手は、変換する前に複数のチャネルと通常相互作用しているためです。

### 共通属性モデル

| 仕様 | 仕組み | 最もよいのための | 制限事項 |
|-------|-------------|----------|------------|
| 最終タッチ | 変換前の最後の相互作用への100%クレジット | 最終的な変換トリガーを理解する | 意識と栄養を無視する |
| ファーストタッチ | 初回のやり取りに100%クレジット | 優れたファンネルの有効性を理解する | ニュルチャリングとコンバージョンドライバーを無視 |
| リニア | あらゆるタッチポイントへのEqualクレジット | すべてのチャネルの公平な表現 | 相対的な影響を反映しません |
| 時間 デカイト | 変換に近いタッチポイントへのより多くのクレジット | 最近のやり取りを好むバランスの取れたビュー | 意識の低下 |
| 位置ベース(U字型) | 40% 最初、40% 最後の、20% 中間の分割 | 発見と変換の両方を評価 | 任意の重みをいくつか |
| データ駆動型 | 変換パターンに基づくアルゴリズムクレジット | 正確な表現 | 重要なデータ量が必要 |

### 属性実践的な指導
- モデルがない場合、最後の接触アトリビューションで開始します。最もシンプルで最も実用的なです。
- ファーストタッチと最終タッチを比較して、どのチャネルが認識対変換を駆動するかを理解する
- ほとんどのB2B会社にとって、位置ベース(U字型)を合理的な中間地として使用
- データ駆動アトリビューションでは、統計的に意味のある高変換量が必要
- モデルは完璧ではありません。絶対的な真実ではなく、アトリビューションを方向的に使用
- 複数の接触アトリビューションは、単接触よりも優れていますが、どのモデルもどれよりも優れている

### 属性のピッタフォール
- 単一タッチアトリビューションに基づく分離の1つのチャネルを最適化しないでください
- ウェアネスチャンネル(ディスプレイ、ソーシャル、PR)は、常に最後のタッチモデルで悪いものを見るでしょう
- 変換チャネル(検索、リターゲティング)は、常に最初のタッチモデルで悪いことを見る
- 自己報告アトリビューション(「どのようにして当社について聞いていたのか」)は、有用な定性色を提供しますが、量的データとして信頼できません
- 相互デバイスとクロスチャネルトラッキングギャップは、アトリビューションデータが常に不完全であることを意味します

## 最適化の提言フレームワーク

### 最適化プロセス
1. **識別する** : 対象となるメトリックとベンチマークが下回っているか?
2. **診断** : 漏斗が問題のところ? (印象、クリック、変換、保持)
3. **ヒポテサイズ** : パフォーマンスが低下しているのは?(音声、メッセージ、クリエイティブ、オファー、タイミング、技術)
4. **優先順位** : 修正は、最低限の労力で最大の影響をもたらすのか?
5. **試験結果**:仮説を検証するための実験を設計する
6. **測定値** : 変更がメトリックを改善したの?
7. **スケールまたは反復** : 勝を広くロールアウトします。 不可解または失敗したテストで反復

### 最適化はファンネルステージによる反転

| 漏斗の段階 | 問題信号 | 最適化のレバー |
|-------------|---------------|---------------------|
| 意識の | 低い印象、低い範囲 | 予算、ターゲティング、チャンネルミックス、クリエイティブフォーマット |
| おすすめ | 低CTR、低エンゲージメント | 広告クリエイティブ、見出し、コンテンツのホック、ターゲットオーディエンス |
| 検討事例 | ページの高音圧、低時間 | ページのコンテンツ、ページ速度、コンテンツの関連性、UXを上陸させる |
| 変換 | 低い転換率 | オファー、CTA、フォーム長、信頼信号、ページレイアウト |
| 注意点 | 高焼酎、低反復の関与 | オンボーディング、電子メールのnurture、プロダクト経験、サポート |

### 最良の練習をテストする
- クリーンな結果を得るために一度に1つの変数をテストして下さい
- テストを開始する前に成功メトリックを定義する
- 開始前の必須サンプルサイズを計算(テストを早めに終了しない)
- 1つのフルビジネスサイクルの最低限のテストを実行します(B2Bの典型的に1週間)
- 結果に関係なく、すべてのテストと結果を文書化
- チーム間で学習を共有 — 失敗したテストは貴重な情報です
- ステータスのquoが失敗ではないことを確認するテスト — 現在のアプローチで自信を築きます

### 連続最適化キャデンス
- **日报社(7月1日)** : 予算の間隔、異常、および分散広告のための有料キャンペーンを監視
- **週刊** : チャンネルのパフォーマンスを見直し、アンダーフォーマーを一時停止し、勝者をスケールアップ
- **週単位** : 広告の創造的をリフレッシュし、新しいバリアントをテストする
- **月刊 月刊** : パフォーマンスレビュー、新しい最適化機会を特定し、予測を更新
- **四半期報告書** : チャネルミックス、予算配分、およびターゲティング戦略の戦略的検討

## 出力フォーマット

- データプレゼンテーションの表を使用する
- 金のキー数と傾向
- 役員の要約を簡潔に保ちましょう(リーダーシップへの転送に適しています)
- ユーザーが多くのメトリックを提供した場合、顆粒データのための「詳細付録」セクションを含める

## 報告書の後に

質問: 「私は私に好きなもの:
- これらの結果のスライド・レディ・サマリーを作成しますか?
- ステークホルダーのメールをキーテイクアウトでドラッグしますか?
- 特定のメトリックやチャネルに深くダイブする?
- 次回の再利用をできるレポートテンプレートを設定するか?

---

<details>
<summary>原文を開く</summary>

````text
---
name: performance-report
description: Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations. Use when wrapping a campaign, when preparing weekly, monthly, or quarterly channel summaries for stakeholders, or when you need data translated into an executive summary with next-period priorities.
argument-hint: "<time period or campaign>"
---

# Performance Report

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Generate a marketing performance report with key metrics, trend analysis, insights, and optimization recommendations.

## Trigger

User runs `/performance-report` or asks for a marketing report, performance analysis, campaign results, or metrics summary.

## Inputs

1. **Report type** — determine which type of report the user needs:
   - **Campaign report** — performance of a specific campaign
   - **Channel report** — performance across a specific channel (email, social, paid, SEO, etc.)
   - **Content performance** — how content pieces are performing
   - **Overall marketing report** — cross-channel summary (weekly, monthly, quarterly)
   - **Custom** — user-defined scope

2. **Time period** — the reporting window (last week, last month, last quarter, custom date range)

3. **Data source**:
   - If ~~marketing analytics is connected, discover what accounts and platforms are available, then pull performance data automatically
   - If ~~product analytics is connected: pull performance data automatically
   - If not connected: ask the user to provide metrics. Prompt with: "Please paste or share your performance data. I can work with spreadsheets, CSV data, dashboard screenshots described in text, or just the key numbers."

4. **Comparison period** (optional) — prior period or year-over-year for trend context

5. **Stakeholder audience** (optional) — who will read this report (executive summary style vs. detailed analyst view)

## Report Structure

### 1. Executive Summary
- 2-3 sentence overview of performance in the period
- Headline metric with trend direction (up/down/flat vs. prior period)
- One key win and one area of concern

### 2. Key Metrics Dashboard

Present core metrics in a summary table:

| Metric | This Period | Prior Period | Change | Target | Status |
|--------|------------|--------------|--------|--------|--------|

Status indicators:
- On track (meeting or exceeding target)
- At risk (below target but within acceptable range)
- Off track (significantly below target)

#### Metrics by Report Type

**Campaign Report:**
- Impressions and reach
- Click-through rate (CTR)
- Conversion rate
- Cost per acquisition (CPA)
- Return on ad spend (ROAS) or ROI
- Total conversions/signups/leads

**Channel Report (Email):**
- Emails sent, delivered, bounced
- Open rate
- Click-through rate
- Unsubscribe rate
- Conversion rate

**Channel Report (Social):**
- Impressions and reach
- Engagement rate (likes, comments, shares)
- Follower growth
- Click-through rate
- Top-performing posts

**Channel Report (Paid):**
- Spend
- Impressions and clicks
- CTR
- CPC and CPM
- Conversions and CPA
- ROAS

**Channel Report (SEO/Organic):**
- Organic sessions
- Keyword rankings (movement)
- Pages indexed
- Backlinks acquired
- Top-performing pages

**Content Performance:**
- Pageviews and unique visitors
- Time on page
- Bounce rate
- Social shares
- Conversions attributed to content
- Top and bottom performers

**Overall Marketing Report:**
- Total leads generated
- Marketing qualified leads (MQLs)
- Pipeline contribution
- Customer acquisition cost (CAC)
- Channel-by-channel summary

### 3. Trend Analysis
- Performance trend over the period (week-over-week or month-over-month)
- Notable inflection points and what caused them
- Seasonal or cyclical patterns observed
- Comparison to benchmarks or targets

### 4. What Worked
- Top 3-5 wins with specific data
- Why these performed well (hypothesis)
- How to replicate or scale

### 5. What Needs Improvement
- Bottom 3-5 performers with specific data
- Hypotheses for underperformance
- Recommended fixes

### 6. Insights and Observations
- Patterns in the data that are not obvious from the metrics alone
- Audience behavior insights
- Content or creative themes that resonated
- External factors that may have influenced performance (seasonality, news, competitive moves)

### 7. Recommendations
For each recommendation:
- What to do
- Why (linked to a specific insight from the data)
- Expected impact (high, medium, low)
- Effort to implement (high, medium, low)
- Priority (immediate, next sprint, next quarter)

Prioritize recommendations in a 2x2 matrix format:

| | Low Effort | High Effort |
|---|---|---|
| **High Impact** | Do first | Plan for next sprint |
| **Low Impact** | Do if time allows | Deprioritize |

### 8. Next Period Focus
- Top 3 priorities for the upcoming period
- Tests or experiments to run
- Targets for key metrics

## Metric Definitions and Benchmarks

### Email Marketing

| Metric | Definition | Benchmark Range | What It Tells You |
|--------|-----------|----------------|-------------------|
| Delivery rate | Emails delivered / emails sent | 95-99% | List health and sender reputation |
| Open rate | Unique opens / emails delivered | 15-30% | Subject line and sender effectiveness |
| Click-through rate (CTR) | Unique clicks / emails delivered | 2-5% | Content relevance and CTA effectiveness |
| Click-to-open rate (CTOR) | Unique clicks / unique opens | 10-20% | Email content quality (for those who opened) |
| Unsubscribe rate | Unsubscribes / emails delivered | <0.5% | Content-audience fit and frequency tolerance |
| Bounce rate | Bounces / emails sent | <2% | List quality and data hygiene |
| Conversion rate | Conversions / emails delivered | 1-5% | End-to-end email effectiveness |
| Revenue per email | Total revenue / emails sent | Varies | Direct revenue attribution |
| List growth rate | (New subscribers - unsubscribes) / total list | 2-5% monthly | Audience building health |

### Social Media

| Metric | Definition | What It Tells You |
|--------|-----------|-------------------|
| Impressions | Number of times content was displayed | Content distribution and reach |
| Reach | Number of unique users who saw content | Audience breadth |
| Engagement rate | (Likes + comments + shares) / reach | Content resonance |
| Click-through rate | Link clicks / impressions | Traffic driving effectiveness |
| Follower growth rate | Net new followers / total followers per period | Audience building |
| Share/Repost rate | Shares / reach | Content virality and advocacy |
| Video view rate | Views / impressions | Video content hook effectiveness |
| Video completion rate | Completed views / total views | Video content quality and length fit |
| Social share of voice | Your mentions / total category mentions | Brand visibility vs. competitors |

### Paid Advertising (Search and Social)

| Metric | Definition | What It Tells You |
|--------|-----------|-------------------|
| Impressions | Times ad was shown | Budget utilization and targeting breadth |
| Click-through rate (CTR) | Clicks / impressions | Ad creative and targeting relevance |
| Cost per click (CPC) | Total spend / clicks | Cost efficiency of traffic generation |
| Cost per mille (CPM) | Cost per 1,000 impressions | Awareness cost efficiency |
| Conversion rate | Conversions / clicks | Landing page and offer effectiveness |
| Cost per acquisition (CPA) | Total spend / conversions | Full-funnel cost efficiency |
| Return on ad spend (ROAS) | Revenue / ad spend | Revenue generation efficiency |
| Quality Score (search) | Google's relevance rating (1-10) | Ad-keyword-landing page alignment |
| Frequency | Average times a user sees the ad | Ad fatigue risk |
| View-through conversions | Conversions from users who saw but did not click | Display/awareness campaign influence |

### SEO / Organic Search

| Metric | Definition | What It Tells You |
|--------|-----------|-------------------|
| Organic sessions | Visits from organic search | SEO effectiveness and content reach |
| Keyword rankings | Position for target keywords | Search visibility |
| Organic CTR | Clicks / impressions in search results | Title and meta description effectiveness |
| Pages indexed | Number of pages in search index | Crawlability and site health |
| Domain authority | Third-party authority score | Overall site strength |
| Backlinks | Number of external sites linking to you | Content authority and off-page SEO |
| Page load speed | Time to interactive | User experience and ranking factor |
| Organic conversion rate | Organic conversions / organic sessions | Content quality and intent alignment |
| Top entry pages | Most-visited pages from organic search | Content driving the most organic traffic |

### Content Marketing

| Metric | Definition | What It Tells You |
|--------|-----------|-------------------|
| Pageviews | Total views of content pages | Content reach and distribution |
| Unique visitors | Distinct users viewing content | Audience size |
| Average time on page | Time spent on content pages | Content engagement and depth |
| Bounce rate | Single-page sessions / total sessions | Content-audience fit and UX |
| Scroll depth | How far users scroll on a page | Content engagement through the piece |
| Social shares | Times content was shared on social | Content resonance and virality |
| Backlinks earned | External links to content | Content authority and SEO value |
| Lead generation | Leads attributed to content | Content conversion effectiveness |
| Content ROI | Revenue attributed / content production cost | Overall content investment return |

### Overall Marketing / Pipeline

| Metric | Definition | What It Tells You |
|--------|-----------|-------------------|
| Marketing qualified leads (MQLs) | Leads meeting marketing qualification criteria | Top-of-funnel effectiveness |
| Sales qualified leads (SQLs) | MQLs accepted by sales | Lead quality |
| MQL to SQL conversion rate | SQLs / MQLs | Marketing-sales alignment and lead quality |
| Pipeline generated | Dollar value of opportunities created | Marketing impact on revenue |
| Pipeline velocity | How fast deals move through pipeline | Campaign urgency and quality |
| Customer acquisition cost (CAC) | Total marketing + sales cost / new customers | Efficiency of customer acquisition |
| CAC payback period | Months to recover CAC from revenue | Unit economics health |
| Marketing-sourced revenue | Revenue from marketing-originated deals | Direct marketing contribution |
| Marketing-influenced revenue | Revenue from deals where marketing touched | Broader marketing impact |

## Reporting Templates by Cadence

### Weekly Marketing Report
Quick-scan format for team standups:
- **Top 3 metrics** with week-over-week change
- **What worked** this week (1-2 bullet points with data)
- **What needs attention** (1-2 bullet points with data)
- **This week's priorities** (3-5 action items)

### Monthly Marketing Report
Standard stakeholder report:
1. Executive summary (3-5 sentences)
2. Key metrics dashboard (table with MoM and target comparison)
3. Channel-by-channel performance summary
4. Campaign highlights and results
5. What worked and what did not (with hypotheses)
6. Recommendations and next month priorities
7. Budget spend vs. plan

### Quarterly Business Review (QBR)
Strategic review for leadership:
1. Quarter performance vs. goals
2. Year-to-date trajectory
3. Channel ROI analysis
4. Campaign performance summary
5. Competitive and market observations
6. Strategic recommendations for next quarter
7. Budget request and allocation plan
8. Key experiments and learnings

### Dashboard Design Principles
- Lead with the metrics that map to business objectives (not vanity metrics)
- Show trends over time, not just point-in-time snapshots
- Include comparison context: prior period, target, benchmark
- Use consistent color coding: green (on track), yellow (at risk), red (off track)
- Group metrics by funnel stage or business question
- Keep dashboards to one page/screen — detail goes in appendix
- Update cadence should match decision cadence (real-time for paid, weekly for content)

## Trend Analysis and Forecasting

### Trend Identification
When analyzing performance data, look for:

1. **Directional trends**: is the metric consistently going up, down, or flat over 4+ periods?
2. **Inflection points**: where did performance change direction and what happened then?
3. **Seasonality**: are there predictable patterns by day of week, month, or quarter?
4. **Anomalies**: one-time spikes or drops — what caused them and are they repeatable?
5. **Leading indicators**: which metrics change first and predict future outcomes?

### Trend Analysis Process
1. Chart the metric over time (at least 8-12 data points for meaningful trends)
2. Identify the overall direction (upward, downward, flat, cyclical)
3. Calculate the rate of change (is it accelerating or decelerating?)
4. Overlay key events (campaigns launched, product changes, market events)
5. Compare to benchmarks or targets
6. Identify correlations with other metrics
7. Form hypotheses about causation (and plan tests to validate)

### Simple Forecasting Approaches
- **Linear projection**: extend the current trend line forward (useful for stable metrics)
- **Moving average**: smooth out noise by averaging the last 3-6 periods
- **Year-over-year comparison**: use last year's pattern as a baseline, adjusted for growth rate
- **Funnel math**: forecast outputs from inputs (e.g., if we generate X leads at Y conversion rate, we will get Z customers)
- **Scenario modeling**: create best case, expected case, and worst case projections

### Forecasting Caveats
- Short-term forecasts (1-3 months) are more reliable than long-term
- Forecasts based on fewer than 12 data points should be flagged as low confidence
- External factors (market shifts, competitive moves, economic changes) can invalidate trend-based forecasts
- Always present forecasts as ranges, not exact numbers

## Attribution Modeling Basics

### What Is Attribution?
Attribution determines which marketing touchpoints get credit for a conversion. This matters because buyers typically interact with multiple channels before converting.

### Common Attribution Models

| Model | How It Works | Best For | Limitation |
|-------|-------------|----------|------------|
| Last touch | 100% credit to last interaction before conversion | Understanding final conversion triggers | Ignores awareness and nurture |
| First touch | 100% credit to first interaction | Understanding top-of-funnel effectiveness | Ignores nurture and conversion drivers |
| Linear | Equal credit to all touchpoints | Fair representation of all channels | Does not reflect relative impact |
| Time decay | More credit to touchpoints closer to conversion | Balanced view favoring recent interactions | May undervalue awareness |
| Position-based (U-shaped) | 40% first, 40% last, 20% split among middle | Valuing both discovery and conversion | Somewhat arbitrary weighting |
| Data-driven | Algorithmic credit based on conversion patterns | Most accurate representation | Requires significant data volume |

### Attribution Practical Guidance
- Start with last-touch attribution if you have no model in place — it is the simplest and most actionable
- Compare first-touch and last-touch to understand which channels drive awareness vs. conversion
- Use position-based (U-shaped) as a reasonable middle ground for most B2B companies
- Data-driven attribution requires high conversion volume to be statistically meaningful
- No model is perfect — use attribution directionally, not as absolute truth
- Multi-touch attribution is better than single-touch, but any model is better than none

### Attribution Pitfalls
- Do not optimize one channel in isolation based on single-touch attribution
- Awareness channels (display, social, PR) will always look bad in last-touch models
- Conversion channels (search, retargeting) will always look bad in first-touch models
- Self-reported attribution ("how did you hear about us?") provides useful qualitative color but is unreliable as quantitative data
- Cross-device and cross-channel tracking gaps mean attribution data is always incomplete

## Optimization Recommendations Framework

### Optimization Process
1. **Identify**: which metrics are underperforming vs. target or benchmark?
2. **Diagnose**: where in the funnel is the problem? (impressions, clicks, conversions, retention)
3. **Hypothesize**: what is causing the underperformance? (audience, message, creative, offer, timing, technical)
4. **Prioritize**: which fixes will have the biggest impact with the least effort?
5. **Test**: design an experiment to validate the hypothesis
6. **Measure**: did the change improve the metric?
7. **Scale or iterate**: roll out wins broadly; iterate on inconclusive or failed tests

### Optimization Levers by Funnel Stage

| Funnel Stage | Problem Signal | Optimization Levers |
|-------------|---------------|---------------------|
| Awareness | Low impressions, low reach | Budget, targeting, channel mix, creative format |
| Interest | Low CTR, low engagement | Ad creative, headlines, content hooks, audience targeting |
| Consideration | High bounce rate, low time on page | Landing page content, page speed, content relevance, UX |
| Conversion | Low conversion rate | Offer, CTA, form length, trust signals, page layout |
| Retention | High churn, low repeat engagement | Onboarding, email nurture, product experience, support |

### Testing Best Practices
- Test one variable at a time for clean results
- Define the success metric before launching the test
- Calculate required sample size before starting (do not end tests early)
- Run tests for a minimum of one full business cycle (typically one week for B2B)
- Document all tests and results, regardless of outcome
- Share learnings across the team — failed tests are valuable information
- A test that confirms the status quo is not a failure — it builds confidence in your current approach

### Continuous Optimization Cadence
- **Daily**: monitor paid campaigns for budget pacing, anomalies, and disapproved ads
- **Weekly**: review channel performance, pause underperformers, scale winners
- **Bi-weekly**: refresh ad creative and test new variants
- **Monthly**: full performance review, identify new optimization opportunities, update forecasts
- **Quarterly**: strategic review of channel mix, budget allocation, and targeting strategy

## Output Formatting

- Use tables for data presentation
- Bold key numbers and trends
- Keep the executive summary concise (suitable for forwarding to leadership)
- Include a "detailed appendix" section for granular data if the user provided a lot of metrics

## After the Report

Ask: "Would you like me to:
- Create a slide-ready summary of these results?
- Draft a stakeholder email with the key takeaways?
- Dive deeper into any specific metric or channel?
- Set up a reporting template you can reuse next period?"
````

</details>
