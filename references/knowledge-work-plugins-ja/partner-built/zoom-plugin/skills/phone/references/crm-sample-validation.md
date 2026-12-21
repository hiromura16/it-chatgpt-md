# CRMサンプル検証 () https://github.com/zoom/CRM-Sample )

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/phone/references/crm-sample-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/phone/references/crm-sample-validation.md`

# CRMサンプル検証 () https://github.com/zoom/CRM-Sample )

## 活用のアーキテクチャパターンを採用

- 専用のiframeサイドバーコンポーネントとしてスマートエンベッド。
- サーバーのみの OAuth トークンは、 `next-auth` コールバックで処理します。
- セッショントークンを読み、電話APIを呼び出す API のルートパターン。
- スマートエンベッドメッセージイベントのクライアント・サイドのイベントリスナー。

## サンプルで観察される環境のキー

- `ZOOM_CLIENT_ID`
- `ZOOM_CLIENT_SECRET`
- `NEXTAUTH_URL`
- `NEXTAUTH_SECRET`

## ライフサイクルパターン抽出

1. ユーザーは、Zoom OAuth で認証します。
2. サーバは、アクセス/リフレッシュトークンセッションの状態を保存します。
3. UI はスマートエンベッドの iframe をレンダリングします。
4. UI は、クリックツーコールコマンドを送信し、イベントをリスニングします。
5. バックエンドフェッチは、CRMビューの履歴/連絡先データを呼び出す.

## 矛盾と漂流の問題が発見されました

- 応答を`data.call_logs`(レガシー形状)でマッピングし、マイグレーションのdocsはコール履歴/コール要素形状にプッシュします。
- README リファレンス `.env.example` 、リポジトリは提供します `.env.sample` .
- ミドルウェアのマッチダーとルートのネーミングは矛盾しています ( `/call-log` 対 `/call-logs` , 欠落 `/api/calls/[id]` 方法で使用される modal).
- サンプルには、ライブAPI呼び出しと一部の画面にハードコードされたデモレコードが含まれています。

## ガイド

- 建築基準としてサンプルを扱い、canonical API 契約ではありません。
- コール履歴フィールドにマイグレーションセーフなノーマライザーを適用します。
- エンドポイントペイロードを現在のPhone API ドキュメントに対して検証します。

---

<details>
<summary>原文を開く</summary>

````text
# CRM Sample Validation (https://github.com/zoom/CRM-Sample)

## Useful architecture patterns adopted

- Smart Embed as dedicated iframe sidebar component.
- Server-only OAuth token handling with `next-auth` callbacks.
- API route pattern that reads session token and calls Phone APIs.
- Client-side event listener for Smart Embed message events.

## Environment keys observed in sample

- `ZOOM_CLIENT_ID`
- `ZOOM_CLIENT_SECRET`
- `NEXTAUTH_URL`
- `NEXTAUTH_SECRET`

## Lifecycle pattern extracted

1. User authenticates with Zoom OAuth.
2. Server stores access/refresh token session state.
3. UI renders Smart Embed iframe.
4. UI sends click-to-call command and listens for events.
5. Backend fetches call history/contact data for CRM views.

## Contradictions and drift issues found

- Sample still maps response via `data.call_logs` (legacy shape) while migration docs push toward call history/call element shapes.
- README references `.env.example`, repository provides `.env.sample`.
- Middleware matcher and route naming are inconsistent (`/call-log` vs `/call-logs`, missing `/api/calls/[id]` route used by modal).
- Sample contains hardcoded demo records in some screens alongside live API calls.

## Guidance

- Treat sample as architectural reference, not canonical API contract.
- Apply migration-safe normalizers for call history fields.
- Validate each endpoint payload against current Phone API docs.
````

</details>
