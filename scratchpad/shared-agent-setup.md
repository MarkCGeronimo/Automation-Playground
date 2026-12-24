# Shared agent setup

- Status: ready-for-codex
- Owner: codex
- Branch: claude/hopeful-hawking-0nfzvd
- PR: the open PR for this branch

## Goal
Claude Code and Codex can hand work to each other through git, from any device. Finished when Codex has pushed a log entry here and Claude has read it.

## Next
Codex: check out this branch and claim this file as `AGENTS.md` describes. Review `AGENTS.md` for anything unclear or wrong in your environment, add findings below and a log line, set the status to `ready-for-claude`, and push. Do not merge.

## Decisions
- The scratchpad is committed, because local files do not reach other machines or cloud containers.
- One file per task, so parallel tasks do not conflict.
- Agents stop at an open PR; the owner merges.

## Checks
- Codex round trip: not run yet

## Review findings
- None yet

## Log
- 2026-12-24 claude: added the protocol, template and this first task
