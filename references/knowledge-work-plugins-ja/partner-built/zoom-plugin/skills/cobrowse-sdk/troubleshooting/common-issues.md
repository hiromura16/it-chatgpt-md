# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/troubleshooting/common-issues.md`

# よくある問題

ZoomレンズのCoBrowse SDKの問題のための速い診断。

- SDKスクリプト/パッケージをロードすることを確認します。
- サーバ上でのJWT生成をロール固有のJWTで検証します。
- トークンの有効期限とクロックスキューを検証します。
- 顧客とエージェント間でセッションPINフローを確認します。

## ドキュメント リンク / 404s

**シンプトム** : 見つかった公式のdocリンクは、スタンルまたは404を返す。

**修正方法**:
- キュレーションされた参照を下で優先します `references/` (外部URLがドリフトしても安定していける)
- 作業コードが必要な場合は、スキルで参照されている公式サンプルリポジトリから始めて、スタックに適応します。

## 「セッションを創るの?」と混乱する

**シンプトム** : 「エージェントがセッションを生成」エンドポイントをビルドしたが、実際に顧客の流れはシェアを開始/PIN を生成するようです。

**修正方法**:
- 扱います **顧客開始/共有** 共有可能なコンテキスト(PIN/セッション)を作成するアクションとして、そのPIN/セッション情報を使用して、**エージェント参加** を実行します。
- サーバの責任を狭く保ちましょう:トークンのマイニング、オプションの監査、ルーティング。SDKが既に所有している「セッション作成」のセマティクスを発明しないようにします。

## 2つのPIN値(最もよくある統合の間違い)

**シンプトム** : UI は、バックエンド/セッションレコードとSDK イベントから別のPINから1つのPINを表示し、エージェントは `Pin not found` または `Cobrowse code not found` を取得します。

**修正方法**:
- エージェントエントリの`session.on("pincode_updated")`を**認証サポートPIN**として扱います。
- UI の 1 つの主PIN を正確に表示します(「サポート PIN」として明確に分類して下さい。)
- ユーザに仮説/デバッグPINを表面にしないでください。
- エージェントページを`?pin=...`で開く場合、新しく生成されたリンクを好むので、ステープルブックマークを避けます。

## エージェントデスクエラー`30308`(ピンコードが見つかりません)

**シンプトム** : Zoomホストエージェントのデスクショー:
- `Cobrowse code not found`
- エラーコード `30308`

**修正方法**:
- エージェントが参加する前に、顧客セッションが有効で期限切れであることを確実にします。
- 最新PINを`pincode_updated`で出力します。
- アプリがメモリ状態を再起動したり、使用したりする場合、パーシストセッション/PIN マッピングや、デスク起動時に厳密なローカル PIN のゲートを回避します。
- エージェントは、新規の顧客セッションから新しいPINを再入力します。

## 明白なHTML/エクスプレス・インテグレーションの摩擦

**シンプトム** : Quickstarts は Vite/modern ビルドパイプラインを想定しています。 プレーンな HTML/Express の適応が壊れています。

**修正方法**:
- 公式スニペットが期待するSDKを正確にロードします(スクリプトオーダーの問題)。
- bundler だけをプレーン HTML (ESM のインポート、 `import.meta` など) で指定しない。

参照:
- [スタート](../get-started.md)
- [スタート(公式)](../references/get-started-official.md)

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostics for Zoom CoBrowse SDK issues.

- Ensure SDK script/package is loaded.
- Verify role-specific JWT generation on server.
- Validate token expiry and clock skew.
- Confirm session PIN flow between customer and agent.

## Docs Links / 404s

**Symptom**: Official doc links you found are stale or return 404.

**Fix**:
- Prefer the curated references under `references/` (these are meant to stay stable even if external URLs drift).
- If you need working code, start from official sample repos referenced by the skill, then adapt to your stack.

## Confusing "Who Creates the Session?"

**Symptom**: You built an "agent creates session" endpoint, but the customer flow seems to actually start the share / generate the PIN.

**Fix**:
- Treat **customer start/share** as the action that creates the shareable context (PIN/session), then the **agent joins** using that PIN/session info.
- Keep your server responsibilities narrow: token minting, optional auditing, and routing; avoid inventing "session creation" semantics that the SDK already owns.

## Two PIN Values (Most Common Integration Mistake)

**Symptom**: UI shows one PIN from backend/session record and another PIN from SDK event, agent gets `Pin not found` or `Cobrowse code not found`.

**Fix**:
- Treat `session.on("pincode_updated")` as the **authoritative support PIN** for agent entry.
- Display exactly one primary PIN in UI (label it clearly as "Support PIN").
- Do not surface provisional/debug PINs to users.
- When opening agent page with `?pin=...`, prefer freshly generated links and avoid stale bookmarks.

## Agent Desk Error `30308` (Pincode is not found)

**Symptom**: Zoom-hosted agent desk shows:
- `Cobrowse code not found`
- error code `30308`

**Fix**:
- Ensure customer session is active and not expired before agent joins.
- Use the latest PIN emitted by `pincode_updated`.
- If your app restarts or uses in-memory state, persist session/PIN mapping or avoid strict local PIN gating for desk launch.
- Have agent re-enter a fresh PIN from a newly started customer session.

## Plain HTML / Express Integration Friction

**Symptom**: Quickstarts assume Vite/modern build pipeline; your plain HTML/Express adaptation breaks.

**Fix**:
- Load the SDK exactly as the official snippet expects (script order matters).
- Avoid bundler-only patterns in plain HTML (ESM imports, `import.meta`, etc.) unless you add a bundler.

See:
- [Get Started](../get-started.md)
- [Get Started (official)](../references/get-started-official.md)
````

</details>
