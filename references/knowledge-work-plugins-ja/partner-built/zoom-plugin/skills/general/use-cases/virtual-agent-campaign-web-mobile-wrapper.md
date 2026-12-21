# バーチャルエージェントキャンペーン Webとモバイル Wrapper

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/virtual-agent-campaign-web-mobile-wrapper.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/virtual-agent-campaign-web-mobile-wrapper.md`

# バーチャルエージェントキャンペーン Webとモバイル Wrapper

ウェブサイトとネイティブモバイルラッパーを横断する仮想エージェントキャンペーン戦略を1つ望むときにこのフローを使用します。

## 使用する場面

- キャンペーンベースのWeb埋め込みを実行し、一貫性のあるモバイル動作が必要です。
- ネイティブアプリのコールバックは、Webボットロジックを維持しながら、終了またはサポートハンドオフに必要です。
- 各プラットフォームでボットUIをネイティブに再構築しないようにします。

## スキルチェーン

1. [virtual-agent](../../virtual-agent/SKILL.ja.md)
2. [virtual-agent/web](../../virtual-agent/web/SKILL.ja.md)
3. [virtual-agent/android](../../virtual-agent/android/SKILL.ja.md) または [virtual-agent/ios](../../virtual-agent/ios/SKILL.ja.md)
4. [contact-center](../../contact-center/SKILL.ja.md)

## 典型的な流れ

1. ボットフローのターゲティングと公開を行うキャンペーンを設定します。
2. キャンペーン制御とイベントリスナーでWeb行動を検証します。
3. Android/iOS WebView コンテナで同じキャンペーン URL を埋め込む。
4. 出口、共通のコマンドおよび `support_handoff` のための橋ハンドルを注入して下さい。
5. URL ガバナンス ( `_self` , `_blank` , `window.open` ) を一貫して適用します。
6. エンゲージメント開始/エンドメトリックの共有監視機能付きリリース。

## 参考資料

- [バーチャルエージェントルートスキル](../../virtual-agent/SKILL.ja.md)
- [Web ライフサイクルとイベント](../../virtual-agent/web/concepts/lifecycle-and-events.md)
- [Android JSブリッジパターン](../../virtual-agent/android/examples/js-bridge-patterns.md)
- [iOS JSブリッジパターン](../../virtual-agent/ios/examples/js-bridge-patterns.md)

---

<details>
<summary>原文を開く</summary>

````text
# Virtual Agent Campaign Web and Mobile Wrapper

Use this flow when you want one Virtual Agent campaign strategy across website and native mobile wrappers.

## When to Use

- You already run campaign-based web embed and need consistent mobile behavior.
- You need native app callbacks for exit or support handoff while keeping web bot logic.
- You want to avoid rebuilding bot UI natively on each platform.

## Skill Chain

1. [virtual-agent](../../virtual-agent/SKILL.md)
2. [virtual-agent/web](../../virtual-agent/web/SKILL.md)
3. [virtual-agent/android](../../virtual-agent/android/SKILL.md) or [virtual-agent/ios](../../virtual-agent/ios/SKILL.md)
4. [contact-center](../../contact-center/SKILL.md)

## Typical Flow

1. Configure campaign targeting and publish bot flow.
2. Validate web behavior with campaign controls and event listeners.
3. Embed the same campaign URL in Android/iOS WebView containers.
4. Inject bridge handlers for exit, common commands, and `support_handoff`.
5. Apply URL governance (`_self`, `_blank`, `window.open`) consistently.
6. Release with shared monitoring for engagement start/end metrics.

## References

- [Virtual Agent Root Skill](../../virtual-agent/SKILL.md)
- [Web Lifecycle and Events](../../virtual-agent/web/concepts/lifecycle-and-events.md)
- [Android JS Bridge Patterns](../../virtual-agent/android/examples/js-bridge-patterns.md)
- [iOS JS Bridge Patterns](../../virtual-agent/ios/examples/js-bridge-patterns.md)
````

</details>
