# リベットのサンプル検証とドリフト観察

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/references/samples-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/references/samples-validation.md`

# リベットのサンプル検証とドリフト観察

検証済みのソース:
- `zoom/rivet-javascript-sample`
- `zoom/isv-rivet-starter`
- `zoom/Rivet-Server-Sample`
- `zoom/rivet-javascript`

## ライフサイクルパターンの確認

- モジュールクライアントは、auth +受信機オプションでインスタンス化されます。
- 起動前後のハンドルは登録されます。
- `client.start()` ブートストラップ受信機/サーバー.
- 複数のモジュールのサンプルはモジュールごとの独特な港を使用します。
- `/zoom/events` エンドポイントのサフィックスは、webhook コールバックに必要です。

## 建築パターンの確認

- リベットはオーケストレーションレイヤーとして機能します。
- API 操作用の型エンドポイントラッパー。
- イベントのWebhookコンシューマーメソッド。
- クライアントのライフサイクルに埋め込まれた OAuth ヘルパー動作。

## スキルに活用できる追加

- マルチモジュールポートの分離とWebhookエンドポイントマッピング。
- モジュールによるパターンの分散
- ngrokとOAuthのインストール用のサンプル生成された操作済み帳票。

## 矛盾と漂流ノート

- 一部のdocs/samplesは、現在のドキュメントが更新されたルーティングを使用する可能性がある間に、古いTeamチャットのdocパス(`team-chat-apps`)を参照しています。
- env変数名付けは、リポジトリ(`StS_*`、`WEBHOOK_SECRET_TOKEN`)に一貫性がない。このスキルは、名前を`environment-variables.md`で標準化します。
- 一部のサンプル README コマンドは、モジュールの受信機が実際に使用しているかもしれない間 1 つのポートを暗黙的に意味します `base+1` または各モジュールの港。
- ユーザー OAuth の動作は、受信機の選択に依存します。 `AwsLambdaReceiver` 制限は明示的に処理する必要があります。

## おすすめ商品

- ローカルの互換性テーブルをキープ: `rivet_version` x `modules_used` x `auth_flows` x `receiver_type` .
- 真実の厳密なソースではなく、パターンとしてサンプルを再利用します。
- 各リリース前にTypeDocとchangelogを再確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Sample Validation and Observed Drift

Validated sources:
- `zoom/rivet-javascript-sample`
- `zoom/isv-rivet-starter`
- `zoom/Rivet-Server-Sample`
- `zoom/rivet-javascript`

## Lifecycle Patterns Confirmed

- Module clients are instantiated with auth + receiver options.
- Handlers are registered before or near startup.
- `client.start()` bootstraps receiver/server.
- Multi-module samples use unique ports per module.
- `/zoom/events` endpoint suffix is required for webhook callbacks.

## Architecture Patterns Confirmed

- Rivet acts as an orchestration layer:
- Typed endpoint wrappers for API operations.
- Webhook consumer methods for events.
- OAuth helper behavior embedded in client lifecycle.

## Useful Additions Incorporated into Skill

- Multi-module port segregation and webhook endpoint mapping.
- Distinct auth patterns by module.
- Sample-derived operational gotchas for ngrok and OAuth install.

## Contradictions and Drift Notes

- Some docs/samples reference older Team Chat doc paths (`team-chat-apps`) while current docs may use updated routing.
- Sample env variable naming is inconsistent across repos (`StS_*`, `WEBHOOK_SECRET_TOKEN`, per-module keys). This skill standardizes names in `environment-variables.md`.
- Some sample README commands imply one port while module receivers may actually use `base+1` or per-module ports.
- User OAuth behavior depends on receiver choice; `AwsLambdaReceiver` limitations must be handled explicitly.

## Recommendations

- Keep a local compatibility table: `rivet_version` x `modules_used` x `auth_flows` x `receiver_type`.
- Treat sample repos as patterns, not strict source of truth.
- Re-check TypeDoc and changelog before each release.
````

</details>
