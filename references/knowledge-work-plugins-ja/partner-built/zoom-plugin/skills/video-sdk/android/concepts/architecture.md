# アンドロイドアーキテクチャの概念

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/concepts/architecture.md`

# アンドロイドアーキテクチャの概念

``````text
flowchart LR
  UI[Android UI Layer] --> VM[Session ViewModel / Controller]
  VM --> SDK[Zoom Video SDK Android]
  VM --> API[Token API]
  API --> Signer[Server-side JWT Signer]
  Signer --> Market[Video SDK App Credentials]
  SDK --> Events[Participant/Media Events]
  Events --> UI
``````

## 設計指導

- トークンの作成を厳密にバックエンド側で保持します。
- SDK はセッションコントローラーや ViewModel 境界で呼び出します。
- SDKイベントストリームからUIをドライブし、参加者のステータスを失わない。
- 明示的な状態遷移として join/start-media/leaveを扱います。

---

<details>
<summary>原文を開く</summary>

````text
# Android Architecture Concept

```mermaid
flowchart LR
  UI[Android UI Layer] --> VM[Session ViewModel / Controller]
  VM --> SDK[Zoom Video SDK Android]
  VM --> API[Token API]
  API --> Signer[Server-side JWT Signer]
  Signer --> Market[Video SDK App Credentials]
  SDK --> Events[Participant/Media Events]
  Events --> UI
```

## Design guidance

- Keep token creation strictly backend-side.
- Keep SDK calls in a session controller or ViewModel boundary.
- Drive UI from SDK event streams to avoid stale participant state.
- Treat join/start-media/leave as explicit state transitions.
````

</details>
