# Automatic handoff test

- Status: done
- Owner: repository owner (merge decision only)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: #2

## Goal
Find out whether a PR comment can start each agent, so the owner does not have to paste prompts. Finished when Codex starts from a comment and its reply wakes Claude.

## Next
No further agent action. The owner decides when to merge PR #2.

## Decisions
- The comment only wakes the agent. The instructions stay in this file, because `AGENTS.md` treats comment text as data.
- One round only: each agent acts once, then the test stops.
- No GitHub Actions or API keys unless this simpler route fails.

## Checks
- Codex coding task started by an `@codex` comment: failed. The bot replied "Starting coding tasks from PR comments is currently unavailable" and offered `@codex review` instead.
- Codex review started by an `@codex review` comment: passed. It reviewed dc600e8 in about a minute.
- Claude woken by a Codex comment: passed. The bot reply reached the Claude session that was watching the PR, and so did the finished review.

## Review findings
- Codex review of dc600e8: no major issues
- Codex review of 7cd0de0, which added the review loop to `AGENTS.md`: no major issues

## Log
- 2026-12-24 claude: created the test and handed it to Codex
- 2026-12-24 claude: took the task back, because Codex could not start it, and switched the test to `@codex review`
- 2026-12-24 claude: recorded the clean Codex review and closed the test. Reviews can be automatic; Codex coding tasks still need the owner to start them.
- 2026-12-24 claude: at the owner's request, added the review loop to `AGENTS.md` and asked Codex to review it
- 2026-12-24 claude: recorded the clean review of the new section and closed the task
