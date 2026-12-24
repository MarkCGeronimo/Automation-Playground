# Automated handoff

- Status: needs-owner
- Owner: repository owner
- Branch: codex/agent-relay
- PR: #3

## Goal
Let the owner start a bounded handoff between two providers once from GitHub, with both PCs offline.

## Next
Review AGENT-RELAY.md and the stacked PRs. Mark this task done before merging. Activate from main, preview a separate ready task and verify provider settings before a live run.

## Decisions
- Build on PR #2 to use the combined scratchpad protocol.
- Keep the runner on the default branch and require an explicit owner launch for each task.

## Checks
- Six offline tests passed with python3 -B tools/test_relay.py. actionlint v1.7.7 and git diff --check passed. GitHub denied access to Actions settings and secret metadata (403). No hosted job or paid calls ran.

## Review findings
- None yet

## Log
- 2026-12-24 codex: checked both PRs and claimed the automation work.
- 2026-12-24 codex: opened PR #3 with a bounded dispatcher, offline tests and activation instructions.
