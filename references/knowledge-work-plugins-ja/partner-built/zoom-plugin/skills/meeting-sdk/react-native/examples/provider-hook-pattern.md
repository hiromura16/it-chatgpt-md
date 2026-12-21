# 提供者ホック パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/provider-hook-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/provider-hook-pattern.md`

# 提供者ホック パターン

ラップパーのコンテキストを一貫して使用してください。

``````text
import { ZoomSDKProvider, useZoom } from '@zoom/meetingsdk-react-native';

function MeetingActions() {
  const zoom = useZoom();
  // zoom.joinMeeting / zoom.startMeeting / zoom.cleanup
}
``````

プロバイダーの初期化が完了する前に、ラッパーメソッドを呼び出しないでください。

---

<details>
<summary>原文を開く</summary>

````text
# Provider Hook Pattern

Use wrapper context consistently.

```tsx
import { ZoomSDKProvider, useZoom } from '@zoom/meetingsdk-react-native';

function MeetingActions() {
  const zoom = useZoom();
  // zoom.joinMeeting / zoom.startMeeting / zoom.cleanup
}
```

Do not call wrapper methods before provider initialization is complete.
````

</details>
