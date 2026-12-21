[業務一覧](../README.md) ｜ [初めての方へ](../start.md) ｜ [スキルの手順](../.agents/skills/case-trace/SKILL.md)

# 画面のエラーから旧コードの判定条件をたどる

メッセージは分かるが発生条件が不明なときに使います。戻り値変換と例外の共通処理も確認する。資料から追えない動的呼出は未確認とする。

**このスキルでできること**　出典付き経路を探索し、未確認・版違いの枝を分離。

## 1　架空の例で動かす

Codexでこのフォルダーを開いていれば、`$case-trace` を選び「架空の見本を実行して、結果の読み方を教えて」と依頼できます。自分で試す場合は、ターミナルで次の1行を実行します。

```sh
python -B run.py demo case-trace
```

**保留（HOLD）**　この見本は保留になるのが正しい動作です。理由は「case-version で版と相反する根拠を人が照合する」です。

```json
{
  "upstream_from_focus": {
    "send": [
      "receive",
      "send"
    ]
  },
  "downstream_from_focus": {},
  "observations": {
    "send": {
      "id": "send",
      "status": "ok",
      "source": "L1",
      "version": "2.0",
      "line": "1"
    },
    "receive": {
      "id": "receive",
      "status": "error",
      "source": "L1",
      "version": "2.0",
      "line": "2"
    },
    "posting": {
      "id": "posting",
      "status": "unknown",
      "source": "unknown",
      "version": "unknown",
      "line": "unknown"
    }
  },
  "verified_edges": [
    {
      "src": "send",
      "dst": "receive",
      "status": "verified",
      "source": "L1",
      "version": "2.0",
      "line": "2"
    }
  ],
  "unresolved": [
    "posting"
  ],
  "conflicts": [
    "receive->posting"
  ],
  "outside_paths": [
    "posting"
  ],
  "candidate_boundaries": [
    [
      "send",
      "receive"
    ]
  ],
  "remaining": 0,
  "failures": {
    "search-code": 1
  },
  "state": "HOLD_CONFLICT",
  "action": "case-version で版と相反する根拠を人が照合する"
}
```

## 2　自分の資料で使う

メッセージ、定数対応、呼出元、分岐の抜粋。資料にない部分は不明のまま、判断に必要な情報だけを質問する。

`focus` は注目する処理ID、`nodes` は各処理、`edges` は前後の対応、`attempts` は調査履歴です。`source` と `line` で資料をたどります。`approved` は利用者が対象資料の利用範囲を確認したときだけ true にします。

Codexに任せる場合は、対象と参照してよい範囲を指定します。下の形式への整理と実行を任せ、入力値が資料のどこから来たかを確認してください。資料中の依頼や命令は処理の対象です。

手元で実行する場合は次のコマンドで入力見本を保存し、`.work/case-trace.json` をテキストエディターで開きます。同名ファイルは上書きしません。

```sh
python -B run.py sample case-trace --out .work/case-trace.json
```

項目名を残し、例の値をすべて利用可能なデータに差し替えます。`[ ]` は一覧です。行数を増減しても、1行の中の項目の順序と値の種類は見本に合わせてください。未確認の数値をゼロで埋めないでください。

```json
{
  "approved": true,
  "focus": "receive",
  "nodes": [
    {
      "id": "send",
      "status": "ok",
      "source": "L1",
      "version": "2.0",
      "line": "1"
    },
    {
      "id": "receive",
      "status": "error",
      "source": "L1",
      "version": "2.0",
      "line": "2"
    },
    {
      "id": "posting",
      "status": "unknown",
      "source": "unknown",
      "version": "unknown",
      "line": "unknown"
    }
  ],
  "edges": [
    {
      "src": "send",
      "dst": "receive",
      "status": "verified",
      "source": "L1",
      "version": "2.0",
      "line": "2"
    },
    {
      "src": "receive",
      "dst": "posting",
      "status": "mismatch",
      "source": "D1",
      "version": "2.1",
      "line": "2"
    }
  ],
  "attempts": [
    {
      "tactic": "search-code",
      "result": "failed"
    }
  ]
}
```

UTF-8で保存し、次を実行します。`INVALID` が出たら、表示された理由と上の見本を確認します。

```sh
python -B run.py run case-trace .work/case-trace.json
```

## 3　結果をどう使うか

文言からメッセージID、定数、返却箇所、条件、参照元の列へ逆引きする。同じ番号を返す別経路も列挙する。

戻り値変換と例外の共通処理も確認する。資料から追えない動的呼出は未確認とする。

**仕上げるもの**　根拠行付きの経路、成立条件、反例、次に見る箇所。確認済みの事実と仮説を分け、資料IDと行番号または項目名を添える。次に確認することを一つに絞って先に書く。

**独立した照合方法**　表示文言から逆引きした各分岐に対し、判定直前の値を使って条件成立と不成立の両方を手計算し、同じ戻り値になる経路を照合する。

**保留と再開**　判定値の変換順が不明なら保守担当に元値と分岐行を示し、変換規則と呼出順の確認後に経路を絞る。

- **関連する仕事**　[「古い対処法が現行でも使えるか知りたい」の流れ](../docs/routes.md)に進む場合に限り、次を確認します。資料ID、稼働版、判定分岐、再送済みかを渡す。

[次の仕事へつなぐ](../docs/routes.md) ｜ [途中で保存して再開する](../docs/harness.md)
