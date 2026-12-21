# UI Toolkit 5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/ui-toolkit/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/ui-toolkit/RUNBOOK.md`

# UI Toolkit 5分プレライトランブック

ディープデバッグの前にこれを使用してください。最も一般的なUI Toolkitの故障をすばやくキャッチします。

## スキル Doc 標準ノート

- エージェントスキル標準のエントリーポイントは`SKILL.md`です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- `SKILL.md` より大きなスキルのドキュメントのナビゲーション・コンベンションです。

## 1) トークンのソースを確認して下さい

- UI Toolkitは、ビデオSDK JWTを引き続き使用しています。
- JWTサーバー側のみを生成(SDKの秘密クライアント側を露出しない)。

## 2) 基本設定の確認

- `videoSDKJWT` , `sessionName` , `userName` は提示する必要があります。
- 有効な機能が期待されるUIの動作にマッチすることを確認します。

## 3) フレームワーク制約の確認

- インストールしたパッケージのピア依存関係を検証します(React versionの不一致は共通です)。
- SSRフレームワークでは、ツールキットクライアント側をロードし、アンマウント上にクリーンアップします。

## 4) CSSとライフサイクルの確認

- ツールキットCSSが読み込まれていることを確認してください。
- コール `closeSession` / `destroy` は、 階段 UI の状態を避けるためにティアダウンで呼び出します。

## 5) 配置パスの確認

- basePath/subpath のデプロイでは、API ルート URL とアセットパスを確認します。
- JSON ではなく API が HTML を返す場合、ルートマッピング/プロキシを再チェックします。

## 6) 速い調査

- トークンエンドポイントはJSONトークンを返します。
- `joinSession` 成功とセッションイベントの火災。
- 閉会セッションは、エラーなしでコンテナをクリーンアップします。

### コピー/ペースト検証コマンド

``````text
# 1) トークンエンドポイントがJSONで応答することを確認します
curl -sS -i "$UI_TOOLKIT_BASE_URL/api/token"

# 2) アプリのルートを検証する
curl -sS -i "$UI_TOOLKIT_BASE_URL"
``````

期待:トークンエンドポイントと有効なHTML用の有効なJSONをアプリのルートに指定します。

## 7) 速い決定の木

- **セッションは参加しません** -> JWT または悪いセッションの設定を無効/終了します。
- **UI 部分的に壊れた** -> CSS の欠如やサポートされていない機能の設定.
- **ローカルで動作し、プロードが失敗する** -> basePath/proxy の不一致

## 8) SDK の選択のガードレール

- ソースコードの事前ビルドしたビデオSDK UIにUI Toolkitを利用します。
- 完全なカスタムレンダリングおよび制御のための未加工ビデオSDKを使用して下さい。

---

<details>
<summary>原文を開く</summary>

````text
# UI Toolkit 5-Minute Preflight Runbook

Use this before deep debugging. It catches the most common UI Toolkit failures quickly.

## Skill Doc Standard Note

- Agent-skill standard entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- `SKILL.md` is also a navigation convention for larger skill docs.

## 1) Confirm Token Source

- UI Toolkit still needs Video SDK JWT.
- Generate JWT server-side only (never expose SDK secret client-side).

## 2) Confirm Basic Config

- `videoSDKJWT`, `sessionName`, `userName` must be present.
- Verify enabled features match your expected UI behavior.

## 3) Confirm Framework Constraints

- Validate your installed package peer dependencies (React version mismatch is common).
- In SSR frameworks, load toolkit client-side and clean up on unmount.

## 4) Confirm CSS and Lifecycle

- Ensure toolkit CSS is loaded.
- Call `closeSession`/`destroy` on teardown to avoid stale UI state.

## 5) Confirm Deployment Paths

- In basePath/subpath deployments, verify API route URLs and asset paths.
- If API returns HTML instead of JSON, re-check route mapping/proxy.

## 6) Quick Probes

- Token endpoint returns JSON token.
- `joinSession` succeeds and session events fire.
- Closing session cleans up container without errors.

### Copy/Paste Validation Commands

```bash
# 1) Verify token endpoint responds with JSON
curl -sS -i "$UI_TOOLKIT_BASE_URL/api/token"

# 2) Verify app route is reachable
curl -sS -i "$UI_TOOLKIT_BASE_URL"
```

Expected: valid JSON for token endpoint and valid HTML for app route.

## 7) Fast Decision Tree

- **Session won't join** -> invalid/missing JWT or bad session config.
- **UI partially broken** -> missing CSS or unsupported feature config.
- **Works local, fails prod** -> basePath/proxy mismatch.

## 8) SDK Selection Guardrail

- Use UI Toolkit for low-code prebuilt Video SDK UI.
- Use raw Video SDK for full custom rendering and control.
````

</details>
