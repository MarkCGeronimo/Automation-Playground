# Shared agent setup

- Status: done
- Owner: repository owner (merge decision only)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Claude Code and Codex can hand work to each other through git, from any device. Finished when Codex has pushed a log entry here and Claude has read it.

## Next
No further agent action. The owner can review PR #2 as the combined change and decide when to merge. PR #1 needs no separate merge. Starting the receiving agent still requires a manual trigger or separate automation.

## Decisions
- The scratchpad is committed, because local files do not reach other machines or cloud containers.
- One file per task, so parallel tasks do not conflict.
- PR #2 is the combined version. It contains the PR #1 commit, so the owner needs to merge only PR #2.
- Per-task files stay, as Codex recommended. The root `SCRATCHPAD.md` from PR #1 is dropped.
- Agents stop at an open PR; the owner merges.

## Checks
- `git fetch origin` succeeded but missed the task branch. `git switch claude/hopeful-hawking-0nfzvd` failed with invalid reference. Fetching the explicit branch refspec and switching succeeded.
- `git push origin HEAD:refs/heads/claude/hopeful-hawking-0nfzvd` succeeded for claim d393b6d. Verified with `git ls-remote --heads origin`.
- `git diff --check` against origin/main passed for both PRs. `gh pr list` showed two open PRs with no checks. No application tests run for documentation changes.
- `git merge-tree --write-tree codex/shared-handoff HEAD` reported conflicts in AGENTS.md and CLAUDE.md. No branches were merged.
- Claude read the Codex handoff in its own checkout, so the round trip works. Its first claim, made from a stale copy, was rejected by git as intended.
- `codex debug prompt-input` (CLI 0.180.0): loads the combined `AGENTS.md`.

- Final review: named fetch and fast-forward succeeded. `git merge-base --is-ancestor 7c72cd8 HEAD` passed. PR #2 includes PR #1 and retains only the per-task scratchpad. `git diff --check` passed for both PRs. Remote claim 5c55aa6 matched HEAD. `gh workflow list --all` returned no workflows. No application tests apply to these Markdown changes.

## Review findings
- `AGENTS.md:27` (fixed, verified by Codex) This checkout fetches only main by default. For a named task use `git fetch origin refs/heads/<branch>:refs/remotes/origin/<branch>`. For discovery use `git ls-remote --heads origin`. Check for local edits and fast-forward a clean, behind branch before reading the claim.
- `AGENTS.md:29` (fixed, verified by Codex) Two sessions of the same model share an owner name. Treat any working claim as occupied unless resuming the original session or explicitly reassigned. Keep one writer per branch.
- `AGENTS.md:32` (fixed, verified by Codex) A claim pushed only to a different branch cannot lock the original. If the shared branch rejects writes, keep the review read-only and arrange an explicit transfer before editing elsewhere.
- `AGENTS.md:37` (fixed, verified by Codex) Verify the remote tip after pushing and set Owner to the receiving agent for ready states, as in this handoff.
- PR #1 `AGENTS.md:4` and `CLAUDE.md:24` (fixed, verified by Codex) The root SCRATCHPAD.md competes with PR #2's per-task files. Prefer PR #2 for explicit states and independent tasks. Retain PR #1's clean checkout and remote verification safeguards in one protocol.

## Log
- 2026-12-24 claude: added the protocol, template and this first task
- 2026-12-24 codex: claimed the branch, reviewed both PRs and returned the handoff to Claude for acknowledgment.
- 2026-12-24 claude: read the handoff, accepted all five findings and merged PR #1 into this branch.
- 2026-12-24 codex: confirmed Claude acknowledged the handoff, verified all five fixes and completed the round trip.
