# 会議パターンに参加する

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/join-meeting-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/join-meeting-pattern.md`

# 会議パターンに参加する

``````text
import { useZoom } from '@zoom/meetingsdk-react-native';

const zoom = useZoom();

await zoom.joinMeeting({
  userName: 'participant-name',
  meetingNumber: '123456789',
  password: 'meeting-password',
  userType: 1,
});
``````

注記

- `meetingNumber` と `userName` は、ラッパー検証で必要です。
- `password` API の形状では任意ですが、ミーティング設定で必須となる場合があります。

---

<details>
<summary>原文を開く</summary>

````text
# Join Meeting Pattern

```tsx
import { useZoom } from '@zoom/meetingsdk-react-native';

const zoom = useZoom();

await zoom.joinMeeting({
  userName: 'participant-name',
  meetingNumber: '123456789',
  password: 'meeting-password',
  userType: 1,
});
```

Notes:

- `meetingNumber` and `userName` are required by wrapper validation.
- `password` is optional in API shape, but may be mandatory by meeting settings.
````

</details>
