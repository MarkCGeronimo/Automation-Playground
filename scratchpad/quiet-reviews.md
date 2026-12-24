# Quiet reviews and weekly maintenance

- Status: done
- Owner: repository owner (merge decision only)
- Branch: claude/hopeful-hawking-0nfzvd
- PR: the open PR for this branch

## Goal
Codex reviews start without an agent commenting as the owner, and a weekly check keeps repo upkeep in one batch.

## Next
Await the Codex review of the maintenance rules. The owner decides when to merge.

## Decisions
- Use Codex's automatic review setting, because comments from a cloud session are signed with the owner's account.
- Removed the standing approval for `@codex review` comments.
- Agent branches are recognised by their `claude/` or `codex/` prefix, because the owner names branches freely.
- One agent runs the weekly check and the other reviews the fixes, to avoid duplicate findings.
- Closed PR #3 (GitHub Actions relay) at the owner's request. Its branch is kept.

## Checks
- PR #3 was opened ready for review and got no Codex review, so automatic reviews appear to be off.
- A review started by marking this PR ready: passed, no major issues in a763298
- A second review started by a push: not tested yet
- Documentation only, so no application tests

## Review findings
- None yet

## Log
- 2026-12-24 claude: replaced review-request comments with Codex's automatic reviews
- 2026-12-24 claude: at the owner's request, added branch ownership, the `ai-maintenance` label and the weekly check
