# ZoomグラフQL API (ベータ)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/references/graphql.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/references/graphql.md`

# ZoomグラフQL API (ベータ)

グラフQL と REST の代替として柔軟なデータクエリ。

## 概要

Zoom GraphQL APIは、Zoomデータのクエリとミュートのエンドポイントを1つ提供しています。REST APIとは異なり、GramQLでは、必要なデータを正確にリクエストできます。

**状態** : ベータ(登録が必要です)

## 重要な URL

| リソース | URL |
|----------|-----|
| **プレイグラウンド** | https://nws.zoom.us/graphql/playground |
| **ベータサインアップ** | https://beta.zoom.us/key/GRAPHQL |
| **エンドポイント** | `https://api.zoom.us/graphql` |

## グラフQL と REST

| 機能 | REST API の | グラフQL API |
|---------|----------|-------------|
| エンドポイント | 600+エンドポイント | シングルエンドポイント |
| データ取得 | エンドポイントごとのデータの固定 | クライアントは、正確なフィールドを指定 |
| 複数のリソース | 複数のリクエスト | シングルリクエスト |
| 過剰取得 | シェア | 排除 |
| シュネマ | オプション (OpenAPI) | 必須、強くタイプされる |
| 学習曲線 | ダウンロー | より高く |

## 認証

OAuth 2.0 と同じ REST API:

``````text
const headers = {
  'Authorization': `Bearer ${accessToken}`,
  'Content-Type': 'application/json'
};
``````

- Server-to-Server OAuth 対応
- ユーザー権限 OAuth をサポート
- 1時間有効なアクセストークン

## 利用可能なエンティティティ

| エントリー | クエリ | ミュテーション |
|--------|-------|----------|
| ユーザー | ✅ | ✅ |
| 会議 | ✅ | パーティクル |
| ウェビナー | ✅ | パーティクル |
| チャットチャネル | パーティクル | - |
| クラウドレコーディング | ✅ | - |
| ダッシュボード | ✅ | - |
| グループ | パーティクル | - |
| レポート | パーティクル | - |

**注意:** : グラフQL では、すべての REST エンドポイントが利用できず (beta)。

## クエリ例

### ユーザリスト

``````text
query ListUsers {
  users(first: 100) {
    edges {
      node {
        id
        firstName
        lastName
        email
        department
        type
        status
      }
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
``````

### ユーザー情報の取得

``````text
query GetUser($userId: ID!) {
  user(id: $userId) {
    id
    firstName
    lastName
    email
    department
    timezone
    type
    createdAt
    lastLoginTime
  }
}
``````

変数:
``````text
{
  "userId": "user_abc123"
}
``````

### リストミーティング

``````text
query ListMeetings($userId: ID!) {
  user(id: $userId) {
    meetings(first: 50) {
      edges {
        node {
          id
          topic
          type
          startTime
          duration
          timezone
          joinUrl
        }
      }
    }
  }
}
``````

### 参加者と会いましょう

``````text
query GetMeetingDetails($meetingId: ID!) {
  meeting(id: $meetingId) {
    id
    topic
    type
    startTime
    duration
    host {
      id
      firstName
      lastName
      email
    }
    participants {
      edges {
        node {
          id
          name
          email
          joinTime
          leaveTime
        }
      }
    }
  }
}
``````

### レコーディングを取得する

``````text
query GetRecordings($userId: ID!, $from: DateTime!, $to: DateTime!) {
  user(id: $userId) {
    recordings(from: $from, to: $to, first: 50) {
      edges {
        node {
          id
          topic
          startTime
          duration
          totalSize
          recordingFiles {
            id
            fileType
            fileSize
            downloadUrl
          }
        }
      }
    }
  }
}
``````

## 突然変流例

### ユーザの作成

``````text
mutation CreateUser($input: UserCreateInput!) {
  createUser(input: $input) {
    id
    email
    firstName
    lastName
    type
  }
}
``````

変数:
``````text
{
  "input": {
    "action": "CUST_CREATE",
    "userInfo": {
      "email": "newuser@example.com",
      "firstName": "John",
      "lastName": "Doe",
      "type": "BASIC"
    }
  }
}
``````

### 更新ユーザー

``````text
mutation UpdateUser($userId: ID!, $input: UserUpdateInput!) {
  updateUser(id: $userId, input: $input) {
    id
    firstName
    lastName
    department
  }
}
``````

変数:
``````text
{
  "userId": "user_abc123",
  "input": {
    "firstName": "Jonathan",
    "department": "Engineering"
  }
}
``````

## リクエストの作成

### JavaScript/Node.js

``````text
async function graphqlQuery(query, variables = {}) {
  const response = await fetch('https://api.zoom.us/graphql', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      query: query,
      variables: variables
    })
  });
  
  const result = await response.json();
  
  if (result.errors) {
    throw new Error(result.errors[0].message);
  }
  
  return result.data;
}

// 使い方
const users = await graphqlQuery(`
  query {
    users(first: 10) {
      edges {
        node {
          id
          email
          firstName
          lastName
        }
      }
    }
  }
`);

console.log(users.users.edges);
``````

### フィードバック

``````text
import requests

def graphql_query(query, variables=None):
    response = requests.post(
        'https://api.zoom.us/graphql',
        headers={
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        },
        json={
            'query': query,
            'variables': variables or {}
        }
    )
    
    result = response.json()
    
    if 'errors' in result:
        raise Exception(result['errors'][0]['message'])
    
    return result['data']

# 使い方
users = graphql_query('''
    query {
        users(first: 10) {
            edges {
                node {
                    id
                    email
                }
            }
        }
    }
''')
``````

### cURL

``````text
curl -X POST https://api.zoom.us/graphql \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "query { users(first: 10) { edges { node { id email } } } }"
  }'
``````

## パージネーション

グラフQL はカーソルベースのペジネーションを使用します。

``````text
query PaginatedUsers($cursor: String) {
  users(first: 100, after: $cursor) {
    edges {
      node {
        id
        email
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
``````

すべてのページをフェッチ:

``````text
async function fetchAllUsers() {
  let allUsers = [];
  let cursor = null;
  let hasNextPage = true;
  
  while (hasNextPage) {
    const result = await graphqlQuery(
      `query($cursor: String) {
        users(first: 100, after: $cursor) {
          edges {
            node { id email firstName lastName }
          }
          pageInfo {
            hasNextPage
            endCursor
          }
        }
      }`,
      { cursor }
    );
    
    allUsers.push(...result.users.edges.map(e => e.node));
    hasNextPage = result.users.pageInfo.hasNextPage;
    cursor = result.users.pageInfo.endCursor;
  }
  
  return allUsers;
}
``````

## エラー処理

GraphQL は HTTP 200 を常に返します。 エラーはレスポンスボディに含まれています:

``````text
{
  "data": null,
  "errors": [
    {
      "message": "User not found",
      "locations": [{ "line": 2, "column": 3 }],
      "path": ["user"],
      "extensions": {
        "code": "NOT_FOUND"
      }
    }
  ]
}
``````

ハンドルの間違い:

``````text
async function safeQuery(query, variables) {
  const response = await fetch('https://api.zoom.us/graphql', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ query, variables })
  });
  
  const result = await response.json();
  
  if (result.errors && result.errors.length > 0) {
    const error = result.errors[0];
    console.error(`GraphQL Error: ${error.message}`);
    console.error(`Code: ${error.extensions?.code}`);
    throw new Error(error.message);
  }
  
  return result.data;
}
``````

## GraphQLとRESTを使用するとき

### グラフQL を使う場合:
- 複雑なネストされたデータから特定のフィールドを取得する
- 複数の関連クエリを1つのリクエストで作成する
- 帯域幅の問題が発生したモバイルアプリの構築
- 相互接続されたユーザー、会議、ウェビナーデータを扱う
- APIの試作と探索

### REST を使う場合:
- 600以上のエンドポイント(グラフQLカバレッジ不完全)にアクセスする必要があります。
- シンプルなCRUDアプリケーションの構築
- HTTPキャッシュを要求して下さい
- チームがGraphQLと非有力です
- 生産安定性は重要な(グラフQLはベータです)

## プレイグラウンド

https://nws.zoom.us/graphql/playground の GraphQL プレイグラウンドは、以下を提供します。
- インタラクティブなクエリエディタ
- 自動補完と構文ハイライト
- クエリ履歴
- 組み込みドキュメント
- スキーマの探検家

**注意:** : ベータアクセスが必要です。

## 制限事項(ベータ版)

| 制限事項 | 補足 |
|------------|-------|
| カバー | REST エンドポイントがすべて利用可能でない |
| 安定性 | ベータ - 機能が変更される可能性があります |
| 交通アクセス | 明示的なベータサインアップが必要です |
| ドキュメント | RESTよりも少ない包括的 |

## 参考資料

- **プレイグラウンド**: https://nws.zoom.us/graphql/playground
- **ベータサインアップ**: https://beta.zoom.us/key/GRAPHQL
- **ポストマンコレクション**: https://www.postman.com/zoom-developer/zoom-public-workspace/collection/2ub5ygf/zoom-graphql-collection-beta
- **ブログ投稿**: https://dev.to/zoom/the-zoom-graphql-api-playground-your-new-favorite-development-tool-59n5

---

<details>
<summary>原文を開く</summary>

````text
# Zoom GraphQL API (Beta)

Flexible data queries with GraphQL as an alternative to REST.

## Overview

Zoom GraphQL API provides a single endpoint for querying and mutating Zoom data. Unlike REST APIs with fixed endpoints, GraphQL allows you to request exactly the data you need.

**Status**: Beta (requires signup)

## Key URLs

| Resource | URL |
|----------|-----|
| **Playground** | https://nws.zoom.us/graphql/playground |
| **Beta Signup** | https://beta.zoom.us/key/GRAPHQL |
| **Endpoint** | `https://api.zoom.us/graphql` |

## GraphQL vs REST

| Feature | REST API | GraphQL API |
|---------|----------|-------------|
| Endpoints | 600+ endpoints | Single endpoint |
| Data fetching | Fixed data per endpoint | Client specifies exact fields |
| Multiple resources | Multiple requests | Single request |
| Over-fetching | Common | Eliminated |
| Schema | Optional (OpenAPI) | Mandatory, strongly typed |
| Learning curve | Lower | Higher |

## Authentication

Same OAuth 2.0 as REST API:

```javascript
const headers = {
  'Authorization': `Bearer ${accessToken}`,
  'Content-Type': 'application/json'
};
```

- Server-to-Server OAuth supported
- User-authorized OAuth supported
- Access tokens valid for 1 hour

## Available Entities

| Entity | Query | Mutation |
|--------|-------|----------|
| Users | ✅ | ✅ |
| Meetings | ✅ | Partial |
| Webinars | ✅ | Partial |
| Chat Channels | Partial | - |
| Cloud Recordings | ✅ | - |
| Dashboards | ✅ | - |
| Groups | Partial | - |
| Reports | Partial | - |

**Note**: Not all REST endpoints are available in GraphQL yet (beta).

## Query Examples

### List Users

```graphql
query ListUsers {
  users(first: 100) {
    edges {
      node {
        id
        firstName
        lastName
        email
        department
        type
        status
      }
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

### Get User Details

```graphql
query GetUser($userId: ID!) {
  user(id: $userId) {
    id
    firstName
    lastName
    email
    department
    timezone
    type
    createdAt
    lastLoginTime
  }
}
```

Variables:
```json
{
  "userId": "user_abc123"
}
```

### List Meetings

```graphql
query ListMeetings($userId: ID!) {
  user(id: $userId) {
    meetings(first: 50) {
      edges {
        node {
          id
          topic
          type
          startTime
          duration
          timezone
          joinUrl
        }
      }
    }
  }
}
```

### Get Meeting with Participants

```graphql
query GetMeetingDetails($meetingId: ID!) {
  meeting(id: $meetingId) {
    id
    topic
    type
    startTime
    duration
    host {
      id
      firstName
      lastName
      email
    }
    participants {
      edges {
        node {
          id
          name
          email
          joinTime
          leaveTime
        }
      }
    }
  }
}
```

### Get Recordings

```graphql
query GetRecordings($userId: ID!, $from: DateTime!, $to: DateTime!) {
  user(id: $userId) {
    recordings(from: $from, to: $to, first: 50) {
      edges {
        node {
          id
          topic
          startTime
          duration
          totalSize
          recordingFiles {
            id
            fileType
            fileSize
            downloadUrl
          }
        }
      }
    }
  }
}
```

## Mutation Examples

### Create User

```graphql
mutation CreateUser($input: UserCreateInput!) {
  createUser(input: $input) {
    id
    email
    firstName
    lastName
    type
  }
}
```

Variables:
```json
{
  "input": {
    "action": "CUST_CREATE",
    "userInfo": {
      "email": "newuser@example.com",
      "firstName": "John",
      "lastName": "Doe",
      "type": "BASIC"
    }
  }
}
```

### Update User

```graphql
mutation UpdateUser($userId: ID!, $input: UserUpdateInput!) {
  updateUser(id: $userId, input: $input) {
    id
    firstName
    lastName
    department
  }
}
```

Variables:
```json
{
  "userId": "user_abc123",
  "input": {
    "firstName": "Jonathan",
    "department": "Engineering"
  }
}
```

## Making Requests

### JavaScript/Node.js

```javascript
async function graphqlQuery(query, variables = {}) {
  const response = await fetch('https://api.zoom.us/graphql', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      query: query,
      variables: variables
    })
  });
  
  const result = await response.json();
  
  if (result.errors) {
    throw new Error(result.errors[0].message);
  }
  
  return result.data;
}

// Usage
const users = await graphqlQuery(`
  query {
    users(first: 10) {
      edges {
        node {
          id
          email
          firstName
          lastName
        }
      }
    }
  }
`);

console.log(users.users.edges);
```

### Python

```python
import requests

def graphql_query(query, variables=None):
    response = requests.post(
        'https://api.zoom.us/graphql',
        headers={
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        },
        json={
            'query': query,
            'variables': variables or {}
        }
    )
    
    result = response.json()
    
    if 'errors' in result:
        raise Exception(result['errors'][0]['message'])
    
    return result['data']

# Usage
users = graphql_query('''
    query {
        users(first: 10) {
            edges {
                node {
                    id
                    email
                }
            }
        }
    }
''')
```

### cURL

```bash
curl -X POST https://api.zoom.us/graphql \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "query { users(first: 10) { edges { node { id email } } } }"
  }'
```

## Pagination

GraphQL uses cursor-based pagination:

```graphql
query PaginatedUsers($cursor: String) {
  users(first: 100, after: $cursor) {
    edges {
      node {
        id
        email
      }
      cursor
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

Fetching all pages:

```javascript
async function fetchAllUsers() {
  let allUsers = [];
  let cursor = null;
  let hasNextPage = true;
  
  while (hasNextPage) {
    const result = await graphqlQuery(
      `query($cursor: String) {
        users(first: 100, after: $cursor) {
          edges {
            node { id email firstName lastName }
          }
          pageInfo {
            hasNextPage
            endCursor
          }
        }
      }`,
      { cursor }
    );
    
    allUsers.push(...result.users.edges.map(e => e.node));
    hasNextPage = result.users.pageInfo.hasNextPage;
    cursor = result.users.pageInfo.endCursor;
  }
  
  return allUsers;
}
```

## Error Handling

GraphQL always returns HTTP 200. Errors are in the response body:

```json
{
  "data": null,
  "errors": [
    {
      "message": "User not found",
      "locations": [{ "line": 2, "column": 3 }],
      "path": ["user"],
      "extensions": {
        "code": "NOT_FOUND"
      }
    }
  ]
}
```

Handle errors:

```javascript
async function safeQuery(query, variables) {
  const response = await fetch('https://api.zoom.us/graphql', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ query, variables })
  });
  
  const result = await response.json();
  
  if (result.errors && result.errors.length > 0) {
    const error = result.errors[0];
    console.error(`GraphQL Error: ${error.message}`);
    console.error(`Code: ${error.extensions?.code}`);
    throw new Error(error.message);
  }
  
  return result.data;
}
```

## When to Use GraphQL vs REST

### Use GraphQL When:
- Fetching specific fields from complex nested data
- Making multiple related queries in one request
- Building mobile apps where bandwidth matters
- Working with interconnected user, meeting, webinar data
- Prototyping and exploring the API

### Use REST When:
- Need access to all 600+ endpoints (GraphQL coverage incomplete)
- Building simple CRUD applications
- Require HTTP caching
- Team is unfamiliar with GraphQL
- Production stability is critical (GraphQL is beta)

## Playground

The GraphQL Playground at https://nws.zoom.us/graphql/playground provides:
- Interactive query editor
- Auto-complete and syntax highlighting
- Query history
- Embedded documentation
- Schema explorer

**Note**: Requires beta access.

## Limitations (Beta)

| Limitation | Notes |
|------------|-------|
| Coverage | Not all REST endpoints available |
| Stability | Beta - features may change |
| Access | Requires explicit beta signup |
| Documentation | Less comprehensive than REST |

## Resources

- **Playground**: https://nws.zoom.us/graphql/playground
- **Beta Signup**: https://beta.zoom.us/key/GRAPHQL
- **Postman Collection**: https://www.postman.com/zoom-developer/zoom-public-workspace/collection/2ub5ygf/zoom-graphql-collection-beta
- **Blog Post**: https://dev.to/zoom/the-zoom-graphql-api-playground-your-new-favorite-development-tool-59n5
````

</details>
