# NotionとAsanaの連携

[共通指示](../../AGENTS.md)を適用する。このフォルダーでは次の判断を追加する。

## 着手時の確認

- 元のID、転記先の閲覧範囲、差分を確認する。連携先への登録、更新、通知は行わない。
- 判断に関係する項目を確認する。対象は両サービスの参照ID、取得日、公開範囲、対応表。
- 確認できない値は仮定で埋めず、不足が結論に与える影響を限定する。無関係な入力は求めない。

## 調査と判断
元IDと版を突き合わせ、作成候補・差分・重複・保留を分ける。
同じ入力を再度受けた場合に同一案件を再作成しないか確認する。
判断保留の条件は次のとおり。転記先に新しい閲覧者を含む、または閲覧範囲が不明、対応IDが複数あり対象を区別できない、通知範囲が不明。根拠のある範囲を示し、再開に必要な情報を尋ねる。

## 手順を選ぶ

該当するリンク先だけを読む。別の業務に引き渡すときは元のIDと未解決事項を残す。

|目的|手順|失敗を見抜く問い|
|---|---|---|
|Notion議事録をAsanaタスク案にする|[collaboration-meeting-to-asana](../../.agents/skills/collaboration-meeting-to-asana/SKILL.md)|提案までタスクにしていないか|
|Asana実績をNotion週報にする|[collaboration-weekly-to-notion](../../.agents/skills/collaboration-weekly-to-notion/SKILL.md)|個別タスク完了を案件完了と誤認していないか|
|Notion要件をAsana作業へ展開する|[collaboration-spec-to-asana](../../.agents/skills/collaboration-spec-to-asana/SKILL.md)|試験タスクが要求にひも付くか|
|Asana障害記録をNotion記事にする|[collaboration-incident-to-notion](../../.agents/skills/collaboration-incident-to-notion/SKILL.md)|復旧で調査を終了扱いしていないか|

## 検証と引渡し

- 成果物に必要な項目は、転記前後の対応表、未解決差分、確認者。対象外は理由を添えて除く。
- 元資料と独立に照合できる箇所を示し、試験結果が提示されていなければ未実施とする。
- 上の問いに答えられない箇所は、確認先と必要な証拠を[引継ぎ票](../../templates/handoff.md)に残す。

複数の工程を扱うときは[業務別のつなぎ方](../../docs/routes.md)で該当する流れだけを選ぶ。前提が変わったら依存する成果の確認をやり直す。確認待ちの枝と独立に進められる枝を区別する。
