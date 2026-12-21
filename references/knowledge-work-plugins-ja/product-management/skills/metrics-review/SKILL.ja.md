# 指標を確認する

[総合目次](../../../README.md) ｜ [プロダクト管理](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/metrics-review/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`product-management/skills/metrics-review/SKILL.md`

## 定義情報

- 登録名　`metrics-review`
- 用途　トレンド分析と実用的な洞察で製品メトリックを見直し、分析します。週単位、月間、四半期ごとのメトリックレビューを実行する際に使用し、突然のスパイクやドロップを調べ、ターゲットに対するパフォーマンスを比較したり、原材料番号を推奨アクションでスコアカードに変えたりします。
- 引数の例　"<time period or metric focus>"


# メトリックレビュー

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

製品メトリックの見直しと分析、トレンドを特定し、表面実用的な洞察力。

## 使い方

``````text
/metrics-review $ の費用
``````

## 作業の流れ

### 1. 収集メトリックデータ

**～製品分析～** が接続されている場合:
- 関連する期間のキー製品メトリックをプル
- 比較データの取得(前年度、同期末、対象)
- 利用可能な場合は、セグメントの故障をプル

分析ツールが接続されていない場合は、ユーザーに提供してください。
- メトリックとその値(テーブル、スクリーンショット、または記述)
- 比較データ(予期せぬ期間、対象)
- 最近の変更(発疹、事件、季節性)に関するあらゆるコンテキスト

ユーザに尋ねる:
- 審査期間は?(最終週、最終月、最終四半期)
- どのようなメトリックに焦点を当てる? または我々は、フル製品メトリックスイートを見直しるべきですか?
- 特定のターゲットや目標が比較できますか?
- 変更(発疹、停電、マーケティングキャンペーン、季節性)を説明する可能性のある既知のイベントはありますか?

### 2. メトリックを整理する

メトリック階層を使用してレビューを構成:上部の北星メトリック、L1健康インジケータ(アクイション、活性化、エンゲージメント、保持、収益、満足度)、およびドリルダウンのためのL2診断メトリック。 参照 **製品のメトリック階層** 以下は、完全な定義のために。

ユーザーがメトリック階層を定義していない場合は、進行前にNorth StarとKey L1のメトリックを識別するのに役立ちます。

### 3. トレンド分析

各キーメトリックの場合:
- **現在の値** : メトリックは今日ですか?
- **トレンド** : 過去の期間と比べて上下、または平ら? 何時間枠を超える?
- **対のターゲット** : 目標やターゲットとどのように比較しますか?
- **変更率** : トレンドが加速または減速していますか?
- **アナマライズ** : 突然の変更、スパイク、またはドロップは?

相関性を識別します。
- 別の指標の変更を1つのメトリックで変更しますか?
- メトリックの変更を遅延する指標は、主要な指標はありますか?
- セグメントの故障は、特定のコホートによって、集計傾向が駆動されていることを明らかにしますか?

### 4. レビューを生成

#### 要点
2-3文:製品全体の健康、最も注目すべき変更、キーコールアウト。

#### メトリックスコアカード
クイックスキャンのためのテーブル形式:

| メトリック | 流れの | 過去の投稿 | 変更点 | ターゲット | 状態 |
|--------|---------|----------|--------|--------|--------|
| [メトリック] | [料金] | [料金] | [+/- %] | [ターゲット] | [トラック・危険・ミス時] |

#### トレンド分析
議論する価値のある各メトリックについて:
- 何が起こったのか、そしてどのように重要な変化が
- どうしても起きる(既知のイベント、相関メトリック、セグメント分析に基づく属性)
- 一度のイベントや、持続的なトレンドであるかどうか

#### 明るいスポット
何がうまくいくのか:
- メトリックの賭けターゲット
- 持続するべきポジティブな傾向
- 強い性能を示すセグメントや機能

#### 懸念領域
注意を要求するもの:
- メトリックの欠落したターゲットまたはネガティブな傾向
- 問題になる前に早期警告信号
- 視認性や理解が欠如するメトリック

#### おすすめのアクション
分析に基づく特定の次のステップ:
- 実行する調査(傾向に関する深い掘り下げ)
- 実験開始(メトリックを改善できるものに関するテスト仮説)
- 投資先の制作(仕事のやり取りを2倍にする)
- アラートを設定(メトリックをもっと密接に監視)

#### コンテキストと洞窟
- データの品質問題を知る
- 比較性に影響を与えるイベント(年齢、休日、発売)
- 追跡するべきメトリックがまだない

### 5. フォローアップ

審査を生成した後:
- どのメトリックがより深い調査を必要とするか尋ねて下さい
- 継続的な監視のためのダッシュボードの仕様を作成するために提供
- 懸念領域の実験提案を起案する
- メトリックレビューテンプレートをセットアップして、再発使用できるようにする

## 製品のメトリック階層

### ノーススターメトリック
製品をキャプチャする1つのメトリックは、ユーザーに配信するコア値をキャプチャします。以下にしてください:

- **値揃え** : 利用者が製品からより多くの価値を得るときの移動
- **リード** : 長期事業の成功予測(収益、保持)
- **アクション可能な** : 作品を通して、製品チームが影響を受ける
- **よくある質問** : 社内の誰もが、それが何を意味するのか理解でき、なぜ重要なのか

**製品の種類別例**:
- コラボレーションツール:週1回のアクティブチームと3人のメンバーが連携
- マーケットプレース:週刊取引完了
- SaaSプラットフォーム: 週単位のアクティブユーザーがコアワークフローを補完
- コンテンツプラットフォーム:週刊読書/閲覧時間
- 開発者ツール: ツールを使用してウィークリー展開

### L1 メトリック(健康インジケータ)
5-7メトリックは、製品健康の完全な画像を一緒にペイントします。 これらのマップは、ユーザーのライフサイクルの重要な段階に:

**株式の取得** : 新規の利用者は製品を見つけるか?
- 新規サインアップまたはトライアル開始(ボリュームとトレンド)
- サインアップ率(加入者)
- チャンネルミックス(新しいユーザーが来場する場所)
- 取得あたりの費用(有料チャンネル)

**アクティベーション** : 値の瞬間に新しいユーザーが到達していますか?
- 活発化率:保持を予測する重要な行為を完了する新しいユーザーの%
- アクティブにするための時間:サインアップからアクティベーションまでの期間
- セットアップ完了率: オンボードのステップを完了する%
- 初期値の瞬間:ユーザーが最初にコア製品価値を体験するとき

**エンゲージメント** : アクティブユーザは値を取得するか?
- DAU/WAU/MAU:異なる時間枠でアクティブなユーザー
- DAU/MAU比(粘着性):月間ユーザーが毎日戻ってくる割合
- コアアクション周波数: ユーザーが最も重要であることをどのくらいの頻度で行うか
- セッションの深さ:セッションごとにどれだけのユーザーが行っているか
- 特徴の採用:キー機能を使用してユーザーの%

**注意点** : ユーザーが戻ってきますか?
- D1、D7、D30保持: 1日後に戻ってくるユーザーの%、7日、30日
- 協調保持曲線:各サインアップコホートの保持が進化する方法
- 利用者または収入の割合は、一定期間失った
- 復活率:帰ってきた急行したユーザーの%

**収益化** : 収益に値が翻訳されるか?
- 変換率:無料(無料)
- MRR / ARR:月次または年々の定期的な収益
- ARPU/ARPA:ユーザーまたはアカウントごとの平均収益
- 拡大収益:既存顧客からの収益成長
- 売上高の保持:増減と契約を含む収益保持

**満足度** : 利用者が製品についてどのように感じているか
- NPS:ネットプロモータースコア
- CSAT: 顧客満足度スコア
- チケットのボリュームと解像度の時間をサポート
- App Storeの評価とレビューの感情

### L2 メトリック(診断)
L1 メトリックの変更を調べるために使用される詳細なメトリック:

- 各ステップでファンネル変換
- 機能レベルの使用法および採用
- セグメント別別分岐(計画、会社規模、地理、ユーザーロール)
- パフォーマンスメトリック(ページの読み込み時間、エラーレート、APIレイテンシ)
- コンテンツ固有のエンゲージメント(機能、ページ、コンテンツタイプがドライブのエンゲージメントを駆動する)

## 一般的な製品メトリック

### ドー / ウー / ムー
**彼らが測定する** : 日、週、月、または月における修飾行動を実行するユニークなユーザー。

**主要な決定**:
- 「アクティブ」としてカウントする? ログイン? ページビュー? コアアクション? これを明確に定義 — 異なる定義は異なるストーリーを伝えます。
- どのタイムフレームが最も重要か?毎日使う製品(メッセージング、メール)のDAU。週刊用WAU(プロジェクト管理)。MAUは頻繁な製品(税金ソフトウェア、旅行予約)を少なくします。

**使い方**:
- DAU/MAU比(粘着性):0.5を超える値が毎日の習慣を示します。0.2以下では、不法な使用を示唆しています。
- トレンドは絶対数よりも重要である。アクティブ使用が成長している、フラット、またはデクライニング?
- ユーザタイプでセグメント化。パワーユーザーやカジュアルなユーザーは、非常に異なる動作をします。

### 注意点
**対策とは** : X の期間で始まっても、Y では % がまだアクティブになっているか?

**共通の保持の時間枠**:
- D1(翌日): 帰っても良い経験はありましたか?
- D7(週1回): 利用者は習慣を確立したのですか?
- D30(月): ユーザは長期的に保持されるか?
- D90(月):これは耐久性のあるユーザーですか?

**保持の使い方**:
- コルトによるプロット保持曲線。 探す:初期のドロップオフ(活性化の問題)、着実な低下(エンゲージメント問題)、またはフラットテンディング(良い — 安定した保持ベースを持っている)。
- 時間の経過とともにコホーツを比較します。より古いものよりも新しいコホールトは保持していますか?つまり、製品改良が機能しています。
- 活性化行動によるセグメント保持。 オンボーディングを完了したユーザーと、未だにしたユーザー。 機能Xを使用したユーザーは、そうしなかった人。

### 変換
**対策とは** : 1段階から次のステージへ移行するユーザーの割合。

**一般的な変換漏斗**:
- サインアップする訪問者
- 活性化へのサインアップ(キー値の瞬間)
- 無償で有料(トライアル変換)
- 有料サブスクリプションの試用
- 毎月の年間プラン

**変換を使用する方法**:
- それぞれのステップでフルファネルをマップし、コンバージョンを測定
- 最大のドロップオフポイントを特定する — これらは、最高の収益改善機会です
- ソース、プラン、ユーザータイプによるセグメント変換。異なるセグメントは、非常に異なるに変換します。
- 時間の経過とともにコンバージョンを追跡します。経験を反復するので改善していますか?

### アクティベーション
**対策とは** : 製品のコア値を体験する瞬間に到達した新規ユーザーの %。

**活性化の定義**:
- 保持されたユーザーと急なユーザーを探します。 保持されたユーザーが、使用したユーザーの行方を把握したことは何ですか?
- 長期保持の活発化イベントは、長期保持の強く予測されるべきです
- 初回または初日数日以内に達成可能
- 例: ファーストプロジェクトを作成、チームメイトを招待し、最初のワークフローを完了し、統合を接続しました。

**活性化の使い方**:
- すべてのサインアップコホートのためのアクティベーション率を追跡
- アクティブ化までの時間を測定 — より速く、常により良い
- ユーザーが有効化の瞬間に誘導するオンボーディングフローの構築
- A/Bテストの活発化は保持、ちょうど活発化率に影響を与え、測定します

## 目標設定フレームワーク

### OKRs(目的と主結果)

**オブジェクト** : 達成したいものを記述する定性的、意欲的な目標。
- 感動的で思い出深い
- タイム・バウンド(四半期または年)
- 方向性、メトリック固有のものではありません

**主要業績** : 目的を達成したかどうかをお伝えする定量的な対策
- 特定および測定可能
- 明確なターゲットを持つタイム・バウンド
- 出力ベースではなく、アウトコンベース
- 目的ごとの2-4の主結果

**例**:
``````text
目的: 日常のワークフローに欠かせない製品を作る

主要な結果:
- 0.35〜0.50までのDAU/MAU比を増加
- 40%から5%までの新規ユーザーのためのD30保持率を向上
- タスク完了率が80%以上ある3つのコアワークフロー
``````

### OKRベストプラクティス
- 野心的だが達成可能なOKRを設定。70%の完了は、OKRをストレッチするためのターゲットです。
- 結果は、出力ではなく、結果(ユーザー行動、ビジネス結果)を測定する必要があります(features が出荷され、タスクが完了しました)。
- あまり多くのOKRは持っていません。 2-3 それぞれ2〜4 KRの目的はたくさんあります。
- OKRsは不快であるべきです。あなたが自信を持っているなら、あなたはそれらすべてに当たるだろう、彼らは十分な野心的ではありません。
- OKRs をミッドペリオドで確認。KR が明確にオフトラックの場合、労務配分を調整します。
- 一定期間終了時に、正直にOKRを等級別にします。 0.0-0.3 = 見逃し、0.4-0.6 = 進行、0.7-1.0 = 達成されます。

### メトリックターゲットの設定
- **ベースライン** : 現在の値とは? ターゲットの設定の前に、信頼できるベースラインが必要です。
- **ベンチマーク** : 比較可能な製品が達成するのは何ですか?業界ベンチマークはコンテキストを提供します。
- **トラジェクトリー** : 現在の傾向は何ですか? メトリックが1ヶ月5%で既に改善されている場合、6%のターゲットは野心的ではありません。
- **活動内容** : 投資がどれくらい遅れているか? より大きな賭けは、より野心的な目標を保証します。
- **自信の秘境** : ターゲットを打つと自信が? 「コミット」 (高い自信) と「ストレッチ」 (迷惑) を設定します。

## メトリックレビューキャデンス

### 週単位のメトリックチェック
**目的** : キャッチの問題はすぐに、実験を監視し、製品健康に触れる。
**期間** : 15-30分
**参加学生** : 営業担当、多分エンジニアリングリード。

**レビュー**:
- ノーススターメトリック:現在の値、週単位変更
- キーL1メトリック: 任意の注目の動き
- 活動的な実験:結果と統計的意義
- 異常:予期しないスパイクやドロップ
- アラート:監視アラートをトリガーしたもの

**対応** : 何かが消えているのであれば、調査します。そうでなければ、注意して移動します。

### 月次メトリックレビュー
**目的** : トレンドの深層分析、目標に対する進捗、戦略的インプリケーション。
**期間** : 30〜60分
**参加学生** : 製品のチーム、主要関係者

**レビュー**:
- 月間トレンドを合わせたフルL1メトリックスコアカード
- 四半期別OKR対象の進捗
- コアト分析:より優れたパフォーマンスを発揮する新しいコホーツですか?
- 機能導入:最近の進水はどのように実行されますか?
- セグメント分析:ユーザーセグメント間の任意のダイバージェンス?

**対応** : 調査・投資する3～1領域を特定します。メトリックが新しい情報を公開する場合の優先事項を更新します。

### 四半期ビジネスレビュー
**目的** : 製品のパフォーマンスの戦略的評価、次の四半期の目標設定。
**期間** : 60-90分
**参加学生** : 製品のエンジニアリング、設計、リーダーシップ

**レビュー**:
- OKR の四半期のスコアリング
- 四半期に存在するすべてのL1メトリックのトレンド分析
- 年収差比較
- 競争的なコンテキスト:市場の変化と競合の動き
- 何が働いたのか、何をしなかったか

**対応** : 次の四半期にOKRを設定。データが示したものに基づいて製品戦略を調整します。

## ダッシュボードデザイン原則

### 有効なプロダクトダッシュボード
グッドダッシュボードは、「製品が何をしているのか」という疑問を一目で解決します。

**経営理念**:

1. **問題から始まり、データではなく** . このダッシュボードがサポートする決定は? 決定書から後方を設計します。

2. **情報階層** . 最も重要なメトリックは最も視覚的に目立つはずです。 上部の北星、次のL1メトリック、ドリルダウンで利用可能なL2メトリック。

3. **数字上のコンテキスト** . コンテキストのない数字は意味がありません。常に表示します: 現在の値、比較(前の期間、ターゲット、ベンチマーク)、トレンド方向。

4. **メトリックのフェーアー、より多くの洞察** . 50メートルのダッシュボードは、誰にも助けません。 その問題に焦点を合わせます。 詳細なレポートで他のすべてを置きます。

5. **一貫した期間** .ダッシュボード上ですべてのメトリックの同時期間を使用します。毎日と月単位のメトリックを組み合わせることで、混乱が生まれます。

6. **ビジュアルステータスインジケータ** . 色を使用して健康を一目で示します:
   - 緑: トラックでまたは改善
   - 黄色: 注意か平たい箱を必要とします
   - 赤:オフトラックまたはデクライニング

7. **アクション性** .ダッシュボード上のすべてのメトリックは、チームが影響する可能性があるものでなければなりません。もしその上で動作しない場合は、製品ダッシュボードに所属しません。

### ダッシュボードレイアウト

**上部の列** : トレンドラインとターゲットの北星メトリック。

**第二行** : L1メトリックスコアカード — 現在の値、変更、ターゲット、各キーメトリックのステータス。

**第三行** : 重要なファネルやコンバージョンメトリック — 各ステージでドロップオフを表示するビジュアルファネル。

**四列目** : 最近の実験と打ち上げ — アクティブ A/B テスト, 初期メトリックで最新の機能が起動します。.

**底/ドリルダウン** : L2メトリック、セグメントの故障、および調査のための詳細な時間シリーズ。

### ダッシュボードの反パターン
- **虚栄心メトリック** : 常に上るメトリックが健康を示すものではありません(総ページビュー)
- **多メトリックのトオ** : スクロールが必要なダッシュボードで、画面に収まらないとメトリックをカットします。
- **比較なし** : コンテキストなしの生数(前期または対象外で現在の値)
- **スタトルダッシュボード** : 更新されていないメトリックや、月単位でレビューされていないメトリック
- **出力ダッシュボード** : チーム活動(チケットのクローズ、PRがマージ)をユーザーやビジネスの成果ではなく測定する
- **すべてのオーディエンスのための1つのダッシュボード** : エグゼクティブ、PM、エンジニアは異なるビューを必要とします。1つのサイズはすべてに適合しません。

### アラート
即時の注意を必要とするメトリックのアラートを設定します。

- **脅威のアラート** : メトリックは下落または重要な閾値上上昇(エラー率>1%、変換&lt;5%)
- **トレンドアラート** : メトリックは、複数の日/週に減少した状態を示しています
- **異常アラート** : 測定範囲が予想される範囲で大幅に低下

**アラート衛生**:
- アラートはアクション可能です。何かしなければ、警告しないでください。
- 定期的にアラートを見直し、調整します。 多くの偽陽性や、すべてのアラートを無視する人々。
- それぞれのアラートの所有者を定義します。誰が火災時に反応しますか?
- 適切な重度レベルを設定します。P0 ではありません。

## 出力形式

スコアカードの表を使用してください。 明確なステータスインジケータを使用します。 要約を堅く保ちます - 読者は30秒で重要な物語を得る必要があります。

## ヒント

- 「そう」で始まります。このメトリクスレビューの中で最も重要なことは何か?それに対処する。
- コンテキストのない絶対数が役に立たない。常に比較(前期、対対象、対面)を表示。
- 帰属について注意を払ってください。相関は注意ではありません。メトリックが動かされた場合、なぜか不確実性を認めてください。
- セグメント分析は、集合的なメトリックが重要な違いを覆うことをしばしば明らかにします。 フラットな全体数は、1つのセグメントの成長と別の縮小を隠す可能性があります。
- メトリックの動きは、すべてではありません。小さな変動がノイズです。意味のある変化に注意を向けます。
- メトリックがターゲットを欠落している場合, ちょうどミスを報告しないでください — それについて何をすべきかをお勧め.
- メトリックレビューは決定を促す必要があります。レビューが少なくとも1つの行動につながりない場合、それは有用ではありませんでした。

---

<details>
<summary>原文を開く</summary>

````text
---
name: metrics-review
description: Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden spike or drop, comparing performance against targets, or turning raw numbers into a scorecard with recommended actions.
argument-hint: "<time period or metric focus>"
---

# Metrics Review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review and analyze product metrics, identify trends, and surface actionable insights.

## Usage

```
/metrics-review $ARGUMENTS
```

## Workflow

### 1. Gather Metrics Data

If **~~product analytics** is connected:
- Pull key product metrics for the relevant time period
- Get comparison data (previous period, same period last year, targets)
- Pull segment breakdowns if available

If no analytics tool is connected, ask the user to provide:
- The metrics and their values (paste a table, screenshot, or describe)
- Comparison data (previous period, targets)
- Any context on recent changes (launches, incidents, seasonality)

Ask the user:
- What time period to review? (last week, last month, last quarter)
- What metrics to focus on? Or should we review the full product metrics suite?
- Are there specific targets or goals to compare against?
- Any known events that might explain changes (launches, outages, marketing campaigns, seasonality)?

### 2. Organize the Metrics

Structure the review using a metrics hierarchy: North Star metric at the top, L1 health indicators (acquisition, activation, engagement, retention, revenue, satisfaction), and L2 diagnostic metrics for drill-down. See **Product Metrics Hierarchy** below for full definitions.

If the user has not defined their metrics hierarchy, help them identify their North Star and key L1 metrics before proceeding.

### 3. Analyze Trends

For each key metric:
- **Current value**: What is the metric today?
- **Trend**: Up, down, or flat compared to previous period? Over what timeframe?
- **vs Target**: How does it compare to the goal or target?
- **Rate of change**: Is the trend accelerating or decelerating?
- **Anomalies**: Any sudden changes, spikes, or drops?

Identify correlations:
- Do changes in one metric correlate with changes in another?
- Are there leading indicators that predict lagging metric changes?
- Do segment breakdowns reveal that an aggregate trend is driven by a specific cohort?

### 4. Generate the Review

#### Summary
2-3 sentences: overall product health, most notable changes, key callout.

#### Metric Scorecard
Table format for quick scanning:

| Metric | Current | Previous | Change | Target | Status |
|--------|---------|----------|--------|--------|--------|
| [Metric] | [Value] | [Value] | [+/- %] | [Target] | [On track / At risk / Miss] |

#### Trend Analysis
For each metric worth discussing:
- What happened and how significant is the change
- Why it likely happened (attribution based on known events, correlated metrics, segment analysis)
- Whether this is a one-time event or a sustained trend

#### Bright Spots
What is going well:
- Metrics beating targets
- Positive trends to sustain
- Segments or features showing strong performance

#### Areas of Concern
What needs attention:
- Metrics missing targets or trending negatively
- Early warning signals before they become problems
- Metrics where we lack visibility or understanding

#### Recommended Actions
Specific next steps based on the analysis:
- Investigations to run (dig deeper into a concerning trend)
- Experiments to launch (test hypotheses about what could improve a metric)
- Investments to make (double down on what is working)
- Alerts to set (monitor a metric more closely)

#### Context and Caveats
- Known data quality issues
- Events that affect comparability (outages, holidays, launches)
- Metrics we should be tracking but are not yet

### 5. Follow Up

After generating the review:
- Ask if any metric needs deeper investigation
- Offer to create a dashboard spec for ongoing monitoring
- Offer to draft experiment proposals for areas of concern
- Offer to set up a metrics review template for recurring use

## Product Metrics Hierarchy

### North Star Metric
The single metric that best captures the core value your product delivers to users. It should be:

- **Value-aligned**: Moves when users get more value from the product
- **Leading**: Predicts long-term business success (revenue, retention)
- **Actionable**: The product team can influence it through their work
- **Understandable**: Everyone in the company can understand what it means and why it matters

**Examples by product type**:
- Collaboration tool: Weekly active teams with 3+ members contributing
- Marketplace: Weekly transactions completed
- SaaS platform: Weekly active users completing core workflow
- Content platform: Weekly engaged reading/viewing time
- Developer tool: Weekly deployments using the tool

### L1 Metrics (Health Indicators)
The 5-7 metrics that together paint a complete picture of product health. These map to the key stages of the user lifecycle:

**Acquisition**: Are new users finding the product?
- New signups or trial starts (volume and trend)
- Signup conversion rate (visitors to signups)
- Channel mix (where are new users coming from)
- Cost per acquisition (for paid channels)

**Activation**: Are new users reaching the value moment?
- Activation rate: % of new users who complete the key action that predicts retention
- Time to activate: how long from signup to activation
- Setup completion rate: % who complete onboarding steps
- First value moment: when users first experience the core product value

**Engagement**: Are active users getting value?
- DAU / WAU / MAU: active users at different timeframes
- DAU/MAU ratio (stickiness): what fraction of monthly users come back daily
- Core action frequency: how often users do the thing that matters most
- Session depth: how much users do per session
- Feature adoption: % of users using key features

**Retention**: Are users coming back?
- D1, D7, D30 retention: % of users who return after 1 day, 7 days, 30 days
- Cohort retention curves: how retention evolves for each signup cohort
- Churn rate: % of users or revenue lost per period
- Resurrection rate: % of churned users who come back

**Monetization**: Is value translating to revenue?
- Conversion rate: free to paid (for freemium)
- MRR / ARR: monthly or annual recurring revenue
- ARPU / ARPA: average revenue per user or account
- Expansion revenue: revenue growth from existing customers
- Net revenue retention: revenue retention including expansion and contraction

**Satisfaction**: How do users feel about the product?
- NPS: Net Promoter Score
- CSAT: Customer Satisfaction Score
- Support ticket volume and resolution time
- App store ratings and review sentiment

### L2 Metrics (Diagnostic)
Detailed metrics used to investigate changes in L1 metrics:

- Funnel conversion at each step
- Feature-level usage and adoption
- Segment-specific breakdowns (by plan, company size, geography, user role)
- Performance metrics (page load time, error rate, API latency)
- Content-specific engagement (which features, pages, or content types drive engagement)

## Common Product Metrics

### DAU / WAU / MAU
**What they measure**: Unique users who perform a qualifying action in a day, week, or month.

**Key decisions**:
- What counts as "active"? A login? A page view? A core action? Define this carefully — different definitions tell different stories.
- Which timeframe matters most? DAU for daily-use products (messaging, email). WAU for weekly-use products (project management). MAU for less frequent products (tax software, travel booking).

**How to use them**:
- DAU/MAU ratio (stickiness): values above 0.5 indicate a daily habit. Below 0.2 suggests infrequent usage.
- Trend matters more than absolute number. Is active usage growing, flat, or declining?
- Segment by user type. Power users and casual users behave very differently.

### Retention
**What it measures**: Of users who started in period X, what % are still active in period Y?

**Common retention timeframes**:
- D1 (next day): Was the first experience good enough to come back?
- D7 (one week): Did the user establish a habit?
- D30 (one month): Is the user retained long-term?
- D90 (three months): Is this a durable user?

**How to use retention**:
- Plot retention curves by cohort. Look for: initial drop-off (activation problem), steady decline (engagement problem), or flattening (good — you have a stable retained base).
- Compare cohorts over time. Are newer cohorts retaining better than older ones? That means product improvements are working.
- Segment retention by activation behavior. Users who completed onboarding vs those who did not. Users who used feature X vs those who did not.

### Conversion
**What it measures**: % of users who move from one stage to the next.

**Common conversion funnels**:
- Visitor to signup
- Signup to activation (key value moment)
- Free to paid (trial conversion)
- Trial to paid subscription
- Monthly to annual plan

**How to use conversion**:
- Map the full funnel and measure conversion at each step
- Identify the biggest drop-off points — these are your highest-leverage improvement opportunities
- Segment conversion by source, plan, user type. Different segments convert very differently.
- Track conversion over time. Is it improving as you iterate on the experience?

### Activation
**What it measures**: % of new users who reach the moment where they first experience the product's core value.

**Defining activation**:
- Look at retained users vs churned users. What actions did retained users take that churned users did not?
- The activation event should be strongly predictive of long-term retention
- It should be achievable within the first session or first few days
- Examples: created first project, invited a teammate, completed first workflow, connected an integration

**How to use activation**:
- Track activation rate for every signup cohort
- Measure time to activate — faster is almost always better
- Build onboarding flows that guide users to the activation moment
- A/B test activation flows and measure impact on retention, not just activation rate

## Goal Setting Frameworks

### OKRs (Objectives and Key Results)

**Objectives**: Qualitative, aspirational goals that describe what you want to achieve.
- Inspiring and memorable
- Time-bound (quarterly or annually)
- Directional, not metric-specific

**Key Results**: Quantitative measures that tell you if you achieved the objective.
- Specific and measurable
- Time-bound with a clear target
- Outcome-based, not output-based
- 2-4 Key Results per Objective

**Example**:
```
Objective: Make our product indispensable for daily workflows

Key Results:
- Increase DAU/MAU ratio from 0.35 to 0.50
- Increase D30 retention for new users from 40% to 55%
- 3 core workflows with >80% task completion rate
```

### OKR Best Practices
- Set OKRs that are ambitious but achievable. 70% completion is the target for stretch OKRs.
- Key Results should measure outcomes (user behavior, business results), not outputs (features shipped, tasks completed).
- Do not have too many OKRs. 2-3 objectives with 2-4 KRs each is plenty.
- OKRs should be uncomfortable. If you are confident you will hit all of them, they are not ambitious enough.
- Review OKRs at mid-period. Adjust effort allocation if some KRs are clearly off track.
- Grade OKRs honestly at end of period. 0.0-0.3 = missed, 0.4-0.6 = progress, 0.7-1.0 = achieved.

### Setting Metric Targets
- **Baseline**: What is the current value? You need a reliable baseline before setting a target.
- **Benchmark**: What do comparable products achieve? Industry benchmarks provide context.
- **Trajectory**: What is the current trend? If the metric is already improving at 5% per month, a 6% target is not ambitious.
- **Effort**: How much investment are you putting behind this? Bigger bets warrant more ambitious targets.
- **Confidence**: How confident are you in hitting the target? Set a "commit" (high confidence) and a "stretch" (ambitious).

## Metric Review Cadences

### Weekly Metrics Check
**Purpose**: Catch issues quickly, monitor experiments, stay in touch with product health.
**Duration**: 15-30 minutes.
**Attendees**: Product manager, maybe engineering lead.

**What to review**:
- North Star metric: current value, week-over-week change
- Key L1 metrics: any notable movements
- Active experiments: results and statistical significance
- Anomalies: any unexpected spikes or drops
- Alerts: anything that triggered a monitoring alert

**Action**: If something looks off, investigate. Otherwise, note it and move on.

### Monthly Metrics Review
**Purpose**: Deeper analysis of trends, progress against goals, strategic implications.
**Duration**: 30-60 minutes.
**Attendees**: Product team, key stakeholders.

**What to review**:
- Full L1 metric scorecard with month-over-month trends
- Progress against quarterly OKR targets
- Cohort analysis: are newer cohorts performing better?
- Feature adoption: how are recent launches performing?
- Segment analysis: any divergence between user segments?

**Action**: Identify 1-3 areas to investigate or invest in. Update priorities if metrics reveal new information.

### Quarterly Business Review
**Purpose**: Strategic assessment of product performance, goal-setting for next quarter.
**Duration**: 60-90 minutes.
**Attendees**: Product, engineering, design, leadership.

**What to review**:
- OKR scoring for the quarter
- Trend analysis for all L1 metrics over the quarter
- Year-over-year comparisons
- Competitive context: market changes and competitor movements
- What worked and what did not

**Action**: Set OKRs for next quarter. Adjust product strategy based on what the data shows.

## Dashboard Design Principles

### Effective Product Dashboards
A good dashboard answers the question "How is the product doing?" at a glance.

**Principles**:

1. **Start with the question, not the data**. What decisions does this dashboard support? Design backwards from the decision.

2. **Hierarchy of information**. The most important metric should be the most visually prominent. North Star at the top, L1 metrics next, L2 metrics available on drill-down.

3. **Context over numbers**. A number without context is meaningless. Always show: current value, comparison (previous period, target, benchmark), trend direction.

4. **Fewer metrics, more insight**. A dashboard with 50 metrics helps no one. Focus on 5-10 that matter. Put everything else in a detailed report.

5. **Consistent time periods**. Use the same time period for all metrics on a dashboard. Mixing daily and monthly metrics creates confusion.

6. **Visual status indicators**. Use color to indicate health at a glance:
   - Green: on track or improving
   - Yellow: needs attention or flat
   - Red: off track or declining

7. **Actionability**. Every metric on the dashboard should be something the team can influence. If you cannot act on it, it does not belong on the product dashboard.

### Dashboard Layout

**Top row**: North Star metric with trend line and target.

**Second row**: L1 metrics scorecard — current value, change, target, status for each key metric.

**Third row**: Key funnels or conversion metrics — visual funnel showing drop-off at each stage.

**Fourth row**: Recent experiments and launches — active A/B tests, recent feature launches with early metrics.

**Bottom / drill-down**: L2 metrics, segment breakdowns, and detailed time series for investigation.

### Dashboard Anti-Patterns
- **Vanity metrics**: Metrics that always go up but do not indicate health (total signups ever, total page views)
- **Too many metrics**: Dashboards that require scrolling to see. If it does not fit on one screen, cut metrics.
- **No comparison**: Raw numbers without context (current value with no previous period or target)
- **Stale dashboards**: Metrics that have not been updated or reviewed in months
- **Output dashboards**: Measuring team activity (tickets closed, PRs merged) instead of user and business outcomes
- **One dashboard for all audiences**: Executives, PMs, and engineers need different views. One size does not fit all.

### Alerting
Set alerts for metrics that require immediate attention:

- **Threshold alerts**: Metric drops below or rises above a critical threshold (error rate > 1%, conversion < 5%)
- **Trend alerts**: Metric shows sustained decline over multiple days/weeks
- **Anomaly alerts**: Metric deviates significantly from expected range

**Alert hygiene**:
- Every alert should be actionable. If you cannot do anything about it, do not alert on it.
- Review and tune alerts regularly. Too many false positives and people ignore all alerts.
- Define an owner for each alert. Who responds when it fires?
- Set appropriate severity levels. Not everything is P0.

## Output Format

Use tables for the scorecard. Use clear status indicators. Keep the summary tight — the reader should get the essential story in 30 seconds.

## Tips

- Start with the "so what" — what is the most important thing in this metrics review? Lead with that.
- Absolute numbers without context are useless. Always show comparisons (vs previous period, vs target, vs benchmark).
- Be careful about attribution. Correlation is not causation. If a metric moved, acknowledge uncertainty about why.
- Segment analysis often reveals that an aggregate metric masks important differences. A flat overall number might hide one segment growing and another shrinking.
- Not all metric movements matter. Small fluctuations are noise. Focus attention on meaningful changes.
- If a metric is missing its target, do not just report the miss — recommend what to do about it.
- Metrics reviews should drive decisions. If the review does not lead to at least one action, it was not useful.
````

</details>
