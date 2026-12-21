# 眉毛5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/RUNBOOK.md`

# 眉毛5分プレライトランブック

ディープデバッグの前にこれを使用してください。 これは、最もよくあるコブラウズの失敗を迅速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) 2 ロール モデルを確認して下さい

- 顧客ロール( `role_type=1`)はセッションを開始します。
- エージェントロール (1 `role_type=2`) セッションに参加します。

デモが一般的なロールのみを持っている場合、壊れた参加行動を期待してください。

## 2) 真実のPINの源を確かめて下さい

- 顧客SDKイベント`pincode_updated`はユーザーのみでピンをフェーシングする。
- エージェントは、同じPINで参加しなければなりません。
- バックエンドレコードからプロビジョナル/デバッグPIN値を表示しないでください。

誤った場合の一般的な症状: `Pincode is not found` / エラー `30308` .

## 3) JWT のクレームの確認

- バックエンドのみでJWTに署名します。
- 要求されたクレーム名を正確に含める(例) `user_id` 、習慣のエイリアスではないです)。
- SDK トークンコンテキストで SDK キーを使用する。SDK シークレットサーバー側をキーにしておく。

クレーム名が間違っている場合は、セッションロジックの前にトークンを却下します。

## 4) セッション注文の確認

推奨シーケンス:
1. 顧客JWTを取得し、セッションを開始します。
2. PINは顧客側(`pincode_updated`)で生成されます。
3. エージェントはエージェントJWTを取得し、そのPINと結合します。

顧客セッションがアクティブにされる前にエージェントフローを始動すると、参加失敗が生じることが多い。

## 5) 配分パターンを確認して下さい

- CDNパス:顧客SDK +Zoomホストエージェントデスクiframe.
- npmを使う方法では個別に連携を実装できます。独自にPINを制御するにはBYOPモードが必要です。

BYOP の期待を使わずに npm エージェントの統合を使用する場合、フローの不一致が起こります。

## 6) ブラウザとセキュリティの制約の確認

- HTTPS は必須 (ループバック/ローカル dev を除く)。
- CSP/CORS はZoomドメインを許可しなければなりません。
- サードパーティのクッキー/プライバシー設定は、再接続動作に影響を与える可能性があります。

API/session チェックが失敗するまで、拡張子/adblock 警告を root 原因として扱うことはありません。

## 7) クイックチェック(バックエンド+UI)

- バックエンド設定エンドポイントは、期待されるクレデンシャルフラグを返します。
- SDKイベントから1つのサポートPINを1つ表示します。
- エージェントページでは、同じサポートPINを使用し、アクション可能なレスポンス(ジェネリック404ではありません)を返します。

### コピー/ペースト検証コマンド

``````text
curl -sS -i "$COBROWSE_BASE_URL/customer"
curl -sS -i "$COBROWSE_BASE_URL/agent"
curl -sS -i "$COBROWSE_BASE_URL/api/config"
``````

期待:顧客/エージェントページ読み込みと設定エンドポイントは、有効なJSONフラグを返します。

## 8)速い決定の木

- **無効トークン** -> JWT のクレーム名と署名シークレットをチェックします。
- **エージェントはPINが見つからない場合** -> 間違ったPINソースまたは間違ったセッション注文。
- **セッションはリフレッシュをドロップ** -> 再接続ウィンドウとブラウザのプライバシー/クッキーをチェックします。
- **ローカルで機能し、プロードを失敗します** -> HTTPS、CSP/CORS、逆プロキシのパスを確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Cobrowse 5-Minute Preflight Runbook

Use this before deep debugging. It catches the most common Cobrowse failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Two-Role Model

- Customer role (`role_type=1`) starts session.
- Agent role (`role_type=2`) joins session.

If your demo only has one generic role, expect broken join behavior.

## 2) Confirm PIN Source of Truth

- Use customer SDK event `pincode_updated` as the only user-facing PIN.
- Agent must join with that same PIN.
- Do not show provisional/debug PIN values from backend records.

Common symptom if wrong: `Pincode is not found` / error `30308`.

## 3) Confirm JWT Claims

- Sign JWT on backend only.
- Include required claim names exactly (for example `user_id`, not custom aliases).
- Use SDK Key for SDK token context; keep SDK Secret server-side.

If claim names are wrong, token is rejected before session logic.

## 4) Confirm Session Order

Recommended sequence:
1. Customer gets customer JWT and starts session.
2. PIN is generated on customer side (`pincode_updated`).
3. Agent gets agent JWT and joins with that PIN.

Starting agent flow before customer session is active often causes join failures.

## 5) Confirm Distribution Pattern

- CDN path: customer SDK + Zoom-hosted agent desk iframe.
- npm path: custom integration (BYOP mode required for custom PIN control).

If using npm agent integration without BYOP expectations, flow mismatches happen.

## 6) Confirm Browser and Security Constraints

- HTTPS required (except loopback/local dev).
- CSP/CORS must allow Zoom domains.
- Third-party cookie/privacy settings can affect reconnect behavior.

Do not treat extension/adblock warnings as root cause until API/session checks fail.

## 7) Quick Checks (Backend + UI)

- Backend config endpoint returns expected credential flags.
- Customer page shows a single Support PIN from SDK event.
- Agent page join uses same Support PIN and returns actionable response (not generic 404).

### Copy/Paste Validation Commands

```bash
curl -sS -i "$COBROWSE_BASE_URL/customer"
curl -sS -i "$COBROWSE_BASE_URL/agent"
curl -sS -i "$COBROWSE_BASE_URL/api/config"
```

Expected: customer/agent pages load and config endpoint returns valid JSON flags.

## 8) Fast Decision Tree

- **Invalid token** -> check JWT claim names and signing secret.
- **Agent cannot find PIN** -> wrong PIN source or wrong session order.
- **Session drops on refresh** -> check reconnection window and browser privacy/cookies.
- **Works locally, fails prod** -> check HTTPS, CSP/CORS, reverse proxy pathing.
````

</details>
