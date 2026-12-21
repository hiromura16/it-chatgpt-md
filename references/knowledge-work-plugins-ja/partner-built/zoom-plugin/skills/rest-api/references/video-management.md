# Zoomビデオ管理 API

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/video-management.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/video-management.md`

# Zoomビデオ管理 API

Video Management の正規エンドポイント在庫。このファイルは、この製品領域の公式のZoom API Hub OpenAPIドキュメントをミラーリングします。

## キヤノンのソース

- OpenAPI JSON: リリース: https://developers.zoom.us/api-hub/video-management/methods/endpoints.json
- ベース URL: `https://api.zoom.us/v2`
- 認証の詳細: [authentication.md](authentication.md)

## 補足

- エンドポイントメソッドとパスは、公式のZoom API Hub `paths`オブジェクトから生成されます。
- スコープ名は、操作ごとに定義され、粒度スコープ名を頻繁に使用します。実装前に、API Hubの動作ページを正確なスコープにチェックします。
- エンドポイントの検出と在庫をこのファイルで使用してください。パス名の正当なソースとしてではなく、オーケストレーションパターンには `../examples/` を使用します。

## カバー

| メトリック | バリュー |
|--------|-------|
| エンドポイント操作 | 25 |
| パステンプレート | 11 |
| 投稿ナビゲーション | 5 |

## タグインデックス

| ツイート | オペレーション |
|-----|------------|
| チャンネル | 6 |
| コンテンツ | 1 |
| 許可の制限 | 4 |
| プレイリスト | 7 |
| 映像 | 7 |

## タグによるエンドポイント

### チャンネル

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| GET | `/video_management/channels` | チャンネルリスト | `listVideoChannels` |
| POST | `/video_management/channels` | チャネルを作成する | `createChannel` |
| DELETE | `/video_management/channels/{channelId}` | チャネルの削除 | `DeleteChannel` |
| GET | `/video_management/channels/{channelId}` | チャンネルの詳細を取得する | `getChannelDetail` |
| PATCH | `/video_management/channels/{channelId}` | チャンネル更新 | `UpdateVideoChannel` |
| PATCH | `/video_management/channels/{channelId}/actions` | チャネルアクション | `channelActions` |

### コンテンツ

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| POST | `/video_management/files` | アップロードファイルビデオ管理 | `uploadVODtFile` |

### 許可の制限

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/permissions` | チャネル権限の削除 | `DeleteChannelPermissions` |
| GET | `/video_management/channels/{channelId}/permissions` | チャンネル権限をリストする | `listChannelPermissions` |
| PATCH | `/video_management/channels/{channelId}/permissions` | チャンネル権限の更新 | `updateChannelPermissions` |
| POST | `/video_management/channels/{channelId}/permissions` | チャネル権限を作成する | `createChannelPermissions` |

### プレイリスト

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/playlists` | チャンネルプレイリストを削除します。 | `DeleteChannelPlaylists` |
| GET | `/video_management/channels/{channelId}/playlists` | チャンネルプレイリストを一覧表示 | `ListChannelPlaylists` |
| POST | `/video_management/channels/{channelId}/playlists` | チャンネルプレイリストの追加 | `AddChannelPlaylists` |
| GET | `/video_management/playlists` | プレイリストを一覧表示 | `ListPlaylists` |
| POST | `/video_management/playlists` | プレイリストを作成する | `createPlaylist` |
| DELETE | `/video_management/playlists/{playlistId}` | プレイリストを削除 | `DeletePlaylist` |
| PATCH | `/video_management/playlists/{playlistId}` | プレイリストの更新 | `UpdatePlaylist` |

### 映像

| メソッド | エンドポイント | 要点 | 操作ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/videos` | チャンネル動画の削除 | `DeleteChannelVideos` |
| GET | `/video_management/channels/{channelId}/videos` | チャンネル動画を一覧表示 | `ListChannelVideos` |
| POST | `/video_management/channels/{channelId}/videos` | チャンネル動画を追加 | `AddChannelVideos` |
| DELETE | `/video_management/playlists/{playlistId}/videos` | プレイリストのビデオを削除します。 | `DeletePlaylistVideos` |
| GET | `/video_management/playlists/{playlistId}/videos` | プレイリストの動画を一覧表示 | `ListPlaylistVideos` |
| POST | `/video_management/playlists/{playlistId}/videos` | playlist動画を追加 | `AddPlaylistVideos` |
| GET | `/video_management/videos` | すべての動画を一覧表示 | `ListAllVideos` |

---

<details>
<summary>原文を開く</summary>

````text
# Zoom Video Management API

Authoritative endpoint inventory for Video Management. This file mirrors the official Zoom API Hub OpenAPI document for this product area.

## Canonical Source

- OpenAPI JSON: https://developers.zoom.us/api-hub/video-management/methods/endpoints.json
- Base URL: `https://api.zoom.us/v2`
- Authentication details: [authentication.md](authentication.md)

## Notes

- Endpoint methods and paths below are generated from the official Zoom API Hub `paths` object.
- Scope names are defined per operation and frequently use granular scope names. Check the API Hub operation page for the exact scopes before implementation.
- Use this file for endpoint discovery and inventory. Use `../examples/` for orchestration patterns, not as the canonical source of path names.

## Coverage

| Metric | Value |
|--------|-------|
| Endpoint operations | 25 |
| Path templates | 11 |
| Tags | 5 |

## Tag Index

| Tag | Operations |
|-----|------------|
| Channels | 6 |
| files | 1 |
| Permissions | 4 |
| Playlists | 7 |
| Videos | 7 |

## Endpoints by Tag

### Channels

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| GET | `/video_management/channels` | List channels | `listVideoChannels` |
| POST | `/video_management/channels` | Create a channel | `createChannel` |
| DELETE | `/video_management/channels/{channelId}` | Delete channel | `DeleteChannel` |
| GET | `/video_management/channels/{channelId}` | Get channel details | `getChannelDetail` |
| PATCH | `/video_management/channels/{channelId}` | Update channel | `UpdateVideoChannel` |
| PATCH | `/video_management/channels/{channelId}/actions` | Channel actions | `channelActions` |

### files

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| POST | `/video_management/files` | Upload file for video management | `uploadVODtFile` |

### Permissions

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/permissions` | Delete channel permissions | `DeleteChannelPermissions` |
| GET | `/video_management/channels/{channelId}/permissions` | List channel permissions | `listChannelPermissions` |
| PATCH | `/video_management/channels/{channelId}/permissions` | Update channel permissions | `updateChannelPermissions` |
| POST | `/video_management/channels/{channelId}/permissions` | Create channel permissions | `createChannelPermissions` |

### Playlists

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/playlists` | Delete channel playlists | `DeleteChannelPlaylists` |
| GET | `/video_management/channels/{channelId}/playlists` | List channel playlists | `ListChannelPlaylists` |
| POST | `/video_management/channels/{channelId}/playlists` | Add channel playlists | `AddChannelPlaylists` |
| GET | `/video_management/playlists` | List playlists | `ListPlaylists` |
| POST | `/video_management/playlists` | Create a playlist | `createPlaylist` |
| DELETE | `/video_management/playlists/{playlistId}` | Delete playlist | `DeletePlaylist` |
| PATCH | `/video_management/playlists/{playlistId}` | Update playlist | `UpdatePlaylist` |

### Videos

| Method | Endpoint | Summary | Operation ID |
|--------|----------|---------|-------------|
| DELETE | `/video_management/channels/{channelId}/videos` | Delete channel videos | `DeleteChannelVideos` |
| GET | `/video_management/channels/{channelId}/videos` | List channel videos | `ListChannelVideos` |
| POST | `/video_management/channels/{channelId}/videos` | Add channel videos | `AddChannelVideos` |
| DELETE | `/video_management/playlists/{playlistId}/videos` | Delete playlist videos | `DeletePlaylistVideos` |
| GET | `/video_management/playlists/{playlistId}/videos` | List playlist videos | `ListPlaylistVideos` |
| POST | `/video_management/playlists/{playlistId}/videos` | Add playlist videos | `AddPlaylistVideos` |
| GET | `/video_management/videos` | List all videos | `ListAllVideos` |
````

</details>
