# 総合スキル5分プレライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/RUNBOOK.md`

# 総合スキル5分プレライトランブック

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- SDK/API 名は、バージョンでドリフトできます。リリース前に、docs/raw-docs に対して現在の名前を検証します。

## 1) 統合の表面を確認して下さい

- 用途 `general` ルーティングハブとして、クロスプロダクツのインテント選択を行います。
- 正しい製品スキルチェーンに各ユースケースのリンクを確認します。
- 複数の製品統合をトラブルシューティングする前に、このランブックを使用します。

## 2) 必須資格情報の確認

- 実装前に OAuth モデル選択 (OAuth と Server-to-Server OAuth ) を検証します。
- 各ユースケースで必要なスコープを文書化します。
- クレデンシャルストレージサーバー側をキープし、クライアントにショートライブトークンのみを公開します。

## 3) ライフサイクルの順序を確認して下さい

1. 製品パスを選ぶ( `REST` , `Meeting SDK` , `Video SDK` , `Apps SDK` , `Phone` , `Contact Center` 等)。
2. 地図のauthの流れおよび必須の規模。
3. イベントモデル( `webhooks` または `websockets`)と相関 ID を定義します。
4. 展開モデルと運用監視の要件を検証します。

## 4)イベント・ステータス処理の確認

- 複数の製品を組み合わせて使用ケースを想定し、明示的に保管してください。
- トレーサビリティのクロスシステム識別子( meeting/session/call/engagement ID)を保存します。
- ドキュメントは、バージョン間でのAPI名/フィールドが漂流したときに動作をフォールバックします。

## 5) クリーンアップの確認+アップグレードの姿勢

- スキルの名前を変更したり、移動するときに、ステープルルートリンクを削除します。
- 注意 `.env` 環境変数参照文書で集中されたキーリファレンス。
- 各メジャーSDK/APIの更新サイクル後に互換性のメモをリフレッシュします。

## 6) 速い調査

- 行列は既存の `SKILL.md` ファイルにまだポイントします。
- 少なくとも1つのコンクリート実装チェーンを含むユースケース。
- OAuth/scopes ガイダンスは、現在のマーケットプレースアプリモデルと一致します。

## 7) 速い決定の木

- ミーティングSDKとビデオSDK→UXモデルによるルート(Zoom会議UIと完全カスタムセッション)の未保証
- 最低レイテンシイベント→Websocketを使用する必要があります。それ以外のwebhookは許容されます。
- 実行中のスコープ/auth の失敗 - > 適切なアプリタイプとスコープで一時停止および再承認します。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/
- https://marketplace.zoom.us/
- https://devforum.zoom.us/

### リポジトリの未加工ドキュメント

- `raw-docs/developers.zoom.us/docs/`
- `raw-docs/marketplacefront.zoom.us/sdk/`

---

<details>
<summary>原文を開く</summary>

````text
# General Skill 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- SDK/API names can drift by version; validate current names against docs/raw-docs before release.

## 1) Confirm Integration Surface

- Use `general` as the routing hub for cross-product intent selection.
- Confirm each use-case links to the correct product skill chain.
- Use this runbook before troubleshooting multi-product integrations.

## 2) Confirm Required Credentials

- Validate OAuth model selection (User OAuth vs Server-to-Server OAuth) before implementation.
- Ensure required scopes are documented in each use-case.
- Keep credential storage server-side; only expose short-lived tokens to clients.

## 3) Confirm Lifecycle Order

1. Pick product path (`REST`, `Meeting SDK`, `Video SDK`, `Apps SDK`, `Phone`, `Contact Center`, etc.).
2. Map auth flow and required scopes.
3. Define event model (`webhooks` or `websockets`) and correlation IDs.
4. Validate deployment model and operational monitoring requirements.

## 4) Confirm Event/State Handling

- Keep use-case assumptions explicit when combining multiple products.
- Store cross-system identifiers (meeting/session/call/engagement IDs) for traceability.
- Document fallback behavior when API names/fields drift between versions.

## 5) Confirm Cleanup + Upgrade Posture

- Remove stale route links whenever skills are renamed or moved.
- Keep `.env` key references centralized in environment variable reference docs.
- Refresh compatibility notes after each major SDK/API update cycle.

## 6) Quick Probes

- Routing matrix still points to existing `SKILL.md` files.
- Use-cases include at least one concrete implementation chain.
- OAuth/scopes guidance matches current Marketplace app model.

## 7) Fast Decision Tree

- Unsure between Meeting SDK and Video SDK -> route by UX model (Zoom meeting UI vs fully custom session).
- Need lowest-latency events -> use websockets; otherwise webhooks are acceptable.
- Scope/auth failures in execution -> pause and re-authorize with correct app type and scopes.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/
- https://marketplace.zoom.us/
- https://devforum.zoom.us/

### Raw docs in repo

- `raw-docs/developers.zoom.us/docs/`
- `raw-docs/marketplacefront.zoom.us/sdk/`
````

</details>
