# 23 · Architecture selection and evolution
Sources [DDD] [FSA] [DDIA] [SWE] [REACT] [NEXT]. Use 06–08 first. Choose the smallest reversible boundary that solves a measured constraint.

| Signal | Decision and example | Fitness check |
|---|---|---|
| One team, shared release, transactional invariants | Modular monolith. Map language and bounded contexts with domain experts. Catalog owns descriptions, ordering owns accepted prices, inventory owns stock | Import rule rejects direct cross-module store access. Verify a published API per context |
| Frequently replaced integration | Use clean or hexagonal dependency direction. Place ReserveStock port beside use case, SQL adapter outside, wire at entry. Skip wrappers for stable trivial CRUD | Run same contract on fake and production adapter in isolation |
| Separate scale or ownership | Extract a boundary only after measuring deploy contention or throughput. Compare failure, network, support and cost impact | Exercise old consumers, timeout and rollback before traffic switch |
| Long multi-service process | Publish committed facts via outbox. Version event envelope with ID, entity revision and correlation. Deduplicate in consumer transaction | Simulate late, reordered and repeated events. Reconcile source of truth |
| Tenant isolation | Compare scoped rows with store enforcement, separate schemas and dedicated databases by risk, residency and operations | Switch tenant during cache hit, export, search and worker execution. Check restore boundaries and fair quotas |

## Distributed work
Use a durable saga state machine for reserve → authorize → fulfill. On failure release reservation or request void under policy. Store compensation status, retry bounds and escalation owner. Avoid assuming global rollback. For scheduled jobs assign period key and timezone, handle DST and missed runs, lease with fencing, checkpoint batches and quarantine poison messages. Test worker death after effect before acknowledgement. For WebSockets authorize channel on subscribe and privileges changing, bound fan-out, use sequence cursors and resnapshot on gaps. For indexing track source version, remove inaccessible records immediately at read time, rebuild side-by-side, compare counts and representative queries, atomically swap with rollback.

## Web boundaries
For a server-rendered product page keep private pricing and checks on server. Pass minimal serializable props to an interactive picker. Tag public catalog by locale and version, invalidate affected lists and detail after commit. Test stale reads, stampedes and account switches. For optimistic edits retain previous value plus operation ID and base revision. Reconcile authoritative response, ignore superseded replies and surface conflicts. Offline drafts need tenant separation, expiry, logout purge and explicit sync. Never cache private pages by default.

Define component inputs, events, controlled/uncontrolled ownership, accessible defaults and focus refs. Headless primitives own behavior and ARIA while skins own appearance. Test alternate renderers. Use feature detection and progressive fallbacks against declared browser support. In monorepos expose package entrypoints, restrict dependency graph, name owners, test affected transitive consumers and compare per-route JS budgets.

## Modernization
Characterize current behavior, add contract tests, route one cohort through a reversible facade and compare sanitized read results. Avoid dual side effects. Track flag owner, default, expiry, fallback, audit and removal issue. Publish API changes additively, count old consumers, communicate migration and sunset with authorization, remove after verified adoption. Prioritize debt by incident frequency, change friction and business harm. Record owner, payoff metric and revisit date. Automate architecture checks for cycles, private imports, contract drift and latency budgets.

For shared caches and workers, exercise same-tenant privilege loss independently from switching tenants. See 19 for both cases.
