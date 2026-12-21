# カスタムミーティングUI(Web)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/custom-meeting-ui-web.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/custom-meeting-ui-web.md`

# カスタムミーティングUI(Web)

実際のZoom会議の周りのカスタムビデオユーザーインターフェイスをWebアプリケーションで構築します。

## 正しいスキルパス

- 第一次スキル: [../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.ja.md)
- 支持のauthの指導: [../../oauth/SKILL.md](../../oauth/SKILL.ja.md)

ユーザが非ミーティングのカスタムを構築している場合を除いて、このユースケースをビデオSDKにルーティングしないでください
セッション製品。

## コンポーネントビューの理由

ミーティング SDK コンポーネントビューをするときに使用します。
- アプリは、実際のZoom会議に参加する必要があります
- ミーティングはページのレイアウト内でレンダリングする必要があります
- Zoom会議UIの周りのカスタム配置とスタイリングが必要です
- 実際のミーティングの参加/スタートの動作など、Zoom会議のセマティックスをまだ望む

ビデオSDKは使用しないでください。
- 条件は特にZoom会議です
- ユーザーは、ミーティングSDKのauth、会議番号、パスワード、ZAK/OBFルール、またはウェビナー動作を期待します。

## 最小限のアーキテクチャ

``````text
ブラウザUI
  -> バックエンドから署名を取得する
  -> ZoomMtgEmbedded.createClient() の
  → client.init({ zoomAppRoot }) の
  → client.join({署名、sdkKey、comendNumber、userName、パスワード)
``````

## 最小限のフロー

1. バックエンドのシグネチャエンドポイントを作成します。
2. ブラウザでは、1 `ZoomMtgEmbedded` クライアントインスタンスを作成します。
3. 実際の DOM コンテナで初期化します。
4. バックエンド生成されたシグネチャとミーティングの認証情報を使用して参加してください。
5. UI の状態で、join/init エラーを明示的に処理します。

## 最小限の例

``````text
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

export async function joinEmbeddedMeeting({
  meetingNumber,
  userName,
  password,
}) {
  const res = await fetch('/api/signature', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ meetingNumber, role: 0 }),
  });

  if (!res.ok) {
    throw new Error(`signature_fetch_failed:${res.status}`);
  }

  const { signature, sdkKey } = await res.json();

  await client.init({
    zoomAppRoot: document.getElementById('meetingSDKElement'),
    language: 'en-US',
    patchJsMedia: true,
    leaveOnPageUnload: true,
  });

  await client.join({
    signature,
    sdkKey,
    meetingNumber,
    userName,
    password,
  });
}
``````

## 一般的な失敗ポイント

- 間違ったルート: Meeting SDK Component View ではなく Video SDK を使用する
- バックエンドのシグネチャ生成を欠く
- 間違ったビューのパスワードフィールド名が間違っています( `password` ここで、 `passWord` )
- アプリアカウント外の会議のOBF/ZAK要件を欠損
- 上限のWebミーティング機能が期待されると、SharedArrayBufferヘッダーを見逃す

## 参考資料

- [../../meeting-sdk/web/SKILL.md](../../meeting-sdk/web/SKILL.ja.md)
- [../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.ja.md)
- [../../meeting-sdk/web/troubleshooting/error-codes.md](../../meeting-sdk/web/troubleshooting/error-codes.md)

---

<details>
<summary>原文を開く</summary>

````text
# Custom Meeting UI (Web)

Build a custom video user interface around a real Zoom meeting in a web application.

## Correct Skill Path

- Primary skill: [../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.md)
- Supporting auth guidance: [../../oauth/SKILL.md](../../oauth/SKILL.md)

Do not route this use case to Video SDK unless the user is building a non-meeting custom
session product.

## Why Component View

Use Meeting SDK Component View when:
- the app must join a real Zoom meeting
- the meeting should render inside your page layout
- you need custom placement and styling around the Zoom meeting UI
- you still want Zoom meeting semantics such as real meeting join/start behavior

Do not use Video SDK when:
- the requirement is specifically a Zoom meeting
- the user expects Meeting SDK auth, meeting numbers, passwords, ZAK/OBF rules, or webinar behavior

## Minimal Architecture

```text
Browser UI
  -> fetch signature from backend
  -> ZoomMtgEmbedded.createClient()
  -> client.init({ zoomAppRoot })
  -> client.join({ signature, sdkKey, meetingNumber, userName, password })
```

## Minimal Flow

1. Create a backend signature endpoint.
2. In the browser, create one `ZoomMtgEmbedded` client instance.
3. Initialize it with a real DOM container.
4. Join using backend-generated signature plus meeting credentials.
5. Handle join/init errors explicitly in UI state.

## Minimal Example

```javascript
import ZoomMtgEmbedded from '@zoom/meetingsdk/embedded';

const client = ZoomMtgEmbedded.createClient();

export async function joinEmbeddedMeeting({
  meetingNumber,
  userName,
  password,
}) {
  const res = await fetch('/api/signature', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ meetingNumber, role: 0 }),
  });

  if (!res.ok) {
    throw new Error(`signature_fetch_failed:${res.status}`);
  }

  const { signature, sdkKey } = await res.json();

  await client.init({
    zoomAppRoot: document.getElementById('meetingSDKElement'),
    language: 'en-US',
    patchJsMedia: true,
    leaveOnPageUnload: true,
  });

  await client.join({
    signature,
    sdkKey,
    meetingNumber,
    userName,
    password,
  });
}
```

## Common Failure Points

- Wrong route: using Video SDK instead of Meeting SDK Component View
- Missing backend signature generation
- Wrong password field name in the wrong view (`password` here, not `passWord`)
- Missing OBF/ZAK requirements for meetings outside the app account
- Missing SharedArrayBuffer headers when higher-end web meeting features are expected

## References

- [../../meeting-sdk/web/SKILL.md](../../meeting-sdk/web/SKILL.md)
- [../../meeting-sdk/web/component-view/SKILL.md](../../meeting-sdk/web/component-view/SKILL.md)
- [../../meeting-sdk/web/troubleshooting/error-codes.md](../../meeting-sdk/web/troubleshooting/error-codes.md)
````

</details>
