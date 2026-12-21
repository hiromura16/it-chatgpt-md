# ライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/lifecycle-workflow.md`

# ライフサイクルワークフロー

推奨ランタイムフロー:

1. アプリのブートストラップとツリーをラップ `ZoomSDKProvider` .
2. `initSDK` は、 `jwtToken` , `domain` で一度実行します。, ログオプション.
3. アクションを打ち合わせる前に、アプリは`isInitialized()`をチェックします。
4. ユーザは以下を選択します。
   - `joinMeeting`(参加者)
   - `startMeeting` (ホスト、ZAK)
5. ネイティブミーティングSDK UI/セッションの実行
6. コールセンター `cleanup()` アプリのシャットダウン/ログアウト

``````text
反応 UI -> ZoomSDKProvider → JS Wrapper (ZoomSDK.ts)
       → ネイティブブリッジ(RNZoomSDK)
       -> iOS MobileRTC / Android ZoomSDK
``````

初期化/auth が失敗した場合は、再試行する前にトークンを止めて回転させます。

---

<details>
<summary>原文を開く</summary>

````text
# Lifecycle Workflow

Recommended runtime flow:

1. App bootstraps and wraps tree with `ZoomSDKProvider`.
2. `initSDK` runs once with `jwtToken`, `domain`, logging options.
3. App checks `isInitialized()` before meeting actions.
4. User chooses:
   - `joinMeeting` (participant)
   - `startMeeting` (host, with ZAK)
5. Native Meeting SDK UI/session runs.
6. Call `cleanup()` on app shutdown/logout.

```text
React UI -> ZoomSDKProvider -> JS Wrapper (ZoomSDK.ts)
       -> Native Bridge (RNZoomSDK)
       -> iOS MobileRTC / Android ZoomSDK
```

If initialization/auth fails, stop and rotate token before retrying.
````

</details>
