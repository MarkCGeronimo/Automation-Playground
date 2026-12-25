# Automation-Playground

AUTOMATION STUDY PLAN – 3 WEEKS

- using automation
- ci/cd pipeline
- breakages in automation
- what to automate what not to automate
- how to build good test frameworks

- have hands on experience 

Goal: be able to explain and defend every automation, CI/CD and burn-in line on my resume.
Practice repo: Live Stream Chat Overlay (Playwright in 3 browsers, GitHub Actions on Windows, macOS and Linux).

Ground rule: write it myself first, then let AI review it. If I can't explain a line, I don't keep it.


WEEK 1 – PLAYWRIGHT FUNDAMENTALS
----------------------------------------
Read and understand
[ ] Read playwright.config line by line and explain each setting out loud:
    projects, baseURL, retries, workers, reporter, use.trace, timeout
[ ] Learn how a locator finds an element and how auto-waiting works
[ ] Learn the difference between web-first assertions (await expect(locator).toBeVisible())
    and one-time checks (isVisible() + toBeTruthy()), and why the first is less flaky

Write by hand (no AI on the first draft)
[ ] 5–10 new tests using role-based locators (getByRole, getByLabel, getByText)
[ ] One custom fixture with test.extend (for example, a ready-to-use page or test data)
[ ] One page object for one screen (Page Object Model): a class with locators and actions
[ ] Log in once in a setup project and reuse the session with storageState
[ ] Create test data through the API (request fixture) instead of clicking through the UI
[ ] Remove every waitForTimeout and replace it with a real wait condition

Debugging
[ ] Run with --ui and --debug and step through a test
[ ] Open a trace in Trace Viewer (npx playwright show-trace) and read the timeline

Done when
[ ] I can explain how a test finds an element, how it waits, and why it failed
[ ] I can explain what a page object is, and when it's worth it and when it's overkill


WEEK 2 – CI/CD: BREAK IT ON PURPOSE, THEN FIX IT
----------------------------------------
Read and understand
[ ] Read the GitHub Actions workflow YAML and explain each part:
    triggers (on: push / pull_request), jobs, steps, runs-on, matrix, caching,
    secrets and env vars, artifacts, needs (job order)
[ ] Learn where tests belong in a pipeline: fast checks on every commit,
    an end-to-end smoke suite before merge, fuller regression nightly or before release

Break it on a branch, read the logs, fix it (one at a time)
[ ] Wrong Node version
[ ] Missing secret or environment variable
[ ] A test that fails only on Windows (path separators or line endings)
[ ] A test that depends on run order, exposed by parallel workers (fullyParallel)
[ ] A job that hits its timeout
[ ] package-lock.json out of sync, so npm ci fails
[ ] Broken or stale cache key

Improve the pipeline
[ ] Upload the Playwright report and traces as artifacts when a run fails
[ ] Download a failed run's trace and diagnose it from Trace Viewer alone
[ ] Write down each failure: the error message, the cause, the fix (my own cheat sheet)

Done when
[ ] I can look at a red build and tell within a couple of minutes whether it's the code,
    the test, or the setup
[ ] I can draw the pipeline from commit to deploy and say what gates each step


WEEK 3 – BURN-IN, PROMOTION AND QUARANTINE
----------------------------------------
Learn the concepts (be able to explain each in 30 seconds)
[ ] Burn-in: new or changed tests run many times in a non-blocking lane before they're trusted
[ ] Promotion: a test that passes burn-in moves into the blocking (gating) suite
[ ] Quarantine: a flaky test leaves the blocking suite but keeps running, non-blocking,
    with a ticket, an owner and a deadline to fix or delete it
[ ] Why it matters: a flaky blocking suite teaches people to ignore red builds

Build it in the practice repo
[ ] Tag unstable tests: test('name', { tag: '@quarantine' }, async ({ page }) => { ... })
[ ] Blocking CI job runs:      npx playwright test --grep-invert @quarantine
[ ] Quarantine CI job runs:    npx playwright test --grep @quarantine
    with continue-on-error: true so it reports but never blocks
[ ] Burn-in CI job runs new or changed tests many times with no retries:
    npx playwright test <files> --repeat-each=20 --retries=0
[ ] Learn what Playwright marks as "flaky" (failed first, passed on retry) and where it shows in the report

Practice the full loop
[ ] Write a deliberately flaky test (for example, a race with an animation or a timer)
[ ] Watch burn-in catch it
[ ] Quarantine it and open a ticket or issue for it
[ ] Find the root cause (timing, shared data, test order, or environment) and fix it
[ ] Burn it in again, then promote it back to the blocking job

Done when
[ ] I can whiteboard the burn-in, promotion and quarantine policy
[ ] I can show it running in my own repo


AFTER THE 3 WEEKS
----------------------------------------
[ ] Write it up in the repo README: what I built, why, and one failure I debugged
[ ] Do a mock technical interview on all three topics
