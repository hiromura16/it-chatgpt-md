# チームチャット5分プレッライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/RUNBOOK.md`

# チームチャット5分プレッライトランブック

ディープデバッグの前にこれを使用してください。最も一般的なチームチャットの失敗を高速にキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) 統合タイプを確認

- ユーザータイプ(Team Chat API): ユーザ OAuth + `/v2/chat/users/...`
- ボットタイプ(チャットボット API):クライアントの資格 + `/v2/im/chat/messages`

間違っていると、他のすべてが失敗します。

## 2) OAuthエンドポイントの確認

- URL の承認: `https://zoom.us/oauth/authorize`
- トークン URL: `https://zoom.us/oauth/token`

トークンリクエストがヒットした場合 `/oauth/token` 404/HTML を期待します。

## 3) 操業時間 Env のローディングを確認して下さい

認証がモードで分割されている場合は、サーバーが実行時に実際のファイルをロードすることを確認します。

- `project/team-chat-api/.env`
- `project/chatbot-api/.env`

根本を想定しない`.env`は十分です。

## 4) App のルート + 逆プロキシを確認します

- 現在のデモページ:
  - `/team-chat/user-demo`
  - `/team-chat/bot-demo`
- API パスは解決すべき: `/team-chat/api/*`

ブラウザが古いルート( `/api/channel/*`)を呼び出し、404を取得した場合は、フロントエンドの更新または互換性のルートを維持する。

## 5) カールプローブを実行

ブラウザデバッグの前にバックエンドプローブを使用します。

``````text
TEAM_CHAT_BASE_URL="http://YOUR_HOST:YOUR_PORT"

curl -sS "$TEAM_CHAT_BASE_URL/team-chat/api/config"
curl -sS -i "$TEAM_CHAT_BASE_URL/team-chat/api/bot/token"
curl -sS -i "$TEAM_CHAT_BASE_URL/team-chat/api/channel/list"
``````

期待される:
- `api/config` 設定したフラグを、必要なフラグに表示します。
- `api/bot/token` JSON (200 または actionable 4xx) を返す必要があります。HTML 404 ページは決してありません。
- `api/channel/list` 検証エラーやデータを返す、一般的な404ではなく。

## 6) ブラウザ固有の現実チェック

`ERR_BLOCKED_BY_CLIENT` 普通の手段 extension/adblock/privacy フィルター干渉。

- Incognitoでテストします。
- ホストのブロックを一時的に無効にします。
- 最初にカールで検証します。

## 7) ユーザー OAuth コールバックフロー (アプリ内)

ユーザーデモの場合、手動コピー/ペーストフローを避けます。

1. UIボタンは、URL生成をバックエンドにトリガーします。 `state` .
2. ブラウザは、Zoom同意ページにリダイレクトします。
3. `state` と `code` のサーバー側をコールバックで検証します。
4. UIが期待する場所(session/db/localのストレージをデモ用に保存)トークンが格納されます。
5. ユーザデモへリダイレクトします。

コールバックが返されたがトークンが不足している場合には、 `state` 検証と永続パスに焦点を合わせます。

## 8)速い決定の木

- **ボットトークンの404** -> トークンURL( `/oauth/token`)をチェックし、プロキシパスを確認します。
- **すべてのチャネル API 404** -> ルートの不一致(旧UIと新しいバックエンドのルート)。
- **OAuth が機能するが、失敗を送信します** -> 誤ったスコープまたはアプリタイプミスマッチ。
- **ブラウザでカールが失敗する** → ブロックされたクライアント/キャッシュされた古いJS。

---

<details>
<summary>原文を開く</summary>

````text
# Team Chat 5-Minute Preflight Runbook

Use this before deep debugging. It catches the most common Team Chat failures fast.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Integration Type

- User type (Team Chat API): user OAuth + `/v2/chat/users/...`
- Bot type (Chatbot API): client credentials + `/v2/im/chat/messages`

If this is wrong, everything else will fail.

## 2) Confirm OAuth Endpoints

- Authorize URL: `https://zoom.us/oauth/authorize`
- Token URL: `https://zoom.us/oauth/token`

If token requests hit `/oauth/token`, expect 404/HTML.

## 3) Confirm Runtime Env Loading

If credentials are split by mode, verify your server loads the actual files at runtime:

- `project/team-chat-api/.env`
- `project/chatbot-api/.env`

Do not assume root `.env` is enough.

## 4) Confirm App Routes + Reverse Proxy

- Current demo pages:
  - `/team-chat/user-demo`
  - `/team-chat/bot-demo`
- API path should resolve: `/team-chat/api/*`

If browser calls old routes (`/api/channel/*`) and gets 404, either update frontend or keep compatibility routes.

## 5) Run Curl Probes

Use backend probes before browser debugging.

```bash
TEAM_CHAT_BASE_URL="http://YOUR_HOST:YOUR_PORT"

curl -sS "$TEAM_CHAT_BASE_URL/team-chat/api/config"
curl -sS -i "$TEAM_CHAT_BASE_URL/team-chat/api/bot/token"
curl -sS -i "$TEAM_CHAT_BASE_URL/team-chat/api/channel/list"
```

Expected:
- `api/config` shows required flags as configured.
- `api/bot/token` should return JSON (200 or actionable 4xx), never HTML 404 page.
- `api/channel/list` returns validation errors or data, not generic 404.

## 6) Browser-Specific Reality Check

`ERR_BLOCKED_BY_CLIENT` usually means extension/adblock/privacy filter interference.

- Re-test in Incognito.
- Temporarily disable blockers for host.
- Validate with curl first.

## 7) User OAuth Callback Flow (In-App)

For user-demo, avoid manual copy/paste flow:

1. UI button triggers backend authorize URL generation with `state`.
2. Browser redirects to Zoom consent page.
3. Callback validates `state` and exchanges `code` server-side.
4. Token is stored where UI expects (session/db/local storage for demo).
5. Redirect back to user-demo.

If callback returns but token is missing, focus on `state` validation and persistence path.

## 8) Fast Decision Tree

- **404 on bot token** -> check token URL (`/oauth/token`), then proxy path.
- **All channel APIs 404** -> route mismatch (old UI vs new backend routes).
- **OAuth works but sends fail** -> wrong scopes or app type mismatch.
- **Works by curl but fails in browser** -> blocked client/cached old JS.
````

</details>
