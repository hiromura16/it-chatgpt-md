# 自動処理の設定　revert-failed-bumps.yml

[総合目次](../../README.md) ｜ [リポジトリ共通資料](../../common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/.github/workflows/revert-failed-bumps.yml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`.github/workflows/revert-failed-bumps.yml`

処理を自動化する設定。記載内容は閲覧用です。

- `1行`　名前: 失敗したBumpsを転換して下さい
- `3行`　禁止されているPRからポリシーの失敗エントリをドロップするので、悪い上流ができない
- `4行`　残りをブロックします。 スキャンプラグインの後に実行します。 workflow_run バンプ/プラグイン-シャス
- `5行`　失敗と結論を: アップロードされたスキャンのper-entryの評論を読みます,
- `6行`　失敗したエントリのsource.shaをメインのピンに戻すだけで、プッシュ
- `7行`　フォローアップ署名コミット、スキャンを再ディスパッチします。 再ディスパッチされたスキャン
- `8行`　新規のdiff でキャッシュされたパスエントリのみを見つけて、秒単位で緑色に行きます。
- `10行`　スコープとガードレール — このジョブは内容:write を持っているので、タイトなものでなければなりません。
- `11行`　- バンプ/プラグイン・シャス(リテラルブランチマッチ)のみで動作します。
- `12行`　- スキャンがディスパッチされたときにのみ機能します( workflow_dispatch イベント)、すなわち.
- `13行`　バグを伴って、バグを解消する。通常のPRでスキャンすると、これをトリガーしない。
- `14行`　- source.sha を変換するだけです。他のフィールドが失敗したエントリに異なる場合
- `15行`　メインから、実行中絶 - つまり、バンプブランチが改ざんされたことを意味します
- `16行`　人間が求めるもの。
- `17行`　- で焼く MAX_REVERT_PASSES 毎晩PRコメントマーカーを介して;
- `18行`　永続ループとは、キャッシュやスキャンが壊れていて、人間のニーズを意味します。
- `19行`　見たい。
- `20行`　- リバースコミットは createCommitOnBranch (GitHub-signed) で作成されます。
- `21行`　想定したHeadOidによる比較・スワップ — ランナーの署名キーなし。
- `25行`　ワークフロー: ["Scan Plugins"]
- `39行`　堅いゲート: 制動機付けのスキャンはで1つである必要があります workflow_dispatch 走って下さい
- `40行`　バンプブランチ(つまり、バッププラグインのshas.ymlがディスパッチされた)失敗した。
- `41行`　通常のPR、通過スキャン、または別のマニュアルディスパッチのスキャン
- `42行`　ブランチは、このジョブに到達しないようにする必要があります。
- `50行`　内容: 書きます # createCommitOnBranch バンプ/プラグイン・シャス
- `51行`　プルリクエスト: #コメントを書いて/ バンプPRを閉じる
- `52行`　アクション: # gh ワークフローの実行 scan-plugins.yml --ref の/プラグイン シェード
- `57行`　アーティファクトは run-failed.json (プラグイン名だけ) を扱い、
- `58行`　run-verdicts.json (PRコメントのフル・パー・エントリー・ベディクト)。
- `59行`　アップロードされたすべての関連ランの scan-plugins.yml で、私たちは伝えることができる
- `60行`　「決して走らない」から「政治失敗」 (赤外線エラー→逆転しない)。
- `61行`　アップロードステップの前にスキャンが死亡したときにアーティファクトは存在しません
- `62行`　(キャッシュはエラー、jqの失敗、タイムアウトを復元) — 赤外線エラーです。
- `63行`　政策の失敗ではなく、正しい動きは何もしないということです。
- `64行`　ダウンロードはジョブに失敗してはならない。次のステップでは、欠落したファイルを取り扱う。
- `65行`　- 名前: スキャンの評論をダウンロードして下さい
- `74行`　- 名前: 逆転セットを決定して下さい
- `77行`　設定 -euo パイプファイル
- `79行`　echo ":warning::スキャンアーティファクトの run-failed.json なし — 逆転するべきことがありません。"
- `84行`　echo ":warning::run-failed.json は JSON 配列ではなく、動作を拒否します。"
- `90行`　スキャンジョブが失敗したが、ゼロポリシーの失敗を報告した:
- `91行`　赤外線エラー(APIキーが欠落し、クローンの故障、スキーマの破損)。
- `92行`　何も反転することは正しいです。 赤外線エラーをサーブすることは、
- `93行`　業務の責任をスキャンします。
- `94行`　echo "::notice:: 禁止されたポリシーの失敗をゼロに失敗しました。 エラーが不正確で、ポリシーの失敗ではありません。 逆転しません。"
- `100行`　echo "失敗エントリ:"
- `103行`　- 名前: 豊富なPRを捜し、逆転の予算を点検して下さい
- `110行`　設定 -euo パイプファイル
- `111行`　ヘッド ref で、バンプ PR を解決します。 `gh pr list --head &lt;ref>` マッチ
- `112行`　フォーク全体で名前を ref することで、ヘッドレポがいないPRを拒否する
- `113行`　フォークPRは、バンプ/プラグインの文字を決して到達してはならない
- `114行`　content:write パスを以下に書きます。
- `118行`　echo "::warning::$でオープンバンプPRなし BUMP_BRANCH — 逆転するのは何もありません。
- `125行`　リストエンドポイントの省略 `commits`; シングルPRエンドポイントはそれを持っています。
- `128行`　echo "::error::Bump PR ヘッドは $ head_repo から、$REPO ではなく、行動を拒否します。"
- `132行`　ループ境界:毎晩のバンプフォースが枝を1つに送ります
- `133行`　commit とすべての revert パスは、正確に 1 つを追加します。コミットをカウントする
- `134行`　したがって、一晩パスカウント+ 1、日付なしの数学はありません
- `135行`　しごしごしさ、コメントのスプーフィングに暴露しません。
- `137行`　echo "::error:: 予算を削減する($((((()) commit_count - 1))/$ MAX_REVERT_PASSES このPRに渡します。 キャッシュやスキャンが壊れている可能性が高い - 人間を必要とします。
- `138行`　gh pr コメント "$ pr_number" --repo "$REPO" --body \
- `139行`　"$ REVERT_MARKER "$'\n'" を NULL️ で 予算を削減 ($((((((() commit_count - 1)) パス。スキャンは、逆転後に失敗し続ける - キャッシュやバグをスキャンする可能性があります。次の夜間のバンプまで自動反転をパサードします。
- `143行`　echo "Bump PR #$ pr_number @ $ head_sha ($ commit_count コミット)"
- `150行`　- 名前: 失敗したSHAを逆転させて下さい
- `158行`　設定 -euo パイプファイル
- `162行`　gh api "repos/$REPO/contents/${MARKETPLACE}?ref=main" --jq '.content' | base64 -d > ワーク/ベース.json
- `164行`　逆転したマーケットプレイスをビルド:各フェイリングプラグインのために、復元
- `165行`　source.sha は、メインの値に値します。他のものが異なる場合は、リユースします。
- `166行`　外部のsource.shaの違いは、ブランチエントリが意味する
- `167行`　ブランチは、改ざんされました。
- `173行`　もし ($fail[.name] // false) と ($b[.name] // null) の場合には、 != null で
- `174行`　デルタだけがソースであることを確認します。シャ — 黙っていません
- `175行`　構造変化のマスカレートをバンプとして受け入れます。
- `179行`　error("entry \(.name) は source.sha の向こうに大きく異なります。
- `183行`　ワーク/head.json ワーク/ベース.json スキャンアウト/実行-failed.json > work/reverted.json.compact
- `185行`　マーケットプレースが既存のかなりプリントにマッチするので、差分は
- `189行`　反応例2:
- `190行`　- 実際に変換されたもの(このPRの差分にない名前を隠しました)
- `191行`　- 全てを反転(ファイルがメイン→PRに戻ります)
- `192行`　たとえば、cmp -s は、work/reverted.json.compact &lt;(jq -c '.' は、work/head.json です。
- `193行`　echo "::notice:: 再変換するエントリはありません(このPRでではなく名前を隠す)。
- `198行`　たとえば、cmp -s は、work/reverted.json.compact &lt;(jq -c '.' は、work/base.json です。
- `199行`　echo "::warning::Every の豊富なエントリが失敗したポリシー — PR は空になります。"
- `205行`　ベンダーエントリは文字列を持っています `source` — オブジェクトの制限
- `206行`　ソースまたは `.source.sha` エラー。
- `212行`　ワーク/head.json ワーク/reverted.json.compact)
- `216行`　msg="Drop $(jq 'length' &lt;&lt;&lt;"$reverted") のポリシー-filingエントリから バンプ
- `217行`　createCommitOnBranch: GitHub-signed、expectHeadOid CAS なので、
- `218行`　夜間のバンプから同時強制リセットがこのプッシュに失敗
- `219行`　代わりに、クローバーされている。 base64'd のマーケットプレイスは
- `220行`　MAX_ARG_STRLEN なので、体はstdinを経由して旅行します。
- `222行`　--rawfile コンテンツのwork/reverted.json\
- `224行`　--arg ブランチ "$ BUMP_BRANCH" \
- `227行`　--arg パス "$MARKETPLACE" \
- `232行`　| gh api のグラフql --input - --jq '.data.createCommitOnBranch.commit.oid'
- `233行`　[[$oid]=~ ^[0-9a-f]{40}$ ]]|{エコー::error::createCommitOnBranchがコミットOIDを返さない
- `236行`　echo "::notice::Pushed はコミット $oid を $ BUMP_BRANCH に戻します。"
- `238行`　- 名前: 空のバンプPRを閉めて下さい
- `245行`　設定 -euo パイプファイル
- `246行`　gh pr コメント "$PR" --repo "$REPO" --body \
- `247行`　"$ REVERT_MARKER"$'\n\n'" は、全てのエントリがポリシースキャンに失敗しました。 閉じる - 次の夜行の実行は再試行します。
- `248行`　gh pr 閉じる "$PR" --repo "$REPO"
- `250行`　- 名前: 逆転の細部とのコメント
- `259行`　設定 -euo パイプファイル
- `262行`　echo "Dropped $(jq 'length' &lt;&lt;&lt;"$ReverTED") entrie(s) は、ポリシースキャンに失敗しました。残りのバンプは影響を受けていませんでした。"
- `266行`　`violations` は、クローニングされた外部から形づくモデル生成されたテキストです。
- `267行`　repo. ストリップのマークダウン制御文字とコードスパンでラップ
- `268行`　そのため、プロンプト注入された上流はスムーグルできません links/images/table
- `269行`　パブリックPRコメントにブレイクアウトします。
- `270行`　jq -r --argjson は "$ReverTED" を返します\
- `271行`　'def は、"[\n\r\[\\]&lt;>`]" と ");
- `272行`　.[] | 選択(.name を $n | $rev | インデックス($n)
- `276行`　echo "これらのエントリは、次の上流のSHAで取得されます。 [スキャン実行]（$SCAN_RUN_URL) 完全な評決を参照してください。"
- `278行`　gh pr コメント "$PR" --repo "$REPO" --body-file /tmp/comment.md
- `280行`　- 名前: 変更された隆起の枝の再派遣のスキャン
- `284行`　run: gh ワークフローが scan-plugins.yml --ref "$ BUMP_BRANCH" を実行します。

---

## 原文

````text
name: Revert Failed Bumps

# Drops policy-failing entries from a bump PR so one bad upstream can't
# block the rest. Runs after a Scan Plugins workflow_run on bump/plugin-shas
# concludes with a failure: read the per-entry verdicts the scan uploaded,
# revert just the failing entries' source.sha back to main's pin, push a
# follow-up signed commit, and re-dispatch the scan. The re-dispatched scan
# finds only cached-pass entries in the new diff and goes green in seconds.
#
# Scope and guardrails — this job has contents:write so it must be tight:
#   - Only acts on bump/plugin-shas (literal branch match).
#   - Only acts when the scan was dispatched (workflow_dispatch event), i.e.
#     by bump-plugin-shas.yml. A scan on a regular PR never triggers this.
#   - Only reverts source.sha. If any other field in a failing entry differs
#     from main, the run aborts — that means the bump branch was tampered
#     with and a human needs to look.
#   - Bounded at MAX_REVERT_PASSES per night via a PR comment marker; a
#     persistent loop means the cache or scan is broken and a human needs
#     to look.
#   - The revert commit is created with createCommitOnBranch (GitHub-signed,
#     compare-and-swap via expectedHeadOid) — no signing key on the runner.

on:
  workflow_run:
    workflows: ["Scan Plugins"]
    types: [completed]

permissions:
  contents: read

env:
  MARKETPLACE: .claude-plugin/marketplace.json
  BUMP_BRANCH: bump/plugin-shas
  MAX_REVERT_PASSES: '3'
  REVERT_MARKER: '<!-- revert-failed-bumps -->'

jobs:
  revert:
    # Tight gate: the triggering scan must be a workflow_dispatch run on the
    # bump branch (i.e. the one bump-plugin-shas.yml dispatched) that failed.
    # A scan on a regular PR, a passing scan, or a manual dispatch on another
    # branch must never reach this job.
    if: >
      github.event.workflow_run.conclusion == 'failure' &&
      github.event.workflow_run.event == 'workflow_dispatch' &&
      github.event.workflow_run.head_branch == 'bump/plugin-shas'
    runs-on: ubuntu-latest
    timeout-minutes: 15
    permissions:
      contents: write       # createCommitOnBranch on bump/plugin-shas
      pull-requests: write  # comment on / close the bump PR
      actions: write        # gh workflow run scan-plugins.yml --ref bump/plugin-shas
    concurrency:
      group: revert-failed-bumps
      cancel-in-progress: false
    steps:
      # The artifact carries run-failed.json (just plugin names) and
      # run-verdicts.json (full per-entry verdicts for the PR comment). It is
      # uploaded by scan-plugins.yml for every relevant run so we can tell
      # "policy failures found" from "scan never ran" (infra error → no revert).
      # The artifact won't exist when the scan died before the upload step
      # (cache restore error, jq failure, timeout) — that is an infra error,
      # not a policy failure, so the right move is to do nothing. The
      # download must not fail the job; the next step handles the missing file.
      - name: Download scan verdicts
        continue-on-error: true
        uses: actions/download-artifact@v4
        with:
          name: scan-verdicts
          run-id: ${{ github.event.workflow_run.id }}
          github-token: ${{ github.token }}
          path: scan-out

      - name: Determine revert set
        id: plan
        run: |
          set -euo pipefail
          if [[ ! -f scan-out/run-failed.json ]]; then
            echo "::warning::No run-failed.json in scan artifact — nothing to revert."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          if ! jq -e 'type == "array"' scan-out/run-failed.json >/dev/null 2>&1; then
            echo "::warning::run-failed.json is not a JSON array — refusing to act."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          fail_count="$(jq 'length' scan-out/run-failed.json)"
          if [[ "$fail_count" -eq 0 ]]; then
            # The scan job failed but reported zero policy failures: that is
            # an infra error (API key missing, clone failure, schema break).
            # Reverting nothing is correct; surfacing the infra error is the
            # scan job's responsibility.
            echo "::notice::Scan failed with zero parsed policy failures — infra error, not a policy failure. Not reverting."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          echo "act=true" >> "$GITHUB_OUTPUT"
          echo "fail_count=$fail_count" >> "$GITHUB_OUTPUT"
          echo "Failing entries:"
          jq -r '.[]' scan-out/run-failed.json

      - name: Locate bump PR and check revert budget
        if: steps.plan.outputs.act == 'true'
        id: pr
        env:
          GH_TOKEN: ${{ github.token }}
          REPO: ${{ github.repository }}
        run: |
          set -euo pipefail
          # Resolve the bump PR by head ref. `gh pr list --head <ref>` matches
          # by ref name across forks, so reject any PR whose head repo isn't
          # ours — a fork PR named bump/plugin-shas must never reach the
          # contents:write paths below.
          pr_json="$(gh api "repos/$REPO/pulls?head=${REPO%%/*}:$BUMP_BRANCH&base=main&state=open&per_page=1" \
            --jq '.[0] // empty')"
          if [[ -z "$pr_json" ]]; then
            echo "::warning::No open bump PR on $BUMP_BRANCH — nothing to revert."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          pr_number="$(jq -r '.number' <<<"$pr_json")"
          head_repo="$(jq -r '.head.repo.full_name' <<<"$pr_json")"
          head_sha="$(jq -r '.head.sha' <<<"$pr_json")"
          # The list endpoint omits `commits`; the single-PR endpoint has it.
          commit_count="$(gh api "repos/$REPO/pulls/$pr_number" --jq '.commits')"
          if [[ "$head_repo" != "$REPO" ]]; then
            echo "::error::Bump PR head is from $head_repo, not $REPO — refusing to act."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          # Loop bound: every nightly bump force-resets the branch to a single
          # commit and every revert pass adds exactly one. Counting commits is
          # therefore the per-night pass count + 1, with no date math, no
          # pagination, and no exposure to comment spoofing.
          if [[ "$commit_count" -gt $(( MAX_REVERT_PASSES + 1 )) ]]; then
            echo "::error::Revert budget exhausted ($((commit_count - 1))/$MAX_REVERT_PASSES passes on this PR). The cache or scan is likely broken — needs a human."
            gh pr comment "$pr_number" --repo "$REPO" --body \
              "$REVERT_MARKER"$'\n\n'"⚠️ Revert budget exhausted ($((commit_count - 1)) passes). The scan keeps failing after reverting — likely a cache or scan bug. Pausing automatic reverts until the next nightly bump."
            echo "act=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          echo "Bump PR #$pr_number @ $head_sha ($commit_count commit(s))"
          {
            echo "act=true"
            echo "number=$pr_number"
            echo "head_sha=$head_sha"
          } >> "$GITHUB_OUTPUT"

      - name: Revert failing SHAs
        if: steps.plan.outputs.act == 'true' && steps.pr.outputs.act == 'true'
        id: revert
        env:
          GH_TOKEN: ${{ github.token }}
          REPO: ${{ github.repository }}
          HEAD_SHA: ${{ steps.pr.outputs.head_sha }}
        run: |
          set -euo pipefail
          mkdir -p work

          gh api "repos/$REPO/contents/${MARKETPLACE}?ref=$HEAD_SHA" --jq '.content' | base64 -d > work/head.json
          gh api "repos/$REPO/contents/${MARKETPLACE}?ref=main" --jq '.content' | base64 -d > work/base.json

          # Build the reverted marketplace: for each failing plugin, restore
          # source.sha to main's value. Refuse if anything else differs — a
          # difference outside source.sha on a bump-branch entry means the
          # branch was tampered with.
          jq -c -s \
            '.[0] as $head | .[1] as $base | (.[2] | map({(.): true}) | add // {}) as $fail
             | ($base.plugins | map({(.name): .}) | add // {}) as $b
             | $head | .plugins = [
                 .plugins[] |
                 if ($fail[.name] // false) and ($b[.name] // null) != null then
                   # Verify the only delta is source.sha — never silently
                   # accept a structural change masquerading as a bump.
                   if (. | del(.source.sha)) == ($b[.name] | del(.source.sha)) then
                     .source.sha = $b[.name].source.sha
                   else
                     error("entry \(.name) differs from main beyond source.sha — refusing to revert")
                   end
                 else . end
               ]' \
            work/head.json work/base.json scan-out/run-failed.json > work/reverted.json.compact

          # Match the marketplace's existing pretty-print so the diff is
          # human-reviewable.
          jq --indent 2 '.' work/reverted.json.compact > work/reverted.json

          # Two no-action cases:
          #  - nothing actually reverted (failed names not in this PR's diff)
          #  - everything reverted (the file is back to main → PR is empty)
          if cmp -s work/reverted.json.compact <(jq -c '.' work/head.json); then
            echo "::notice::No entries to revert (failing names not in this PR)."
            echo "committed=false" >> "$GITHUB_OUTPUT"
            echo "empty=false" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          if cmp -s work/reverted.json.compact <(jq -c '.' work/base.json); then
            echo "::warning::Every bumped entry failed policy — the PR would be empty."
            echo "committed=false" >> "$GITHUB_OUTPUT"
            echo "empty=true" >> "$GITHUB_OUTPUT"
            exit 0
          fi

          # Vendored entries have a string `source` — restrict to object
          # sources or `.source.sha` errors.
          reverted="$(jq -c -s \
            '.[0] as $head | .[1] as $rev
             | ($head.plugins | map(select(.source | type == "object") | {(.name): .source.sha}) | add // {}) as $h
             | [$rev.plugins[] | select(.source | type == "object")
                | select(($h[.name] // null) != .source.sha) | .name]' \
            work/head.json work/reverted.json.compact)"
          echo "Reverted: $reverted"
          echo "reverted=$reverted" >> "$GITHUB_OUTPUT"

          msg="Drop $(jq 'length' <<<"$reverted") policy-failing entries from bump"
          # createCommitOnBranch: GitHub-signed, expectedHeadOid CAS so a
          # concurrent force-reset from the nightly bump fails this push
          # loudly instead of being clobbered. The base64'd marketplace can
          # exceed MAX_ARG_STRLEN, so the body travels via stdin.
          oid="$(jq -n \
            --rawfile content work/reverted.json \
            --arg repo   "$REPO" \
            --arg branch "$BUMP_BRANCH" \
            --arg oid    "$HEAD_SHA" \
            --arg msg    "$msg" \
            --arg path   "$MARKETPLACE" \
            '{
              query: "mutation($repo:String!,$branch:String!,$oid:GitObjectID!,$msg:String!,$path:String!,$contents:Base64String!){createCommitOnBranch(input:{branch:{repositoryNameWithOwner:$repo,branchName:$branch},message:{headline:$msg},fileChanges:{additions:[{path:$path,contents:$contents}]},expectedHeadOid:$oid}){commit{oid}}}",
              variables: { repo: $repo, branch: $branch, oid: $oid, msg: $msg, path: $path, contents: ($content | @base64) }
            }' \
            | gh api graphql --input - --jq '.data.createCommitOnBranch.commit.oid')"
          [[ "$oid" =~ ^[0-9a-f]{40}$ ]] || { echo "::error::createCommitOnBranch did not return a commit OID."; exit 1; }
          echo "committed=true" >> "$GITHUB_OUTPUT"
          echo "empty=false" >> "$GITHUB_OUTPUT"
          echo "::notice::Pushed revert commit $oid to $BUMP_BRANCH."

      - name: Close empty bump PR
        if: steps.revert.outputs.empty == 'true'
        env:
          GH_TOKEN: ${{ github.token }}
          REPO: ${{ github.repository }}
          PR: ${{ steps.pr.outputs.number }}
        run: |
          set -euo pipefail
          gh pr comment "$PR" --repo "$REPO" --body \
            "$REVERT_MARKER"$'\n\n'"Every bumped entry failed the policy scan. Closing — the next nightly run will retry."
          gh pr close "$PR" --repo "$REPO"

      - name: Comment with revert detail
        if: steps.revert.outputs.committed == 'true'
        env:
          GH_TOKEN: ${{ github.token }}
          REPO: ${{ github.repository }}
          PR: ${{ steps.pr.outputs.number }}
          REVERTED: ${{ steps.revert.outputs.reverted }}
          SCAN_RUN_URL: ${{ github.event.workflow_run.html_url }}
        run: |
          set -euo pipefail
          {
            printf '%s\n\n' "$REVERT_MARKER"
            echo "Dropped $(jq 'length' <<<"$REVERTED") entrie(s) that failed the policy scan. The remaining bumps were unaffected."
            echo
            echo "| Plugin | Violations |"
            echo "|---|---|"
            # `violations` is model-generated text shaped by a cloned external
            # repo. Strip markdown control characters and wrap in a code span
            # so a prompt-injected upstream can't smuggle links/images/table
            # breakouts into a public PR comment.
            jq -r --argjson rev "$REVERTED" \
              'def neutralize: gsub("[|\n\r\\[\\]<>`]"; " ");
               .[] | select(.name as $n | $rev | index($n))
               | "| \(.name) | `\(.violations | neutralize | .[0:200])` |"' \
              scan-out/run-verdicts.json
            echo
            echo "These entries will be retried at their next upstream SHA. See the [scan run]($SCAN_RUN_URL) for full verdicts."
          } > /tmp/comment.md
          gh pr comment "$PR" --repo "$REPO" --body-file /tmp/comment.md

      - name: Re-dispatch scan on revised bump branch
        if: steps.revert.outputs.committed == 'true'
        env:
          GH_TOKEN: ${{ github.token }}
        run: gh workflow run scan-plugins.yml --ref "$BUMP_BRANCH"
````
