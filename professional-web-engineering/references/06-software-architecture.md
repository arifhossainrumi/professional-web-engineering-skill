# 06 · Architecture proportional to risk
Sources [FSA] [DDIA] [C4] [WAF] [SWE].

Start from one important operation. Trace browser → entry point → decision → durable store → downstream effect → visible outcome. Mark external trust boundaries, data classes, failure modes, rate/volume, owner and recovery goal. For a new system sketch C4 context and containers if helpful. Include only useful levels. For a change verify actual imports, runtime and deployment before drawing a proposed boundary.

| Conditions | Candidate | Reconsider if |
|---|---|---|
| Infrequent public updates | Static generation and cached assets | Editors require immediate controlled publishing |
| Per-user access or fresh writes | Server routes with cohesive modules and a managed store | Measured latency or isolation needs exceed the deployment model |
| Slow retryable side effects | Durable jobs, idempotent consumers and a visible pending state | Delivery intent must commit with local state. An [outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) records intent atomically. External delivery can still repeat or fail |
| Independent scaling, compliance boundary or ownership | Isolate the specific workload | Added networking, duplicated operations and failure modes outweigh the measured benefit |

Choose among plausible options against the same constraints: reliability, security, budget, operating effort, performance and change cost. Prefer existing conventions when they meet the brief. Record hard-to-reverse choices, rejected alternatives and revisit triggers in an ADR. Avoid services or layers that do not isolate a real concern.

Keep business invariants close to the owning feature. For example, a checkout handler authenticates, parses input and calls a use case. The use case re-prices, reserves stock and records an idempotent order. Storage enforces invariants. Adapters deliver external effects. The UI maps typed outcomes to recovery. Enforce module boundaries with existing lint/import rules or focused tests where useful. Keep dependencies directional, public APIs small and private data out of browser types. Avoid duplicated implementation per route.

Stress-test the choice with a slow dependency, replayed request, old client, failed migration and projected peak. Estimate peak concurrency against pool, queue and vendor capacity. Bound queue age, timeouts and retries. Specify overload rejection, degradation, logging and recovery. Trace at least one constraint through a test or monitor. For an isolated visual patch leave this architecture intact.
