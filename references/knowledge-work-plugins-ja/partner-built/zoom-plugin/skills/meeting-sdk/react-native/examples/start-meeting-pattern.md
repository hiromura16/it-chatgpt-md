# 会議パターンの開始

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/start-meeting-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/start-meeting-pattern.md`

# 会議パターンの開始

``````text
import { useZoom } from '@zoom/meetingsdk-react-native';

const zoom = useZoom();

await zoom.startMeeting({
  userName: 'host-name',
  meetingNumber: '123456789',
  zoomAccessToken: '<ZAK>',
});
``````

注記

- `zoomAccessToken` ホストがラッパー検証で起動する際は、必要です。
- ネイティブ起動失敗コードを返す/拡張ZAK。

---

<details>
<summary>原文を開く</summary>

````text
# Start Meeting Pattern

```tsx
import { useZoom } from '@zoom/meetingsdk-react-native';

const zoom = useZoom();

await zoom.startMeeting({
  userName: 'host-name',
  meetingNumber: '123456789',
  zoomAccessToken: '<ZAK>',
});
```

Notes:

- `zoomAccessToken` is required for host start in wrapper validation.
- Missing/expired ZAK returns native start failure code.
````

</details>
