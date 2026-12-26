# 10 · Verify behavior and appearance
Sources [SWE] [PW] [SNAP] [WCAG] [HEURISTICS].

## Plan by risk
Map each changed acceptance condition to the cheapest reliable check and one failure path. Establish existing failures before editing when feasible. Inspect commands before running, especially install hooks, migrations and network-dependent scripts. Use synthetic records and isolated services. Never update production to generate evidence.

- Static checks: project formatter check, lint, types, production build, boundary rules, relevant secret and dependency checks. Respect the project's coverage floors. Record commands and actual results.
- Unit: deterministic rules, validation boundaries, state transitions, formatting and time. For defects capture a failing regression first when practical.
- Integration: handler, auth, persistence, cache invalidation, job delivery, provider contracts and migration compatibility. Test denied and concurrent cases using disposable fixtures.
- Browser: automate the primary journey and highest-risk interruption. Use role/name locators, isolated contexts, stable fixtures and condition-based assertions. Assert a visible result, e.g. activate Save by keyboard, reload and verify persisted values. Exercise failure and retry without duplicate writes. Avoid sleeps, CSS internals and retries that conceal failures. Run supported browser engines and real-device checks proportional to the audience.
- Visual: compare narrow, medium and wide screenshots, intermediate breakpoints, zoom, focus, error states, empty data, longest content and supported themes. Pin locale, timezone, clock, fonts, media, viewport and browser for baselines. Justify tolerances per region. Review each meaningful diff before accepting a new baseline. Check the actual rendered page, then rerun after repairs.
- For changed APIs run producer/consumer contract tests. For capacity or dependency risks use bounded isolated load, interruption and recovery tests.
- Review the diff for unnecessary edits, complexity, API compatibility, missing states, security and test validity. Label self-review accurately. If independent review is required, identify outstanding review.

## Optional local smoke script
From the web project use a maintained [supported Node line](https://playwright.dev/docs/intro#system-requirements) (latest 22, 24 or 26 at review), pinned local Playwright or @playwright/test with routeWebSocket (API since 1.48), and [matching Chromium](https://playwright.dev/docs/browsers). Reference pair 1.63.0 and revision 1243. Check the installed playwright-core/browsers.json when versions change.
```sh
node "/path/to/professional-web-engineering/scripts/project-quality-checks.cjs" http://127.0.0.1:3000/ new-local-report
```
Use a fresh private untracked directory per representative route. Screenshots may contain sensitive data. For a trusted Chromium override set PWE_CHROMIUM, record the version and rerun fixtures for compatibility. Use trusted local synthetic fixtures disconnected from live integrations.

The script rejects non-loopback entry, blocks service workers and intercepted sockets, and filters routed GET/HEAD by origin. [Routing alone](https://playwright.dev/docs/api/class-page#page-route) can miss redirects. [Fetching one hop](https://playwright.dev/docs/api/class-route#route-fetch) checks destinations before following. It buffers bodies and can alter cookies, relative subresource bases, timing, caching and streaming. Use direct final URLs for fidelity. No general sandbox or guarantee for other transports, server calls, popups or delayed activity. Require independent environment-level egress restrictions for guaranteed isolation. Retest blocked resources with approved assets.

Review report.json and PNGs at 320/390/768/1440 CSS px and reduced motion. Inspect overflow, alt presence, HTTP status, resource failures, console errors, exceptions, title, language and images. Counts overlap. Initial views with animations disabled cannot establish motion, behavior, WCAG, field performance or aesthetics. Exit 0 sample clear, 1 findings, 2 incomplete, including fontsTimedOut even if a later sample looks ready. Inspect the report before interpreting screenshots. If unavailable use equivalent tools or mark NOT RUN.

## Evidence format
Scope + revision + environment | criterion | command or manual steps | observed result | status | evidence location | remaining risk. Prioritize blockers by user harm. Do not convert a missing browser, unobserved review or inaccessible deployment into PASS.

Run `node scripts/project-quality-checks.cjs --self-test` inside the skill to test synthetic DOM calculations without Playwright. This does not run a browser. Real fixture tests use scripts/test-browser.py as described in module 16.
