# 自動処理の設定　close-external-prs.yml

[総合目次](../../README.md) ｜ [リポジトリ共通資料](../../common.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/.github/workflows/close-external-prs.yml)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`.github/workflows/close-external-prs.yml`

処理を自動化する設定。記載内容は閲覧用です。

- `1行`　名前: 外部PRを閉めて下さい
- `3行`　書き込みアクセスなしで誰かによって開いたすべてのプルリクエストを閉じます, と
- `4行`　プラグインが送信される場所へのポインタ。リポジトリの独自の自動化
- `5行`　(bump PRs, GITHUB_TOKEN で開く) は、単独で残されます。
- `7行`　唯一のテストは誰が行動しているかです。プルリクエストには、決して除外しません。
- `9行`　メンテナンス担当者は、再オープンすることにより、クローズドプルリクエストを取ることができます。 再開
- `10行`　再オープンする人もチェックしておいて、外部の作者は閉じることができないし、
- `11行`　プルリクエストを再度開いたままにしてください。
- `17行`　プルリクエストのコンテンツにチェックアウトし、何も読まない。
- `27行`　- 名前: 会員またはこのリポジトリの自動化が開いて、または再オープンされていないPRを閉じる
- `32行`　制約 pr = context.payload.pull_request;
- `33行`　投稿者 = pr.user.login;
- `35行`　著者にマッチするだけ:フォークは設定できませんが、選択できます
- `36行`　ブランチ名。このログインは、ここのGITHUB_TOKENのみです。
- `42行`　人から離れる = [著者];
- `45行`　ユーザ名(ユーザ名) {
- `46行`　ログインのスローは、アプリなどの検索はできません。
- `47行`　とはいえ、そうでないとカウントします。
- `48行`　許可 = 'none';
- `50行`　このページは、JavaScriptを使用しています。ブラウザの設定でJavaScriptを有効にしてください。
- `59行`　まずは、PRを離れることができませんので、失敗したコメントは公開されません。
- `61行`　github.rest.pulls.update({所有者、repo、 pull_number : pr.number、state:'closed' });
- `63行`　github.rest.issues.createComment({{{{}})を待っています。
- `67行`　ボディ: `Thanks for your interest! This repo only accepts contributions from Anthropic team members. If you'd like to submit a plugin to the marketplace, please submit your plugin [here]（https://clau.de/plugin-directory-submission).`

---

## 原文

````text
name: Close External PRs

# Closes every pull request opened by someone without write access, with a
# pointer to where plugins are submitted. The repository's own automation
# (bump PRs, opened with GITHUB_TOKEN) is left alone.
#
# The only test is who acted. What a pull request contains never exempts it.
#
# A maintainer can take on a closed pull request by reopening it. On a reopen
# the person reopening is checked too, so an outside author cannot close and
# reopen their own pull request to keep it open.

on:
  pull_request_target:
    types: [opened, reopened]

# No checkout, and nothing in the pull request's content is read.
permissions:
  pull-requests: write
  issues: write

jobs:
  check-membership:
    if: vars.DISABLE_EXTERNAL_PR_CHECK != 'true'
    runs-on: ubuntu-latest
    steps:
      - name: Close PR unless a member or this repo's automation opened or reopened it
        uses: actions/github-script@v7
        with:
          script: |
            const { owner, repo } = context.repo;
            const pr = context.payload.pull_request;
            const author = pr.user.login;

            // Match on the author only: a fork cannot set it, but it can choose
            // its branch name. This login is only ever the GITHUB_TOKEN here.
            if (author === 'github-actions[bot]') {
              console.log(`${author} is this repo's automation — allowing PR`);
              return;
            }

            const people = [author];
            if (context.payload.action === 'reopened') people.push(context.payload.sender.login);

            for (const username of people) {
              // Throws for a login it cannot look up, such as an app's. Anything
              // but a clear yes counts as no.
              let permission = 'none';
              try {
                const { data } = await github.rest.repos.getCollaboratorPermissionLevel({ owner, repo, username });
                permission = data.permission;
              } catch (e) {
                console.log(`Permission lookup failed for ${username}: ${e.message}`);
              }
              console.log(`${username} has ${permission} access`);
              if (['admin', 'write'].includes(permission)) return;
            }

            // Close first, so a failed comment cannot leave the PR open.
            console.log(`Closing PR from ${author}`);
            await github.rest.pulls.update({ owner, repo, pull_number: pr.number, state: 'closed' });

            await github.rest.issues.createComment({
              owner,
              repo,
              issue_number: pr.number,
              body: `Thanks for your interest! This repo only accepts contributions from Anthropic team members. If you'd like to submit a plugin to the marketplace, please submit your plugin [here](https://clau.de/plugin-directory-submission).`,
            });
````
