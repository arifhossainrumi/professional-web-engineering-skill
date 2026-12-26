# Host compatibility

These are documented routes. Native discovery, execution and precedence remain unverified here for every row. Paths denote parent folders. Project paths start at the project root.

| Host and official reference | Personal | Project | Invoke or check |
| --- | --- | --- | --- |
| [Antigravity App and CLI](https://antigravity.google/docs/skills/) | ~/.gemini/config/skills/ or lower-priority ~/.agents/skills/ | .agents/skills/ | /professional-web-engineering |
| [Antigravity IDE](https://antigravity.google/docs/skills/?tab=ide) | ~/.gemini/config/skills/ | .agents/skills/ | Inspect Customizations and request by name |
| [Codex CLI and IDE extension](https://developers.openai.com/codex/skills/) | ~/.agents/skills/ | .agents/skills/ | $professional-web-engineering or /skills |
| [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Skills library where enabled | No local lookup assumed | Select by name with @ where available |
| [Claude Code](https://code.claude.com/docs/en/skills) | ~/.claude/skills/ | .claude/skills/ | /professional-web-engineering |
| Other [Agent Skills](https://agentskills.io/specification) clients | Host-defined | Host-defined | Confirm referenced files are readable |

Reading requires a Markdown-capable agent with file access or pasted context. Validation and export use Python 3.11+ standard library. Optional host-managed validation requires PyYAML 6.x. Browser examples need their own isolated Node, Playwright and browser setup. Host permissions, cloud file access and operating system support vary. Package validation checks local files. Confirm native activation separately with the [fresh-session test](INSTALLATION.md).
