# 会議SDK署名の Playbook

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/references/signature-playbook.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/references/signature-playbook.md`

## 定義情報

タイトル:「SDK署名の Playbook をミーティングする」


# 会議SDK署名の Playbook

ほとんどの「結合失敗」の問題は、署名された生成や不一致した入力に減少します。

## ルールのルール

1. **署名サーバー側だけを生成** . SDK Secretをブラウザ/アプリに発送しないでください。
2. `meetingNumber` 数字のみでなければなりません。
3. `role` 何をしているかにマッチしなければなりません。
   - `0`=参加者として参加
   - `1` = ホストとして起動する
4. 保存する `iat/exp` 時計のスキュー(サーバー時間の問題)の合理的かつアカウント。

## 必要なペイロードフィールド(共通パターン)

フィールドは、以下のようなフィールドが表示されます。

- `sdkKey`
- `mn`(会議番号)
- `role`
- `iat`, `exp`, `tokenExp`

開発者がREST API OAuthトークンやMarketplace JWTアプリ型トークンで混合する場合、停止および明確化します。これらは **なし** Meeting SDK 署名です。

## 一般的な故障モード

- **無効な署名**:
  - 間違った秘密
  - 間違った `mn` フォーマット
  - 有効期限 `exp/tokenExp`
  - role=1 の署名を生成しますが、参加 (またはその逆)
- **4003 Invalidの変数**(Web「スタート」のフローに共通):
  - 役割の不一致か不足しているホストの条件(ホストの開始の流れのための多くの場合ZAKを必要とします)
- **ローカルでではなく、プロットで動作します**:
  - 異なる env vars/secret
  - prod サーバークロックスキュー

## Webスペクティフィック・ゴッチャ: `passWord`

Web Client View( `ZoomMtg.join`) では、キーは `passWord` (キャピタールW) です。会議がパスコードを持っている場合、欠落/名前が付けられている場合は、auth のトラブルのように見える方法で参加できません。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Meeting SDK Signature Playbook"
---

# Meeting SDK Signature Playbook

Most “join failed” issues reduce to signature generation or mismatched inputs.

## Rules

1. **Generate signatures server-side only**. Never ship the SDK Secret to the browser/app.
2. `meetingNumber` must be digits only.
3. `role` must match what you are doing:
   - `0` = join as attendee
   - `1` = start as host
4. Keep `iat/exp` reasonable and account for clock skew (server time matters).

## Required Payload Fields (Common Pattern)

You’ll typically see fields like:

- `sdkKey`
- `mn` (meeting number)
- `role`
- `iat`, `exp`, `tokenExp`

If the developer is mixing in REST API OAuth tokens or Marketplace JWT app-type tokens, stop and clarify: those are **not** Meeting SDK signatures.

## Common Failure Modes

- **Invalid signature**:
  - wrong secret
  - wrong `mn` format
  - expired `exp/tokenExp`
  - generating signature for role=1 but joining (or vice versa)
- **4003 Invalid Parameter** (common on Web “start” flows):
  - role mismatch or missing host requirements (often needs ZAK for host start flows)
- **Works locally but not in prod**:
  - different env vars/secret
  - prod server clock skew

## Web-Specific Gotcha: `passWord`

On Web Client View (`ZoomMtg.join`) the key is `passWord` (capital W). If the meeting has a passcode and it’s missing/misnamed, join fails in a way that looks like auth trouble.

````

</details>
