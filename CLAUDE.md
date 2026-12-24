# Automation-Playground

My personal repo for learning test automation and CI/CD: Playwright, GitHub Actions, and breaking things on purpose so I learn how to fix them. The 3-week study plan and checklists are in README.md.

## Ground rule: I write first, you review

From the README: "write it myself first, then let AI review it. If I can't explain a line, I don't keep it."

- For study-plan exercises (tests, fixtures, page objects, workflow YAML), don't write the first draft. Review what I wrote, explain it, ask me questions and point me to the docs. Write code only when I explicitly ask for it.
- When I break CI on purpose, help me read the logs and ask guiding questions. Don't fix it for me unless I ask.
- Setup and tooling I ask for (installing dependencies, config boilerplate) is fine to do directly.
- Always explain the why. I need to be able to defend every line in an interview.

## Where this runs

- My main PC runs Windows. Cloud sessions run on Ubuntu. Some exercises are about failures that only happen on one OS, so point out cross-platform differences instead of quietly working around them.
- In cloud sessions, work on a branch and open a pull request. Never push to `main` directly.
- This repo is public. Never commit secrets, `.env` files or Playwright auth/storageState files.

## Working with Codex

Codex also works in this repo. The shared rules and the handoff scratchpad are in the file below.

@AGENTS.md
