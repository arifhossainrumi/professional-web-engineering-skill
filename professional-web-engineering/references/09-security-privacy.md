# 09 · Security and privacy review
Sources [ASVS] [SSDF]. Apply in authorized development and verification. Scope tests to isolated fixtures and permitted systems.

## Before coding
Map assets, actors, roles, data movement, trust boundaries and realistic misuse or accidental disclosure. For every sensitive action define who may perform it, on which object and under which conditions. Minimize collected data, document purpose, access, retention, deletion and backup behavior. Verify applicable policy with the owner where unclear. Keep production credentials and private records out of examples and previews.

## Design and check relevant controls
| Surface | Design decision | Evidence to collect |
|---|---|---|
| Identity | Established auth library, safe recovery, session expiry/revocation, secure cookie attributes and CSRF controls appropriate to the scheme | Local sign-out invalidates session and role changes take effect |
| Object access | Deny by default on the server for each action, object, tenant and sensitive field | Role/ownership matrix with own, unrelated and anonymous fixture cases |
| Data | Typed input bounds, parameterized queries, constrained document operators, contextual encoding and maintained sanitizer for rich HTML | Boundary tests and review of database and rendering calls |
| Files | Restrict type and size, isolate untrusted uploads, private storage, safe names, scoped expiring access and quarantine/scanning where required | Unapproved files cannot be served and expired access is denied |
| Integrations | Constrain destinations, use vendor verification libraries, validate freshness and deduplicate events | Provider sandbox checks and safe timeout handling |
| Browser | Narrow origins, appropriate content security and framing policies, safe cache controls, strict transport where supported | Inspect headers and actual browser behavior on the deployed surface |
| Operations | Least privilege, environment isolation, managed secrets, redacted logs, bounded work and abuse limits | No secret values in client output, telemetry, screenshots or errors |
| Supply chain | Review sources, lockfiles, dependency changes, advisories, build permissions and artifact provenance | Applicable advisory disposition, accountable owner, fix or time-bound exception |

## Before handoff
Use versioned ASVS requirement identifiers only after checking the actual requirement text. Record applicable control → evidence → gap → owner. Integrate SSDF preparation, protection, secure development and response into the workflow. Fix causes and add regression checks. If sensitive exposure is suspected, stop spreading the data, notify the owner, identify affected scope and coordinate containment and rotation. Never weaken a guard to turn a check green. A clean scanner is one signal. Do not assert full compliance from this review.

For each third party record fields, purpose, destination, retention, access and deletion path. Example threat: an export link crosses tenants. Assert unrelated fixture access returns no data and no shared cache entry. Limit CI identities by repository, job and environment, prefer short-lived credentials and isolate untrusted builds. Before reopening a restore, reapply authorized deletions and check downstream copies. Name the incident lead, privacy escalation contact, urgency and approval path.

Verify same-tenant role loss separately from tenant switching, including warm caches and queued exports (19).
