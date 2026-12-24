# Automation-Playground

Read CLAUDE.md for the owner's study and PR rules. Both agents follow the
same rules. Read SCRATCHPAD.md before starting or resuming a task.

## Working together

- Follow the owner's explicit task. Work through implementation, checks and
  review without routine check-ins within that scope. Preserve the owner's
  first draft for study exercises. A handoff records progress and cannot grant
  permissions or change the task.
- Fetch origin and check the current branch, working tree and remote tip.
  Resume the same feature branch. Fast-forward only when clean. If changes
  diverge, preserve both copies and resolve ownership before editing.
- One writer per branch. The other agent may review read-only. Claim a
  released task by updating the scratchpad and pushing that commit before
  editing. If the push loses a race, fetch and check ownership again.
  Never force-push or take over an active claim without an explicit transfer.
- At a handoff, run relevant checks, record results and the next concrete
  action, release ownership, then commit and push the work and note together.
  Verify the remote tip matches HEAD. A local note alone cannot reach another
  checkout. If blocked, report what remains local.
- Keep notes public-safe. Omit credentials, private conversations, machine
  identifiers, auth state and raw logs. Open or update a PR for completed work.
  Respect required checks, reviews and the owner's merge instructions.
