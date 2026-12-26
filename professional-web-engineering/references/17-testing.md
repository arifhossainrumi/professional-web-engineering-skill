# 17 · Select tests from potential harm
Sources [SWE] [PW] [ASVS]. Pair with 10. Run python scripts/quality.py plan component identity for combined changes. This selects checks, never executes a project. Keep stricter project gates. Use assets/test-plan.md and assets/evidence.md for consequential work.

| Change | Cheapest decisive check | Escalate when |
|---|---|---|
| Copy | Render longest label, focus and accessible name in affected consumers | Shared width or translation changes break the journey |
| Component | Mount with controlled data. Activate by keyboard, assert emitted value once and visible state. Compare region and axe results | Add E2E for routing, persistence or focus across screens |
| Identity | Test policy function then real session middleware with disposable store. Check old session after downgrade | Include recovery, revoked credentials, tenant changes and audit events |
| API | Pin old and new consumer examples. Validate request, response, error and optional fields against provider in CI | Exercise real adapter with sandbox timeouts, stale responses and retries |
| Checkout | Unit totals, provider contract, last-item race, sufficient stock and competing same-key payloads, full journey after lost response | Reconcile orders, stock and charge records after delayed delivery per 08 |
| Migration | Restore representative snapshot, rehearse mixed writers, interrupt and resume batch twice | Check keys, duplicates, counts, sampled semantic values, old reads and rollback time |
| Traffic | Compare bounded baseline with measured arrival mix | Use 18 for exhaustion, bursts, leaks and recovery |
| Tracking | Assert storage and outbound fields for each permission state | Trace queued events, deletion and restored copies per 20 |
| Release | Map required CI outcomes to artifact, smoke, monitoring and rollback gates per 12–13 | Any material unknown needs a named decision owner |

## Determinism and depth
Use synthetic factories with explicit roles, tenant IDs, boundary dates, timezone, seed and fake clock. Give each worker its own schema or namespace. Roll back or dispose even on failure. Verify cleanup and stub call counts. Keep at least one test using the real local persistence adapter. Barrier-synchronize racing workers, collect both outcomes and inspect committed state via a fresh connection.

For pricing, generate baskets including zeros, limits, duplicates and reordered lines. With consistent rounding, permuting lines must preserve total. A rejected basket leaves all stocks unchanged. Save seed and minimized counterexample as a regression. For mutation testing, change one comparison in a disposable copy (stock >= quantity to >). Exact-stock test must fail. Inspect surviving changes for equivalence or missing assertions. Restore original and rerun. Compare branch coverage on changed decisions to project floors. Investigate uncovered failure branches even at high line coverage.

## Triage and acceptance
Reproduce intermittent failures with original seed and worker count. Compare isolated, parallel and shuffled order. Inspect trace for clocks, shared records and late network effects. Retain first failure. Time-box quarantine with owner, expiry and replacement signal. A retry cannot clear a critical unknown.

Classify by harm. S1 irreversible loss, disclosure or duplicate money movement stops exposure. S2 broken primary path holds affected scope. S3 recoverable friction and S4 cosmetic defects get owner and target date. Escalate accessibility barriers by actual task impact. Record failing case, root cause, fix, regression and independent retest. A second reviewer should challenge the oracle and missing negatives. For UAT have the business owner complete a representative task from a fresh session, compare actual receipt or state to agreed outcome, record decision separately from automated results.

## Offline example
Run python scripts/test-domain.py to exercise a temporary SQLite inventory with two workers, replay, rollback on failed insert and exhaustive small permutations. Use the assertions as examples. Replace SQLite with the actual disposable engine for application confidence. The example omits payment, tenancy and authentication. To demonstrate mutation detection on a scratch copy only, change the stock predicate from >= to > and verify the exact-stock test fails.
