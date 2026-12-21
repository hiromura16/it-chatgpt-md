# ビデオSDK 5分プリライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/RUNBOOK.md`

# ビデオSDK 5分プリライトランブック

ディープデバッグの前に使用します。最も一般的なビデオSDKの故障が高速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) 商品の選択を確認

- ビデオSDKは、カスタムビデオ体験(Zoom Meeting UIではありません)の対象となります。
- ネイティブZoom会議UIの動作を期待している場合は、代わりにミーティングSDKを使用してください。

## 2) ライフサイクルの順序を確認して下さい

必須注文:
1. `createClient()`
2. `init()`
3. `join()`
4. `getMediaStream()`
5. `startAudio()` / `startVideo()`

`join()` 前のストリーム API を呼び出すと、サイレント障害が発生します。

## 3)トークン生成の確認

- サーバ側で生成するJWTは、サーバー側の生成を行なう必要があります。
- 検証 `app_key` , `role_type` , `tpc` , `iat` , `exp` の請求.
- トピック( `tpc`)が、クライアントが参加する内容にマッチするようにします。

## 4) レンダリングパターンを確認して下さい

- 参加者のビデオにイベント駆動の添付/剥離フローを使用する。
- ユーザの参加/リーブとピアのビデオの状態の変更を処理します。
- リモートビデオ自動レンダリングを想定しないでください。

## 5) 配達方法の確認

- npm vs CDN globals differ (`ZoomVideo` vs `WebVideoSDK.default`).
- CDN/module の設定では、SDK ロードレースの条件をガードします。

## 6) 速い調査

- 署名エンドポイントは有効なJWTペイロードを返します。
- 同じ`topic`で2人のユーザーに対して成功を収める
- 音声/ビデオの開始は、リターン成功を呼び出します。
- ブラウザログは、混合コンテンツ/CORSブロックを表示しません。

### コピー/ペースト検証コマンド

``````text
# 1) 署名/トークンエンドポイントの応答を確認します
curl -sS -i "$VIDEO_SDK_BASE_URL/api/signature"

# 2) 確認画面が届きます
curl -sS -i "$VIDEO_SDK_BASE_URL"
``````

期待:アプリのルートからトークンエンドポイントとHTMLからJSONが期待できます。

## 7) 速い決定の木

- **メディアストリームなし** -> ライフサイクルの注文確認 ( `getMediaStream` 以降 `join` )
- **ローカル映像作品のみ** -> 欠如イベント主導リモートアタッチフロー。
- **auth エラーに参加** -> JWT は、不一致または期限切れのトークンを主張します。

## 8) SDK の選択のガードレール

- 設計するカスタムビデオセッションにビデオSDKを使用します。
- ミーティングSDKを使用して、Zoom-nativeミーティング体験の埋め込みを行います。

## 9) 間違ったパスの探知器(SDK 対 REST/Meeting SDK)

- 実装が`meetingNumber`を要求するか、`join_url`を使用する場合は、ビデオSDKフローでは使用していません。
- 実装が参加フローの`/v2/meetings`でリソースを作成する場合、REST/Meetingパスです。
- ビデオSDK MVPの場合、ビデオSDK JWT + `client.join(topic, ...)` + メディアストリームのライフサイクルが必要です。

---

<details>
<summary>原文を開く</summary>

````text
# Video SDK 5-Minute Preflight Runbook

Use this before deep debugging. It catches the most common Video SDK failures fast.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Product Choice

- Video SDK is for custom video experiences (not Zoom Meeting UI).
- If you expect native Zoom meeting UI behavior, use Meeting SDK instead.

## 2) Confirm Lifecycle Order

Required order:
1. `createClient()`
2. `init()`
3. `join()`
4. `getMediaStream()`
5. `startAudio()` / `startVideo()`

Calling stream APIs before `join()` causes silent failures.

## 3) Confirm Token Generation

- JWT must be generated server-side.
- Validate `app_key`, `role_type`, `tpc`, `iat`, `exp` claims.
- Ensure topic (`tpc`) matches what clients join with.

## 4) Confirm Rendering Pattern

- Use event-driven attach/detach flow for participant video.
- Handle user join/leave and peer video state changes.
- Do not assume remote video auto-renders.

## 5) Confirm Delivery Method

- npm vs CDN globals differ (`ZoomVideo` vs `WebVideoSDK.default`).
- In CDN/module setups, guard for SDK-load race conditions.

## 6) Quick Probes

- Signature endpoint returns valid JWT payload.
- Join succeeds for two users on same `topic`.
- Audio/video start calls return success.
- Browser logs show no mixed-content/CORS blocking.

### Copy/Paste Validation Commands

```bash
# 1) Verify signature/token endpoint responds
curl -sS -i "$VIDEO_SDK_BASE_URL/api/signature"

# 2) Verify app page is reachable
curl -sS -i "$VIDEO_SDK_BASE_URL"
```

Expected: JSON from token endpoint and HTML from app route.

## 7) Fast Decision Tree

- **No media stream** -> check lifecycle order (`getMediaStream` after `join`).
- **Only local video works** -> missing event-driven remote attach flow.
- **Join auth errors** -> JWT claims mismatch or expired token.

## 8) SDK Selection Guardrail

- Use Video SDK for custom video sessions you design.
- Use Meeting SDK for Zoom-native meeting experience embedding.

## 9) Wrong-Path Detector (SDK vs REST/Meeting SDK)

- If implementation asks for `meetingNumber` or uses `join_url`, you are not in Video SDK flow.
- If implementation creates resources via `/v2/meetings` for join flow, you are on REST/Meeting path.
- For Video SDK MVP, require: Video SDK JWT + `client.join(topic, ...)` + media stream lifecycle.
````

</details>
