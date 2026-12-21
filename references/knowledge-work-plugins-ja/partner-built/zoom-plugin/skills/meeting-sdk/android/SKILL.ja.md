# 会議SDK（Android）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/SKILL.md`

## 定義情報

- 登録名　`zoom-meeting-sdk-android`
用途
  Android ネイティブアプリ用のZoom会議SDK。 AndroidでZoom会議を埋め込むときに使用
  デフォルト/カスタム UI、PKCE + SDK のauth、join/start フロー、および Meeting SDK API の統合。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「食用SDKアンドロイド」
  - 「ZoomアンドロイドSDK」
  - "android デフォルト ui"
  - "androidカスタムui"
  - 「共同会議アンドロイド」
  - 「会議アンドロイドの開始」


# Zoom会議SDK(Android)

埋め込まれたZoom会議機能を持つAndroidアプリを構築するときに、このスキルを使用します。

## 詳細はこちら

1. [android.md](android.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/android-reference-map.md](references/android-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## ルーティングノート

- 利用条件 **デフォルト UI** 最初に成功したjoin/start検証のために。
- 移動する **カスタムUI** 一度、状態遷移と権限の打ち合わせが安定しています。
- 署名/JWTの間違いについては、[../../oauth/SKILL.md](../../oauth/SKILL.ja.md)と[../references/signature-playbook.md](../references/signature-playbook.md)のチェーンをチェーンします。

## 主要ソース

- ドキュメント: https://developers.zoom.us/docs/meeting-sdk/android/
- API リファレンス: https://marketplacefront.zoom.us/sdk/meeting/android/index.html
- 広いガイド: [../SKILL.md](../SKILL.ja.md)

## オペレーション

- [RUNBOOK.md](RUNBOOK.md) - 5分のプリフライトとデバッギングチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-meeting-sdk-android
description: |
  Zoom Meeting SDK for Android native apps. Use when embedding Zoom meetings in Android with
  default/custom UI, PKCE + SDK auth, join/start flows, and Meeting SDK API integration.
user-invocable: false
triggers:
  - "meeting sdk android"
  - "zoom android sdk"
  - "android default ui"
  - "android custom ui"
  - "join meeting android"
  - "start meeting android"
---

# Zoom Meeting SDK (Android)

Use this skill when building Android apps with embedded Zoom meeting capabilities.

## Start Here

1. [android.md](android.md)
2. [concepts/lifecycle-workflow.md](concepts/lifecycle-workflow.md)
3. [concepts/architecture.md](concepts/architecture.md)
4. [examples/join-start-pattern.md](examples/join-start-pattern.md)
5. [scenarios/high-level-scenarios.md](scenarios/high-level-scenarios.md)
6. [references/android-reference-map.md](references/android-reference-map.md)
7. [references/environment-variables.md](references/environment-variables.md)
8. [references/versioning-and-compatibility.md](references/versioning-and-compatibility.md)
9. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Routing Notes

- Use **default UI** first for first successful join/start validation.
- Move to **custom UI** once auth, meeting state transitions, and permissions are stable.
- For signature/JWT mistakes, chain with [../../oauth/SKILL.md](../../oauth/SKILL.md) and [../references/signature-playbook.md](../references/signature-playbook.md).

## Key Sources

- Docs: https://developers.zoom.us/docs/meeting-sdk/android/
- API reference: https://marketplacefront.zoom.us/sdk/meeting/android/index.html
- Broader guide: [../SKILL.md](../SKILL.md)

## Operations

- [RUNBOOK.md](RUNBOOK.md) - 5-minute preflight and debugging checklist.
````

</details>
