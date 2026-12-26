# Payment transitions
Evaluate authoritative state in priority order. Lock decisions per order. Keep a durable intent before remote effects.

| Verified state | Allowed effect | Invariant |
|---|---|---|
| Repeated event or same effect via another ID | Replay recorded result after authorization | Never duplicate a charge, release, shipment or refund |
| Refund or void started or complete | Reconcile to completion, escalate uncertainty | No fulfillment or second compensation |
| Cancellation final, late charge confirmed | Persist one compensation intent and reconcile void or refund | No reacquisition, even with available stock |
| Paid after expiry without cancellation | Default to compensation. Only if policy and buyer authorization allow, atomically reacquire stock and elect fulfillment before any compensation starts | If unavailable compensate once. Never elect both effects |
| Paid with active reservation | Commit fulfillment intent once after checking totals and ownership | Consume only the reserved units |
| Pending or unknown | Trace original attempt and show status | No second charge or assumption of failure |
| Definitively unpaid | Retry only with current buyer intent and a valid fresh hold | Preserve original history and use a distinct authorized attempt |

Test reversal versus late success, new event IDs for the same effect, simultaneous expiry, refund in progress and both stock outcomes. Stop and escalate inconsistent states before dispatch.
