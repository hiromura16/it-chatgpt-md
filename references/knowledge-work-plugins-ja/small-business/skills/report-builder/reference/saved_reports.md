# 保存レポート

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/report-builder/reference/saved_reports.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/report-builder/reference/saved_reports.md`

# 保存レポート

オーナーが既に構築したレポート定義。 **質問の前にこのファイルを読んでください** — 先月定義したレポートについて、誰かがこのスキルを壊す最速の方法です。

各ステップ7以降に新しいエントリを追加してください。 エントリーを上書きしないでください。 レポートの変更があった場合は、日付の下のリビジョン行を追加します。

**このファイルが書き込まれないときは、代わりに所有者の作業の横にある定義を保存します。** インストールされたランタイムでは、スキルフォルダーは読み書きがよくありますので、ここで追加しても失敗します。定義をドロップし、保存したことを未定です。作業ディレクトリに`report-definitions.md`に書いて、その場所を正確に所有者に伝え、それで何をすべきかを指示してください。

> 「このフォルダにreport-definitions.mdの定義をまとめました。そのファイルをレポートで保存してください。次回はチャットに戻り、何も聞かずにこれを再実行します」

次の実行で、両方の場所を確認してください。このファイルが最初に、作業ディレクトリの`report-definitions.md`、[所有者が添付したもの]をチェックします。

---

## 保存されたレポートへのリクエストに一致させる方法

所有者は、レポートの正確な名前をほとんど使用しません。 意図的に一致します:

| オーナーは言う | マッチする |
|---|---|
| 「週1回実行」 | 週刊の経理のみを報告するか、または数回かわってほしい |
| 「最終回と同じ」 | 最近実行レポート |
| 「月数」 | 月曜日が経年である報告 |
| 「マイセールスレポート」 | 第一次メトリックが販売されているレポート |

複数のレポートが完全に一致している場合は、名前でそれらをリストし、その短い質問をしてください。

何もマッチしないと、新しいレポートとして扱い、ステップ2に行きます。

---

## エントリー形式

``````text
### <Report name>
作成: `<YYYY-MM-DD>`
最後の実行: `<YYYY-MM-DD>`
ケース: `<one-off | weekly | monthly | quarterly>`

<the full spec, in the format from report_spec.md>

改定:
  <YYYY-MM-DD> — <what changed and why>
``````

---

## レポート

※保存したレポートは未だ。最初の投稿は、初回の実行後に追加されます。*

---

<details>
<summary>原文を開く</summary>

````text
# Saved Reports

Report definitions the owner has already built. **Read this file before asking any questions** — re-interviewing someone about a report they defined last month is the fastest way to make this skill feel broken.

Append a new entry after each Step 7. Never overwrite an entry; if a report changes, add a revision line beneath it with the date.

**When this file can't be written to, save the definition next to the owner's work instead.** In an installed runtime the skill folder is often read-only, so appending here fails. Don't drop the definition and don't pretend it saved. Write it to `report-definitions.md` in the working directory, and tell the owner exactly where it went and what to do with it:

> "Saved the definition to report-definitions.md in this folder. Keep that file with your reports — drop it back in the chat next time and I'll rerun this without asking you anything."

On the next run, check both places: this file first, then `report-definitions.md` in the working directory, then anything the owner attached.

---

## How to match a request to a saved report

Owners rarely use the report's exact name. Match on intent:

| Owner says | Match to |
|---|---|
| "run the weekly one" | The only report with weekly cadence, or ask which if several |
| "same as last time" | Most recently run report |
| "the Monday numbers" | Report whose cadence is Monday |
| "my sales report" | Report whose primary metric is sales |

If two or more reports plausibly match, list them by name and ask which — one short question, not a re-interview.

If nothing matches, treat it as a new report and go to Step 2.

---

## Entry format

```
### <Report name>
Created:   <YYYY-MM-DD>
Last run:  <YYYY-MM-DD>
Cadence:   <one-off | weekly | monthly | quarterly>

<the full spec, in the format from report_spec.md>

Revisions:
  <YYYY-MM-DD> — <what changed and why>
```

---

## Reports

*No saved reports yet. The first one gets appended here after its first run.*
````

</details>
