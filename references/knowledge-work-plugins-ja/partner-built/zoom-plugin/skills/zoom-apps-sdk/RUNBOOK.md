# ZoomアプリSDK 5分プリライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/RUNBOOK.md`

# ZoomアプリSDK 5分プリライトランブック

ディープデバッグの前にこれを使用してください。 一般的なZoomアプリの統合が迅速に失敗します。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) Appのタイプおよびコンテキストを確認して下さい

- アプリの種類は、マーケットプレイスでZoomアプリでなければなりません。
- 想定される実行コンテキスト(`inMeeting`、`inMainClient`、`inWebinar`など)を確認します。

コンテキストの不一致は、API が不足しているようなことが多いです。

## 2) ドメイン許可リストの確認

- アプリが使用する dev/prod ドメインをホワイトリストします。
- アプリパネルが空白であるか、ロードを拒否した場合、ドメインの許可リストは最初にチェックされます。

### 空白のパネルのトリム(60s)

- ブラウザでアプリのURLがHTTPSで直接アクセス可能であることを確認してください。
- 正確なホストがマーケットプレース(サブドメインの差を含む)にあることを確認します。
- リダイレクトループ(30xのリピート対応のネットワークタブを見る)は確認できません。
- CSP/X-Frame-Options が、Zoom 組み込みブラウザの使用をブロックしないことを確認してください。
- ローカルトンネル URL をアプリ設定で確認すると、現在のアクティブなトンネルがマッチします。

## 3) 確認して下さい入力OAuthのセットアップ

- Zoomアプリのフローに正しいリダイレクト/コールバック処理を使用します。
- 実装した場合には、state/PKCE の処理を検証します。
- スコープ変更後にスコープを確認し、再承認します。

## 4)SDKの機能の使用法を確認して下さい

- 現行のコンテキスト/キャパビリティセットでサポートされるときのみ、API を呼び出す。
- 初期化と機能交渉結果の特定

### 機能プローブスニペット

利用停止APIの呼び出しを回避するために、アプリ起動時にこの初期使用を行います。

``````text
import zoomSdk from '@zoom/appssdk';

async function probeSdk() {
  const config = await zoomSdk.config({
    capabilities: [
      'getSupportedJsApis',
      'getRunningContext',
      'authorize',
      'openUrl',
      'shareApp',
    ],
  });

  console.log('runningContext:', config.runningContext);
  console.log('supportedApis:', config.supportedApis || []);

  const supported = new Set(config.supportedApis || []);
  if (!supported.has('authorize')) {
    console.warn('authorize API unavailable in this context/capability set');
  }
}
``````

## 5) ローカル開発トンネルを確認して下さい

- 安定した HTTPS トンネル(ngrok または同等の)を使用してください。
- トンネル URL の変更時に、マーケットプレースの設定を更新します。

## 6) 速い調査

- 空白パネルなしでZoomクライアント内のアプリロード。
- SDK の init は、期待する機能の成功とリターンをします。
- OAuth フローが完了し、API は与えられたスコープで動作します。

### コピー/ペースト検証コマンド

``````text
# 1) アプリの URL が到達可能で、HTML を返す
curl -sS -i "$ZOOM_APP_URL"

# 2) OAuthコールバックURLが到達可能であることを確認します
curl -sS -i "$ZOOM_APP_CALLBACK_URL"

# 3) バックエンドトークン/コンフィグエンドポイントが JSON を返すことを確認します
curl -sS -i "$ZOOM_APP_BASE_URL/api/config"
``````

期待: HTTP 200/3xx と有効な HTML/JSON (一般的な 404/502 ページ).

## 7) 速い決定の木

- **空白のパネル** -> ドメインのallowlist, HTTPS, CSPヘッダー.
- **API が利用できなくなった** → 間違った実行コンテキストや機能が付与されていない。
- **OAuth ループ/失敗** -> redirect/state/scope 不一致。

## 8) SDK の選択のガードレール

- Zoomクライアントのコンテキスト内でアプリが実行されると**ZoomアプリSDK**を使用します。
- Zoom会議UIを自社のWebサイト/アプリに組み込むときには**会議SDK**を使用します。
- スタンドアローンブラウザページで「Zoom Apps APIs」をデバッグしている場合は、SDK/runtime が間違っている可能性があります。

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Apps SDK 5-Minute Preflight Runbook

Use this before deep debugging. It catches common Zoom Apps integration failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm App Type and Context

- App type must be Zoom App in Marketplace.
- Confirm expected running context (`inMeeting`, `inMainClient`, `inWebinar`, etc.).

Context mismatch often looks like missing APIs.

## 2) Confirm Domain Allowlist

- Whitelist the exact dev/prod domains used by your app.
- If app panel is blank or refuses to load, domain allowlist is first check.

### Blank Panel Triage (60s)

- Confirm app URL is HTTPS and reachable directly in a browser.
- Confirm the exact host is allowlisted in Marketplace (including subdomain differences).
- Confirm no redirect loop (watch network tab for repeated 30x responses).
- Confirm CSP/X-Frame-Options do not block Zoom embedded browser usage.
- Confirm local tunnel URL in app config matches current active tunnel.

## 3) Confirm In-Client OAuth Setup

- Use correct redirect/callback handling for Zoom Apps flow.
- Validate state/PKCE handling if implemented.
- Confirm scopes and re-authorize after scope changes.

## 4) Confirm SDK Capability Usage

- Call APIs only when supported in current context/capability set.
- Inspect initialization and capability negotiation results.

### Capability Probe Snippet

Use this early in app startup to avoid calling unavailable APIs:

```javascript
import zoomSdk from '@zoom/appssdk';

async function probeSdk() {
  const config = await zoomSdk.config({
    capabilities: [
      'getSupportedJsApis',
      'getRunningContext',
      'authorize',
      'openUrl',
      'shareApp',
    ],
  });

  console.log('runningContext:', config.runningContext);
  console.log('supportedApis:', config.supportedApis || []);

  const supported = new Set(config.supportedApis || []);
  if (!supported.has('authorize')) {
    console.warn('authorize API unavailable in this context/capability set');
  }
}
```

## 5) Confirm Local Development Tunnel

- Use stable HTTPS tunnel (ngrok or equivalent).
- Update Marketplace config when tunnel URL changes.

## 6) Quick Probes

- App loads inside Zoom client without blank panel.
- SDK init succeeds and returns expected capabilities.
- OAuth flow completes and API calls work with granted scopes.

### Copy/Paste Validation Commands

```bash
# 1) Verify app URL is reachable and returns HTML
curl -sS -i "$ZOOM_APP_URL"

# 2) Verify OAuth callback URL is reachable
curl -sS -i "$ZOOM_APP_CALLBACK_URL"

# 3) Verify backend token/config endpoint returns JSON
curl -sS -i "$ZOOM_APP_BASE_URL/api/config"
```

Expected: HTTP 200/3xx and valid HTML/JSON (not generic 404/502 pages).

## 7) Fast Decision Tree

- **Blank panel** -> domain allowlist, HTTPS, CSP headers.
- **API unavailable** -> wrong running context or capability not granted.
- **OAuth loop/failure** -> redirect/state/scope mismatch.

## 8) SDK Selection Guardrail

- Use **Zoom Apps SDK** when app runs inside Zoom client contexts.
- Use **Meeting SDK** when embedding Zoom meeting UI into your own website/app.
- If you are debugging "missing Zoom Apps APIs" in a standalone browser page, you are likely in the wrong SDK/runtime.
````

</details>
