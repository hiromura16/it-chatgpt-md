# 月末処理を準備する

[総合目次](../../../README.md) ｜ [小規模事業の実務](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/month-end-prep/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/month-end-prep/SKILL.md`

## 定義情報

- 登録名　`month-end-prep`
用途
  会計のレジャー(MYOB、NetSuite、QuickBooks、Xero、またはZohoを交換する
  書籍) PayPal、Shopify、Square、Stripeの決済、フラグに対する
  注意が必要なトランザクション、疑わしい重複、および欠落
  領収書は、プレーン・英語のP&Lの物語を書いて、近いものをエクスポートします
  パケット(xlsx + 1ページPDF)。 これは/close-monthの最初のリンクです
  コマンド;月や本を閉じるリクエスト、そしてそこに
  予測と配布をさがす前に、このスキルを実行します
  パケット。所有者が望むときに直接このスキルを使用してください
  更新なしの予測と配布なしの、単独での再調整: "ちょうど
  再構成、パケットなし、「本から欠落しているもの」
  重複して領収書を欠落させる」または「P&Lの物語をこのために書きます
  月」


# 月間終了準備

## クイックスタート

簿記帳と少なくとも1つの支払プロセッサを接続し、「完了」と言います
月を閉じる。」Claudeは、チェックリストの各ステップを歩くと、
それぞれのゲートで入力して、先に進むと、

接続されたレジャーは閉じます。各読み取り用の参照ファイルを持ち、
ネッズ・ケア: [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md)
[reference/xero-reconcile.md](reference/xero-reconcile.md),
[reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md) ; NetSuite および MYOB
は [reference/v2_sources.md](reference/v2_sources.md) . Ledgers はピア
( `../../shared/connector-neutrality.md` ): 2つが接続されている場合は、その2つを保持しているか尋ねます。
書籍は閉まっているので、そのほかに、ユニークに保持しているものだけを読んで、決して合計しません。
両者を越える姿

取引通貨( `../../shared/currency-and-locale.md` )に、各金額が加算されます。
以下は、(0.50, 0.01, 25)その通貨です。

コネクターが欠落している場合、ClaudeはCSVエクスポートを求めるために戻って落ちる - それはない
静かにステップをスキップします。

## 作業の流れ

注文してこれらの手順を操作します。各ステップは完了状態を持っています。事前にはいけません
現行のステップが解決するまで。

### ステップ1 — 対象月への同意

閉じる月のユーザーを尋ねます。 デフォルトは、彼らがそうでないなら、前のカレンダー月
任意のデータを引き出す前に確認します。

### ステップ2 — レジャーのP&Lを引き出し、登録

羽根:
- 目標月利益と損失の報告(収益、COGS、総売上高、運用)
  費用、純利益)
- レジャーのリファレンスファイルを定義するレジスタ。QuickBooks:
  取引リスト、すべての収入と経費ライン。 Xero:請求書、請求書、および
  パケットに示されているスコープを持つ銀行トランザクションキュー。 Zoho Books:請求書、
  輸出から来ているP&L自体で費用と購入注文、
  コネクターにレポートのエンドポイントがありません。

すぐにフラグ、レジャーの「ネッズ・ケア」信号を使用して:
- **QuickBooks** — 未分類行(「無分類化」、空白、「私の会計士を攻撃する」)
  およびそのニーズレビューフラグ
- **サインイン** — 銀行線は、月間も解禁されない
- **蔵書・書籍** ・・・ `uncategorized_transactions` 各銀行口座のカウント

カウント(14トランザクションは注意が必要)を提示し、ユーザーに表示する
進行前にレジャーで解決します。 開いている項目を事前に進んではいけません
ユーザは「今のスキップ」と明示的に言う。

おすすめ [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md) ,
[reference/xero-reconcile.md](reference/xero-reconcile.md) と
[reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md) フィールド
マッピングと API のメモ。

### ステップ3 — 決済処理プロセッサの決済を引き出します

PayPal、Square、Stripe、Shopifyの決済レポートが発行されます。
同じカレンダー月のために接続 — 。

**銀行のフィードを最初にチェックします。** プロセッサが銀行フィードを通した際に、
すでにレジャーラインであり、問題は一致しているかどうかです。
プロセッサーを命名し、プロセッサーごとにリストする非協調銀行ラインを見つけます
CSV マッチをする前にアクション項目。 これは、任意のレジャーに適用される
銀行は、再調整された状態でフィードします。Xeroの通常のケースとQuickBooks銀行フィード
コネクターがそれらを露出するときライン。MYOBは銀行の側面を握り、Zohoの本はexposes
残高が残らず、銀行取引リストがないため、MYOBやZoho Booksは直進して
CSV のマッチは以下です。

**ネットに比べると、どのラインも壊れているかがわかります。** レジャーはネット銀行を記録します
預金; プロセッサのレポートは、総販売を示しています。 直接、すべてのものをマッチ
行は、手数料の正確なサイズを矛盾するを示しています。 プロセッサーの使用 **純ペイアウト**
(総計のマイナス手数料) — 参照してください。 [reference/gotchas.md](reference/gotchas.md) .

レジャーの銀行預金ラインに対する各決済預金にマッチ:
- **マッチ** — 金額と日付は、2日以内に合意 → 一致した
- **差分 &lt; 0.50** — 丸み/フィード; 注意がフラグではなく
- **相違の≥ 0.50** — デルタの量でフラグ
- **決済は、レジャーのデポジットはありません** — "レジャーで従う" フラグ
- **敷金は、決済なし** — "プロセッサーデータではなく、デポジット" としてフラグ

おすすめ [reference/paypal-settlements.md](reference/paypal-settlements.md) 決済のため
レポートフィールドマッピング(PayPal、Square、Stripe)
[reference/v2_sources.md](reference/v2_sources.md) Shopify の

### ステップ4 — 疑わしい重複を検出する

重複した料金や預金のレジスタをスキャンします。トランザクションをとしてフラグ付けます
**3** マッチ時に疑わしい重複:
- 同じ量(0.01で)
- ベンダーや顧客名
- 掲示されます。 5 カレンダーの日 それぞれ

レジャーが実際に保持しているものをスキャンします。トランザクションリストであるQuickBooksでは、
トランザクションIDが最初にグループ化された分割行。Xeroでは2回キーをつけて2つを生成します
未払いの書類と銀行線なし、請求書や請求書をスキャン(同じ連絡先)
合計、銀行ではなく5日以内に、未払いまたは1つの支払済)
行 — マッピングは [reference/xero-reconcile.md](reference/xero-reconcile.md) です。
蔵書は同じ形です:書類として請求書や費用をスキャン
([reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md)).

ユーザーにフラグが付けられたペア。それぞれが正当なかどうかを判断します(例、a
週単位のサブスクリプションを再帰)、または無効に実質的に重複します。

**5日間のウィンドウは、保証ではなくフィルタです。** 同じチャージキーをキャッチ
週単位の請求書を回収する所有者を溺れさせない2倍、実質の二重支払い
スリップを3週間離れて。スキャンされた(「5日以内に繰り返します」)と言い、
彼らがそれをきれいに呼ぶよりもむしろ疑わしいベンダーのためのウィンドウを広げました。

おすすめ [reference/gotchas.md](reference/gotchas.md) 一般的な偽陽性パターン
それらを区別する方法。

### ステップ5 - チェックを受け取ります

最初にレジャーをチェック:トランザクションの添付ファイルがファイルのレシートとしてカウントします
( `AttachmentCount` クイックブックス `has_attachments` で Xero, のみ返された
`include_line_items=true` ; `has_attachment` ゾホブックス請求書と費用で。その後、
デスクトップコネクターが利用できるら、スキャンして下さい
領収書フォルダ(パスのユーザを呼びます。デフォルトは `~/Documents/Receipts`)
対象月

添付文書無しで25を超える費用取引の場合:
- マッチングレシートファイル(数量別0.50、3日以内にマッチ)のチェック
- **マッチング** → 「ファイルへのレシート」として注目
- **マッチしない** → 「領収書を守る」というフラグ

リスト欠落したレシート。ユーザーは「レシート不要」としてファイルやマークを供給することができます。
(例:受領なしの自動支払を再発する)

デスクトップコネクターが利用できない場合は、ユーザーがどの費用を持っていたか確認するように依頼してください。
領収書は、このステップを静かにスキップしません。

### ステップ5a — ペイロールクロスチェック

ペイロールコネクタが接続されるときだけ実行します(GustoまたはQuickBooks Payroll —ピア、
どの接続も)。 それ以外の場合は、それをスキップしてパケットがペイロールカラムを運ぶことはありません。

実際に月で支払われたものを、合計だけ引っ張って下さい:

- **ガスト** — `list_payrolls` と `include=totals` , ペイロールを保持する
  `check_date` 対象月が下落します。各`totals`から`gross_pay`、
  `employer_taxes` , `employee_taxes` , `net_pay` . それから `list_contractor_payments` のために
  同じ日付範囲で `group_by_date=true` , 服用 `total.wages` と
  `total.reimbursements` . 契約者総計は米国の請負業者のみをカバーしています。
  パケットの足音。
- **QuickBooks ペイロール** — `qbo_payroll_get_company_last_payroll_run` 一番多く
  最近の実行; 月が早い実行は、給与集計エクスポートから来ています。
  (最終受付は終了前まで)

レジャーに対するクロスチェック:ネットペイプラス雇用税プラス契約者賃金は、
月間給与計算行として出現する。0.50を超える差は、調整
アイテム — 通常、間違った月に投稿された実行、または未公開のペイロールジャーナル。

**人びと、決して人びと。** パケットは月の合計とカウントを運ぶ
実行します。従業員名、率、または一人の量がコネクタを離れません。つまり、
給与データ、 `payroll-prep` は所属する場所です。参照
[reference/v2_sources.md](reference/v2_sources.md) フィールドマッピングのため。

### ステップ6 — オーナーサインオフゲート

今後は、要約を提示する:

``````text
注意が必要(無所属または解禁):XのXは解決しました
決済の矛盾:Xフラグが付けられ、Xは解決しました
疑わしい重複:Xフラグが付けられ、Xクリア
領収書を欠く:Xの顕著な
ペイロールの交差逆止:一致しました/X相違/無ペイロールのコネクター
``````

質問:「P&L要約を書いて、閉じたパケットをエクスポートする準備は?」

**明示的な確認なしに、7～8ステップに進みません。**

### ステップ7 — P&Lの物語を書く

月の平野英語の要約を書く — 所有者は、その人と共有する
CFOメモではなく、配偶者や会計士。 150〜250語の目的。

構造:
1. **ヘッドライン** — 1つの文:「3月はAUD12,400ネットで2月の6%上回りました。」通貨コード、決してベアシンボルはありません。
2. **返品について** — 番号を運転する。商品、サービス、または顧客の名前
   データの集中表示
3. **総売上高** — 開催、バラ、圧縮、および主な理由
4. **主要費用** — 以上10%のMoMを移動させたり、通常の外にある行
   範囲;各1つの文。
5. **最下線** — 純利益対前月; 比較対象のものを持っているかどうか尋ねます。
6. **ウォッチリスト** — 1–3 月を監視する。

jargonを避けてください。 普通の英語(「MoM」=月間)を記述しないものを定義します。

おすすめ [reference/examples/pl-narrative.md](reference/examples/pl-narrative.md) は、
作業例

### ステップ8 — 閉じたパケットをエクスポートする

2つのファイルを生成します。

**`close-packet-[YYYY-MM].xlsx`** — 3枚のシート、4枚のペイロールコネクターが接続される場合:
- `P&L` — レジャーのP&Lデータ、フォーマット
- `Reconciliation` — サイドバイサイドでマッチングし、フラグを立てる
- `Action Items` — 任意の優れたフラグ(無分類、欠落したレシートなど)
- `Payroll` — デルタの給与費に加えて、ステップ5a合計

**`close-packet-[YYYY-MM]-summary.pdf`** — 1ページ目:
- 月・商号をトップに
- 主要数字(収入、総利益率%、純利益)
- ステップ7からP&Lの物語
- アクション項目のオープン数、

デスクトップに保存(または、ユーザが指定したパス)。ファイルの場所を確認します。

列の[reference/close-packet-format.md](reference/close-packet-format.md)を参照してください
仕様とPDFレイアウトの詳細。

また、所有者の保存された出力設定ごとにページとして閉じることもできます。
マークダウンファイルへのデフォルトは決してありません。 `## Business context` ブロックのチェック
`Output preference` (共有スタイルのガイドルール, `../../shared/artifact-style.md` ):

- **ビジュアルアーティファクト(デフォルト):** 閉じるHTMLページとして、
  家のスタイル — チャットの要約とファイルへの添加、決してありません
  置換。収入、総利益率、純利益は統計タイルです
  月間平均的な変化をコンテキストラインとして、調整
  結果は、表数の量を持つテーブルです。各フラグはステータスを処理します
  丸薬 — 再調整、欠落した領収書と無分類のために警告
  未解決の決済ギャップと重複のための重要なアイテム、P&L
  ナレーションとオープンアイテムのチェックリストは、それぞれパネルを取得します。
- **docx / md / ノニオン / キャンバスの好み:** 同じコンテンツをその中に配信する
  フォーム — DOCX またはマークダウンファイル、コネクターを介して作成されたノクションページ
  (名前付き宛先、決して上書きしない)、またはCanva Docによって作成される
  コネクタ(日付で示される新しい設計各実行;テーブルはなります
  リスト。NotionまたはCanvaがそうでなければ視覚的アーティファクトに戻ってきて下さい
  接続 — と言い、なぜか。パケット xlsx と PDF は、その
  フォーマット。
- **スキルのベスト:** 視覚的アーティファクトを使用する — クローズはレビューされます
  パケットが会計士に進む前に画面を移動します。

### ステップ9 - 閉じた後

閉じたものとまだ開いているものの1ラインで言う。 次に、最も単一のものを提供する
関連する次のステップ、そして他のほとんどの2つで:

- キャッシュ・予測は、`cash-flow-snapshot`を切って、新しいクローズド・ナンバーをクリアします。
- 「レポートを作成」が実行されます `report-builder` パケットを公開し、配布する。
- 「税金」が実行される `/tax-prep` 四半期または年末が近い場合 — 提供されたときのみ
  チェーンの税数学は米国連邦であるので、ビジネスコンテキストは国は米国であると言う。

マックス3つのオファー。このセッションを低下させ、提供者を繰り返すことはありません。

## 承認ゲート

- **ファイルが提出された月には、再調整を実行しません。** 書籍の確認
  データを引き出す前にまだ開いています。
- **レジャートランザクションを直接無効または変更しないでください。** 表面フラグ;所有者
  レジャーの変化をします。
- **ステップ6で常に一時停止** 出力を生成する前に. 未解決のフラグは、
  明示的にスキップされたか、または明示的にスキップします。
- **一人当たりの支払い、SSN、銀行番号を再現しない** 閉じたパッケージ
  ジャーナル総数を超えて( `../../shared/personal-data.md` )。

## グレースフル・デグラデーション

| コネクターを欠くこと | フォールバック |
|---|---|
| QuickBooks | **2つの別々の輸出** を申し立てます。利益と損失の報告、およびアカウントレポートによる取引詳細。 1 つのファイルは両方を運ぶことはありません。 「QB エクスポート」を求めると、それらのいずれかと 2 番目のラウンドトリップが取得します |
| サインイン | 回答 **2つの輸出** — 利益と損失報告、およびアカウント取引は選択したすべてのアカウントで報告します。また、銀行の合意画面から解明されていない行数がエクスポートされず |
| ネットスイートまたはマイオーブ | 月間、P&Lと取引の詳細を2つのエクスポートとして依頼してください。MYOBは銀行残高を保持しないため、銀行側はステートメントから来ています |
| 蔵書・書籍 | 接続しても、**利益と損失** エクスポート(レポートエンドポイントなし)と **銀行口座** (銀行取引フィードなし) を要求します。登録者と無分類のカウントは、コネクタから来ています。接続されていない: アカウントトランザクションのエクスポートを追加します |
| 支払プロセッサ | プロセッサのWebサイトからCSVを決済するように依頼します。 手数料欄、総数だけでなく、ステップ3でネット対ネマッチを行うことはできません |
| 支払プロセッサは接続されますが、期間のゼロペイアウトを戻します | クリーンなゼロではなく、データギャップとして扱います。 コネクタは月のために何も返さなかったことを言うと、同じ決済CSV(フィード列を含む)を要求し、空のセットに対する調整ではなくレポート内のギャップを名前を付けてください |
| ペイロールコネクタ(Gusto、QuickBooks Payroll) | ステップ5aをスキップします。 パケットはペイロールシートがなく、サマリーは「ペイロールコネクタなし」と言います。 レジャーのペイロール費用ラインはP&Lでチェックされていない状態で表示されます |
| デスクトップ(レシート) | フラグド費用ごとにレシートステータスを確認するためにユーザに尋ねる |

## より多くのソース

マッピングの`reference/v2_sources.md`を読みます。

- **ショップ** — 第一級の脚として再調整を決済します。各土地の注文、支払い、手数料は異なります。それは、未明なギャップの一般的なソースです
- **NetSuite** — レコードのレジャー、セグメントの大きい端で共通; レポートとSuptyQLはP&Lを供給し、登録
- **サインイン** — 独自のレジスタ形状(ビル、請求書、銀行のキュー)と独自の注意信号(未確認銀行線)でレコードのレジャー。 `reference/xero-reconcile.md`
- **MYOB** — P&L と AR/AP の残高; 銀行残高なし、銀行側のクローズはステートメントから来る
- **蔵書・書籍** — 文書レジスタ(請求書、経費、購入注文)、銀行残高の記録を注目信号として分類されていないカウントで、レポートや銀行フィードエンドポイントがない場合、P&Lとペイアウトマッチはエクスポートから来ている; 地図に表示された `reference/zoho-books-reconcile.md`
- **ランプ、費用** — カードと費用の詳細、それは費やされたものとコードされたものの間のギャップを閉じます
- **Gusto, QuickBooks 給与** — 実際に実行される給与: grossの支払い、雇用主税、純ペイ、契約者支払いを月々合計として受けるので、ステップ5aは、計画されたものではなく、支払われたものとのレジャーの給与を交換します。 集計のみ; パーマデータがパケットに入らない

同じクローズシーケンス、同じパケット。 より多くのソースが再調整されます。

**QuickBooks 要約フィールドは嘘です。** 読みます `../../shared/quickbooks-report-traps.md` クイックブックス要約オブジェクトから合計を引用する前に:AP 老化の要約ネットベンダーは、そのバケットにクレジットを発行し、負のオーバーデュー図を表示することができ、P&L 要約は、実際の行に対してゼロとして経費を報告することができます。 行全体、または詳細コールを使用する。

## 参照ファイル

- [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md) — QBフィールド
  マッピング、API のペジネーション、一般的なデータの問題
- [reference/xero-reconcile.md](reference/xero-reconcile.md) — Xero レジスタ
  定義、非調整ライン信号、文書レベルの重複スキャン、添付ファイル
- [reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md) — 蔵書
  定義を登録します。, 比類のない国信号, 輸出が必要なもの
- [reference/paypal-settlements.md](reference/paypal-settlements.md) — 決済
  PayPal、スクエア、ストライプのレポート構造
- [reference/close-packet-format.md](reference/close-packet-format.md) — xlsx カラム
  仕様、PDFレイアウト、ファイル命名規則
- [reference/gotchas.md](reference/gotchas.md) — 偽陽性を複製し、分割
  取引、部分的な月間エッジケース
- [reference/examples/pl-narrative.md](reference/examples/pl-narrative.md) 作業
  P&L の物語例

## リストされていないツールを使用する

このスキルで示されているコネクタは、壁ではなくテストされたパスです。 所有者がこのフローを望んでいるならば、接続されていないツールを使用してリストされていると、提供してください `build-connector` — それは最初にコネクターディレクトリをチェックし、Zapierを介して接続します。そうしないと、未加工APIに対する手書きはありません。 接続が存在すると、このツールは、同じ承認ゲートの下に、他の任意のオプションコネクタのようなこのスキルに参加します。

---

<details>
<summary>原文を開く</summary>

````text
---
name: month-end-prep
description: >
  Reconciles the accounting ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho
  Books) against PayPal, Shopify, Square, and Stripe settlements, flags
  transactions that need attention, suspicious duplicates, and missing
  receipts, then writes a plain-English P&L narrative and exports a close
  packet (xlsx + one-page PDF). This is the first link of the /close-month
  command; a request to close the month or the books routes there, and the
  command runs this skill before refreshing the forecast and distributing
  the packet. Use this skill directly only when the owner wants the
  reconciliation alone, with no forecast refresh and no distribution: "just
  reconcile, no packet," "what's missing from the books," "flag the
  duplicates and missing receipts," or "write the P&L narrative for this
  month."
---

# Month End Prep

## Quick start

Connect your bookkeeping ledger and at least one payment processor, then say "let's
close the month." Claude walks you through each step of the checklist, pausing for
your input at each gate before moving forward.

Any connected ledger runs the close. Each has a reference file for its reads and
its "needs attention" signal: [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md),
[reference/xero-reconcile.md](reference/xero-reconcile.md),
[reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md); NetSuite and MYOB
are in [reference/v2_sources.md](reference/v2_sources.md). Ledgers are peers
(`../../shared/connector-neutrality.md`): if two are connected, ask which holds the
books being closed, read the other only for what it uniquely holds, and never sum a
figure across both.

Every amount is in the business's currency (`../../shared/currency-and-locale.md`).
The thresholds below (0.50, 0.01, 25) are in that currency.

If a connector is missing, Claude falls back to asking for a CSV export — it won't
silently skip a step.

## Workflow

Work through these steps in order. Each step has a completion state; don't advance
until the current step is settled.

### Step 1 — Agree on the target month

Ask the user which month to close. Default to the prior calendar month if they don't
specify. Confirm before pulling any data.

### Step 2 — Pull the ledger's P&L and register

Fetch:
- Profit & Loss report for the target month (revenue, COGS, gross margin, operating
  expenses, net income)
- The register, as the ledger's reference file defines it. QuickBooks: the
  transaction list, every income and expense line. Xero: bills, invoices, and the
  bank-transaction queue, with that scope stated in the packet. Zoho Books: invoices,
  expenses, and purchase orders, with the P&L itself coming from an export because the
  connector has no report endpoint.

Flag immediately, using the ledger's own "needs attention" signal:
- **QuickBooks** — uncategorized lines ("Uncategorized," blank, "Ask My Accountant")
  and its Needs Review flag
- **Xero** — bank lines still unreconciled at month end
- **Zoho Books** — the `uncategorized_transactions` count on each bank account

Present the count ("14 transactions need attention") and list them for the user to
resolve in the ledger before proceeding. Don't advance with open items unless the
user explicitly says "skip for now."

See [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md),
[reference/xero-reconcile.md](reference/xero-reconcile.md), and
[reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md) for field
mappings and API notes.

### Step 3 — Pull payment processor settlements

Fetch settlement reports from PayPal, Square, Stripe, or Shopify — whichever are
connected — for the same calendar month.

**Check the bank feed first.** When a processor pays out through a bank feed, the
payout is already a ledger line and the question is whether it has been matched.
Find unreconciled bank lines naming a processor and list them per processor as the
action items before doing any CSV match. This applies to any ledger that carries a
bank feed with a reconciled state — the usual case in Xero, and QuickBooks bank-feed
lines when the connector exposes them. MYOB holds no bank side, and Zoho Books exposes
balances but no bank-transaction list, so a MYOB or Zoho Books close goes straight to
the CSV match below.

**Compare net to net, or every line looks broken.** The ledger records the net bank
deposit; the processor's report shows the gross sale. Match those directly and every
row shows a discrepancy the exact size of the fee. Use the processor's **net payout**
(gross minus fees) — see [reference/gotchas.md](reference/gotchas.md).

Match each settlement deposit against the ledger's bank deposit line:
- **Match** — amount and date agree within 2 days → mark as reconciled
- **Difference < 0.50** — rounding/fee; note but don't flag
- **Difference ≥ 0.50** — flag with the delta amount
- **Settlement exists, no ledger deposit** — flag as "missing in the ledger"
- **Ledger deposit exists, no settlement** — flag as "deposit not in processor data"

See [reference/paypal-settlements.md](reference/paypal-settlements.md) for settlement
report field mappings (PayPal, Square, Stripe) and
[reference/v2_sources.md](reference/v2_sources.md) for Shopify.

### Step 4 — Detect suspicious duplicates

Scan the register for likely duplicate charges or deposits. Flag a transaction as a
suspicious duplicate when **all three** match:
- Same amount (within 0.01)
- Same vendor or customer name
- Posted within 5 calendar days of each other

Scan what the ledger actually holds. In QuickBooks that is the transaction list,
with split rows grouped by transaction id first. In Xero a bill keyed twice makes two
unpaid documents and no bank line, so scan bills and invoices (same contact, same
total, within 5 days, both unpaid or one paid inside the window) rather than bank
lines — the mapping is in [reference/xero-reconcile.md](reference/xero-reconcile.md).
Zoho Books is the same shape: scan invoices and expenses as documents
([reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md)).

Present flagged pairs to the user. They decide whether each is legitimate (e.g., a
recurring weekly subscription) or a real duplicate to void.

**The 5-day window is a filter, not a guarantee.** It catches the same charge keyed
twice without drowning the owner in recurring weekly bills, but a real double payment
three weeks apart slips through. Say what was scanned ("repeats within 5 days"), and
widen the window for a vendor they're suspicious about rather than calling it clean.

See [reference/gotchas.md](reference/gotchas.md) for common false-positive patterns
and how to distinguish them.

### Step 5 — Receipts check

Check the ledger first: an attachment on the transaction counts as a receipt on file
(`AttachmentCount` in QuickBooks; `has_attachments` in Xero, returned only with
`include_line_items=true`; `has_attachment` on Zoho Books invoices and expenses). Then,
if the Desktop connector is available, scan the
receipts folder (ask the user for the path; default `~/Documents/Receipts`) for the
target month.

For each expense transaction above 25 with no attached document:
- Check for a matching receipt file (match by amount ± 0.50 and date within 3 days)
- **Matched** → note as "receipt on file"
- **Not matched** → flag as "missing receipt"

List missing receipts. The user can supply the file or mark as "receipt not required"
(e.g., a recurring auto-pay with no receipt).

If Desktop connector is not available, ask the user to confirm which expenses they have
receipts for — don't silently skip this step.

### Step 5a — Payroll cross-check

Runs only when a payroll connector is connected (Gusto or QuickBooks Payroll — peers,
whichever is connected). Otherwise skip it and say the packet carries no payroll column.

Pull what was actually paid in the month, totals only:

- **Gusto** — `list_payrolls` with `include=totals`, keeping the payrolls whose
  `check_date` falls in the target month. From each `totals`: `gross_pay`,
  `employer_taxes`, `employee_taxes`, `net_pay`. Then `list_contractor_payments` for
  the same date range with `group_by_date=true`, taking `total.wages` and
  `total.reimbursements`. Contractor totals cover US contractors only — say so in the
  packet footnote.
- **QuickBooks Payroll** — `qbo_payroll_get_company_last_payroll_run` for the most
  recent run; earlier runs in the month come from the payroll summary export.
  (Confirm before the first close.)

Cross-check against the ledger: net pay plus employer taxes plus contractor wages should
appear as the month's payroll expense lines. A difference above 0.50 is a reconciliation
item — usually a run posted to the wrong month, or a payroll journal not yet posted.

**Totals only, never people.** The packet carries the month's totals and the count of
runs. No employee name, rate, or per-person amount leaves the connector — that is
payroll data, and `payroll-prep` is where it belongs. See
[reference/v2_sources.md](reference/v2_sources.md) for the field mapping.

### Step 6 — Owner sign-off gate

Present a summary before going further:

```
Needs attention (uncategorized or unreconciled):  X of X resolved
Settlement discrepancies:                        X flagged, X resolved
Suspicious duplicates:                           X flagged, X cleared
Missing receipts:                                X outstanding
Payroll cross-check:                             matched / X difference / no payroll connector
```

Ask: "Ready to write the P&L summary and export the close packet?"

**Do not proceed to Steps 7–8 without explicit confirmation.**

### Step 7 — Write the P&L narrative

Write a plain-English summary of the month — the kind an owner would share with their
spouse or accountant, not a CFO memo. Aim for 150–250 words.

Structure:
1. **Headline** — one sentence: "March came in at AUD 12,400 net, up 6% from February." Currency code, never a bare symbol.
2. **Revenue** — what drove the number; name products, services, or customers if
   the data shows concentration.
3. **Gross margin** — whether it held, rose, or compressed, and the main reason why.
4. **Key expenses** — any line that moved more than 10% MoM or is outside the normal
   range; one sentence each.
5. **Bottom line** — net income vs. prior month; ask if they have a target to compare.
6. **Watch list** — 1–3 things to monitor next month.

Avoid jargon; define anything that isn't plain English ("MoM" = month over month).

See [reference/examples/pl-narrative.md](reference/examples/pl-narrative.md) for a
worked example.

### Step 8 — Export the close packet

Produce two files:

**`close-packet-[YYYY-MM].xlsx`** — three sheets, four when a payroll connector is connected:
- `P&L` — the ledger's P&L data, formatted
- `Reconciliation` — matched and flagged transactions side by side
- `Action Items` — any outstanding flags (uncategorized, missing receipts, etc.)
- `Payroll` — the Step 5a totals beside the ledger's payroll expense, with the delta

**`close-packet-[YYYY-MM]-summary.pdf`** — one page:
- Month and business name at the top
- Key figures (revenue, gross margin %, net income)
- The P&L narrative from Step 7
- Count of open action items, if any

Save both to the Desktop (or a path the user specifies). Confirm the file locations.

See [reference/close-packet-format.md](reference/close-packet-format.md) for column
specs and PDF layout details.

Also deliver the close as a page, per the owner's stored output preference —
never default to a markdown file. Check the `## Business context` block's
`Output preference` (shared style guide rule, `../../shared/artifact-style.md`):

- **Visual artifact (the default):** render the close as an HTML page in the
  house style — additive to the chat summary and the files, never a
  replacement. Revenue, gross margin percent, and net income are stat tiles
  with their month-over-month change as context lines; the reconciliation
  results are a table with tabular-nums amounts; each flag carries a status
  pill — good for reconciled, warn for missing receipts and uncategorized
  items, critical for unresolved settlement gaps and duplicates; the P&L
  narrative and the open-items checklist each get a panel.
- **docx / md / notion / canva preference:** deliver the same content in that
  form — a DOCX or markdown file, a Notion page created via the connector
  (named destination, never overwriting), or a Canva Doc created via the Canva
  connector (a new design each run, named with the date; tables become
  lists); fall back to the visual artifact if Notion or Canva is not
  connected — and say that is why. The packet xlsx and PDF keep their
  formats.
- **Best for skill:** use the visual artifact — the close is reviewed on
  screen before the packet goes to the accountant.

### Step 9 — After the close

Say in one line what closed and what is still open. Then offer the single most
relevant next step, plus at most two others nearby:

- "Cash forecast" runs `cash-flow-snapshot` off the freshly closed numbers.
- "Build me a report" runs `report-builder` to publish and distribute the packet.
- "Taxes" runs `/tax-prep` when quarter or year end is near — offered only when the
  business context says Country is US, since that chain's tax math is US federal.

Max three offers. Never repeat an offer the owner declined this session.

## Approval gates

- **Never run reconciliation on a month that has been filed.** Confirm the books are
  still open before pulling data.
- **Never void or modify a ledger transaction directly.** Surface flags; the owner
  makes changes in the ledger.
- **Always pause at Step 6** before producing outputs. Unresolved flags must be
  acknowledged or explicitly skipped.
- **Never reproduce per-person pay, SSNs, or bank numbers** in the close package
  beyond the journal totals (`../../shared/personal-data.md`).

## Graceful degradation

| Missing connector | Fallback |
|---|---|
| QuickBooks | Ask for **two separate exports** — the Profit & Loss report, and the Transaction Detail by Account report. One file will not carry both; asking for "a QB export" gets you one of them and a second round trip |
| Xero | Ask for **two exports** — the Profit and Loss report, and the Account Transactions report with all accounts selected — plus the unreconciled line count from the bank reconciliation screen, which no export carries |
| NetSuite or MYOB | Ask for the P&L and the transaction detail for the month as two exports; MYOB holds no bank balances, so the bank side comes from a statement |
| Zoho Books | Even when connected, ask for the **Profit and Loss** export (no report endpoint) and a **bank statement** (no bank-transaction feed); the register and the uncategorised count come from the connector. Not connected: add the Account Transactions export |
| Payment processor | Ask for a settlement CSV from the processor's website. It must include the fee column, not just the gross amount, or the net-to-net match in Step 3 can't be done |
| Payment processor connected but returns zero payouts for the period | Treat as a data gap, not a clean zero. Say the connector returned nothing for the month, ask for the same settlement CSV (fee column included), and name the gap in the report rather than reconciling against an empty set |
| Payroll connector (Gusto, QuickBooks Payroll) | Skip Step 5a. The packet has no Payroll sheet and the summary says "no payroll connector"; the ledger's payroll expense lines still appear in the P&L unchecked |
| Desktop (receipts) | Ask the user to confirm receipt status for each flagged expense |

## More sources

Read `reference/v2_sources.md` for the mapping:

- **Shopify** — settlement reconciliation as a first-class leg. Orders, payouts, and fees each land differently, and it's a common source of unexplained gaps
- **NetSuite** — a ledger of record, common at the larger end of the segment; reports and SuiteQL supply the P&L and register
- **Xero** — a ledger of record with its own register shape (bills, invoices, bank queue) and its own attention signal (unreconciled bank lines); mapped in `reference/xero-reconcile.md`
- **MYOB** — P&L and AR/AP balances; no bank balances, so the bank side of the close comes from a statement
- **Zoho Books** — a ledger of record with a document register (invoices, expenses, purchase orders), bank balances with an uncategorised count as the attention signal, and no report or bank-feed endpoints, so the P&L and the payout match come from exports; mapped in `reference/zoho-books-reconcile.md`
- **Ramp, Expensify** — card and expense detail, which closes the gap between what was spent and what was coded
- **Gusto, QuickBooks Payroll** — payroll actually run: gross pay, employer taxes, net pay, and contractor payments as month totals, so Step 5a reconciles the ledger's payroll expense against what was paid rather than what was planned. Totals only; no per-person data enters the packet

Same close sequence, same packet. More sources reconciled.

**QuickBooks summary fields lie.** Read `../../shared/quickbooks-report-traps.md` before quoting any total from a QuickBooks summary object: the AP aging summary nets vendor credits into its buckets and can show a negative overdue figure, and the P&L summary can report expenses as zero against real rows. Total the rows, or use the detail call.

## Reference files

- [reference/quickbooks-reconcile.md](reference/quickbooks-reconcile.md) — QB field
  mappings, API pagination, common data issues
- [reference/xero-reconcile.md](reference/xero-reconcile.md) — Xero register
  definition, unreconciled-line signal, document-level duplicate scan, attachments
- [reference/zoho-books-reconcile.md](reference/zoho-books-reconcile.md) — Zoho Books
  register definition, uncategorised-count signal, what needs an export
- [reference/paypal-settlements.md](reference/paypal-settlements.md) — settlement
  report structure for PayPal, Square, and Stripe
- [reference/close-packet-format.md](reference/close-packet-format.md) — xlsx column
  specs, PDF layout, file naming convention
- [reference/gotchas.md](reference/gotchas.md) — duplicate false positives, split
  transactions, partial-month edge cases
- [reference/examples/pl-narrative.md](reference/examples/pl-narrative.md) — worked
  P&L narrative example

## Using a tool that isn't listed

The connectors named in this skill are the tested paths, not a wall. If the owner wants this flow to use a tool that isn't connected or listed, offer `build-connector` — it checks the connector directory first and connects through Zapier otherwise, never hand-building against a raw API. Once the connection exists, the tool joins this skill like any other optional connector, under the same approval gates.
````

</details>
