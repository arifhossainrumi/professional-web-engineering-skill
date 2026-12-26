# Security verification record
Record candidate digest, environment, decision owner, assurance profile, applicable standard version, target and review date. Read actual requirements. Replace sample rows with project evidence. Separate one requirement per row and count unmapped items.

| Control and versioned ID | Scope and reason | Implementation | Positive and denied evidence | Independent reviewer | Status and action |
|---|---|---|---|---|---|
| Export authorization, ID pending | Tenant PII | Handler, cache, worker, download | Own authorized export vs revocation during queue | Unassigned | NOT RUN |
| Recovery, ID pending | Factor loss | Identity provider and session store | Accessible replacement vs stale session and token replay | Unassigned | NOT RUN |

## Access matrix
| Principal and environment | Action / resource / field | Expected allow or deny | Side effects permitted | Observed and proof |
|---|---|---|---|---|
| Preview builder | Read production backup | Deny | None | NOT RUN |
| Scoped worker | Read own queued job | Allow | One authorized delivery | NOT RUN |
| Revoked tenant admin | Download old export | Deny | Redacted audit only | NOT RUN |

## Remediation and exceptions
Advisory or finding / affected component and range / shipped version and SBOM reference / reachability and harm / containment / owner and due date / replacement digest / independent regression and rescan / closure.
If accepting residual risk record reason, compensating control, approver, expiry, recheck trigger and stop condition. Expired or unknown exceptions require review.

## Incident exercise
In an isolated fixture simulate revoked export access while an old job is queued. Capture detection time, impacted audience and data class, pause decision, containment authority, restricted evidence location, privacy lead, communication approval, recovery timing and recurrence test. Close after independent replay confirms no unauthorized delivery, allowed tasks still work and audit evidence contains no sensitive payload.
