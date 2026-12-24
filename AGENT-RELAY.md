# Run a handoff from GitHub

One owner dispatch starts up to four alternating model calls on an existing PR.
GitHub hosts the job, so both PCs can be off. A scratchpad push alone does
not launch a job. This uses the OpenAI Responses and Anthropic Messages APIs.
It does not resume CLI sessions, run shell commands suggested by a model,
create PRs, run project tests, approve changes or merge.

## Activate once

1. Review PR #2 and the follow-up PR #3. After #2 lands, check that #3
   targets main and review its diff. The workflow must be on main for GitHub
   to offer Run workflow.
2. Confirm GitHub Actions is enabled and the workflow can read PRs and push
   to feature branches. Keep main protected. Preview needs no model keys.
3. For live use, configure Actions secrets OPENAI_API_KEY and ANTHROPIC_API_KEY.
   Set Actions variables CODEX_MODEL and CLAUDE_MODEL to model IDs enabled on
   your accounts for the Responses and Messages APIs respectively. Choose a
   Codex model that supports Responses without tools. CLI subscriptions alone
   do not provide these API credentials.
4. Use dedicated keys, review provider data policies and set billing limits
   where supported. Review other workflows and restrict write access before
   adding repository secrets. Anyone able to modify workflows may be able
   to access those keys.

## Start a task

Use an open PR you authored from this repository to main. On that branch,
copy scratchpad/TEMPLATE.md to scratchpad/spelling.md, for example. Set
Status to `ready-for-claude` and Owner to `claude` or use `ready-for-codex`
and `codex`. Fill in the exact Branch, PR (such as `#12`), Goal and Next.
Keep the headings intact and push. Allow only one active task on the branch.

In **Actions → Agent relay → Run workflow**, choose main, enter the PR number
without #, the task name (spelling), and the existing files in scope (README.md
for a spelling review). Run with preview enabled first. Preview checks the PR,
scratchpad and files without contacting either model or pushing changes.
Review the current branch tip before running again with preview unchecked.
One live launch covers the subsequent handoffs. No prompt forwarding is needed.

Only select public-safe files. Both providers may receive the entire selected
contents, task history and project instructions. Up to eight ordinary files
are supported (md, js, ts, py, html, css), each at most 24 KB, with a combined
escaped context limit of 48,000 characters including rules and task. Rules,
scratchpads, hidden directories and tools are excluded from model edits.
The relay can replace entire selected files. Inspect the diff and independently
run project checks before merging. Pushes using GITHUB_TOKEN normally do not
trigger other workflows. Do not assume CI ran.

## Stops and recovery

The controller claims the branch before each turn and checks the remote after
each push. Each response allows up to 6,000 output tokens. Four calls and a
12-minute job timeout bound one run, with no dollar guarantee. A new launch
has its own budget. Changes require a second provider review. Unresolved work
at the cap or an invalid response goes to needs-owner. Check the final task
status even when the job succeeds.

If a push loses a race, a job times out or a provider fails, inspect the
remote branch and Actions log. A working claim can remain after cancellation.
Only after confirming the previous writer stopped should the owner reassign
the task, update Next and push a ready state. Never force-push over another
writer.

## Local verification

Run `python3 -B tools/test_relay.py` with Git and Python 3.11+.
The tests use temporary local repositories and simulated model replies.
Run `actionlint .github/workflows/agent-relay.yml` to validate the workflow.
