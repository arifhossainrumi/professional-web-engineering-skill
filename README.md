# Professional Web Engineering Skill

Give an AI agent a concrete way to make web design decisions, test changes and explain what still needs human review.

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

Use the portable ZIP from [Releases](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases) when available, or copy the entire professional-web-engineering folder from the reviewed tag. Place the complete folder under one [host location](docs/COMPATIBILITY.md). Codex and Antigravity can share a project installation under `.agents/skills/`. Claude Code uses `.claude/skills/`. ChatGPT supports upload where enabled.

Try a bounded first request in a fresh session.

> Use professional-web-engineering. State the version and relevant modules. Compare two mobile layouts for a bilingual school notice board using the same three notices. Explain how a parent finds tomorrow’s closure. Stop before implementation.

> Use professional-web-engineering to review checkout retries after a timeout. Identify the authoritative payment state and propose a regression test. Use synthetic data only.

> Review release evidence for this migration. Separate local checks from hosted results. If recovery is unproven, state what is missing. Do not deploy.

## How it stays focused

The core routes work to 24 numbered references and 10 templates. A label correction can stay with the component and its tests. A release review adds security, QA, performance, delivery and operations, then expands by risk. For manual use, run this inside the skill folder.

```sh
python scripts/context.py --profile search
```

The [source register](professional-web-engineering/references/source-register.md) connects 51 groups of readings to decisions. It distinguishes standards, vendor guidance and local heuristics. Follow the source for the version you deploy.

## Evidence and limits

Local package validation, domain and assurance regressions passed for v1.2.1. Focused exports use different readings for search and performance. Profiles can add prerequisites and increase context. In one earlier blinded comparison, the reviewer favored v1.2.1 for bilingual fallback while a previous version made rollout stops more explicit. Small synthetic comparisons cannot establish general quality gains, cost savings or native host support.

## Navigate and contribute

- `professional-web-engineering/` contains the portable bundle. See [architecture](docs/ARCHITECTURE.md).
- `docs/` contains operator guides and the [roadmap](docs/ROADMAP.md).
- `tools/` and `.github/` hold repository checks and release automation.
- [Contribute and prepare releases](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [Report a vulnerability](SECURITY.md)

Maintained by [Arif Hossain Rumi](https://arifhossainrumi.com). [MIT license](LICENSE) for original project material. Linked works retain their own terms.
