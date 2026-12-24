# Automation-Playground

AUTOMATION STUDY PLAN – 3 WEEKS

- using automation
- ci/cd pipeline
- breakages in automation
- what to automate what not to automate
- how to build good test frameworks

- have hands on experience 

 1. Week 1: Playwright fundamentals
     - Read your own playwright.config line by line: projects, baseURL, retries, workers, reporter and trace.
     - Write 5–10 tests by hand. Use role-based locators, web-first assertions, one custom fixture (test.extend), one
       page object, and a single login reused through storageState.
     - You're done when you can explain how a test finds an element, how it waits, and why it failed.
  2. Week 2: break CI on purpose, then fix it
     - On a branch, cause each of these and fix it from the logs:
       - a wrong Node version
       - a missing secret
       - a test that fails only on Windows
       - a test that only passes in a certain order, so it breaks under parallel workers
       - a job timeout
       - an out-of-sync package-lock that makes npm ci fail
     - Upload the trace when a run fails, and open it in Trace Viewer.
     - You're done when you can look at a red build and tell within a couple of minutes whether the problem is the code,
       the test or the setup.
  3. Week 3: burn-in and quarantine
     - Tag unstable tests with { tag: '@quarantine' }.
     - The blocking job runs --grep-invert @quarantine. A separate non-blocking job runs --grep @quarantine with
       continue-on-error: true.
     - Add a burn-in job that runs new tests with --repeat-each=20 --retries=0.
     - Write a deliberately flaky test. Watch burn-in catch it, quarantine it, fix the cause, and promote it back to the
       blocking job.
     - You're done when you can whiteboard the policy and show it running.

  When you've finished, write it up in the repo's README. That gives you a real story you can defend ("I built a burn-in
  and quarantine pipeline") and, once you're comfortable explaining it, a new resume bullet.

  Resumes in the meantime: keep the Page Object Model, TeamCity and burn-in lines off QA resumes, or low on the page,
  until you can hold up under a deep follow-up. Lead with your proven strengths instead. I've noted this so I flag those
  lines on future builds.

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
[ ] Only then add an automation or CI bullet to my resume, in words I can defend
[ ] Until then, keep Page Object Model, TeamCity and burn-in off QA resumes or low on the page
