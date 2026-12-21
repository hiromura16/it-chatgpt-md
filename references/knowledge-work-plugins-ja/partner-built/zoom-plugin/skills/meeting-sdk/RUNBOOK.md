# 会議SDK 5分プリフライトのランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/RUNBOOK.md`

# 会議SDK 5分プリフライトのランブック

ディープデバッグの前に使用します。高周波会議SDKの不具合を迅速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) 統合モードの確認

- Webクライアントビュー(CDN/global `ZoomMtg` )またはWebコンポーネントビュー(npm `ZoomMtgEmbedded` )。
- モード間で API を混入しないでください。

## 2) 署名パスの確認

- SDK Secret で署名サーバー側を生成します。
- ブラウザコードでSDKシークレットを露出しないでください。
- 署名付きペイロードマッチの参加リクエストで`meetingNumber`と`role`を確認します。

## 3) 確認の入るペイロードHygiene

- 有効な値だけを渡して下さい;未定義任意分野を避けて下さい。
- 会議番号が数字文字列として正規化されていることを確認します。
- レンダリングの問題が現れる場合、より安全なデフォルトビュー設定でテストします。

## 4) ブラウザの確認 + セキュリティのプレハブ

- 高度なメディア機能を使用する場合は、必要に応じてクロスオリジン絶縁設定(COOP/COEP)を検証します。
- ZoomUIレイアウトを破るグローバルCSSのリセットを回避します。
- ミーティングコンテナを非表示にしないページオーバーレイ/z-index が確実に確認できます。

## 5) ルーティングとベースパスの確認

- 署名エンドポイントは、フロントエンド(サメ起源プロキシ推奨)から到達可能でなければなりません。
- サブパスの展開では、フェッチ URL とリバースプロキシのリライトを確認します。

## 6) 速い調査

- 署名エンドポイントは、非空記号でJSONを返します。
- コールのリターンアクション可能なSDKエラー(一般的な404 HTMLではなく)に参加してください。
- ブラウザコンソールには、明らかに混在コンテンツ/CORSブロックはありません。

### コピー/ペースト検証コマンド

``````text
# 1) 署名エンドポイントがJSONに対応していることを確認します
curl -sS -i "$MEETING_SDK_BASE_URL/api/signature"

# 2) アプリページが到達可能で、HTMLを返す
curl -sS -i "$MEETING_SDK_BASE_URL"
``````

期待:エンドポイントは、有効なJSON/HTML(一般的な404/502ページではなく)を返す。

## 7) 速い決定の木

- **ブラック/ブランク UI** -> CSS/z-index、モードの不一致、およびペイロードフィールド衛生をチェックします。
- **すぐに失敗する** -> 署名付きペイロードの不一致または期限切れの署名
- **断続的な負荷問題** -> 外部遮断またはブラウザ拡張機能

## 8) SDK の選択のガードレール

- ミーティング体験を埋め込む際のミーティングSDKを利用します。
- 完全なカスタムビデオUXを作成するときにビデオSDKを使用します。

## 9) 間違ったパスの探知器(SDK 対 REST)

- SDK の呼び出しではなく、実装が `join_url` リンクを生成している場合は、REST パス上にいます。
- コードが`GET/POST /v2/meetings`に依存しているが、ユーザーがアプリ内課金UXに尋ねた場合は、間違ったパスになります。
- ミーティングSDK MVPでは、署名エンドポイント+フロントエンド`ZoomMtg`/ `ZoomMtgEmbedded`参加が必要です。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK 5-Minute Preflight Runbook

Use this before deep debugging. It catches high-frequency Meeting SDK failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Integration Mode

- Web Client View (CDN/global `ZoomMtg`) or Web Component View (npm `ZoomMtgEmbedded`).
- Do not mix APIs between modes.

## 2) Confirm Signature Path

- Generate signature server-side with SDK Secret.
- Never expose SDK Secret in browser code.
- Confirm `meetingNumber` and `role` in signature payload match join request.

## 3) Confirm Join Payload Hygiene

- Pass only valid values; avoid undefined optional fields.
- Ensure meeting number is normalized as digits string.
- If rendering issues appear, test with safer default view settings.

## 4) Confirm Browser + Security Prereqs

- If using advanced media features, validate cross-origin isolation setup (COOP/COEP) when required.
- Avoid global CSS resets that break Zoom UI layouts.
- Ensure page overlays/z-index do not hide meeting container.

## 5) Confirm Routing and Base Path

- Signature endpoint must be reachable from frontend (same origin proxy recommended).
- In subpath deployments, verify fetch URLs and reverse proxy rewrites.

## 6) Quick Probes

- Signature endpoint returns JSON with non-empty signature.
- Join call returns actionable SDK errors (not generic 404 HTML).
- Browser console has no obvious mixed-content/CORS blocks.

### Copy/Paste Validation Commands

```bash
# 1) Verify signature endpoint responds with JSON
curl -sS -i "$MEETING_SDK_BASE_URL/api/signature"

# 2) Verify app page is reachable and returns HTML
curl -sS -i "$MEETING_SDK_BASE_URL"
```

Expected: endpoints return valid JSON/HTML (not generic 404/502 pages).

## 7) Fast Decision Tree

- **Black/blank UI** -> check CSS/z-index, mode mismatch, and payload field hygiene.
- **Join fails quickly** -> signature payload mismatch or expired signature.
- **Intermittent load issues** -> cross-origin isolation or browser extension interference.

## 8) SDK Selection Guardrail

- Use Meeting SDK when embedding Zoom meeting experiences.
- Use Video SDK when building fully custom video UX.

## 9) Wrong-Path Detector (SDK vs REST)

- If implementation is producing `join_url` links instead of SDK join calls, you are on REST path.
- If code depends on `GET/POST /v2/meetings` but user asked for embedded in-app join UX, you are on wrong path.
- For Meeting SDK MVP, require: signature endpoint + frontend `ZoomMtg`/`ZoomMtgEmbedded` join.
````

</details>
