# パスを作成する

[総合目次](../../../../README.md) ｜ [小規模事業の実務](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/build-connector/reference/paths.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`small-business/skills/build-connector/reference/paths.md`

# パスを作成する

設定順にオプション。退屈させるものを好む — 所有者は11月に失敗する巧妙な統合をデバッグすることはできません。

**直接APIビルドパスはありません。** ツールがきれいで文書化されたREST APIを持っている場合でも、コネクターをハンドビルドしないでください。コードは、トークンの配管、レート制限、サイレントベンダーの変更、そしてここで誰も維持するビジネスの維持になります。 Claudeコネクタディレクトリに何もない場合、ビルドパスはZapierです。

---

## 1. 既存のClaudeのコネクター/MCPサーバー

**場合:** Claudeコネクタディレクトリ(またはMCPレジストリ)に存在するもの。

常に最初の選択肢。誰かがそれを維持し、ベンダーAPIの変更を生き残り、壊れる習慣はありません。

作業:インストール、認証、スコープの検証。通常は数分。

---

## 2. ザーピア接続

**場合:** ディレクトリに何もないと、ツールはZapierの8,000以上のアプリの一つです。 これは、ディレクトリが何も持っていない場合のビルドパスです。 メカニックスは `use-zapier.md` .

グッドフォー: "仕事の注文が作成されるとき、X" Zapierはトリガーと配管を処理します。

貧しい: バルク歴史の引き、または何かの高ボリューム。 タスクごとのZapier法案と算術はすぐに悪い取得します。

**コストアウトが大声で言う。** 統合を非難しなかったUSD 70の月刊Zapier法を発見した所有者は、その人は間違っているわけではありません。

``````text
これはZapierを介して動作します。 ほぼ40のタスクをあなたのボリュームで、それは
彼らのUSD 30の層。 それが価値があるなら良い - 私たちが構築する前に知っておく価値があります。
``````

---

## 3. スケジュールされた輸出

**場合:** ディレクトリではなく、Zapier ではない場合、システムがメールやファイルをスケジュールにドロップすることができます。

**審査結果** トークンが期限切れにならない、レート制限なし、APIの変更はありません。1日1回限り必要なのは、ライブ統合よりも厳密に改善されます。

セットアップ:

1. ソースシステム内のエクスポートを特定のアドレスに毎日設定する
2. ファイルの受信トレイを見る
3. それを解析し、使用して下さい

主力はレイテンシです。毎日エクスポートが同じ時間データを必要とするものをサポートすることはできません。所有者が発見するのではなく、そう言ってください。

**故障モードは静かです。** エクスポートが到着を中止した場合、エラーは発生しません。データがスタレになります。チェックでビルドしてください:ファイルが予想される間隔よりも長く到着しなかった場合は、大声で言う。

---

## 4. スクリーンレベルの回避

**場合:** それ以外のすべてが失敗し、必要性は本物です。

自然に壊れやすい。ベンダーがインターフェイスを変更したときに、警告なしに行う。

適切な場合のみ:

- データを本物に別の方法に達しません
- メンテナンスを正当化するのに十分な必要性は重要です
- オーナーは、それが壊れるだろうと理解し、どのくらいの頻度

言うと、それは普通に:

``````text
これは機能しますが、テープと一緒に保持されます。 インターフェイスは変更します
側が壊れ、データ停止を終わらないと警告がありません。

そこで行く前に:週に一度手動でこれをエクスポートできますか? 少ない賢い、
来年も仕事が続けていきます。
``````

壊れやすいオートメーション上の手動輸出を交換することは、通常正しい呼び出しであり、所有者は言うことを尊敬しています。

---

## 複数の作業をするときの選択

| 優先度 | リーシング |
|---|---|
| フェーウェスト可動部品 | どのコンポーネントも、未だに破壊できるもの |
| 何も維持しない | 所有者はそれをデバッグすることはできませんし、誰かに支払うことはありません |
| 失敗大声 | コネクター無しで無声故障が悪くない |
| 可能な限り読む | 狭いアクセス、小数の結果 |
| パータスク費用なし | 所有者が同意した場合を除き |

**四半期を破るライブAPIを常に動作させるCSV。** オーナーの実際の要件は、その朝の短いところが、その統合がエレガントではないということです。

---

## ビルドのスコープ

パスが何であれ、スコープされたものだけをビルドします。

``````text
悪い: ServiceTradeを接続します。
グッド: 顧客、説明および代入と毎日開いた仕事の発注を、引きて下さい
      朝の短い時間に現れます。
``````

第二は、この午後に構築可能であり、既知の回答に対してテスト可能です。最初のものは、定義のないプロジェクトです。

何かが必要とするときに、より多くのエンドポイントを追加できます。API 全体の表面をフロントに構築することで、コードの保持とメンテナンスは何も使用しません。

---

<details>
<summary>原文を開く</summary>

````text
# Build Paths

Options in order of preference. Prefer the boring one — the owner cannot debug a clever integration that fails in November.

**There is no direct-API build path.** Even when a tool has a clean, documented REST API, do not hand-build a connector against it: that code becomes the business's to maintain — token plumbing, rate limits, silent vendor changes — and nobody here will maintain it. When the Claude connector directory has nothing, the build path is Zapier.

---

## 1. Existing Claude connector / MCP server

**When:** one exists in the Claude connector directory (or the MCP registry) and covers the need.

Always first choice. Someone else maintains it, it survives vendor API changes, and there is nothing custom to break.

Work: install, authenticate, verify scope. Usually minutes.

---

## 2. Zapier connection

**When:** nothing in the directory, and the tool is one of Zapier's 8,000+ apps. This is the build path when the directory has nothing; the mechanics are in `use-zapier.md`.

Good for: "when a work order is created, do X." Zapier handles the trigger and the plumbing.

Poor for: bulk historical pulls, or anything high-volume. Zapier bills per task and the arithmetic gets bad quickly.

**Say the cost out loud.** An owner who discovers a USD 70 monthly Zapier bill they didn't expect blames the integration, and they are not wrong to.

```
This works through Zapier. Roughly 40 tasks a day at your volume, which is
their USD 30 tier. Fine if that's worth it — worth knowing before we build.
```

---

## 3. Scheduled export

**When:** not in the directory and not on Zapier, but the system can email or drop a file on a schedule.

**Underrated.** No tokens to expire, no rate limits, no API changes. For a once-daily need it is often strictly better than a live integration.

Set up:

1. Configure the export in the source system — daily, to a specific address
2. Watch that inbox for the file
3. Parse and use it

The main weakness is latency. A daily export cannot support anything needing same-hour data. Say so rather than letting the owner discover it.

**The failure mode is quiet.** If the export stops arriving, nothing errors — the data just goes stale. Build in a check: if no file has arrived in longer than the expected interval, say so loudly.

---

## 4. Screen-level workaround

**When:** everything else failed and the need is real.

Fragile by nature. It breaks whenever the vendor changes their interface, which they do without warning.

Only appropriate when:

- The data genuinely cannot be reached another way
- The need is significant enough to justify the maintenance
- The owner understands it will break, and roughly how often

Say it plainly:

```
This would work, but it's held together with tape — any interface change on
their side breaks it, and you'd have no warning beyond the data stopping.

Before we go there: can you export this manually once a week? Less clever,
but it'll still work next year.
```

Recommending the manual export over the fragile automation is usually the right call, and owners respect being told.

---

## Choosing when several work

| Priority | Reasoning |
|---|---|
| Fewest moving parts | Every component is something that can break unmonitored |
| Nothing to maintain | The owner cannot debug it and will not pay someone to |
| Fails loudly | Silent failure is worse than no connector |
| Read-only where possible | Narrower access, smaller consequences |
| No per-task cost | Unless the owner has agreed to it |

**A daily CSV that always works beats a live API that breaks quarterly.** The owner's actual requirement is that their morning brief is right, not that the integration is elegant.

---

## Scoping the build

Whatever the path, build only what was scoped.

```
Bad:  Connect ServiceTrade.
Good: Pull open work orders daily, with customer, description, and assignee,
      so they appear in the morning brief.
```

The second is buildable this afternoon and testable against a known answer. The first is a project with no definition of done.

More endpoints can be added when something needs them. Building the whole API surface up front means securing and maintaining code nothing uses.
````

</details>
