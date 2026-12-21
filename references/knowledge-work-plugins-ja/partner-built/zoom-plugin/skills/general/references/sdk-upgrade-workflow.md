# SDKアップグレードワークフロー(変更履歴+RSS)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/sdk-upgrade-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/sdk-upgrade-workflow.md`

# SDKアップグレードワークフロー(変更履歴+RSS)

古い顧客バージョンから、低回帰リスクでZoom SDKの統合をアップグレードするための再利用可能なプロセス。

## いつ使うか

- 顧客とは、複数のバージョンの背後にあることです。
- 変更を破棄すると、現在の状態と最新状態が変化する可能性があります。
- 守備不能なバージョンバイバージョンアップグレードプランが必要です。

## 必須入力

1. 製品およびプラットフォーム
- 例: `Meeting SDK Android` , `Video SDK iOS` , `Contact Center Web` .

2. 生産の現在のバージョン
- 例: `6.3.1` , `2.1.0`

3. ターゲットバージョン
- 変更ログから通常最新の安定状態

4. 使用中の重要な特徴
- 例:カスタムUI、生データ、録音、チャット、ライブトランスクリプション、トークンフロー。

## キヤノンのソース

- 変更ログのエントリ ポイント: https://developers.zoom.us/changelog/

## 作業の流れ

### 1)アップグレードレーンのスコープ

- リリースを収集する前に、正確な製品+プラットフォームレーンを確認します。
- レーンを混入しない(例:SDK Web会議、SDK iOS会議は別途処理する必要があります)。

### 2) プラットフォーム固有のRSSフィードを探し込む

から `https://developers.zoom.us/changelog/` :
- 製品・プラットフォームでフィルタリング
- フィルタリングされたレーンのRSSリンクを見つけます。
- リリースコレクションのフィードのみを使用してください。

フィードの発見が不明な場合:
- フィルタされた変更ログページを開き、RSS アイコン/リンクを見つけます。
- フィードエントリが同じ製品/プラットフォームレーンにマッチすることを確認します。

### 3) リリースのledgerを造って下さい

リリースを全て収集する:
- `current_version`(排他的)最大`target_version`(包括的)、ターゲットが`latest`の場合、最新。

各リリースエントリーキャプチャの対象:
- バージョン
- リリース日
- リリースURL
- ブレイク/非推奨のノート
- 必須マイグレーションアクション

アップグレード手順を昇順にソートします。

### 4) プランのアップグレードホップ

デフォルト戦略:
- パッチ/マイナージャンプは、多くの場合、グループ化することができます。
- 主要な変更は、専用のホップに分離されるべきです。

推奨ホップパターン:
1. `current -> next safe checkpoint`
2. `checkpoint -> next major boundary`
3. 最新情報まで繰り返します

### 5)ホップごとの必要なアクションを抽出する

各ホップに対して、以下のアクションを分類します。
- Auth/token 契約変更
- APIの名前/署名の変更
- 初期化/ライフサイクルの変更
- イベントのペイロード/コールバックの変更
- Build/dependency/runtime 要件
- 機能除去/非推奨

### 6) 互換性の監視を適用して下さい

- アダプターの後ろに名前を変更/非推奨呼び出しをラップします。
- ペイロード変更のための一時的な互換性マッピングをキープします。
- 必要に応じて、動作がトグルされる機能フラグを追加します。

### 7) 継続する前に各ホップを検証

最小限の検証セット:
- SDK の init/auth
- Join/start/session エントリーフロー
- コアメディアフロー( audio/video/share) 該当する場合
- 顧客による重要な製品固有の機能
- Cleanup/leave/disconnect 行動

現在のホップが不安定な場合は、次のホップにスキップしないでください。

### 8)最終的な改善のパッケージを作り出して下さい

配達:
- ステップバイステップアップグレード行列
- ホップコード/コンフィグ変更リスト
- 予期しない置換マップ
- リスクとロールバックノート
- 最終ターゲット状態チェックリスト

## 出力ひな型

``````text
## アップグレードプラン: `<product/platform>`

- Current: `<x.y.z>`
- 対象: `<a.b.c or latest>`
- 供給源: `<rss_url>`

### ホップ1: `<x.y.z ->` x.y+1.z>
- リリースノート:
  - <url>
- ブレイク/非推奨:
  - <item>
- 必要な変更:
  - <item>
- 検証:
  - <item>

### ホップ2:<...>
...

## 廃止予定の→交換マップ
- <old> -> <new>

## リスク
- <risk>

## ロールバック
- <rollback step>
``````

## 運営規則

- リリースノートは、最新のメモだけを十分想定しない。
- 常に顧客バージョンとターゲット間の中間リリースを処理します。
- 生産アップグレードの最速パスを優先する最小リスクパス。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Upgrade Workflow (Changelog + RSS)

Reusable process for upgrading Zoom SDK integrations from an older customer version to latest with low regression risk.

## Use This When

- Customer is multiple versions behind.
- Breaking changes may exist between current and latest.
- You need a defensible, version-by-version upgrade plan.

## Inputs Required

1. Product and platform
- Example: `Meeting SDK Android`, `Video SDK iOS`, `Contact Center Web`.

2. Current version in production
- Example: `6.3.1`, `2.1.0`.

3. Target version
- Usually latest stable from changelog.

4. Critical features in use
- Example: custom UI, raw data, recording, chat, live transcription, token flow.

## Canonical Source

- Changelog entry point: https://developers.zoom.us/changelog/

## Workflow

### 1) Scope the upgrade lane

- Confirm exact product + platform lane before collecting releases.
- Do not mix lanes (for example, Meeting SDK Web and Meeting SDK iOS must be treated separately).

### 2) Locate the platform-specific RSS feed

From `https://developers.zoom.us/changelog/`:
- Filter by product/platform.
- Find the RSS link for that filtered lane.
- Use only that feed for release collection.

If feed discovery is unclear:
- Open the filtered changelog page and locate the RSS icon/link.
- Confirm feed entries match the same product/platform lane.

### 3) Build the release ledger

Collect all releases from:
- `current_version` (exclusive) up to `target_version` (inclusive), then latest if target is `latest`.

For each release entry capture:
- Version
- Release date
- Release URL
- Breaking/deprecated notes
- Required migration actions

Sort upgrade steps in ascending version order.

### 4) Plan upgrade hops

Default strategy:
- Patch/minor jumps can often be grouped.
- Major changes should be isolated into dedicated hops.

Recommended hop pattern:
1. `current -> next safe checkpoint`
2. `checkpoint -> next major boundary`
3. Repeat until latest

### 5) Extract required actions per hop

For each hop, classify actions under:
- Auth/token contract changes
- API renames/signature changes
- Initialization/lifecycle changes
- Event payload/callback changes
- Build/dependency/runtime requirements
- Feature removals/deprecations

### 6) Apply compatibility guards

- Wrap renamed/deprecated calls behind adapters.
- Keep temporary compatibility mappings for payload changes.
- Add feature flags for behavior toggles when needed.

### 7) Validate each hop before continuing

Minimum validation set:
- SDK init/auth
- Join/start/session entry flow
- Core media flows (audio/video/share) if applicable
- Critical product-specific features used by customer
- Cleanup/leave/disconnect behavior

Do not skip to next hop if the current hop is unstable.

### 8) Produce final upgrade package

Deliver:
- Step-by-step upgrade matrix
- Per-hop code/config change list
- Deprecated-to-replacement map
- Risks and rollback notes
- Final target-state checklist

## Output Template

```markdown
## Upgrade Plan: <product/platform>

- Current: <x.y.z>
- Target: <a.b.c or latest>
- Source feed: <rss_url>

### Hop 1: <x.y.z -> x.y+1.z>
- Release notes:
  - <url>
- Breaking/deprecations:
  - <item>
- Required changes:
  - <item>
- Validation:
  - <item>

### Hop 2: <...>
...

## Deprecated -> Replacement Map
- <old> -> <new>

## Risks
- <risk>

## Rollback
- <rollback step>
```

## Operating Rules

- Never assume only latest release notes are sufficient.
- Always process intermediate releases between customer version and target.
- Prefer smallest-risk path over fastest path for production upgrades.
````

</details>
