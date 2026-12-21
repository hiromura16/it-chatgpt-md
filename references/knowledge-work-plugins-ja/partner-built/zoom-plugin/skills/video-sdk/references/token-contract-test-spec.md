# ビデオSDKトークン契約試験仕様

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/token-contract-test-spec.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/token-contract-test-spec.md`

# ビデオSDKトークン契約試験仕様

## 目的

Android、iOS、macOS、Unity クライアントが使用するバックエンドトークン契約と検証シーケンスを定義します。

## 契約入力

| 項目 | 必須 | 説明 |
| --- | --- | --- |
| `sessionName` | はい | セッション/トピック識別子が参加に使用されます |
| `userName` | はい | セッションの名称を表示 |
| `roleType` | 任意 | トークンクレームにおけるロール/パーミッションの形成 |
| `expirationSeconds` | 任意 | トークンTTLはポリシーウィンドウ内でオーバーライド |

## 受託出力

| 項目 | 必須 | 説明 |
| --- | --- | --- |
| `token` | はい | ショートライブビデオSDK JWT |
| `expiresAt` | はい | 絶対的な有効期限のタイムスタンプ |
| `sessionName` | はい | セッション ID の結合 |

## 必須のバックエンドアサーション

1. 署名はサーバーの設定から`ZOOM_VIDEO_SDK_KEY` + `ZOOM_VIDEO_SDK_SECRET`を使用します。
2. トークンTTLは、短期的にも政策対応のもの。
3. 回答は秘密の資料を露出しません。
4. 無効な入力は構造化された4xx間違いのペイロードを戻します。

## クライアント側煙テスト(全プラットフォーム)

1. 同じ `sessionName` パターンとユニークな `userName` でトークンをリクエストする。
2. 返されたトークンを使用してセッションに参加します。
3. 成功コールバック/イベントに参加することを確認します。
4. ローカルメディアを起動し、参加者のステートイベントを検証します。
5. セッションを離れ、クリーンアップコールバック/イベントを確認。

## 故障診断

- `join failed/auth` 一つのプラットフォームのみ:
  - クレームペイロード処理とSDKバージョンの違いを比較します。
- `token expired` 即刻:
  - サーバクロックのドリフトとTTLの設定をチェックします。
- `works native, fails Unity`:
  - 検証する wrapper は、このバージョンの同じ参加/トークンの期待をサポートしています。

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK Token Contract Test Spec

## Purpose

Define one backend token contract and validation sequence used by Android, iOS, macOS, and Unity clients.

## Contract inputs

| Field | Required | Description |
| --- | --- | --- |
| `sessionName` | Yes | Session/topic identifier used for join |
| `userName` | Yes | Display name in session |
| `roleType` | Optional | Role/permission shaping in token claims |
| `expirationSeconds` | Optional | Token TTL override within policy window |

## Contract output

| Field | Required | Description |
| --- | --- | --- |
| `token` | Yes | Short-lived Video SDK JWT |
| `expiresAt` | Yes | Absolute expiration timestamp |
| `sessionName` | Yes | Echoed join session identifier |

## Required backend assertions

1. Signing uses `ZOOM_VIDEO_SDK_KEY` + `ZOOM_VIDEO_SDK_SECRET` from server config.
2. Token TTL is short-lived and policy-compliant.
3. Response does not expose secret material.
4. Invalid input returns structured 4xx error payload.

## Client-side smoke test (all platforms)

1. Request token with same `sessionName` pattern and unique `userName`.
2. Join session using returned token.
3. Confirm join success callback/event.
4. Start local media and verify participant state event.
5. Leave session and verify cleanup callback/event.

## Failure diagnostics

- `join failed/auth` on one platform only:
  - compare claim payload handling and SDK version differences.
- `token expired` immediately:
  - check server clock drift and TTL config.
- `works native, fails Unity`:
  - validate wrapper supports same join/token expectation for this version.
````

</details>
