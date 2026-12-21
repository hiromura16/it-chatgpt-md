# サンプル比較

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/references/sample-comparison.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/references/sample-comparison.md`

# サンプル比較

チームチャットやチャットボットのサンプル形状を選択したり、独自の統合を構築したりすることができます。

| サンプル形状 | 最重要時期 | 強み | 時計アウト |
|--------------|-----------|-----------|------------|
| 最小限の webhook ボット | イベントフローを素早く検証したい | 最速セットアップ、簡単な署名検証レビュー | 通常、メモリ状態のみ |
| チャットボットのサンプル | コマンド、カード、ボットレスポンスを一緒にスラッシュする必要があります。 | エンドツーエンドのチャットライフサイクルを表示する | シンプルな受信機よりも、より移動する部品 |
| LLM強化ボット | 要約やアシスタントの行動をしたい | 迅速な組み立てと応答の形成のための良好な参考 | 厳しいレイテンシとフォールバック設計が必要です |
| 多言語サンプル | 実行時間を渡るパリティが必要です | authと検証パターンを比較するのに便利です | 機能カバレッジは、言語間のドリフトがよくあります |

## 比較する

- OAuth フロータイプとトークン処理
- Webhook のシグネチャ検証アプローチ
- メッセージカードレンダリングサポート
- 永続モデル:メモリ、ファイル、データベース
- ローカル開発戦略:トンネル、モックイベント、リプレイフィックス

---

<details>
<summary>原文を開く</summary>

````text
# Sample Comparison

Use this quick matrix to choose the right Team Chat or chatbot sample shape before building your own integration.

| Sample shape | Best when | Strengths | Watch-outs |
|--------------|-----------|-----------|------------|
| Minimal webhook bot | You want to validate event flow quickly | Fastest setup, easy signature verification review | Usually in-memory state only |
| Full chatbot sample | You need slash commands, cards, and bot responses together | Shows end-to-end chat lifecycle | More moving parts than a simple receiver |
| LLM-enhanced bot | You want summarization or assistant behavior | Good reference for prompt assembly and response shaping | Requires stricter latency and fallback design |
| Multi-language sample | You need parity across runtimes | Useful for comparing auth and verification patterns | Feature coverage often drifts between languages |

## What to Compare

- OAuth flow type and token handling
- Webhook signature verification approach
- Message card rendering support
- Persistence model: in-memory, file, or database
- Local development strategy: tunnel, mock events, replay fixtures
````

</details>
