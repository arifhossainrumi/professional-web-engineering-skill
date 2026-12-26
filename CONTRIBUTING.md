# Contributing

Define the problem, scope, risks and observable acceptance criteria in an issue. Use [private reporting](SECURITY.md) for vulnerabilities. External contributors should fork this repository, clone their fork, branch from an up-to-date main and push the branch to their fork. Open a pull request from that branch to this repository’s main. The owner reviews and merges passing changes. Fork workflow runs require maintainer approval. Apply the stable skill modules relevant to the change and preserve unrelated work.

Update affected references, templates and regression cases together. Cite primary sources and document redistribution rights. Submit only material you can license under MIT. Exclude client data, archives, credentials and private evidence.

Use SemVer. A patch corrects compatible behavior, a minor release adds compatible capabilities and a major release breaks a public contract. Update SKILL.md, validator expectations, inventory, source register and changelog together for a new release. Have a reviewer inspect intentional changes before updating fingerprints. Include negative cases. Never rewrite a published version.

Run [validation](docs/VALIDATION.md), inspect the staged diff and scan for secrets. Open a pull request with evidence, omissions and rollback steps. The maintainer reviews scope, attribution, security, tests and migration impact before merging a passing change.

## Dependency maintenance

Dependabot checks GitHub Actions monthly. Review the upstream release, permissions and full commit SHA before merging any update. Keep checkout pinned in both workflows. New external actions require an explicit allowlist review. Dependency pull requests follow the same validation and owner review process. Do not auto-merge them.

The validation workflow downloads Gitleaks separately. On a release or advisory, check the publisher’s release notes and verify the Linux x64 archive against the publisher’s checksum. Update the version, filename, digest and validation guide together. Run the scanner with redaction and confirm the hosted scan passes.

## Owner release procedure

1. Confirm the reviewed main commit and passing validation. Record date, migration, limitations and rollback target. Obtain explicit owner approval for the exact version and public assets.
2. Check the commit and version before creating the owner-authorized annotated vX.Y.Z tag on that commit and push only that tag. The read-only tag workflow builds and verifies a temporary package. It cannot publish.
3. In a clean checkout of the tag run `python tools/check.py --tag vX.Y.Z --build` with the real tag. Retain dist outside Git. Prefer the verified original ZIP for v1.2.1 and its single matching checksum line. Run the wrapper with --verify against the selected ZIP.
4. Prepare a draft GitHub release with the portable ZIP and SHA256SUMS.txt. Verify both attachments before publishing. Future releases are immutable once published. Separate original evidence from release checks. Review visibility and publish only with authorization. Download anonymously, verify bytes against the tag and test the installation links.
5. Update installed copies only on separate request. If a defect is found, warn users, restore the [previous verified bundle](docs/INSTALLATION.md) and issue a reviewed correction under a new version. Preserve published history.
