# 未加工データ パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/raw-data-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/examples/raw-data-pattern.md`

# 未加工データ パターン

生データの流れは高度であり、堅くなることを必要とします。

## 典型的な使用例

- ローカルAI処理
- 品質管理
- コンプライアンスキャプチャ。

## パターン

1. 参加後の生データモジュールを有効にします。
2. 関連するストリームを購読します。
3. 制御された IPC/data パスによるフレーム/サンプルを移して下さい。
4. バックプレッシャー、バッファリング、およびクリーンシャットダウン処理を適用します。

## リスク

- フレームの処理がバインドされていない場合の性能の頭上。
- 生バッファが保護されていない場合、感度データ暴露。
- ネイティブアドオン依存関係におけるバージョンの不正なリスク。

---

<details>
<summary>原文を開く</summary>

````text
# Raw Data Pattern

Raw data flows are advanced and require hardening.

## Typical use cases

- Local AI processing.
- Quality monitoring.
- Compliance capture.

## Pattern

1. Enable raw data module after meeting join.
2. Subscribe to relevant streams.
3. Transfer frames/samples through controlled IPC/data path.
4. Apply backpressure, buffering, and clean shutdown handling.

## Risks

- Performance overhead if frame handling is not bounded.
- Sensitive data exposure if raw buffers are not protected.
- Version mismatch risks in native addon dependencies.
````

</details>
