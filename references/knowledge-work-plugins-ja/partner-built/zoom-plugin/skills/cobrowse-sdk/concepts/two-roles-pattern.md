# 2つのロールパターン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/two-roles-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/concepts/two-roles-pattern.md`

# 2つのロールパターン

Zoomレンズのコブラウスは2つの役割を使用します:

- `role_type=1` : 顧客セッション
- `role_type=2` : エージェントセッション

各ロールにJWTを分けて、サーバー上でトークン生成を保ちましょう。

## 通常は作成されるもの

ほとんどの実装では、次のオブジェクトを順番に作成します。

1. **顧客セッション記録** (サーバー側)
   - `session_id`
   - 生成されたPIN
   - ステータス( `active` / `revoked` )
   - タイムスタンプ
2. **顧客トークン** (`role_type=1`)
   - 顧客ブラウザ SDK で利用して、セッションの開始/共有
3. **エージェントトークン** (`role_type=2`)
   - PIN 検証後に作成
   - エージェントデスク iframe またはカスタムエージェント UI をロードするために使用

## 真実のPIN源

練習では、エージェントに手渡すPINは、顧客SDKイベントで発信する値です。

- `session.on("pincode_updated", ...)`

ユーザ・フェーシングフローのプレスタートバックエンドレコードからプレースホルダー/プロビジョンPIN値に依存しないでください。
UI(例:「サポートPIN」)で1つのラベルをつけ、エージェントリンクの同じ値を再使用してください。

## 推奨エンドポイントスプリット

- `POST /api/customer/start` -> セッション+顧客トークン+PINを作成する
- `POST /api/agent/connect` -> PIN + 発行エージェントトークンの検証
- `POST /api/session/revoke` -> セッション終了
- `GET /api/session/list` -> 運用可視性

参照:
- [スタート](../get-started.md)
- [認可(公式)](../references/authorization-official.md)

---

<details>
<summary>原文を開く</summary>

````text
# Two Roles Pattern

Zoom Cobrowse uses two roles:

- `role_type=1`: customer session
- `role_type=2`: agent session

Use separate JWTs for each role and keep token generation on the server.

## What Is Usually Created

In most real implementations, you create these objects in order:

1. **Customer session record** (server-side)
   - `session_id`
   - generated PIN
   - status (`active`/`revoked`)
   - expiry timestamp
2. **Customer token** (`role_type=1`)
   - used by customer browser SDK to start/share session
3. **Agent token** (`role_type=2`)
   - created after PIN validation
   - used to load agent desk iframe or custom agent UI

## PIN Source of Truth

In practice, the PIN you should hand to agents is the value emitted by customer SDK event:

- `session.on("pincode_updated", ...)`

Do not rely on placeholder/provisional PIN values from pre-start backend records for user-facing flows.
Always show one clearly labeled PIN in UI (for example, "Support PIN") and reuse that same value in agent links.

## Recommended Endpoint Split

- `POST /api/customer/start` -> create session + customer token + PIN
- `POST /api/agent/connect` -> validate PIN + issue agent token
- `POST /api/session/revoke` -> end session
- `GET /api/session/list` -> operational visibility

See:
- [Get Started](../get-started.md)
- [Authorization (official)](../references/authorization-official.md)
````

</details>
