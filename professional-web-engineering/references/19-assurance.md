# 19 · Security assurance by exposure
Sources [ASVS] [SSDF] [BOM]. Start with 09. Use assets/threat-model.md. These profiles guide effort and do not imply ASVS verification levels.

## Select controls
- Public brochure. Check publishing authority, third-party scripts, headers, origin isolation, dependencies and form data. Reassess for any account, personal data or privileged integration.
- Accounts or tenant data. Include identity recovery, resource authorization, session lifecycle, caching, export, upload and audit. Require negative fixture evidence across boundaries.
- High consequence such as payments, health or administrative access. Add independent design and implementation review, provider sandbox reconciliation, recovery exercise and applicable specialist or regulatory review. Resolve critical gaps before rollout.

Select an agreed ASVS version and target level with the owner. Read actual requirement text for each applicable area. Record versioned ID, applicability, implementation location, evidence for success and denial, gap and reviewer. Reconcile unmapped requirements before any coverage claim. A profile or scanner alone provides no certification.

## Identity and API review
For MFA and passkeys use maintained provider flows. Review relying-party and origin configuration against official guidance. Require recent verification for enrollment, factor replacement, recovery changes and privileged actions. Support accessible alternatives and loss of the last device. Rate-limit and audit recovery, notify through a verified channel, invalidate replaced factors and old sessions, rotate sessions on privilege changes and enforce idle and absolute expiry. Recovery restores identity only. Re-read current membership before issuing access. Test sign-out across tabs and devices in fixtures.

For every API operation including batch, worker, subscription and export list caller, action, object, tenant, field, server policy and returned shape. Test own, teammate, unrelated tenant, anonymous, suspended and recently downgraded fixtures. Verify denial has no data, durable change, job or shared cache entry. Bound request size, pagination, expensive work and per-tenant usage. Review version sunset, origin policy, safe error codes, DTO minimization and audit event. Reject unknown writable fields. Verify async delivery still respects current access.

## Build to response
Use trusted pinned tooling. At review run applicable SAST, secret, dependency, license and infrastructure configuration checks. Triage by affected build, reachability, exposure and impact. Use authorized security verification in isolated environments. Link an SBOM such as CycloneDX to each artifact digest, including transitive and runtime components. Verify trusted builder identity and provenance before promotion. Track advisory through owner, update, compatibility tests, deployment and rescan. Exceptions need rationale, compensating measure and expiry.

For cloud IAM map human, CI and runtime principals to exact resources and environments. Review public access, encryption settings, audit availability and break-glass approvals against declared configuration. Compare deployed state read-only where authorized. Review drift before any correction. For incidents stop exposure through approved controls, preserve restricted evidence, identify affected versions and data, engage response and privacy leads, coordinate revocation, recovery, notification decisions and follow-up tests. Record timeline and decision authority.

A lost factor plus a revoked role needs two decisions. Test denial through direct requests and old sessions after recovery. Require a separate authorized grant for renewed privileges.

Isolate role changes from tenant changes. Warm a privileged view, queue an export and retain a prior download link. Downgrade the same user inside the same tenant without signing out. Verify the old session cannot read stale privileged content, worker delivery and old link are denied, and still-permitted actions work. Separately switch tenants with equal roles to catch cache partition errors. Require the same checks for role-dependent browser caches.

## Release evidence
Use assets/assurance.md to map selected ASVS requirements, access boundaries and exceptions. In a trusted CI runner require the reviewed SAST, secret, dependency and infrastructure jobs on the candidate revision. Treat missing, skipped, stale or partial results as gaps. Record scanner version, rule set, artifact identity, exclusions, retained redacted reports and owner. Reproduce each relevant finding with synthetic data where safe. Confirm the fixed artifact and SBOM replace the affected component. An independent reviewer checks policy coverage, unreachable-code claims, denied paths and remediation expiry before sign-off. Do not run privileged jobs on untrusted changes.

For identity recovery test expired, replayed and cancelled recovery requests. Bind replacement enrollment to verified recovery, enforce attempt limits and verify old credentials fail. Check both permitted work and denial of direct privileged requests. For a privacy incident rehearse detection, containment and authorized restoration with processing and external sends disabled. Use 20 for deletion replay before reopening.
