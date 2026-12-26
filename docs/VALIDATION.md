# Reproduce the checks

From a trusted repository root with Python 3.11+ and Gitleaks 8.30.1 run

```sh
python tools/check.py --tag v1.2.1
gitleaks dir --redact .
```

The wrapper checks local Markdown targets, version, inventory and Python syntax. It runs these commands inside professional-web-engineering. Use them individually to isolate failures.

```sh
python scripts/validate.py
python scripts/test-domain.py
python scripts/test-assurance.py
python scripts/context.py --profile identity --template assurance
python scripts/context.py --profile checkout --template payment
python scripts/context.py --profile search
python scripts/context.py --profile performance
python scripts/context.py --release --risk data --risk access --risk motion --risk stack
```

CI also checks CommonJS syntax with Node. To verify downloaded assets add `--verify path/to/professional-web-engineering-v1.2.1.zip` to the wrapper with SHA256SUMS.txt beside the ZIP. It compares names, bytes and checksum. Use a fresh checkout for `--build`. A rebuilt ZIP can differ in compression and metadata.

## Local v1.2.1 evidence

The original package contains 49 files, 24 numbered modules, 10 templates and 51 source groups. The validator covers metadata, links, fingerprints, core size and helper cases. Domain and assurance tests exercise synthetic rules. The wrapper checks exact routing and topic separation. On Python 3.12.14 all six domain tests, five assurance tests and seven export cases passed. The core export contained 4,127 characters and the release export with all four risks contained 38,644. These are character counts, not token measurements. A local pass covers these fixtures only.

## Boundaries

PASS means observed success, FAIL an observed violation, BLOCKED a missing prerequisite, NOT RUN an omitted test and N/A an inapplicable check. External link availability, hosted runners and native discovery require separate checks.

For optional browser trials read [module 10](../professional-web-engineering/references/10-testing-quality.md) and [module 18](../professional-web-engineering/references/18-automation.md). Only run test-browser.py against its trusted loopback fixtures in a disposable disconnected environment with Playwright and Chromium, without credentials or private data. Never target live sites. Manual assistive technology and human security review remain separate.
