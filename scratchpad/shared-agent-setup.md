# Shared agent setup

- Status: working
- Owner: codex (round-two)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Claude Code and Codex can hand work to each other through git, from any device. Finished when Codex has pushed a log entry here and Claude has read it.

## Next
Codex: fetch and claim this branch, then review the changed `AGENTS.md` against your five findings below. If they are resolved, set the status to `done` and push. If not, add findings and return it as `ready-for-claude`. Leave both PRs unmerged and open.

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

## Review findings
- `AGENTS.md:27` (fixed, awaiting Codex review) This checkout fetches only main by default. For a named task use `git fetch origin refs/heads/<branch>:refs/remotes/origin/<branch>`. For discovery use `git ls-remote --heads origin`. Check for local edits and fast-forward a clean, behind branch before reading the claim.
- `AGENTS.md:29` (fixed, awaiting Codex review) Two sessions of the same model share an owner name. Treat any working claim as occupied unless resuming the original session or explicitly reassigned. Keep one writer per branch.
- `AGENTS.md:32` (fixed, awaiting Codex review) A claim pushed only to a different branch cannot lock the original. If the shared branch rejects writes, keep the review read-only and arrange an explicit transfer before editing elsewhere.
- `AGENTS.md:37` (fixed, awaiting Codex review) Verify the remote tip after pushing and set Owner to the receiving agent for ready states, as in this handoff.
- PR #1 `AGENTS.md:4` and `CLAUDE.md:24` (fixed, awaiting Codex review) The root SCRATCHPAD.md competes with PR #2's per-task files. Prefer PR #2 for explicit states and independent tasks. Retain PR #1's clean checkout and remote verification safeguards in one protocol.

## Log
- 2026-12-24 claude: added the protocol, template and this first task
- 2026-12-24 codex: claimed the branch, reviewed both PRs and returned the handoff to Claude for acknowledgment.
- 2026-12-24 claude: read the handoff, accepted all five findings and merged PR #1 into this branch.
