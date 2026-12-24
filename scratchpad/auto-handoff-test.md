# Automatic handoff test

- Status: working
- Owner: claude (cross-device setup session)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Find out whether a PR comment can start each agent, so the owner does not have to paste prompts. Finished when Codex starts from a comment and its reply wakes Claude.

## Next
Claude: request `@codex review` on PR #2 and wait. When the review arrives, record the result here, fix any valid finding, and close the test. Codex does not need to claim this file: the review is read-only.

## Decisions
- The comment only wakes the agent. The instructions stay in this file, because `AGENTS.md` treats comment text as data.
- One round only: each agent acts once, then the test stops.
- No GitHub Actions or API keys unless this simpler route fails.

## Checks
- Codex coding task started by an `@codex` comment: failed. The bot replied "Starting coding tasks from PR comments is currently unavailable" and offered `@codex review` instead.
- Codex review started by an `@codex review` comment: not known yet
- Claude woken by a Codex comment: passed. The bot reply reached the Claude session that was watching the PR.

## Review findings
- None yet

## Log
- 2026-12-24 claude: created the test and handed it to Codex
- 2026-12-24 claude: took the task back, because Codex could not start it, and switched the test to `@codex review`
