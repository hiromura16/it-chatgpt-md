# Zoomの問題を調べる

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/debug-zoom/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/debug-zoom/SKILL.md`

## 定義情報

- 登録名　`debug-zoom`
- 用途　失敗ポイントを分離し、正しいZoomリファレンスにルーティングすることにより、壊れたZoomインのデバッグを行います。auth、API、webhook、SDK、またはMCPの動作が失敗したときに使用して、ランク付けされた仮説リストと検証手順が必要です。
- 引数の例　"<symptoms, error, or failing flow>"


# /debug-zoom

> 見慣れない仮の記号や接続先を確認するには、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

ドキュメントのセット全体を通してワンダリングすることなく、Zoom auth、API、webhook、SDK、またはMCPの問題をデバッグします。

## 使い方

``````text
/debug-zoom $ の費用
``````

## 作業の流れ

1. 失敗層を特定します。:auth、APIリクエスト、webhook、SDKインシット、メディア/セッションの動作、またはMCPトランスポート。
2. 最小限の欠落証拠を求める: 正確なエラー、プラットフォーム、要求/応答、イベントペイロード、またはコードパス。
3. 2-4 の確率的原因を、可能性によってランク付けします。
4. 関連する最も深い参照へのルート `skills/` 。
5. ユーザーが修正を確認できるように、短い検証計画を提示します。

## 出力

- ほとんどの場合、故障層
- ランク付けされた仮説
- ターゲット修正ステップ
- 検証チェックリスト
- 関連するスキルリンク

## 関連スキル

- [debug-zoom-integration](../debug-zoom-integration/SKILL.ja.md)
- [setup-zoom-oauth](../setup-zoom-oauth/SKILL.ja.md)
- [design-mcp-workflow](../design-mcp-workflow/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: debug-zoom
description: Debug a broken Zoom integration by isolating the failure point and routing into the right Zoom references. Use when auth, API, webhook, SDK, or MCP behavior is failing and you need a ranked hypothesis list plus verification steps.
argument-hint: "<symptoms, error, or failing flow>"
---

# /debug-zoom

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Debug Zoom auth, API, webhook, SDK, or MCP issues without wandering through the entire docs set.

## Usage

```text
/debug-zoom $ARGUMENTS
```

## Workflow

1. Identify the failing layer: auth, API request, webhook, SDK init, media/session behavior, or MCP transport.
2. Ask for the minimum missing evidence: exact error, platform, request/response, event payload, or code path.
3. Produce 2-4 plausible causes ranked by likelihood.
4. Route to the most relevant deep references in `skills/`.
5. Give a short verification plan so the user can confirm the fix.

## Output

- Most likely failure layer
- Ranked hypotheses
- Targeted fix steps
- Verification checklist
- Relevant skill links

## Related Skills

- [debug-zoom-integration](../debug-zoom-integration/SKILL.md)
- [setup-zoom-oauth](../setup-zoom-oauth/SKILL.md)
- [design-mcp-workflow](../design-mcp-workflow/SKILL.md)
````

</details>
