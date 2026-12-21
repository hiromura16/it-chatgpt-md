# 検索対象を管理する

[総合目次](../../../README.md) ｜ [社内横断検索](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/source-management/SKILL.md)

> 日本語訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`enterprise-search/skills/source-management/SKILL.md`

**スキル名**　`source-management`

**説明**　社内横断検索で使うMCP接続先を管理する。使える情報源を検出し、新規接続を利用者に案内し、検索先の優先順位を管理しながら、リクエスト回数の制限に配慮する。

**利用者による直接呼び出し**　不可（`user-invocable: false`）

# 情報源の管理

> 見慣れない仮の名称がある場合や、接続済みのツールを確認する場合は、[CONNECTORS.md](../../CONNECTORS.md)を参照してください。

利用可能な情報源を把握し、新しい情報源への接続を支援し、各情報源への問い合わせ方法を管理する。

## 利用可能な情報源の確認

利用可能なツールからMCPで接続済みの情報源を判定する。情報源ごとに対応するMCPツール群がある。

| 情報源 | 主な機能 |
|--------|-----------------|
| **`~~chat`** | メッセージ検索、チャンネルとスレッドの閲覧 |
| **`~~email`** | メッセージ検索、個々のメールの閲覧 |
| **`~~cloud storage`** | ファイル検索、文書の内容の取得 |
| **`~~project tracker`** | タスク検索、入力候補の検索 |
| **`~~CRM`** | レコードの照会（取引先、連絡先、商談） |
| **`~~knowledge base`** | 意味に基づく検索、キーワード検索 |

該当の接頭辞を持つツールが使えれば、その情報源は接続済みで検索できる。

## 情報源への接続方法を案内する

利用者が検索しようとしたときに接続済みの情報源が少ない、またはひとつもない場合は以下のように案内する。

```
現在接続している情報源は[N]件です。[一覧]

検索範囲を広げるには、MCP設定で情報源を追加できます。
- ~~chat　メッセージ、スレッド、チャンネル
- ~~email　メール、やり取り、添付ファイル
- ~~cloud storage　文書、表計算シート、スライド
- ~~project tracker　タスク、プロジェクト、マイルストーン
- ~~CRM　取引先、連絡先、商談
- ~~knowledge base　Wikiページ、ナレッジベースの記事

接続する情報源が増えるほど検索結果の網羅性が高まります。
```

未接続の特定のツールについて利用者から聞かれた場合は以下のように案内する。

```
[ツール名]は現在接続されていません。以下の手順で追加できます。
1. MCP設定を開きます。
2. [ツール名]のMCPサーバー設定を追加します。
3. 指示に従って認証します。

接続すると、次回から自動的に検索対象に含まれます。
```

## 情報源の優先順位

問い合わせの種類によって優先すべき情報源が異なる。次の順位は結果の重み付けに使う。順位が低い情報源も検索対象に含める。

### 問い合わせの種類別

**決定事項**（「〜について何を決めたか」）

```
1. ~~chat（決定に至った会話）
2. ~~email（決定の確認、告知）
3. ~~cloud storage（議事録、決定履歴）
4. Wiki（決定事項を文書化している場合）
5. タスク管理（タスクに決定事項を記録している場合）
```

**現状**（「〜の状況はどうか」）

```
1. タスク管理（~~project tracker、正式な状態）
2. ~~chat（リアルタイムの議論）
3. ~~cloud storage（状況をまとめた文書、報告書）
4. ~~email（進捗報告メール）
5. Wiki（プロジェクトページ）
```

**文書**（「〜の文書はどこか」）

```
1. ~~cloud storage（文書の主な保管場所）
2. Wiki・~~knowledge base（ナレッジベース）
3. ~~email（メールで共有された文書）
4. ~~chat（チャンネルで共有された文書）
5. タスク管理（タスクからリンクされた文書）
```

**人物**（「〜を担当している人は」「〜に詳しい人は」）

```
1. ~~chat（メッセージの投稿者、チャンネルのメンバー）
2. タスク管理（タスクの担当者）
3. ~~cloud storage（文書の著者、共同編集者）
4. ~~CRM（取引先の担当者、連絡先）
5. ~~email（メールのやり取りに参加した人）
```

**事実・方針**（「〜に関する当社の方針は」）

```
1. Wiki・~~knowledge base（公式文書）
2. ~~cloud storage（方針を示す文書、ハンドブック）
3. ~~email（方針の告知）
4. ~~chat（方針に関する議論）
```

### 既定の優先順位（一般的な問い合わせ）

問い合わせの種類が不明な場合は次の順にする。

```
1. ~~chat（件数が最多で即時性が最も高い）
2. ~~email（正式な連絡）
3. ~~cloud storage（文書とファイル）
4. Wiki・~~knowledge base（体系化された知識）
5. タスク管理（作業項目）
6. CRM（顧客データ）
```

## リクエスト回数の制限への配慮

MCP接続先にはリクエスト回数の制限がある場合がある。次のように対処する。

### 検出

制限に達した際の典型的な応答は以下のとおり。

- HTTP 429の応答
- 「rate limit」（回数制限）、「too many requests」（要求過多）、「quota exceeded」（割り当て超過）を含むエラーメッセージ
- 速度を制限された応答や遅延した応答

### 対処

特定の情報源で制限に達した場合は次のようにする。

1. **すぐには再試行しない。** 制限を守る。
2. **ほかの情報源で検索を続ける。** 検索全体を止めない。
3. **利用者に知らせる。**

```
注記　[情報源]で一時的にリクエスト回数の制限に達しています。
以下は[ほかの情報源]の結果です。数分後に再試行すれば[情報源]も含められます。
```

4. **ダイジェストの場合**　調査の途中で制限に達したら、それまでに確認できた期間を明記する。

### 予防

- 不要なAPI呼び出しを避ける。検索する前に、その情報源に関連結果がありそうか確認する。
- 可能なら検索範囲を絞って問い合わせる。
- ダイジェストでは、APIが対応していればリクエストをまとめて送る。
- キャッシュを考慮する。直前に実施した検索と同じ問い合わせをすぐに繰り返さない。

## 情報源の稼働状況

セッション中に各情報源の利用可否を追跡する。

```
情報源の状態
  ~~chat             ✓ 利用可能
  ~~email            ✓ 利用可能
  ~~cloud storage    ✓ 利用可能
  ~~project tracker  ✗ 未接続
  ~~CRM              ✗ 未接続
  ~~knowledge base   ⚠ 回数制限中（2分後に再試行）
```

検索結果の報告には検索した情報源を記載し、回答の対象範囲が利用者に分かるようにする。

## 独自の情報源を追加する

この社内横断検索プラグインはMCP接続のあるすべての情報源で動作する。新しいMCPサーバーが利用可能になれば、`.mcp.json` の設定に追加できる。検索コマンドとダイジェストコマンドは、利用可能なツールに基づき、新しい情報源を自動検出して対象に含める。

追加手順は次のとおり。

1. `.mcp.json` にMCPサーバー設定を追加する。
2. 必要に応じて認証する。
3. 次回からの検索に情報源が自動的に含まれる。

---

<details>
<summary>原文を開く</summary>

````text
---
name: source-management
description: Manages connected MCP sources for enterprise search. Detects available sources, guides users to connect new ones, handles source priority ordering, and manages rate limiting awareness.
user-invocable: false
---

# Source Management

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Knows what sources are available, helps connect new ones, and manages how sources are queried.

## Checking Available Sources

Determine which MCP sources are connected by checking available tools. Each source corresponds to a set of MCP tools:

| Source | Key capabilities |
|--------|-----------------|
| **~~chat** | Search messages, read channels and threads |
| **~~email** | Search messages, read individual emails |
| **~~cloud storage** | Search files, fetch document contents |
| **~~project tracker** | Search tasks, typeahead search |
| **~~CRM** | Query records (accounts, contacts, opportunities) |
| **~~knowledge base** | Semantic search, keyword search |

If a tool prefix is available, the source is connected and searchable.

## Guiding Users to Connect Sources

When a user searches but has few or no sources connected:

```
You currently have [N] source(s) connected: [list].

To expand your search, you can connect additional sources in your MCP settings:
- ~~chat — messages, threads, channels
- ~~email — emails, conversations, attachments
- ~~cloud storage — docs, sheets, slides
- ~~project tracker — tasks, projects, milestones
- ~~CRM — accounts, contacts, opportunities
- ~~knowledge base — wiki pages, knowledge base articles

The more sources you connect, the more complete your search results.
```

When a user asks about a specific tool that is not connected:

```
[Tool name] isn't currently connected. To add it:
1. Open your MCP settings
2. Add the [tool] MCP server configuration
3. Authenticate when prompted

Once connected, it will be automatically included in future searches.
```

## Source Priority Ordering

Different query types benefit from searching certain sources first. Use these priorities to weight results, not to skip sources:

### By Query Type

**Decision queries** ("What did we decide..."):
```
1. ~~chat (conversations where decisions happen)
2. ~~email (decision confirmations, announcements)
3. ~~cloud storage (meeting notes, decision logs)
4. Wiki (if decisions are documented)
5. Task tracker (if decisions are captured in tasks)
```

**Status queries** ("What's the status of..."):
```
1. Task tracker (~~project tracker — authoritative status)
2. ~~chat (real-time discussion)
3. ~~cloud storage (status docs, reports)
4. ~~email (status update emails)
5. Wiki (project pages)
```

**Document queries** ("Where's the doc for..."):
```
1. ~~cloud storage (primary doc storage)
2. Wiki / ~~knowledge base (knowledge base)
3. ~~email (docs shared via email)
4. ~~chat (docs shared in channels)
5. Task tracker (docs linked to tasks)
```

**People queries** ("Who works on..." / "Who knows about..."):
```
1. ~~chat (message authors, channel members)
2. Task tracker (task assignees)
3. ~~cloud storage (doc authors, collaborators)
4. ~~CRM (account owners, contacts)
5. ~~email (email participants)
```

**Factual/Policy queries** ("What's our policy on..."):
```
1. Wiki / ~~knowledge base (official documentation)
2. ~~cloud storage (policy docs, handbooks)
3. ~~email (policy announcements)
4. ~~chat (policy discussions)
```

### Default Priority (General Queries)

When query type is unclear:
```
1. ~~chat (highest volume, most real-time)
2. ~~email (formal communications)
3. ~~cloud storage (documents and files)
4. Wiki / ~~knowledge base (structured knowledge)
5. Task tracker (work items)
6. CRM (customer data)
```

## Rate Limiting Awareness

MCP sources may have rate limits. Handle them gracefully:

### Detection

Rate limit responses typically appear as:
- HTTP 429 responses
- Error messages mentioning "rate limit", "too many requests", or "quota exceeded"
- Throttled or delayed responses

### Handling

When a source is rate limited:

1. **Do not retry immediately** — respect the limit
2. **Continue with other sources** — do not block the entire search
3. **Inform the user**:
```
Note: [Source] is temporarily rate limited. Results below are from
[other sources]. You can retry in a few minutes to include [source].
```
4. **For digests** — if rate limited mid-scan, note which time range was covered before the limit hit

### Prevention

- Avoid unnecessary API calls — check if the source is likely to have relevant results before querying
- Use targeted queries over broad scans when possible
- For digests, batch requests where the API supports it
- Cache awareness: if a search was just run, avoid re-running the same query immediately

## Source Health

Track source availability during a session:

```
Source Status:
  ~~chat:        ✓ Available
  ~~email:        ✓ Available
  ~~cloud storage:  ✓ Available
  ~~project tracker:        ✗ Not connected
  ~~CRM:   ✗ Not connected
  ~~knowledge base:      ⚠ Rate limited (retry in 2 min)
```

When reporting search results, include which sources were searched so the user knows the scope of the answer.

## Adding Custom Sources

The enterprise search plugin works with any MCP-connected source. As new MCP servers become available, they can be added to the `.mcp.json` configuration. The search and digest commands will automatically detect and include new sources based on available tools.

To add a new source:
1. Add the MCP server configuration to `.mcp.json`
2. Authenticate if required
3. The source will be included in subsequent searches automatically
````

</details>
