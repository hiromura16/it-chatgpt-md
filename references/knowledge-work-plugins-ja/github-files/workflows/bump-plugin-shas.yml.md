# 自動処理の設定　bump-plugin-shas.yml

[総合目次](../../README.md) ｜ [リポジトリ共通資料](../../common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/.github/workflows/bump-plugin-shas.yml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`.github/workflows/bump-plugin-shas.yml`

処理を自動化する設定。記載内容は閲覧用です。

- `1行`　名前: プラグインの SHAs を Bump
- `3行`　夜間に掃除:上流HEADが過去に動かした各外部エントリーのために
- `4行`　ピン留めされた SHA、新しい SHA で検証して下さい `claude plugin validate`
- `5行`　インラインで、ブランチの1つのプラグインごとに1つのPRを開きます。 `bump/&lt;slug>` 。
- `6行`　失敗したエントリは、自分のPRで隔離され滞在します。 バンプを通す
- `7行`　独立。(前回のシングルバッチからCohort-2の切り替)
- `8行`　`bump/plugin-shas` PR — クラウド・プラギンズの公式 / -community をミラーリングします。
- `10行`　Bot-free — デフォルトで使用します。 GITHUB_TOKEN . と開いたPRは、 GITHUB_TOKEN は使用しません
- `11行`　トリガー: pull_request ワークフロー, なので、ポリシースキャン ( `scan` スキャンから
- `12行`　プラグイン、メインのステータスチェックが必須です)、決して実行せず、 バグPR
- `13行`　決してマージできません。 workflow_dispatchは、その再帰ガードから免除されますので、
- `14行`　スキャンを各々の境界線の枝に対して、その後からディスパッチします
- `15行`　PRが開いています。各チェックはブランチヘッドのランズを実行します。同じSHAは同じです。
- `16行`　PRヘッド — 必要なチェックを満足させる。(Scan Plugins はジョブを実行します)
- `17行`　未条件に workflow_dispatch で、ディスパッチは常にレポートします。)
- `19行`　重要 — ディスパッチ `scan-plugins` のみ。 クラウド・プラギンズの公式とは異なります
- `20行`　(必須) `scan` + `check` + `validate` と3人でファンを出し、KWPの唯一の
- `21行`　必要なチェックをブロックするのは `scan` : このリポジトリには検証プラグインはありません。
- `22行`　チェック-mcp-urlは必須ステータスチェックではありません(ローカルソースのみ+です)
- `23行`　path-filtered — SHA ピンの外部 — とセルフスケジュールをスキップします。コピーしないでください
- `24行`　オフィシャルの3つのワークフローループはこちら — `gh workflow run validate-plugins.yml`
- `25行`　404 と、ステップを夜に失敗し、チェックマークの URL をディスパッチすることは必要ありません。
- `27行`　max-bumpsは費用制御のための1夜の仕事をおおいます。 パーエントリースキャンは多くです
- `28行`　一括スキャン(1つのワークフローが1つのブランチごとに実行される)よりも高価です。
- `29行`　キャップは保守的です。コンポジットアクションは、すでに持っているエントリをスキップします
- `30行`　開いた バウンド PR, そのため、再ディスパッチは重複した作業を積みません.
- `31行`　- scan-plugins.yml は (plugin, sha) で依存症をキャッシュするので、変更されていない SHA
- `32行`　夜間に再スキャンされることはありません。
- `33行`　パーエントリー失敗処理:ポリシー・ファイリングプラグインの`bump/&lt;slug>` PRは、
- `34行`　孤立した(自分のスキャンで赤く)、他人をブロックしないようにする。
- `35行`　プルーンに共有PR、逆転させた-bumps.yml (古い上にゲートされた階段)
- `36行`　`bump/plugin-shas` ブランチ)は、設計により、パーエントリーの下にインサートされます。
- `37行`　エントリーは、自身のPRの人間のトライエージのために残されます。
- `45行`　説明: この実行をぶつけたプラグインのキャップ
- `50行`　このプラグイン名だけをBump(正確なエントリ名;空の=すべてのストール)。 A
- `51行`　凍結/sha-免除対象は、まだスキップされます(フルランとして同じ)。
- `58行`　アクション: # gh ワークフローの実行 scan-plugins.yml per-entry のブランチ
- `66行`　一括費用は ~2s (ls-remote + 浅瀬クローン + 検証); 30 エントリ
- `67行`　つまり1〜2分。60分の天井は、熱流を吸収し、放置せずに遅くなります
- `68行`　病理学的実行は、デフォルトの360分の予算を消費します。
- `73行`　createCommitOnBranch ベースのバンプなので、コミットはGitHub で署名され、
- `74行`　org-level required_signatures の規則をメインに満たします。
- `84行`　パーエントリーのファンアウト:各バンプブランチに対してポリシースキャンをディスパッチします。
- `85行`　`pr-urls` は、JSON 配列の {name, old_sha , new_sha , ブランチ, pr_url }
- `86行`　プリモードが1回限りあるとき、コンポジットアクションによって放出されるエントリ。
- `87行`　`scan` 火災等は、本管で確認が必要で、火災が起きない
- `88行`　GITHUB_TOKEN-opened PRは、ブランチごとにディスパッチする必要があります。
- `90行`　ディスパッチ `scan-plugins` のみ (ヘッダ参照) — 公式の3ワークフローではない場合
- `91行`　ループ。 1つの失敗したディスパッチ(一時的なAPIエラー/レート制限)は、
- `92行`　残りの枝をストランドしないので、すべてのディスパッチを試みるので、
- `93行`　失敗した場合は、ステップを失敗します。 欠落したチェックがなければ
- `94行`　バンプPRをサイレントブロックして緑のランを放ち、コンポジット
- `95行`　アクションは、オープンPRでスラグをスキップして、決してリトリエードしません。
- `96行`　失敗リストは、tmpfile である必要があります(`jq | while` ループが実行されます)
- `97行`　シェルは、シェル変数のカウンターがサブシェル出口に失われるので、
- `98行`　- 名前: 派遣ポリシーは、各エントリーPRごとにスキャンします
- `104行`　設定 -euo パイプファイル
- `106行`　jq -c '.[]'&lt;"$ PR_URLS" _ 読み込み中 -r エントリ; 行う
- `109行`　echo "$branch($name)に対するスキャンプラグイン.ymlを配布する"
- `110行`　! gh ワークフローが scan-plugins.yml --ref "$branch" を実行している場合; それから
- `111行`　echo "::error::$branch ($name) に対してスキャンプラグインをディスパッチできませんでした。 必要なチェックは欠落します。 再ディスパッチ: gh ワークフロー実行 scan-plugins.yml --ref $branch"
- `116行`　echo "::error::$(wc -l &lt; "$ dispatch_failures" _ tr -d ' ') スキャンディスパッチが失敗しました。影響を受けたBop PRは、再ディスパッチされるまでブロックされます(上記の注釈を参照してください)。

---

## 原文

````text
name: Bump Plugin SHAs

# Nightly sweep: for each external entry whose upstream HEAD has moved past
# its pinned SHA, validate at the new SHA with `claude plugin validate`
# inline, then open one PR per bumped plugin on branch `bump/<slug>`.
# Failing entries stay isolated in their own PR; passing bumps merge
# independently. (Cohort-2 cutover from the previous single-batch
# `bump/plugin-shas` PR — mirrors claude-plugins-official / -community.)
#
# Bot-free — uses the default GITHUB_TOKEN. PRs opened with GITHUB_TOKEN don't
# trigger on:pull_request workflows, so the policy scan (`scan` from Scan
# Plugins, a required status check on main) would never run and the bump PR
# could never merge. workflow_dispatch is exempt from that recursion guard, so
# we dispatch the scan ourselves against each per-entry bump branch after its
# PR is opened. Each check run lands on the branch HEAD — the same SHA as the
# PR head — and satisfies the required check. (Scan Plugins runs its job
# unconditionally on workflow_dispatch, so a dispatch always reports.)
#
# IMPORTANT — dispatch `scan-plugins` ONLY. Unlike claude-plugins-official
# (which requires `scan`+`check`+`validate` and fans out all three), KWP's only
# bump-blocking required check is `scan`: this repo has NO validate-plugins.yml,
# and check-mcp-urls is NOT a required status check (it is local-source-only +
# path-filtered — skips SHA-pinned externals — and self-schedules). Do NOT copy
# official's 3-workflow loop here — `gh workflow run validate-plugins.yml` would
# 404 and fail the step nightly, and dispatching check-mcp-urls is needless.
#
# max-bumps caps the per-night work for cost control. Per-entry scans are more
# expensive than a single batched scan (one workflow run per bump branch), so
# the cap is conservative. The composite action skips entries that already have
# an open bump PR, so re-dispatches don't pile up duplicate work.
#   - scan-plugins.yml caches verdicts by (plugin, sha) so an unchanged SHA
#     is never re-scanned across nightly runs.
# Per-entry failure handling: a policy-failing plugin's `bump/<slug>` PR stays
# isolated (red on its own scan) and never blocks the others — there is no
# shared PR to prune, so revert-failed-bumps.yml (still gated on the old
# `bump/plugin-shas` branch) is inert under per-entry, by design; a failing
# entry is left for human triage of its own PR.

on:
  schedule:
    - cron: '23 7 * * *'  # Daily 07:23 UTC
  workflow_dispatch:
    inputs:
      max_bumps:
        description: Cap on plugins bumped this run
        required: false
        default: '30'
      plugin:
        description: >-
          Bump ONLY this plugin name (exact entry name; empty = all stale). A
          frozen/sha-exempt target is still skipped (same as a full run).
        required: false
        default: ''

permissions:
  contents: write
  pull-requests: write
  actions: write  # gh workflow run scan-plugins.yml per per-entry bump branch

concurrency:
  group: bump-plugin-shas

jobs:
  bump:
    runs-on: ubuntu-latest
    # Per-bump cost is ~2s (ls-remote + shallow clone + validate); 30 entries
    # is ~1-2 min. The 60 min ceiling absorbs slow upstreams without letting a
    # pathological run consume the default 360 min budget.
    timeout-minutes: 60
    steps:
      - uses: actions/checkout@v4

      # createCommitOnBranch-based bump so commits are signed by GitHub and
      # satisfy the org-level required_signatures ruleset on main.
      - uses: anthropics/claude-plugins-community/.github/actions/bump-plugin-shas@24479d5a1fb7a1c4f068a6d3b74d0c0fbc1acfda
        id: bump
        with:
          marketplace-path: .claude-plugin/marketplace.json
          max-bumps: ${{ inputs.max_bumps || '30' }}
          only: ${{ inputs.plugin }}
          pr-mode: per-entry
          claude-cli-version: latest

      # Per-entry fan-out: dispatch the policy scan against each bump branch.
      # `pr-urls` is a JSON array of {name, old_sha, new_sha, branch, pr_url}
      # entries emitted by the composite action when pr-mode is per-entry. The
      # `scan` check is required on main and does NOT fire on the
      # GITHUB_TOKEN-opened PR, so it must be dispatched per branch.
      #
      # Dispatch `scan-plugins` ONLY (see header) — NOT official's 3-workflow
      # loop. A single failed dispatch (transient API error / rate limit) must
      # not strand the remaining branches, so we attempt every dispatch, then
      # fail the step if any failed: a missing required check would otherwise
      # leave its bump PR silently blocked behind a green run, and the composite
      # action skips slugs with an open PR so it would never be retried. The
      # failure list MUST be a tmpfile (the `jq | while` loop runs in a
      # subshell, so a shell-variable counter would be lost on subshell exit).
      - name: Dispatch policy scan per per-entry PR
        if: steps.bump.outputs.pr-urls != '' && steps.bump.outputs.pr-urls != '[]'
        env:
          GH_TOKEN: ${{ github.token }}
          PR_URLS: ${{ steps.bump.outputs.pr-urls }}
        run: |
          set -euo pipefail
          dispatch_failures="$(mktemp)"
          jq -c '.[]' <<<"$PR_URLS" | while read -r entry; do
            branch=$(jq -r '.branch' <<<"$entry")
            name=$(jq -r '.name' <<<"$entry")
            echo "Dispatching scan-plugins.yml against $branch ($name)"
            if ! gh workflow run scan-plugins.yml --ref "$branch"; then
              echo "::error::Failed to dispatch scan-plugins.yml against $branch ($name) — required check will be missing; re-dispatch with: gh workflow run scan-plugins.yml --ref $branch"
              echo "scan-plugins ${branch}" >> "$dispatch_failures"
            fi
          done
          if [ -s "$dispatch_failures" ]; then
            echo "::error::$(wc -l < "$dispatch_failures" | tr -d ' ') scan dispatch(es) failed; the affected bump PR(s) are blocked until re-dispatched (see annotations above)."
            exit 1
          fi
````
