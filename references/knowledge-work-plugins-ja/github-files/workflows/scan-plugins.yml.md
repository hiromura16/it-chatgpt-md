# 自動処理の設定　scan-plugins.yml

[総合目次](../../README.md) ｜ [リポジトリ共通資料](../../common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/.github/workflows/scan-plugins.yml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`.github/workflows/scan-plugins.yml`

処理を自動化する設定。記載内容は閲覧用です。

- `1行`　名前: スキャンプラグイン
- `3行`　変更された外部市場参入のClaudeポリシースキャン。
- `5行`　`scan` は、メインのステータスチェックです。パスフィルタワークフローは決してありません
- `6行`　パスが一致しないとチェックランを報告します。これは関係のないままになります
- `7行`　PRは永遠にブロックされているので、このワークフローはすべてのPRで実行され、重大をスキップします
- `8行`　スキャン関連が変更されていないとき、ステップレベルでセットアップをスキャンします。チェック
- `9行`　常にレポートします。
- `11行`　評決キャッシュ:各(プラグイン、シェー)ペアがスキャンされます。 バンプ
- `12行`　ワークフローフォースレセットのバンパー/プラグイン・シャスは毎晩、同じようにします
- `13行`　SHAは、キャッシュなしで、連続した夜に差分で再出現します
- `14行`　スキャンは、1泊1回のエントリあたりのClaude時間〜90秒を再燃します。 キャッシュは
- `15行`　実際に実行するポリシーのハッシュにキーをつけて、プロンプトや
- `16行`　スキーマの変更は、すべての依存症を無効化し、クリーンな再スキャンをトリガーします。
- `17行`　キャッシュディレクトリとそのポリシーは、ランナーのテンプディレクトリの下に存在します。
- `18行`　チェックアウトの外; 評論は実際のところのみ読み戻されます
- `19行`　アクション/キャッシュ復元、およびオンにのみ workflow_dispatch 実行 — A pull_request
- `20行`　変更されたエントリを常にレビューする。
- `22行`　障害処理: キャッシュされた `passes:false` 評論家はまだジョブに失敗します。
- `23行`　失敗したBumpsワークフローを反転(revert-failed-bumps.yml)は、そのように反応します
- `24行`　バンプPRから失敗したエントリをドロップするので、悪い上流はできない
- `25行`　残りをブロックします。 逆転した後、再ディスパッチされたスキャンは、唯一のものを見つける
- `26行`　キャッシュされたパスエントリは秒単位で緑色に行きます。
- `33行`　説明: 外部エントリ(フルリレビュー)をスキャンします。スロー。
- `39行`　id-token: # 整形手術負荷のIDF (スキャンプラウガンアクション) を書く
- `41行`　再ディスパッチがレースするので、リノベーションごとにスキャンをシリアライズ
- `42行`　元の、または手動のディスパッチ)は同じキャッシュを回復しません、スキャン
- `43行`　重複セット, 保存上の別の別の評論を失う.
- `51行`　CACHE_DIR と POLICY_PROMPT は「プレパア・スキャン・ディレクトリー」でエクスポートされます。
- `52行`　and Policy(ポリシー) のステップ。 ランナーのテンプディレクトリの下にある両方のポイント。
- `63行`　同じパスは、ゲートに使用したワークフローレベルのフィルタ。 workflow_dispatch
- `64行`　スキャン(PR diff が検査対象外)を常に実行します。
- `65行`　- 名前: スキャン関連の変更の点検
- `71行`　設定 -euo パイプファイル
- `78行`　git diff --quiet "$ BASE_SHA" HEAD -- "$MARKETPLACE" .github/policy/ の場合
- `80行`　echo "::notice::marketplace.json やポリシー/ — スキッピングポリシースキャンの変更はありません。
- `85行`　Auth: 共有スキャンプラグインのアクションは、ワーClaudeのアイデンティティを使用する
- `86行`　連邦(人類化連邦-連邦-ルール-ID入力) — IDはリテラル
- `87行`　このファイルでは、アクションの「auth がなければスキップ」パスはトリガーできません。
- `88行`　前の「Require ANTHROPIC_API_KEY」は、ガードを閉じるのに失敗します
- `89行`　そのため、不要。
- `91行`　予測キャッシュとポリシーは、スキャンが両方のライブで実行されます
- `92行`　ランナーのテンプディレクトリは、PRチェックアウト中にありません。
- `93行`　pull_request ポリシーファイル(.github/policy/)は、ベースから読み込まれます
- `94行`　commit: ポリシーを編集するPRは、既にポリシーの下にスキャンされます
- `95行`　ベースブランチでは、その編集はスキャンの後に有効になります
- `96行`　merges. A workflow_dispatch 実行は、ディスパッチされた ref のコピーを使用します。
- `97行`　キャッシュがキーにされるハッシュを出すステップも行います。
- `98行`　- 名前: スキャンディレクトリとポリシーを用意する
- `105行`　設定 -euo パイプファイル
- `111行`　! git cat-file -e "${ BASE_SHA }: .github/policy/prompt.md "2>/dev/null; と
- `112行`　echo "::error: .github/policy/prompt.md はベースコミット ${ BASE_SHA に存在しません。スキャンポリシーは、使用する前にベースブランチ上になければなりません。"
- `125行`　echo "::notice::Scan ポリシー $ policy_hash から $([[[[[[[] $ EVENT_NAME ==「 pull_request」]]) &&echo "ベースコミット ${ BASE_SHA :0:12}" _|エコーは「ディスパッチされた ref」。」
- `127行`　上記のステップからポリシーコンテンツハッシュにキーをつけた、キャッシュを検証します。
- `128行`　キャッシュされたすべての評論家が無効に変更するプロンプト
- `129行`　意図的。 保存キーには run_id が含まれているので、各実行は新鮮な
- `130行`　キャッシュ; 復元キーは、最新のものを選ぶ。 より古い評論
- `131行`　CACHE_TTL_DAYS キャッシュサイズをバインドするために復元時に実行されます
- `132行`　市場は成長します。.
- `134行`　キャッシュはworkflow_dispatchのみで使用されます。 PRは実行します
- `135行`　変更されたエントリを毎回更新することを確認します。
- `136行`　- 名前: 依存症のキャッシュを復元
- `142行`　run_attempt そのため、再実行は独自の評論を保存できます(キャッシュキーはあります)
- `143行`　不変性;再実行なしでは、黙って保存に失敗します)。
- `148行`　diff をキャッシュされた (skip) と uncached (scan) エントリに分割します。
- `149行`　キャッシュキーは「 `&lt;name>` @ `&lt;sha>`」です。SHAは不変なので、
- `150行`　固定ポリシーの下に(プラグイン、シェー)がパーマ
- `151行`　- 名前: キャッシュに対するフィルタスキャンターゲット
- `160行`　設定 -euo パイプファイル
- `163行`　頂点マップを初期化/プルーンします。Verdicts.jsonは信頼されるだけです
- `164行`　アクション/キャッシュが実際に上記のステップで1つを復元したとき。
- `166行`　TTL よりも古いエントリをドロップします。. 評論家は、毎の不変です (プラグイン, シェー)
- `167行`　しかし、剪定はキャッシュを永遠に蓄積し続けます。
- `169行`　jq --arg カットオフ "$cutoff" \
- `177行`　変更セットをビルド: オブジェクトがベースと異なるHEADのエントリ。
- `178行`　scan_all 「外部エントリー」にオーバーライド(全レビュー)
- `183行`　git cat-file -e "${ BASE_REF }:${MARKETPLACE}" 2>/dev/null の場合
- `198行`　分割されたエントリは、キャッシュされた対キャッシュされていないに変換されます。ヒットは、
- `199行`　*whole* ソースオブジェクト(repo、sha、path、 ref) でキャッシュされたマッチ
- `200行`　エントリは、名前@shaではなく、リポジトリの移行やパスの変更を伴って変更します。
- `201行`　同じ SHA は異なるスキャン内容で、キャッシュを見逃さなければなりません。
- `219行`　未準備のエントリのみを含むフィルタリングされた市場をビルドします。
- `220行`　アクションのマーケットプレースパスとしてこれを渡すことは、アクションの独自の意味
- `221行`　ベース差分(gitの外にパスを解決できない)が戻ってくる
- `222行`　空のベースとファイルをスキャンする - まさに
- `223行`　to-scan set 。Annotations は、実際のものではなくテンプファイルを指します。
- `224行`　市場は、しかし、その知覚がまだアーティファクトに上陸する
- `225行`　とステップ要約。
- `235行`　echo "::notice::$ changed_count は、entrie(s): $ cached_count キャッシュされた ($ cached_fail_count の失敗), $ to_scan_count スキャンします。
- `237行`　- 名前: スキャンによって不必要な記入項目
- `240行`　アクションの1つの入力出力を、ゼロから出る場合でもキャプチャします。
- `241行`　頂点(変更+新規)は、アクションの動作ではなく、ジョブをゲートするものです
- `242行`　ソースコードを出て、ワークフローを反転すると、失敗してもアーティファクトが必要になります。
- `244行`　パンは、本管プラグ・プラウジン・コミュニティ・メインブランチ・コミットに。
- `247行`　ワーClaude・アイデンティティ・フェデレーションによる人類学のauth — アクション
- `248行`　GitHub OIDCトークン(id-token: 上書き)をミントトし、それを交換する
- `249行`　短命のベアラー用。フェデレーションルールは
- `250行`　このリポジトリにバインド ( repository_id-pinned ).
- `258行`　キャッシュに新しい依存症をマージし、この実行のフルを組み立てる
- `259行`　ダウンストリームの消費者にverdictセット(キャッシュ+フレッシュ)。 いつも実行
- `260行`　スキャンステップが失敗すると、依存症もキャッシュされるので失敗しました。
- `261行`　ワークフローを反転させるものと、同じものをストップさせるもの
- `262行`　毎晩再スキャンされるからSHAを失敗させる。
- `263行`　- 名前: 合併症の予測と実行レポートを組み立てる
- `266行`　アクションの`scanned`出力は、 env var 経由でここで旅行します。
- `267行`　OS argv/envp サイズの制限 (~128 KiB の Linux) の対象となります。
- `268行`　バイト/エントリは〜400エントリ — 上記の大きさの順序
- `269行`　コールドスタートケース、キャッシュで安定した状態が〜10/nightです。
- `270行`　制限は、スクリプトの前にランナーが失敗するまでヒットします
- `271行`　run(「引数リストが長すぎる」) — 正しい応答はクリア
- `272行`　キャッシュキーを一時的に下回る。ここに文書化したので、
- `273行`　誰もそれを再発見しなければならない。
- `277行`　設定 -euo パイプファイル
- `282行`　防御的:部分的なまたは比類のない行動出力は毒をしてはならない
- `283行`　キャッシュ。 "何も缶詰にされた"としてそれを扱います。
- `286行`　echo ":warning::scan アクション出力は有効な JSON 配列ではなく、空の処理です。"
- `290行`　深さの防衛: 評論者のテキストは、外部リポジトリによって形成されます。
- `291行`　sk-antキーとJWT(three base64urlセグメント、最初の2つをスクラブ
- `292行`　"eyJ") を始めて、クレデンシャル型の文字列はキャッシュに達しません。
- `293行`　成果物、PRコメント
- `301行`　アクションの`scanned`出力はSHAまたはソースを持たないため、それを組み合わせて結合します。
- `302行`　キャッシュキー + のどちらを回復するために名前で設定された変更
- `303行`　ソース品質ルックアップガード。
- `304行`　jq -c -s --arg 今 "$now" \
- `313行`　name@sha でキーをつけたキャッシュに新しい依存症をマージします。
- `314行`　完全なソースオブジェクトは、将来のリポジトリ/パスの変更を、
- `315行`　同じSHAは、ルックアップガードに失敗します。サマリー/バイオレーションはモデルです
- `316行`　出力 — キャッシュサイズをバインドする(アーティファクトは運ぶ)
- `317行`　生成した実行のテキストをフルに。
- `330行`　この実行の差分に対する完全な永続的評論: キャッシュされた評論
- `331行`　新しくスキャンされた頂点をプラス。 ワークフローを反転すると、
- `332行`　`failed` リストは、どのSHAがドロップするかを正確に把握します。
- `356行`　`summary` と `violations` はモデル生成されたテキストを形にしています。
- `357行`　クローンされた外部リポジトリ。 ストリップのマークダウン制御文字とラップ
- `358行`　パブリックレンダリングされたシンクに当たる前にコードがスパン
- `359行`　スパンは、自動リンクされたベア URL をプロンプト注入したインジェクトを中和します
- `360行`　アップストリームは、スムーグルすることができます。 バックティックスをストリッピングすると、まず停止します
- `361行`　コードスパンからブレイクアウトします。
- `363行`　echo "##ポリシースキャン(評論キャッシュ付き)"
- `365行`　echo "Changed entry: ${total} · キャッシュされた: $(jq 'length' "$ CACHE_DIR /cached.json") · スキャンした新鮮な: $(jq 'length' "$ CACHE_DIR /fresh.json") · エラー: ${ fail_count }"
- `370行`　jq -r 'def は、"[\n\r\\\\\\\\\\\]&lt;>`; "); を中和します。
- `371行`　.[] | 「|\(.name)」 | `\(.sha[0:8])` | \(.passes その後「〇」終了) | \(.source) | `\(.summary | neutralize | .[0:120])` |
- `377行`　jq -r 'def は、"[\n\r\\\\\\\\\\\]&lt;>`; "); を中和します。
- `382行`　どのエントリがドロップするかを知るために、revert-failed-bumps.yml によって使用される。 常に
- `383行`　関連するので、ワークフローを反転すると「スキャン」が区別できます
- `384行`　「走らない」から「ポリシーの失敗」を発見しました(エラー→逆転なし)。
- `385行`　- 名前: アップロードのスキャンはアーティファクトを評論します
- `395行`　スキャンが失敗した場合でも保存します。 不具合の予測は、私たちを阻止するものです
- `396行`　毎晩既知の悪い形のClaude時間を再焼却。
- `397行`　- 名前: 評決キャッシュを保存
- `404行`　必須チェックゲート。新鮮なまたはキャッシュされたポリシーの失敗に失敗します。
- `405行`　既知の悪い SHA は、変換されるか上流されるまで失敗し続ける必要があります
- `406行`　修正します。(新しい SHA は新しいキャッシュキーで、新鮮なスキャンを取得します)。
- `407行`　- 名前: ポリシーの評決のゲート
- `414行`　設定 -euo パイプファイル
- `416行`　echo "::error::$FAILED entrie(s) はポリシーを失敗します。 評決の実行要約を参照してください。"
- `419行`　アクションはポリシーの頂点なしでも失敗する (エラーをクローンする)
- `420行`　API エラー、スキーマの不一致)。ゼロ解析失敗と
- `421行`　逆転がないように、赤外線エラーである。
- `422行`　ワークフローは「やり過ぎる」と誤って行わない。
- `424行`　echo "::error:: 解析可能なポリシーの頂点(つまり、不法なエラー)なしで失敗するスキャンステップ。"
- `427行`　外部エントリーは、それぞれが独自の通過する依存症を必要とします。
- `430行`　echo "::error:$CHANGED の外部エントリの $passed は、渡されたポリシーの評論を持っています。スキャンステップログを参照してください。"

---

## 原文

````text
name: Scan Plugins

# Claude policy scan of changed external marketplace entries.
#
# `scan` is a required status check on main. A path-filtered workflow never
# reports a check run when its paths don't match, which would leave unrelated
# PRs blocked forever — so this workflow runs on every PR and skips the heavy
# scan setup at the step level when nothing scan-relevant changed. The check
# always reports.
#
# Verdict cache: each (plugin, sha) pair is scanned at most once. The bump
# workflow force-resets bump/plugin-shas every night, which makes the same
# SHAs reappear in the diff on consecutive nights — without a cache, the
# scan would re-burn ~90s of Claude time per entry per night. The cache is
# keyed on the hash of the policy the run actually uses, so a prompt or
# schema change invalidates all verdicts and triggers a clean re-scan. The
# cache directory and that policy live under the runner's temp directory,
# outside the checkout; verdicts are only read back from an actual
# actions/cache restore, and only on workflow_dispatch runs — a pull_request
# run always reviews its changed entries fresh.
#
# Failure handling: a cached `passes:false` verdict still fails the job. The
# Revert Failed Bumps workflow (revert-failed-bumps.yml) reacts to that by
# dropping the failing entries from the bump PR, so one bad upstream can't
# block the rest. After the revert, the re-dispatched scan finds only
# cached-pass entries and goes green in seconds.

on:
  pull_request:
  workflow_dispatch:
    inputs:
      scan_all:
        description: Scan every external entry (full re-review). Slow.
        type: boolean
        default: false

permissions:
  contents: read
  id-token: write # Anthropic Workload Identity Federation (scan-plugins action)

# Serialize scans per ref so concurrent runs (a re-dispatch racing the
# original, or a manual dispatch) don't both restore the same cache, scan
# overlapping sets, and lose one another's verdicts on save.
concurrency:
  group: scan-plugins-${{ github.event.pull_request.number || github.ref }}
  cancel-in-progress: false

env:
  MARKETPLACE: .claude-plugin/marketplace.json
  CACHE_TTL_DAYS: '30'
  # CACHE_DIR and POLICY_PROMPT are exported by the "Prepare scan directories
  # and policy" step; both point under the runner's temp directory.

jobs:
  scan:
    runs-on: ubuntu-latest
    timeout-minutes: 360
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      # Same paths the workflow-level filter used to gate on. workflow_dispatch
      # always runs the scan (no PR diff to inspect).
      - name: Check for scan-relevant changes
        id: changes
        env:
          EVENT_NAME: ${{ github.event_name }}
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
        run: |
          set -euo pipefail
          if [[ "$EVENT_NAME" == "workflow_dispatch" ]]; then
            echo "relevant=true" >> "$GITHUB_OUTPUT"
            echo "base_ref=origin/main" >> "$GITHUB_OUTPUT"
            exit 0
          fi
          echo "base_ref=$BASE_SHA" >> "$GITHUB_OUTPUT"
          if git diff --quiet "$BASE_SHA" HEAD -- "$MARKETPLACE" .github/policy/; then
            echo "relevant=false" >> "$GITHUB_OUTPUT"
            echo "::notice::No changes to marketplace.json or policy/ — skipping policy scan."
          else
            echo "relevant=true" >> "$GITHUB_OUTPUT"
          fi

      # Auth: the shared scan-plugins action below uses Workload Identity
      # Federation (anthropic-federation-rule-id input) — the IDs are literal
      # in this file, so the action's "skip if no auth" path can't trigger.
      # The previous "Require ANTHROPIC_API_KEY" fail-closed guard is
      # therefore no longer needed.

      # The verdict cache and the policy the scan runs with both live under
      # the runner's temp directory, never inside the PR checkout. On
      # pull_request the policy files (.github/policy/) are read from the base
      # commit: a PR that edits the policy is scanned under the policy already
      # on the base branch, and its edit takes effect for scans after it
      # merges. A workflow_dispatch run uses the dispatched ref's own copy.
      # The step also emits the hash the cache is keyed on.
      - name: Prepare scan directories and policy
        if: steps.changes.outputs.relevant == 'true'
        id: policy
        env:
          EVENT_NAME: ${{ github.event_name }}
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
        run: |
          set -euo pipefail
          cache_dir="$RUNNER_TEMP/scan-cache"
          policy_dir="$RUNNER_TEMP/scan-policy"
          rm -rf "$cache_dir" "$policy_dir"
          mkdir -p "$cache_dir" "$policy_dir"
          if [[ "$EVENT_NAME" == "pull_request" ]]; then
            if ! git cat-file -e "${BASE_SHA}:.github/policy/prompt.md" 2>/dev/null; then
              echo "::error::.github/policy/prompt.md does not exist at base commit ${BASE_SHA}; the scan policy has to be on the base branch before it can be used."
              exit 1
            fi
            git archive --format=tar "$BASE_SHA" .github/policy | tar -x -C "$policy_dir" --strip-components=2
          else
            cp -R .github/policy/. "$policy_dir/"
          fi
          policy_hash="$(cd "$policy_dir" && find . -type f -print0 | sort -z | xargs -0r sha256sum | sha256sum | cut -c1-16)"
          {
            echo "CACHE_DIR=$cache_dir"
            echo "POLICY_PROMPT=$policy_dir/prompt.md"
          } >> "$GITHUB_ENV"
          echo "hash=$policy_hash" >> "$GITHUB_OUTPUT"
          echo "::notice::Scan policy $policy_hash from $([[ "$EVENT_NAME" == "pull_request" ]] && echo "base commit ${BASE_SHA:0:12}" || echo "the dispatched ref")."

      # Verdict cache, keyed on the policy content hash from the step above.
      # A prompt change invalidates every cached verdict — that is
      # intentional. The save key includes run_id so each run writes a fresh
      # cache; restore-keys picks the most recent one. Verdicts older than
      # CACHE_TTL_DAYS are pruned on restore to bound cache size as the
      # marketplace grows.
      #
      # The cache is only used on workflow_dispatch (the nightly bump path). PR runs
      # review their changed entries fresh each time.
      - name: Restore verdict cache
        if: steps.changes.outputs.relevant == 'true' && github.event_name != 'pull_request'
        id: cache-restore
        uses: actions/cache/restore@v4
        with:
          path: ${{ env.CACHE_DIR }}
          # run_attempt so a re-run can save its own verdicts (cache keys are
          # immutable; without it a re-run would silently fail to save).
          key: scan-verdicts-${{ steps.policy.outputs.hash }}-${{ github.run_id }}-${{ github.run_attempt }}
          restore-keys: |
            scan-verdicts-${{ steps.policy.outputs.hash }}-

      # Split the diff into cached (skip) and uncached (scan) entries. The
      # cache key is "<name>@<sha>" — a SHA is immutable, so a verdict for a
      # given (plugin, sha) is permanent under a fixed policy.
      - name: Filter scan targets against cache
        if: steps.changes.outputs.relevant == 'true'
        id: filter
        env:
          BASE_REF: ${{ steps.changes.outputs.base_ref }}
          SCAN_ALL: ${{ inputs.scan_all || 'false' }}
          TTL_DAYS: ${{ env.CACHE_TTL_DAYS }}
          CACHE_MATCHED_KEY: ${{ steps.cache-restore.outputs.cache-matched-key }}
        run: |
          set -euo pipefail
          mkdir -p "$CACHE_DIR"

          # Initialize / prune the verdict map. A verdicts.json is only trusted
          # when actions/cache actually restored one in the step above.
          if [[ -n "$CACHE_MATCHED_KEY" && -f "$CACHE_DIR/verdicts.json" ]] && jq -e 'type == "object"' "$CACHE_DIR/verdicts.json" >/dev/null 2>&1; then
            # Drop entries older than TTL. Verdicts are immutable per (plugin, sha)
            # but pruning keeps the cache from accumulating forever.
            cutoff="$(date -u -d "-${TTL_DAYS} days" +%Y-%m-%dT%H:%M:%SZ)"
            jq --arg cutoff "$cutoff" \
              'with_entries(select(.value.scanned_at >= $cutoff))' \
              "$CACHE_DIR/verdicts.json" > "$CACHE_DIR/verdicts.json.tmp"
            mv "$CACHE_DIR/verdicts.json.tmp" "$CACHE_DIR/verdicts.json"
          else
            echo '{}' > "$CACHE_DIR/verdicts.json"
          fi

          # Build the change set: entries in HEAD whose object differs from base.
          # scan_all overrides to "every external entry" (full re-review).
          if [[ "$SCAN_ALL" == "true" ]]; then
            jq -c '[.plugins[] | select(.source | type == "object")]' "$MARKETPLACE" \
              > "$CACHE_DIR/changed.json"
          else
            if git cat-file -e "${BASE_REF}:${MARKETPLACE}" 2>/dev/null; then
              git show "${BASE_REF}:${MARKETPLACE}" > "$CACHE_DIR/base.json"
            else
              echo '{"plugins":[]}' > "$CACHE_DIR/base.json"
            fi
            jq -c -s \
              '(.[0].plugins | map({(.name): .}) | add // {}) as $b
               | [.[1].plugins[]
                  | select(.source | type == "object")
                  | select(($b[.name] // null) != .)]' \
              "$CACHE_DIR/base.json" "$MARKETPLACE" > "$CACHE_DIR/changed.json"
          fi

          changed_count="$(jq 'length' "$CACHE_DIR/changed.json")"

          # Split changed entries into cached vs uncached. A hit requires the
          # *whole* source object (repo, sha, path, ref) to match the cached
          # entry, not just name@sha — a repo migration or path change with the
          # same SHA is different scan content and must miss the cache.
          jq -c -s \
            '.[0] as $cache
             | (.[1] | map(. + {key: (.name + "@" + (.source.sha // "")) })) as $entries
             | {
                 to_scan:  [$entries[] | select(($cache[.key].source // null) != .source)],
                 cached:   [$entries[] | select(($cache[.key].source // null) == .source)
                            | . + {verdict: $cache[.key]}]
               }' \
            "$CACHE_DIR/verdicts.json" "$CACHE_DIR/changed.json" > "$CACHE_DIR/split.json"

          jq -c '.to_scan' "$CACHE_DIR/split.json" > "$CACHE_DIR/to-scan.json"
          jq -c '.cached'  "$CACHE_DIR/split.json" > "$CACHE_DIR/cached.json"

          to_scan_count="$(jq 'length' "$CACHE_DIR/to-scan.json")"
          cached_count="$(jq 'length' "$CACHE_DIR/cached.json")"
          cached_fail_count="$(jq '[.[] | select(.verdict.passes == false)] | length' "$CACHE_DIR/cached.json")"

          # Build a filtered marketplace containing only the uncached entries.
          # Passing this as the action's marketplace-path means the action's own
          # base diff (which can't resolve a path outside git) falls back to an
          # empty base and scans everything in the file — which is exactly the
          # to-scan set. Annotations point to the temp file rather than the real
          # marketplace, but the per-entry verdicts still land in the artifact
          # and the step summary.
          jq -c '{plugins: .}' "$CACHE_DIR/to-scan.json" > "$CACHE_DIR/scan-targets.json"

          {
            echo "changed=$changed_count"
            echo "to_scan=$to_scan_count"
            echo "cached=$cached_count"
            echo "cached_failures=$cached_fail_count"
          } >> "$GITHUB_OUTPUT"

          echo "::notice::$changed_count changed entrie(s): $cached_count cached ($cached_fail_count failing), $to_scan_count to scan."

      - name: Scan uncached entries
        if: steps.changes.outputs.relevant == 'true' && steps.filter.outputs.to_scan != '0'
        id: scan
        # Capture the action's per-entry outputs even when it exits nonzero.
        # The verdict (cached + fresh) is what gates the job, not the action's
        # exit code, and the revert workflow needs the artifact even on failure.
        continue-on-error: true
        # Pin to a claude-plugins-community main-branch commit.
        uses: anthropics/claude-plugins-community/.github/actions/scan-plugins@456db8779f3333f235c86169cc40b45457407a87
        with:
          # Anthropic auth via Workload Identity Federation — the action
          # mints a GitHub OIDC token (id-token: write above) and exchanges it
          # for a short-lived bearer. The federation rule is
          # bound to this repository (repository_id-pinned).
          anthropic-federation-rule-id: fdrl_01AnM1ihR2h7PCjXfDqfedpq
          anthropic-organization-id: 1ec12c5c-6542-4da8-bf2f-c15919aef01c
          anthropic-service-account-id: svac_01UaBRpFouHrgVdfvAM7Bt39
          marketplace-path: ${{ env.CACHE_DIR }}/scan-targets.json
          policy-prompt: ${{ env.POLICY_PROMPT }}
          fail-on-findings: "true"

      # Merge fresh verdicts into the cache and assemble this run's full
      # verdict set (cached + fresh) for downstream consumers. Runs even when
      # the scan step failed so that fail verdicts are also cached — that is
      # what lets the revert workflow drop them and what stops the same
      # failing SHA from being re-scanned every night.
      - name: Merge verdicts and assemble run report
        if: steps.changes.outputs.relevant == 'true'
        id: report
        # The action's `scanned` output travels here via an env var, which is
        # subject to the OS argv/envp size limit (~128 KiB on Linux). At ~300
        # bytes/entry that is ~400 entries — an order of magnitude above the
        # cold-start case, and steady state with the cache is ~10/night. If
        # the limit is ever hit the runner fails the step before the script
        # runs ("argument list too long") — the right response is to clear
        # the cache key and lower max-bumps temporarily. Documented here so
        # nobody has to rediscover it.
        env:
          SCANNED_JSON: ${{ steps.scan.outputs.scanned || '[]' }}
        run: |
          set -euo pipefail
          mkdir -p "$CACHE_DIR"
          [[ -f "$CACHE_DIR/cached.json" ]]  || echo '[]' > "$CACHE_DIR/cached.json"
          [[ -f "$CACHE_DIR/changed.json" ]] || echo '[]' > "$CACHE_DIR/changed.json"

          # Defensive: a partial or unparseable action output must not poison
          # the cache. Treat it as "scanned nothing".
          printf '%s' "$SCANNED_JSON" > "$CACHE_DIR/scanned-raw.json"
          if ! jq -e 'type == "array"' "$CACHE_DIR/scanned-raw.json" >/dev/null 2>&1; then
            echo "::warning::scan action output is not a valid JSON array — treating as empty."
            echo '[]' > "$CACHE_DIR/scanned-raw.json"
          fi

          # Defense in depth: the verdict's text is shaped by an external repo.
          # Scrub sk-ant- keys and JWTs (three base64url segments, the first two
          # starting "eyJ"), so credential-shaped strings never reach the cache,
          # artifact, or PR comment.
          jq -c '(.. | strings) |= (gsub("sk-ant-[A-Za-z0-9_-]{8,}"; "[REDACTED]")
                                   | gsub("eyJ[A-Za-z0-9_-]{8,}\\.eyJ[A-Za-z0-9_-]{8,}\\.[A-Za-z0-9_-]{8,}"; "[REDACTED]"))' \
            "$CACHE_DIR/scanned-raw.json" > "$CACHE_DIR/scanned-raw.json.tmp"
          mv "$CACHE_DIR/scanned-raw.json.tmp" "$CACHE_DIR/scanned-raw.json"

          now="$(date -u +%Y-%m-%dT%H:%M:%SZ)"

          # The action's `scanned` output has no SHA or source — join it with
          # the change set by name to recover both for the cache key + the
          # source-equality lookup guard.
          jq -c -s --arg now "$now" \
            '.[0] as $changed
             | (.[1] // []) as $scanned
             | ($changed | map({(.name): .source}) | add // {}) as $srcs
             | [$scanned[]
                | . + {source: ($srcs[.name] // null), sha: ($srcs[.name].sha // ""), scanned_at: $now}]' \
            "$CACHE_DIR/changed.json" "$CACHE_DIR/scanned-raw.json" \
            > "$CACHE_DIR/fresh.json"

          # Merge fresh verdicts into the cache, keyed by name@sha. The
          # full source object is stored so a future repo/path change with the
          # same SHA fails the lookup guard. summary/violations are model
          # output — truncate to bound cache size (the artifact carries the
          # full text for the run that produced it).
          jq -c -s \
            '.[0] + ([.[1][] | select(.sha != "") | {(.name + "@" + .sha): {
                source: .source,
                passes: .passes,
                summary: ((.summary // "") | .[0:300]),
                violations: ((.violations // "") | .[0:500]),
                scanned_at: .scanned_at
              }}] | add // {})' \
            "$CACHE_DIR/verdicts.json" "$CACHE_DIR/fresh.json" \
            > "$CACHE_DIR/verdicts.json.tmp"
          mv "$CACHE_DIR/verdicts.json.tmp" "$CACHE_DIR/verdicts.json"

          # The full per-entry verdict for THIS run's diff: cached verdicts
          # plus freshly-scanned verdicts. The revert workflow consumes the
          # `failed` list to know exactly which SHAs to drop.
          jq -c -s \
            '(.[0] | map({name, sha: .source.sha, passes: .verdict.passes,
                          summary: (.verdict.summary // ""),
                          violations: (.verdict.violations // ""),
                          source: "cache"}))
             + (.[1] | map({name, sha, passes,
                            summary: (.summary // ""),
                            violations: (.violations // ""),
                            source: "scan"}))' \
            "$CACHE_DIR/cached.json" "$CACHE_DIR/fresh.json" \
            > "$CACHE_DIR/run-verdicts.json"

          jq -c '[.[] | select(.passes == false) | .name]' "$CACHE_DIR/run-verdicts.json" \
            > "$CACHE_DIR/run-failed.json"

          fail_count="$(jq 'length' "$CACHE_DIR/run-failed.json")"
          total="$(jq 'length' "$CACHE_DIR/run-verdicts.json")"

          {
            echo "failed_count=$fail_count"
            echo "total=$total"
          } >> "$GITHUB_OUTPUT"

          # `summary` and `violations` are model-generated text shaped by a
          # cloned external repo. Strip markdown control characters AND wrap
          # in code spans before they hit a publicly-rendered sink — code
          # spans neutralize auto-linked bare URLs that a prompt-injected
          # upstream could smuggle in. Stripping backticks first stops a
          # breakout from the code span.
          {
            echo "## Policy scan (with verdict cache)"
            echo
            echo "Changed entries: ${total} · cached: $(jq 'length' "$CACHE_DIR/cached.json") · scanned fresh: $(jq 'length' "$CACHE_DIR/fresh.json") · failures: ${fail_count}"
            echo
            if [[ "$total" -gt 0 ]]; then
              echo "| Plugin | SHA | Passes | Source | Summary |"
              echo "|---|---|---|---|---|"
              jq -r 'def neutralize: gsub("[|\n\r\\[\\]<>`]"; " ");
                .[] | "| \(.name) | `\(.sha[0:8])` | \(if .passes then "✅" else "❌" end) | \(.source) | `\(.summary | neutralize | .[0:120])` |"' \
                "$CACHE_DIR/run-verdicts.json"
            fi
            if [[ "$fail_count" -gt 0 ]]; then
              echo
              echo "### Violations"
              jq -r 'def neutralize: gsub("[|\n\r\\[\\]<>`]"; " ");
                .[] | select(.passes == false) | "- **\(.name)** — `\(.violations | neutralize | .[0:500])`"' "$CACHE_DIR/run-verdicts.json"
            fi
          } >> "$GITHUB_STEP_SUMMARY"

      # Used by revert-failed-bumps.yml to know which entries to drop. Always
      # uploaded when relevant so the revert workflow can distinguish "scan
      # found policy failures" from "scan never ran" (infra error → no revert).
      - name: Upload scan verdicts artifact
        if: steps.changes.outputs.relevant == 'true'
        uses: actions/upload-artifact@v4
        with:
          name: scan-verdicts
          path: |
            ${{ env.CACHE_DIR }}/run-verdicts.json
            ${{ env.CACHE_DIR }}/run-failed.json
          retention-days: 7

      # Save even when the scan failed — fail verdicts are what stop us from
      # re-burning Claude time on a known-bad SHA every night.
      - name: Save verdict cache
        if: always() && steps.changes.outputs.relevant == 'true' && env.CACHE_DIR != '' && github.event_name != 'pull_request'
        uses: actions/cache/save@v4
        with:
          path: ${{ env.CACHE_DIR }}
          key: scan-verdicts-${{ steps.policy.outputs.hash }}-${{ github.run_id }}-${{ github.run_attempt }}

      # Required-check gate. Fails on either fresh or cached policy failures —
      # a known-bad SHA must keep failing until it is reverted or upstream
      # fixes it (a new SHA is a new cache key and gets a fresh scan).
      - name: Gate on policy verdict
        if: steps.changes.outputs.relevant == 'true'
        env:
          CHANGED: ${{ steps.filter.outputs.changed }}
          FAILED: ${{ steps.report.outputs.failed_count || '0' }}
          SCAN_OUTCOME: ${{ steps.scan.outcome }}
        run: |
          set -euo pipefail
          if [[ "$FAILED" != "0" ]]; then
            echo "::error::$FAILED entrie(s) fail policy. See the run summary for verdicts."
            exit 1
          fi
          # The action can also fail without a policy verdict (clone error,
          # API error, schema mismatch). With zero parsed failures and a
          # nonzero exit, that is an infra error — fail loudly so the revert
          # workflow does NOT misread it as "everything passed".
          if [[ "$SCAN_OUTCOME" == "failure" ]]; then
            echo "::error::Scan step failed without a parseable policy verdict (likely an infra error)."
            exit 1
          fi
          # Every changed external entry needs its own passing verdict.
          passed="$(jq '[.[] | select(.passes == true)] | length' "$CACHE_DIR/run-verdicts.json")"
          if [[ "$passed" != "$CHANGED" ]]; then
            echo "::error::$passed of $CHANGED changed external entries have a passing policy verdict. See the scan step log."
            exit 1
          fi
````
