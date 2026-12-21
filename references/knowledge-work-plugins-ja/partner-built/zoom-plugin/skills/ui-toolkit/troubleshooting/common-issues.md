# よくある問題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/ui-toolkit/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/ui-toolkit/troubleshooting/common-issues.md`

# よくある問題

ZoomビデオSDK UIツールキット(Web)用のクイック診断。

## CSS 読み込みなし / UI は未定のスタイルを見ます

**修正方法**:
- ツールキットCSSをインポートすることを確認してください。
  - `@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css`
- バンドルでは、CSSの処理が有効になっていることを確認します(Vite/Next.js)。

## SSR / Next.js エラー(「window は定義されません」)

**修正方法**:
- UI Toolkitをクライアントにのみロードします(クライアントコンポーネントの動的インポート)。

## セッションに参加しない

**一般的な原因**:
- ミス/無効 `videoSDKJWT`
- 期限切れのJWT
- ビデオSDKの認証情報/JWTではなく、SDKの認証情報/署名をミーティングする
- セッション名/パスコードの不一致

**修正方法**:
- JWTサーバー側を生成し、TTLを短く保ち、クロックスキューをチェックします。
- ツールキットコールバックで表された参加エラーをログに記録します。

## UI のレンダリングは空白/刻まれます

**一般的な原因** : コンテナは高さがないので(フレックスレイアウトでは共通)

**修正方法**:
- コンテナが明示的な高さ(例1`height: 100vh`)を持っていることを確認してください。

## 「私は、粒状UIコンポーネントが必要」

**リアルな** : UI Toolkitは、高速で事前ビルドされたUIに最適化されたものです。 つまり、内部のタイル/コントロールを一流のプリミティブとして露出するものではありません。

**修正方法**:
- 完全なカスタムレイアウトが必要な場合は、生 **Zoom Video SDK** を使用して独自の UI を作成してください。

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

Quick diagnostics for Zoom Video SDK UI Toolkit (Web).

## CSS Not Loading / UI Looks Unstyled

**Fix**:
- Ensure you import the toolkit CSS:
  - `@zoom/videosdk-ui-toolkit/dist/videosdk-zoom-ui-toolkit.css`
- For bundlers, verify CSS handling is enabled (Vite/Next.js).

## SSR / Next.js Errors ("window is not defined")

**Fix**:
- Load UI Toolkit only on the client (dynamic import in a client component).

## Session Doesn't Join

**Common causes**:
- Missing/invalid `videoSDKJWT`
- Expired JWT
- Using Meeting SDK credentials/signature instead of Video SDK credentials/JWT
- Session name/passcode mismatch

**Fix**:
- Generate JWT server-side; keep TTL short; check clock skew.
- Log the join errors surfaced by the toolkit callbacks.

## UI Renders Blank / Cropped

**Common cause**: The container has no height (common in flex layouts).

**Fix**:
- Ensure the container has an explicit height (for example `height: 100vh`).

## "I Need Granular UI Components"

**Reality**: UI Toolkit is optimized for fast, prebuilt UI. It’s not meant to expose every internal tile/control as a first-class primitive.

**Fix**:
- If you need fully custom layout, use raw **Zoom Video SDK** and build your own UI.
````

</details>
