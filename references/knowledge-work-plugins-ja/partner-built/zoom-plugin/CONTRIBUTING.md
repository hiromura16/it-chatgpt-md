# Zoom開発者向けプラットフォームエージェントスキルの獲得

[総合目次](../../README.md) ｜ [Zoomの開発・連携](index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/CONTRIBUTING.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/CONTRIBUTING.md`

# Zoom開発者向けプラットフォームエージェントスキルの獲得

ご協力のほどよろしくお願いします!この文書は、これらのエージェントスキルに貢献するためのガイドラインを提供します。

## 貢献する道

これらのいずれかの方法で貢献することができます。

1. プルリクエストを改良で提出してください。
2. バグ、ギャップ、拡張のアイデアをGitHubで作成する。
3. [Zoom開発者フォーラム](https://devforum.zoom.us/) にリーチし、これらのエージェントのスキルに対するフィードバックと改善提案をします。

### 1. 報告書の課題
- ドキュメントのエラーや情報発信
- 使用事例やシナリオを欠く
- 正しいコード例

### 2. ドキュメントの改良
- typosを修正し、説明を明らかにする
- 不足しているコード例を追加
- SDKバージョンの更新

### 3. 新規スキルの追加
- 新規ユースケース
- 新しいプラットフォームのカバレッジ
- 新しい統合パターン

## 貢献プロセス

### 小さな変化(タイポ、明確化)のために

1. リポジトリをフォークする
2. 変更を加える
3. 明確な説明でプルリクエストを提出する

### より大きな変更(新しい使用例、スキル)

1. 提案された変更について最初に議論する問題を開きます
2. リポジトリをフォークする
3. 機能ブランチを作成する
4. スキルフォーマットのガイドラインを以下にフォローしてください
5. プルリクエストを提出する

## スキル形式ガイドライン

### SKILL.mdの構造

``````text
---
名前: スキル名
用途
  簡単な説明(1-3文)。
  このスキルを使用するときに含める。
---

# スキルタイトル

[PLAN.md のテンプレートに続くコンテンツ]
``````

### ガイドライン

1. **500行以下のSKILL.mdをキープ** - 詳細は`references/`に移動します。
2. **最大3つのディレクトリレベル** - `skill/references/file.md`
3. **コード例を添付** - 実際の作業コード開発者が使用できる
4. **ドキュメントのコツ** - 一般的な間違いと制限
5. **正式なソースへのリンク** - 優先Zoomドキュメント

### メンテナンスチェックリスト

ドキュメントやスキルの変更をマージする前に、このチェックリストを使用します。

1. 正しいスキルや製品フォルダを編集していることを確認してください。
2. スキルディレクトリーのエントリポイントとして `SKILL.md` をキープします。
3. たとえば、認証情報を含む場合、参照 `.env` 符号化した値ではなくキー。
4. マシンローカルの絶対パスや機械固有のエンドポイントをコミットしないでください。
5. ドキュメントの移動や名前変更後、関連する親`SKILL.md`ファイルからクロスリンクを更新します。
6. フロントマッターが正確であることを確認します: `name` , `description` および、 `triggers` , `argument-hint` または `user-invocable` などのオプションのフィールド。
7. デッドリンクを削除し、製品クレームを任意のリファクターまたはバージョンの更新後に固定します。
8. 少なくとも1つの親ナビゲーションファイルから、すべての新しいマークダウンファイルが到達可能であることを確認してください。
9. 予期しない追跡と明示的に名前を変更して、将来のアップデートは移行安全のままです。

### リポジトリのネーミング条約

- 正規のスキルフォルダー名を揃えて保存してください。 [skills/start/SKILL.md](skills/start/SKILL.ja.md) .
- 現在の正式フォルダには、以下が含まれます。
- `general`, `rest-api`, `webhooks`, `websockets`, `meeting-sdk`, `video-sdk`, `zoom-apps-sdk`
- `rtms`, `team-chat`, `ui-toolkit`, `cobrowse-sdk`, `oauth`, `zoom-mcp`
- `contact-center`, `virtual-agent`, `phone`, `rivet-sdk`, `probe-sdk`

### マークダウンリンクルール(必須)

- ローカルのドキュメント(例: `text -> docs/example.md` )に実際のマークダウンリンクを使用します。
- 関係グラフでカウントしたいときにローカルのドキュメント参照用のバックティックは使用しないでください。
- リポジトリに依存するパスを使う。マシンローカルの絶対パスをコミットしない(例 `/home/your-user/...`)。
- それぞれの新しい `.md` ファイルが少なくとも 1 つの親/インデックス/ `SKILL.md` ファイルからリンクする必要があります。

## 貢献のためのClaudeの使用

クラウデ(または他のAIアシスタント)を使用して、スキルを作成または改善することができます。

### 推奨ワークフロー

1. **研究フェーズ**
``````text
   [トピック] の公式Zoomドキュメントを研究します。
   開発者フォーラムで共通問題がないかご確認ください。
   作業コードの例を調べます。
``````

2. **ドラフトフェーズ**
``````text
   SKILL.mdテンプレートの後にスキルを作成します。
   実用的なコード例を同梱します。
   ドキュメントの既知の制限とロッチャ。
``````

3. **検証フェーズ**
``````text
   公式のZoom docsですべての情報をクロスチェックします。
   コード例を合成的に修正します。
   リンクが有効であることを確認してください。
``````

### クラウデ特異のヒント

- **具体的に** : 「RTMS の音声ストリーミング用ユースケースを S3 へ作成」ではなく「RTMS について書き込む」
- **コンテキストを提供** : 既存のスキルを例に共有する
- **ツイート** : 見直し案の作成と改善依頼
- **検証** : 人工知能の生成コンテンツを公式ソースで常にクロスチェック

### 何がクラウデが助けることができるか

| タスク | クラウデが助ける方法 |
|------|------------------|
| リサーチ | ドキュメント、フォーラム、GitHub を検索して情報を検索 |
| ドラフト | テンプレートの次の初期スキルコンテンツを作成する |
| コード例 | 作業コードスニペットを生成 |
| クロスレフェレンス | スキルを介した一貫性をチェック |
| フォーマット | マークダウンが正しいことを確認します |

### 人間の見直しが必要

| タスク | なぜ人間レビュー |
|------|------------------|
| 技術的な正確さ | AIは、APIや機能の実装を促す可能性があります。 |
| リアルワールド・ゲッチャ | 実際の開発経験から来られる |
| ビジネスロジック | Zoom固有の要件とポリシー |
| セキュリティの実践 | 正式な指導に対して検証しなければならない |

## 品質規格

### ドキドキ

- 公正な文書ですべてのクレームを検証
- 作業、テストされたコード例を含める
- 著名な制限文書
- 公正なリソースへのリンク
- 簡単な例と実用性を保ちましょう
- ドキュメントの移動または名前変更がまだインバウンドリンクを持っていることを確認してください
- 現在のプラグイン構造にマッチしない古いガイダンスを削除

### してはならない

- 統一された情報を含む
- ドキュメントされていない動作について推測する
- 許可なく独自のコードをコピー
- 通知なしで、古いAPIや非推奨APIを含める
- オーバーエンジン例

## 行動規範

- 敬意をもって、建設的である
- ドキュメントの改善に重点を置いています
- 適切なクレジットソース
- Zoomの開発者向けサービス利用規約に従ってください

## 質問?

- GitHub で貢献する質問をするには、GitHub の課題を開きます。
- 既存の問題をチェックして、新しいものを作成してください。
- 参加する [Zoom開発者フォーラム](https://devforum.zoom.us/) これらのエージェントのスキルに対するZoom固有の質問、フィードバック、改善要求

## ライセンス

貢献することで、あなたの貢献はMITライセンスの下でライセンスされるものと同意します。

---

<details>
<summary>原文を開く</summary>

````text
# Contributing to Zoom Developer Platform Agent Skills

Thank you for your interest in contributing! This document provides guidelines for contributing to these Agent Skills.

## Ways to Contribute

You can contribute in any of these ways:

1. Submit a pull request with improvements.
2. Raise an issue on GitHub for bugs, gaps, or enhancement ideas.
3. Reach out on the [Zoom Developer Forum](https://devforum.zoom.us/) with feedback and improvement suggestions for these agent skills.

### 1. Report Issues
- Documentation errors or outdated information
- Missing use cases or scenarios
- Incorrect code examples

### 2. Improve Documentation
- Fix typos and clarify explanations
- Add missing code examples
- Update for new SDK versions

### 3. Add New Skills
- New use cases
- New platform coverage
- New integration patterns

## Contribution Process

### For Small Changes (typos, clarifications)

1. Fork the repository
2. Make your changes
3. Submit a pull request with a clear description

### For Larger Changes (new use cases, skills)

1. Open an issue first to discuss the proposed change
2. Fork the repository
3. Create a feature branch
4. Follow the skill format guidelines below
5. Submit a pull request

## Skill Format Guidelines

### SKILL.md Structure

```markdown
---
name: skill-name
description: |
  Brief description (1-3 sentences).
  Include when to use this skill.
---

# Skill Title

[Content following the template in PLAN.md]
```

### Guidelines

1. **Keep SKILL.md under 500 lines** - Move details to `references/`
2. **Max 3 directory levels** - `skill/references/file.md`
3. **Include code examples** - Real, working code developers can use
4. **Document gotchas** - Common mistakes and limitations
5. **Link to official sources** - Prefer Zoom documentation

### Maintenance Checklist

Use this checklist before merging documentation or skill changes:

1. Confirm you are editing the correct skill or product folder.
2. Keep `SKILL.md` as the entrypoint in every skill directory.
3. If examples include credentials, reference `.env` keys rather than hardcoded values.
4. Never commit machine-local absolute paths or machine-specific endpoints.
5. After moving or renaming docs, update cross-links from the relevant parent `SKILL.md` files.
6. Verify frontmatter stays accurate: `name`, `description`, and any optional fields such as `triggers`, `argument-hint`, or `user-invocable`.
7. Remove dead links and stale product claims after any refactor or version update.
8. Make sure every new markdown file is reachable from at least one parent navigation file.
9. Track deprecations and renames explicitly so future updates remain migration-safe.

### Repository Naming Conventions

- Keep canonical skill folder names aligned with [skills/start/SKILL.md](skills/start/SKILL.md).
- Current canonical folders include:
- `general`, `rest-api`, `webhooks`, `websockets`, `meeting-sdk`, `video-sdk`, `zoom-apps-sdk`
- `rtms`, `team-chat`, `ui-toolkit`, `cobrowse-sdk`, `oauth`, `zoom-mcp`
- `contact-center`, `virtual-agent`, `phone`, `rivet-sdk`, `probe-sdk`

### Markdown Linking Rules (Required)

- Use real markdown links for local docs (for example: `text -> docs/example.md`).
- Do not use backticks for local doc references if you want them counted in relationship graphs.
- Use repository-relative paths; do not commit machine-local absolute paths (for example `/home/your-user/...`).
- Every new `.md` file should be linked from at least one parent/index/`SKILL.md` file.

## Using Claude for Contributions

You can use Claude (or other AI assistants) to help create or improve skills:

### Recommended Workflow

1. **Research Phase**
   ```
   Research the official Zoom documentation for [topic].
   Check the developer forum for common issues.
   Find working code examples.
   ```

2. **Drafting Phase**
   ```
   Create a skill following the SKILL.md template.
   Include practical code examples.
   Document known limitations and gotchas.
   ```

3. **Validation Phase**
   ```
   Cross-check all information with official Zoom docs.
   Verify code examples are syntactically correct.
   Ensure links are valid.
   ```

### Claude-Specific Tips

- **Be specific**: "Create a use case for RTMS audio streaming to S3" not "write about RTMS"
- **Provide context**: Share relevant existing skills as examples
- **Iterate**: Review drafts and ask for improvements
- **Verify**: Always cross-check AI-generated content with official sources

### What Claude Can Help With

| Task | How Claude Helps |
|------|------------------|
| Research | Search docs, forums, GitHub for information |
| Drafting | Create initial skill content following templates |
| Code examples | Generate working code snippets |
| Cross-referencing | Check consistency across skills |
| Formatting | Ensure markdown is correct |

### What Requires Human Review

| Task | Why Human Review |
|------|------------------|
| Technical accuracy | AI may hallucinate APIs or features |
| Real-world gotchas | Comes from actual development experience |
| Business logic | Zoom-specific requirements and policies |
| Security practices | Must be verified against official guidance |

## Quality Standards

### Do

- Verify all claims with official documentation
- Include working, tested code examples
- Document known limitations prominently
- Link to official resources
- Keep examples simple and practical
- Check that moved or renamed docs still have inbound links
- Remove outdated guidance that no longer matches the current plugin structure

### Don't

- Include unverified information
- Speculate about undocumented behavior
- Copy proprietary code without permission
- Include outdated or deprecated APIs without noting it
- Over-engineer examples

## Code of Conduct

- Be respectful and constructive
- Focus on improving the documentation
- Credit sources appropriately
- Follow Zoom's developer terms of service

## Questions?

- Open a GitHub issue for questions about contributing
- Check existing issues before creating new ones
- Join the [Zoom Developer Forum](https://devforum.zoom.us/) for Zoom-specific questions, feedback, and improvement requests for these agent skills

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
````

</details>
