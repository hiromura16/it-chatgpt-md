# トランスクリプトとサマリーの検索

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-mcp/examples/transcript-retrieval.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-mcp/examples/transcript-retrieval.md`

# トランスクリプトとサマリーの検索

目標がミーティングコンテンツを検索し、ミーティングリンクされた取得する際にZoomMCPサーバーを使用する
ミーティング後に、アセット、またはレコード指向のリソースを取得。

## パス1:セマンティック検索と会議資産

ユーザーがコンテンツ、トピック、または時間範囲から始まるときにこのパスを使用します。

### 前提条件

- `meeting:read:search`
- `meeting:read:assets`
- 便利なデータ容量に対応した、AI Companion機能( **スマート録画**, **会議概要**)

### ステップ1: ミーティングを検索する

``````text
search_meetings
  q:「Q4予算議論」
  から: "2026-03-01"
  宛先: "2026-03-06"
  page_size: 20
``````

### ステップ2:会議を選択し、アセットを取得

``````text
get_meeting_assets
  会議: " MEETING_ID_OR_UUID"
``````

ミーティングリンクされたアセットバンドルを含む結果が期待できます。実際には、以下が含まれます。
- AI 要約または再構成されたコンテンツ
- 記録の参照
- 関連する文書
- ホワイトボードリンク

現在のライブレスポンスをチェックせずに、正確なフィールド名をハードコードしないでください。

## パス 2: 記録指向性検索

ユーザーがトランスクリプトで使えるリソース、再生リソースの記録を必要とするときにこのパスを使用します。
またはユーザー/日付範囲で検索結果を録画します。

### 前提条件

- `cloud_recording:read:list_user_recordings`
- `cloud_recording:read:content`

### ステップ1:録画リスト

``````text
recordings_list
  userId: "me" の使い方
  から: "2026-03-01"
  宛先: "2026-03-06"
  page_size: 50
``````

### ステップ2:記録リソースの取得

``````text
get_recording_resource
  会議: " MEETING_UUID_OR_RECORDING_ID"
``````

以下のような録画指向のデータが必要な場合は、これを使用してください。
- トランスクリプトのタイムライン
- 集計セグメント
- 次のステップセグメント
- 再生URL
- メタデータの記録

## パス間の選択

| おすすめ | 優先パス |
|------|----------------|
| トピックで検索するか、議論されたもの | `search_meetings` → `get_meeting_assets` |
| 会議・リンクされた資産の全てを把握 | `get_meeting_assets` |
| ユーザ/日付による記録の一覧 | `recordings_list` |
| 特定の会議のための記録指向のリソースをフェッチ | `get_recording_resource` |

## ダウンロード

返されたレコードリソースにダイレクトURLが含まれている場合は、同じベアラートークンで取得します。
デフォルトではURLが公開されていない。

## 問題への対処

**`search_meetings` は、行方不明のスコープで失敗します。**
- 追加 `meeting:read:search`

**`get_meeting_assets` は、行方不明のスコープで失敗します。**
- 追加 `meeting:read:assets`

**`recordings_list` は、行方不明のスコープで失敗します。**
- 追加 `cloud_recording:read:list_user_recordings`

**`get_recording_resource` は、行方不明のスコープで失敗します。**
- 追加 `cloud_recording:read:content`

**調査結果は、スパールまたは低品質です。**
- スマート録画と会議のまとめを有効にします
- 日付ウィンドウを広く表示
- 録画コンテンツの投稿を実際に求めている場合は、`recordings_list`に戻って落ちる

---

<details>
<summary>原文を開く</summary>

````text
# Transcript and Summary Retrieval

Use the Zoom MCP server when the goal is to search meeting content, retrieve meeting-linked
assets, or fetch recording-oriented resources after a meeting.

## Path 1: Semantic Search and Meeting Assets

Use this path when the user starts from content, topic, or time range.

### Prerequisites

- `meeting:read:search`
- `meeting:read:assets`
- AI Companion features such as **Smart Recording** and **Meeting Summary** enabled for useful recap data

### Step 1: Search meetings

```text
search_meetings
  q: "Q4 budget discussion"
  from: "2026-03-01"
  to: "2026-03-06"
  page_size: 20
```

### Step 2: Choose a meeting and retrieve assets

```text
get_meeting_assets
  meetingId: "MEETING_ID_OR_UUID"
```

Expect the result to contain a meeting-linked asset bundle. In practice, this can include:
- AI summary or recap-linked content
- recording references
- linked documents
- whiteboard links

Do not hardcode exact field names without checking a current live response.

## Path 2: Recording-Oriented Retrieval

Use this path when the user needs transcript-capable resources, recording playback resources,
or recording lookup by user/date range.

### Prerequisites

- `cloud_recording:read:list_user_recordings`
- `cloud_recording:read:content`

### Step 1: List recordings

```text
recordings_list
  userId: "me"
  from: "2026-03-01"
  to: "2026-03-06"
  page_size: 50
```

### Step 2: Retrieve recording resources

```text
get_recording_resource
  meetingId: "MEETING_UUID_OR_RECORDING_ID"
```

Use this when the user needs recording-oriented data such as:
- transcript timelines
- summary segments
- next-step segments
- playback URLs
- recording metadata

## Choosing Between the Paths

| Need | Preferred path |
|------|----------------|
| Search by topic or what was discussed | `search_meetings` → `get_meeting_assets` |
| Inspect all meeting-linked assets | `get_meeting_assets` |
| List recordings by user/date | `recordings_list` |
| Fetch recording-oriented resources for a specific meeting | `get_recording_resource` |

## Direct Downloads

If a returned recording resource includes a direct URL, fetch it with the same bearer token.
The URL is not public by default.

## Troubleshooting

**`search_meetings` fails with missing scope:**
- add `meeting:read:search`

**`get_meeting_assets` fails with missing scope:**
- add `meeting:read:assets`

**`recordings_list` fails with missing scope:**
- add `cloud_recording:read:list_user_recordings`

**`get_recording_resource` fails with missing scope:**
- add `cloud_recording:read:content`

**Search results are sparse or low quality:**
- enable Smart Recording and Meeting Summary
- widen the date window
- fall back to `recordings_list` if the user is really asking for post-meeting recording content
````

</details>
