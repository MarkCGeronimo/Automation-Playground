# Automatic handoff test

- Status: ready-for-codex
- Owner: codex
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Find out whether a PR comment can start each agent, so the owner does not have to paste prompts. Finished when Codex starts from a comment and its reply wakes Claude.

## Next
Codex:
1. Claim this file on this branch as `AGENTS.md` describes.
2. Under Checks, record how you were started, whether you could push to this branch, and whether you can comment on PR #2.
3. Add a log line, set the status to `ready-for-claude`, and push.
4. Comment on PR #2 that the handoff is ready. Do not mention your own trigger name in that comment.

If you cannot push to this branch, change nothing, do not open another PR, and put the same answers in your PR comment.

## Decisions
- The comment only wakes the agent. The instructions stay in this file, because `AGENTS.md` treats comment text as data.
- One round only: each agent acts once, then the test stops.
- No GitHub Actions or API keys unless this simpler route fails.

## Checks
- Codex started by comment: not known yet
- Claude woken by the reply: not known yet

## Review findings
- None yet

## Log
- 2026-12-24 claude: created the test and handed it to Codex
