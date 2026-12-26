# 12 · Repeatable delivery and recovery
Sources [CD] [DORA] [CANARY] [SSDF] [WAF].

## Size the process
For an isolated demo, verify build, asset paths, mock-only behavior, visibility policy and recovery to the previous artifact. For a transactional release include data compatibility, side effects, access, backups, monitoring and a tested recovery procedure. Use the release template for decisions.

1. Identify target, source revision, owner, change scope, pending work and authority. Keep batches small. Check which branches, tags or file changes trigger external actions before using them. Treat a request to prepare a release as readiness work only.
2. In CI pin runtime and package manager, restore from the lockfile, use least-privilege identities, isolate untrusted contributions and protect secrets. Run fast checks before integration and build. Use disposable databases and sandbox services. Produce a traceable artifact with revision, dependency and configuration provenance. Match immutable artifact digest to trusted build evidence before promotion. Promote the same artifact where possible. If public values are baked in at build time, review and verify the environment-specific build.
3. Use preview settings separate from production. Compare required variable names and scoping without values. Check origins, DNS plan, TLS, cache behavior, redirects, storage permissions, webhooks, jobs, analytics, emails, indexability, per-request cost and provider constraints. Inspect actual responses.
4. Plan data rollout separately. Verify a restorable backup and previous-client compatibility for risky migrations. Keep old readers working through rollout, client drain and rollback window. Rehearse in isolation. Define rollback trigger, decision owner, previous artifact, feature switch, safe data recovery or forward repair. Never assume app rollback restores data or unsends an effect.
5. Record GO / HOLD for the named stage. HOLD production on unresolved critical defects, absent required evidence, unsafe data recovery or missing release authority. Explain the smallest unblocker. A GO assessment does not perform a release.
6. When explicitly authorized, deploy only the agreed target and revision. Prefer staged exposure when useful. Compare representative traffic with a baseline and predeclared stop conditions, smoke-test critical paths without real transactions and monitor for the agreed window. If harm appears, stop expansion and follow the authorized recovery plan. Report any unobserved interval.

Example rollout rule for checkout: agree cohort, duration and minimum eligible sample before launch. Stop immediately on duplicate charge or access breach. If traffic falls short, hold expansion and extend observation under approval. Synthetic probes supplement, never substitute for missing field evidence.

For ongoing engineering track changes over time per service using DORA's lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate. Use trends to change one constraint at a time. Avoid treating a single release as a team performance score.
