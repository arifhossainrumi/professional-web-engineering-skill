# Release evidence
Record revision, environment, requested stage, artifact identity, digest and provenance, authority, owner and window. Replace each NOT RUN only with evidence. Use PASS, FAIL, BLOCKED, NOT RUN or N/A with a reason. Split mixed outcomes. State which gates apply before or after the requested stage. Record missing modules and stale evidence. BLOCKED means a dependency prevents verification. NOT RUN means untested. Explain N/A.

| Gate | Status | Observed evidence, command or gap | Owner and next action |
|---|---|---|---|
| Scope, review and design contract | NOT RUN | | |
| Build, lint, types and unit tests | NOT RUN | | |
| Integration, migration and integrity | NOT RUN | | |
| Primary journey, failure and recovery | NOT RUN | | |
| Render review, browsers, locale and motion | NOT RUN | | |
| Keyboard, contrast, zoom and assistive technology, media (criterion, browser/AT versions, task, manual outcome) | NOT RUN | | |
| Access, privacy, dependencies, logs and secrets | NOT RUN | | |
| Performance, indexing and preview isolation | NOT RUN | | |
| Environment, backup, rehearsal and rollback (owner, restore point, observed loss/time vs RPO/RTO) | NOT RUN | | |
| Authorization, rollout and monitoring (cohort and minimum sample) | NOT RUN | | |
| Post-release smoke and observation | NOT RUN | | |

State GO or HOLD for the requested stage only. Identify critical blockers, accepted exceptions with owner and expiry, exact stop conditions, rollback action, unresolved risk and the difference between a planned and completed release.
