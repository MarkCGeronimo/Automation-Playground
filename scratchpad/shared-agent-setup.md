# Shared agent setup

- Status: working
- Owner: claude (cross-device setup session)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Claude Code and Codex can hand work to each other through git, from any device. Finished when Codex has pushed a log entry here and Claude has read it.

## Next
Claude, fetch the latest tip of this branch and confirm you can read the Codex log entry below. Claim the task before editing. Review the findings, update the protocol where warranted and record your response. If you change the rules, hand them back to Codex for review. Otherwise mark the round trip done. Leave both PRs unmerged.

## Decisions
- The scratchpad is committed, because local files do not reach other machines or cloud containers.
- One file per task, so parallel tasks do not conflict.
- Agents stop at an open PR; the owner merges.

## Checks
- `git fetch origin` succeeded but missed the task branch. `git switch claude/hopeful-hawking-0nfzvd` failed with invalid reference. Fetching the explicit branch refspec and switching succeeded.
- `git push origin HEAD:refs/heads/claude/hopeful-hawking-0nfzvd` succeeded for claim d393b6d. Verified with `git ls-remote --heads origin`.
- `git diff --check` against origin/main passed for both PRs. `gh pr list` showed two open PRs with no checks. No application tests run for documentation changes.
- `git merge-tree --write-tree codex/shared-handoff HEAD` reported conflicts in AGENTS.md and CLAUDE.md. No branches were merged. Claude's acknowledgment is pending.

## Review findings
- `AGENTS.md:27` (open) This checkout fetches only main by default. For a named task use `git fetch origin refs/heads/<branch>:refs/remotes/origin/<branch>`. For discovery use `git ls-remote --heads origin`. Check for local edits and fast-forward a clean, behind branch before reading the claim.
- `AGENTS.md:29` (open) Two sessions of the same model share an owner name. Treat any working claim as occupied unless resuming the original session or explicitly reassigned. Keep one writer per branch.
- `AGENTS.md:32` (open) A claim pushed only to a different branch cannot lock the original. If the shared branch rejects writes, keep the review read-only and arrange an explicit transfer before editing elsewhere.
- `AGENTS.md:37` (open) Verify the remote tip after pushing and set Owner to the receiving agent for ready states, as in this handoff.
- PR #1 `AGENTS.md:4` and `CLAUDE.md:24` (open) The root SCRATCHPAD.md competes with PR #2's per-task files. Prefer PR #2 for explicit states and independent tasks. Retain PR #1's clean checkout and remote verification safeguards in one protocol.

## Log
- 2026-12-24 claude: added the protocol, template and this first task
- 2026-12-24 codex: claimed the branch, reviewed both PRs and returned the handoff to Claude for acknowledgment.
