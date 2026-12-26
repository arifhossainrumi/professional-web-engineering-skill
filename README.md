# Professional Web Engineering Skill

Give an AI agent a concrete way to make web design decisions, test changes and explain what still needs human review.

[![Validation](https://github.com/arifhossainrumi/professional-web-engineering-skill/actions/workflows/validation.yml/badge.svg?branch=main)](https://github.com/arifhossainrumi/professional-web-engineering-skill/actions/workflows/validation.yml)

**Current stable release [v1.2.1](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/tag/v1.2.1)** · [Download ZIP](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/download/v1.2.1/professional-web-engineering-v1.2.1.zip) · [SHA-256](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/download/v1.2.1/SHA256SUMS.txt) · [MIT license](LICENSE)

[Install](docs/INSTALLATION.md) · [Compare hosts](docs/COMPATIBILITY.md) · [Inspect the core](professional-web-engineering/SKILL.md) · [Validation](docs/VALIDATION.md)

## What changes in a task?

A prompt like “make this store modern” leaves the agent to guess what matters. The result might look like every other storefront, with checkout failures left unexplored. This skill starts with the customer, the content and a testable outcome. It asks the agent to compare compositions using the same material and record the chosen design before expanding it.

| When you need to | Ask the agent to |
| --- | --- |
| Plan a product | Map users, constraints, languages, journeys and recovery states |
| Design a distinctive interface | Use real content to evaluate typography, hierarchy, responsive layout and keyboard access |
| Add motion or 3D | Define interaction purpose, reduced motion, static fallback and a device budget |
| Implement a service | Identify trust boundaries, data retention, authorization and retry behavior |
| Verify a change | Exercise success and failure, inspect renders and document gaps against applicable WCAG criteria |
| Prepare delivery | Check field performance, search visibility, monitoring and rollback evidence |

## Quick start

1. Download the ZIP and checksum above. Follow the [verification steps](docs/INSTALLATION.md) before running any scripts.
2. Copy the entire extracted `professional-web-engineering` folder into one [host location](docs/COMPATIBILITY.md). Codex and Antigravity can share a project copy under `.agents/skills/`. Claude Code uses `.claude/skills/`. For ChatGPT use the Skills uploader where available.
3. Open a fresh session and ask the agent to identify v1.2.1 and read module 16. A passing package check alone cannot confirm discovery.

Try a bounded first request in a fresh session.

> Use professional-web-engineering. State the version and relevant modules. Compare two mobile layouts for a bilingual school notice board using the same three notices. Explain how a parent finds tomorrow’s closure. Stop before implementation.

> Use professional-web-engineering to review checkout retries after a timeout. Identify the authoritative payment state and propose a regression test. Use synthetic data only.

> Review release evidence for this migration. Separate local checks from hosted results. If recovery is unproven, state what is missing. Do not deploy.

## Worked example · checkout retry

**Request** — “A shopper timed out after paying. Can we safely retry?”

Run `python scripts/context.py --profile checkout --template payment` inside the skill folder. The export selects 08 (backend and data), 09 (security), 10 (quality), 17 (testing) and the payment template.

**Illustrative decision** — Keep the order pending while the payment outcome is unknown. Look up the original payment before retrying and reuse the operation’s idempotency key.

**Evidence to request** — A synthetic timeout followed by a delayed confirmation and a duplicate callback should leave one payment and one fulfilled order. Verify both counts and capture the state transitions. This scenario describes a test to run on your application.

## How it stays focused

The core routes work to 24 numbered references and 10 templates. A label correction can stay with the component and its tests. A release review adds security, QA, performance, delivery and operations, then expands by risk. For manual use, run this inside the skill folder.

```sh
python scripts/context.py --profile search
```

The [source register](professional-web-engineering/references/source-register.md) connects 51 groups of readings to decisions. It distinguishes standards, vendor guidance and local heuristics. Follow the source for the version you deploy.

## Evidence and limits

Local package validation, domain and assurance regressions passed for v1.2.1. Focused exports use different readings for search and performance. Profiles can add prerequisites and increase context. The [reproducible checks](docs/VALIDATION.md) cover synthetic cases and file selection. They do not establish general quality gains, cost savings or native host support.

## Navigate and contribute

- `professional-web-engineering/` contains the portable bundle. See [architecture](docs/ARCHITECTURE.md).
- `docs/` contains operator guides and the [roadmap](docs/ROADMAP.md).
- `tools/` and `.github/` hold repository checks and release automation.
- [Contribute and prepare releases](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [Report a vulnerability](SECURITY.md)

Maintained by [Arif Hossain Rumi](https://arifhossainrumi.com). [MIT license](LICENSE) for original project material. Linked works retain their own terms.
