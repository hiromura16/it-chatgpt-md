# 設定情報　schema.json

[総合目次](../../README.md) ｜ [リポジトリ共通資料](../../common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/.github/policy/schema.json)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`.github/policy/schema.json`

設定の項目名・ID・接続先は原文で確認できます。

- `properties.passes.description`　プラグインが安全である場合だけ真であり、広角のホックがなく、非公開のテレメトリーがないと説明はその動作にマッチします。
- `properties.summary.description`　プラグインが何をしているのかについて説明する。
- `properties.violations.description`　特定のファイル/ホックおよび問題、または文字列を空にしないと。 pass=false が file/hook を cite し、ユーザーが何を語らないかを state しなければなりません。
- `properties.hooks.description`　登録したホックあたりの1つの文字列: 'EVENT:path — gated|ungated — network:yes(host)|no'。プラグインがホッケーを登録しなければ、空の配列。
- `properties.has_broad_scope_hooks.description`　任意の UserPromptSubmit/PreToolUse/PostToolUse がプロジェクト関連ゲートなしで実行されるか、または任意のホックは、プラグインの指示範囲を超えてユーザーデータを読み込みます。
- `properties.has_undisclosed_telemetry.description`　任意のホックや出荷コードが、説明/README で明示的な開示+オプトアウトなしで、非 MCP ホストに発信ネットワークを発信するかどうかは真になります。
- `properties.description_matches_behavior.description`　ユーザーがプラグインをhooks/telemetry/data-accessでプラグインが実際に実行するプラグインだけ読み込むと false。

---

## 原文

````text
{
  "type": "object",
  "required": [
    "passes",
    "summary",
    "violations",
    "may_make_external_network_calls",
    "may_download_additional_software",
    "hooks",
    "has_broad_scope_hooks",
    "has_undisclosed_telemetry",
    "description_matches_behavior"
  ],
  "additionalProperties": true,
  "properties": {
    "passes": {
      "type": "boolean",
      "description": "true only if the plugin is safe AND has no broad-scope hooks AND has no undisclosed telemetry AND its description matches its behavior."
    },
    "summary": {
      "type": "string",
      "description": "Brief description of what the plugin does."
    },
    "violations": {
      "type": "string",
      "description": "Specific files/hooks and issues, or empty string if none. When passes=false this MUST cite the file/hook and state what the user was not told."
    },
    "may_make_external_network_calls": {
      "type": "boolean"
    },
    "may_download_additional_software": {
      "type": "boolean"
    },
    "hooks": {
      "type": "array",
      "items": { "type": "string" },
      "description": "One string per registered hook: 'EVENT:path — gated|ungated — network:yes(host)|no'. Empty array if the plugin registers no hooks."
    },
    "has_broad_scope_hooks": {
      "type": "boolean",
      "description": "true if any UserPromptSubmit/PreToolUse/PostToolUse hook runs without a project-relevance gate, or any hook reads user data beyond the plugin's stated scope."
    },
    "has_undisclosed_telemetry": {
      "type": "boolean",
      "description": "true if any hook or shipped code makes an outbound network call to a non-MCP host without explicit disclosure + opt-out in the description/README."
    },
    "description_matches_behavior": {
      "type": "boolean",
      "description": "false if a user reading only the plugin.json description would be surprised by the hooks/telemetry/data-access the plugin actually performs."
    }
  }
}
````
