# 広範囲ネットワーク診断パターン

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/examples/comprehensive-network-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/examples/comprehensive-network-pattern.md`

# 広範囲ネットワーク診断パターン

``````text
import { Prober } from "@zoom/probesdk";

const prober = new Prober();

export async function runComprehensiveDiagnostic() {
  const jsUrl = "";   // 任意カスタムホストされたProper.js
  const wasmUrl = ""; // 任意習慣によってホストされるProper.wasmの積込み機

  const config = {
    probeDuration: 120 * 1000,
    connectTimeout: 20 * 1000,
    domain: "zoom.us",
  };

  const statsHistory = [];

  const report = await prober.startToDiagnose(jsUrl, wasmUrl, config, (stats) => {
    statsHistory.push(stats);
  });

  return {
    report,
    statsHistory,
  };
}

export async function stopEarlyAndCollect() {
  const partial = await prober.stopToDiagnose();
  prober.cleanup();
  return partial;
}
``````

## 補足

- リアルタイムチャートの統計コールバックを使う。コールバックを軽量に保ちます。
- バージョンドリフト用のアダプターレイヤーの後ろにある最終レポートフィールドをラップします。

---

<details>
<summary>原文を開く</summary>

````text
# Comprehensive Network Diagnostic Pattern

```javascript
import { Prober } from "@zoom/probesdk";

const prober = new Prober();

export async function runComprehensiveDiagnostic() {
  const jsUrl = "";   // optional custom hosted prober.js
  const wasmUrl = ""; // optional custom hosted prober.wasm loader

  const config = {
    probeDuration: 120 * 1000,
    connectTimeout: 20 * 1000,
    domain: "zoom.us",
  };

  const statsHistory = [];

  const report = await prober.startToDiagnose(jsUrl, wasmUrl, config, (stats) => {
    statsHistory.push(stats);
  });

  return {
    report,
    statsHistory,
  };
}

export async function stopEarlyAndCollect() {
  const partial = await prober.stopToDiagnose();
  prober.cleanup();
  return partial;
}
```

## Notes

- Use stats callback for realtime charting; keep callback lightweight.
- Wrap final report fields behind adapter layer for version drift.
````

</details>
