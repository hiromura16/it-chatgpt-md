# 連携の不具合を調べる

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/debug-zoom-integration/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/debug-zoom-integration/SKILL.md`

## 定義情報

- 登録名　`debug-zoom-integration`
- 用途　実装を素早くデバッグします。auth、webhooks、SDK が結合する際、MCP トランスポート、またはリアルタイムのメディアワークフローが失敗し、修正を提案する前にレイヤーを分離する必要があります。
- 利用者による呼び出し　`false`


# デバッグZoomインテグレーション

既に何かをビルドしておいて失敗したら、このスキルを使う。

## トライアージオーダー

1. Auth とアプリの設定
2. 工事・イベントの確認の依頼
3. SDKの初期化やプラットフォームのミスマッチ
4. メディア/セッションの動作
5. MCP輸送と機能の前提

## リクエストへの証拠

- エラーテキストの正確なエラー
- プラットフォームとSDK/ランタイム
- 関連する要求か積み込みのサンプル
- 何が失敗したかを対立させたか
- 問題が再現可能であるか、断続的であるかどうか

## 参照のルーティング

- [oauth(オウス)](../oauth/SKILL.ja.md)
- [rest-api](../rest-api/SKILL.ja.md)
- [ウェビオク](../webhooks/SKILL.ja.md)
- [meeting-sdk](../meeting-sdk/SKILL.ja.md)
- [video-sdk](../video-sdk/SKILL.ja.md)
- [トムス](../rtms/SKILL.ja.md)
- [zoom-mcp](../zoom-mcp/SKILL.ja.md)

## 出力

- ほとんどの場合、レイヤーに失敗する可能性が高い
- ランク付けされた仮説
- ショートフィックスプラン
- 検証手順

---

<details>
<summary>原文を開く</summary>

````text
---
name: debug-zoom-integration
description: Debug broken Zoom implementations quickly. Use when auth, webhooks, SDK joins, MCP transport, or real-time media workflows are failing and you need to isolate the layer before proposing a fix.
user-invocable: false
---

# Debug Zoom Integration

Use this skill when the user already built something and it is failing.

## Triage Order

1. Auth and app configuration
2. Request construction or event verification
3. SDK initialization or platform mismatch
4. Media/session behavior
5. MCP transport and capability assumptions

## Evidence To Request

- Exact error text
- Platform and SDK/runtime
- Relevant request or payload sample
- What worked versus what failed
- Whether the issue is reproducible or intermittent

## Reference Routing

- [oauth](../oauth/SKILL.md)
- [rest-api](../rest-api/SKILL.md)
- [webhooks](../webhooks/SKILL.md)
- [meeting-sdk](../meeting-sdk/SKILL.md)
- [video-sdk](../video-sdk/SKILL.md)
- [rtms](../rtms/SKILL.md)
- [zoom-mcp](../zoom-mcp/SKILL.md)

## Output

- Most likely failing layer
- Ranked hypotheses
- Short fix plan
- Verification steps
````

</details>
