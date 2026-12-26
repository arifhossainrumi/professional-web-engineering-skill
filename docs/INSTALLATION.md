# Install one copy

The [MIT license](../LICENSE) applies to the original project materials. The v1.2.1 ZIP omits the license file. Keep the copyright and permission notice with copies you redistribute.

1. Open [stable v1.2.1](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/tag/v1.2.1). Download [professional-web-engineering-v1.2.1.zip](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/download/v1.2.1/professional-web-engineering-v1.2.1.zip) and [SHA256SUMS.txt](https://github.com/arifhossainrumi/professional-web-engineering-skill/releases/download/v1.2.1/SHA256SUMS.txt) together. GitHub source archives contain the whole repository.
2. Compare the digest against the matching filename in SHA256SUMS.txt. Stop on mismatch. A matching checksum detects corruption. Verify publisher and tag separately.

| Platform | Run in the download folder |
| --- | --- |
| Windows PowerShell | `Get-FileHash .\professional-web-engineering-v1.2.1.zip -Algorithm SHA256` |
| macOS | `shasum -a 256 -c SHA256SUMS.txt` |
| Linux | `sha256sum -c SHA256SUMS.txt` |

3. Extract outside discovery folders. Inspect the contents before running scripts. From inside professional-web-engineering run `python scripts/validate.py`. Use python3 on Unix or py -3 on Windows if appropriate. A checkout of the reviewed tag also works.
4. Choose one [personal or project parent](COMPATIBILITY.md) on a supported OS. Use your home directory for ~, or $HOME in PowerShell. Create missing parents, then copy the complete folder once. Check for competing copies in ancestor projects, personal folders and linked paths first.

For Antigravity App, IDE, CLI or Codex CLI and IDE, a project install ends at `.agents/skills/professional-web-engineering/SKILL.md`. For Claude Code use `.claude/skills/professional-web-engineering/SKILL.md`. Other clients need their documented parent and access to sibling files.

For ChatGPT open Skills, choose Add and the upload option where available. Supply the verified portable ZIP if accepted by the current uploader. Check included files and visibility before saving. Keep it personal unless sharing is authorized.

The validator checks the files on disk. Python isolated mode (`-I`) prevents it from importing sibling helpers such as `contrast`. Use the documented command in a trusted environment where local imports are permitted.

## Verify and recover

Start a fresh session. Use the selector in the matrix and ask “Which version is loaded? Read module 16 and name the four release risk switches. Make no edits.” Expect 1.2.1 and access, data, stack, motion. Record host build, selected path and outcome. If discovery fails, check nesting, workspace policy and duplicate names.

For upgrades save the working bundle and any local customizations outside discovery. Review the [changelog](../CHANGELOG.md), validate the replacement separately and swap whole folders. Preserve host-managed settings through the host interface. Reopen and repeat the probe. On failure disable the replacement and restore the saved folder or reimport the previous verified archive. Recheck discovery before resuming work.

## Manual use

If no loader is available, run `python scripts/context.py 3 4 5 --template design-contract` inside the extracted folder and paste the output with the brief. Alternatively attach SKILL.md and selected files. Ask the agent to report missing references and stop at your chosen boundary. Repeat in new sessions.
