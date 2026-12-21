# シート形式を実行します

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/payroll-prep/reference/run_sheet_format.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/payroll-prep/reference/run_sheet_format.md`

# シート形式を実行します

オーナーが言う前に、そうである。

---

## デザイン原則

所有者は、この順序で2つのことをチェックしています。誰の行が間違っているのかを確認し、ビジネスは合計を手に入れることができます。シート上のすべてがそれらの1つに役立ちます。他の人は、スキムをそれほど注意させる混乱です。

---

## パーソンブロック

1人1ブロック。 人が添付したフラグは、スキップされる下部の別のセクションで収集されません。

``````text
マーカス・レイ
  普通 32.0 h @ USD 34.00 JPY 1,088.00
  残業時間 0.0 h
  8.0 hの$ 272.00
  総計USD 1,360.00
  FLAG木曜日3/12 — 6:40に時計を浴び、時計を外さない。 時間の不明。
        上記は、そのシフトを除外します。
``````

**シフトが不明な時間がある場合、総数が除外されていると言います。** それ以外の場合は、番号は最終として読み込まれ、所有者は不完全なチェックを承認します。

---

## 総ブロック

``````text
支払期限 3月2日～3月15日
支払日 3月20日

人 5
定休日 182.0
超過時間 32.0
PTO時間 16.0

総給与 $ 9,840.00
雇用税 $ 812.00
現金合計 USD 10,652.00

初期期間 $ 8,960.00 (+9.8%)
フラグを開く 2
``````

給与者が支払う場合のみ雇用税が表示される。 **決して税額控除を行わない。** ペイロールプロバイダが接続されていない場合、行は「利用可能なものではなく、ペイロールプロバイダーが接続されていない」と読み、合計は総賃金のみをラベル付けされます。 GustoとQuickBooks Payrollは、図を両方供給します。 誰が来たのかの名前。 推定税番号の周りの現金を計画している所有者は、正確に見える数で誤っています。

---

## 分散ライン

運転開始前から10%以上を上回ると、運転中の1つの文章が1つにまらない。

> 先週のUSD 880をアップ。Deeの初のフルウィークアカウントは、USD 640で、残りはMercusのオーバータイムです。

ドライバーがデータから識別できない場合は、理論を提供するのではなく、そのことを言います。

---

## 現金ライン

利用可能なキャッシュデータ:

> 口座残高はUSD 31,400です。この実行は20日でUSD 10,652を要します。 ファーグソンの支払いは、米ドル 22,140も18日のためにキューに入れられます。これはUSD 8,608を残します。

なし:

> 残高がない場合、現在の残高は20日までに口座にUSD 10,652が必要です。

---

## 承認質問

シートの最後のもの、合計と日付で述べた:

> 5名、230時間、USD 10,652は3月20日、まだ2つの旗が開いています。 ステージング?

2つのフラグはまだ開いているとは、所有者がそれらを残すことを選択したことを意味します。 とにかくカウントを言ってください。シートがペイチェックされる前に、それは彼らの最後のチャンスです。

---

## 出力形式

- **チャットの要約** — トータルブロック、分散線、キャッシュライン、フラグカウント
- **XLSX の操業シート** — 1人1回、各パンチの詳細なタブと、所有者またはそのブックキーパーは任意の行を監査することができます
- **手動式シート** ペイロールコネクターが存在しない時 — オーナーのプロバイダが要求する順番にレイアウトされた同じデータが、翻訳ではなく、その中のキーはトランスクリプションである

---

<details>
<summary>原文を開く</summary>

````text
# Run Sheet Format

What the owner looks at before saying yes.

---

## Design principle

The owner is checking two things, in this order: does anyone's line look wrong, and can the business afford the total. Everything on the sheet serves one of those. Anything else is clutter that makes the skim less careful.

---

## Per-person block

One block per person. Flags attached to the person, not collected in a separate section at the bottom where they get skipped.

```
Marcus Reyes
  Regular      32.0 h @ USD 34.00      USD 1,088.00
  Overtime      0.0 h
  PTO           8.0 h               $  272.00
  Gross                             USD 1,360.00
  FLAG  Thursday 3/12 — clocked in 6:40 AM, no clock-out. Hours unknown.
        Gross above excludes that shift.
```

**When a shift has unknown hours, say what the gross excludes.** Otherwise the number reads as final and the owner approves an incomplete check.

---

## Totals block

```
Pay period      Mar 2 – Mar 15
Pay date        Mar 20

People                    5
Regular hours         182.0
Overtime hours         32.0
PTO hours              16.0

Gross wages       $ 9,840.00
Employer taxes    $   812.00
Total cash        USD 10,652.00

Prior period      $ 8,960.00   (+9.8%)
Open flags                 2
```

Employer taxes appear only when the payroll provider supplies them. **Never estimate the tax figure.** If no payroll provider is connected, the line reads "not available — no payroll provider connected" and the total is labeled gross wages only. Gusto and QuickBooks Payroll both supply the figure; name whichever one it came from. An owner planning cash around an estimated tax number is being misled by a number that looks precise.

---

## The variance line

Any move over 10% from the prior period gets one sentence naming the driver.

> Up USD 880 from last period. Dee's first full week accounts for USD 640 of it; the rest is Marcus's overtime on the Maple St callback.

If the driver cannot be identified from the data, say that instead of offering a theory.

---

## Cash line

With cash data available:

> Account balance is USD 31,400. This run takes USD 10,652 on the 20th. The Ferguson payment run of USD 22,140 is also queued for the 18th, which would leave USD 8,608 — tight but clear.

Without it:

> I do not have a current balance. This run needs USD 10,652 in the account by the 20th.

---

## The approval question

Last thing on the sheet, stated as a total and a date:

> 5 people, 230 hours, USD 10,652 out on March 20, with 2 flags still open. Stage it?

Two flags still open means the owner chose to leave them. Say the count anyway — it is their last chance to change their mind before the sheet becomes a paycheck.

---

## Output formats

- **Chat summary** — the totals block, the variance line, the cash line, flag count
- **XLSX run sheet** — one row per person per pay type, plus a detail tab with every punch, so the owner or their bookkeeper can audit any line
- **Manual-entry sheet** when no payroll connector is present — the same data laid out in the order the owner's provider asks for it, so keying it in is transcription rather than translation
````

</details>
