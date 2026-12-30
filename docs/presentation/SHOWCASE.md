<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Roo Code"></p>

# HiTechCloud for Roo Code: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

MCP settings, rules, skills and an Ops mode for people who still use Roo Code.

Download: [PowerPoint](hitechcloud-roo-en.pptx) · [PDF](hitechcloud-roo-en.pdf)

## For an extension that is no longer developed

| Before | With this project |
| --- | --- |
| Roo has no OAuth sign-in for MCP servers | A token from an environment variable, never in a file |
| Installing overwrites your modes and servers | install.py merges and keeps other entries |
| Code mode can touch the account during a refactor | Ops mode has file reads and MCP tools only |

## What gets installed

<img src="images/features-en.png" alt="MCP entry; HiTechCloud Ops mode; Rules; 52 skills">

## Steps from token to answer

<img src="images/flow-en.png" alt="Create a token → Export it → Install → Switch mode">

## What is in the repository

| Part | What it does |
| --- | --- |
| .roo/ | mcp.json, rules and skills for a project |
| .roomodes | The HiTechCloud Ops mode |
| examples/mcp_settings.json | The same server for Roo's global settings |
| scripts/install.py | Project or global install, and uninstall |

## Set up a project

1. Create a read-only personal access token
2. Export HITECHCLOUD_TOKEN and restart the editor
3. Run install.py project with your folder
4. Pick HiTechCloud Ops and ask a question

```bash
export HITECHCLOUD_TOKEN=hbuat_...

git clone --depth 1 \
  https://github.com/hitechcloudvn/hitechcloud-roo.git
cd hitechcloud-roo

python3 scripts/install.py project /path/to/your/project
python3 scripts/install.py global
python3 scripts/install.py global --editor cursor
python3 scripts/install.py uninstall
```

## Good to know

- **Roo Code is archived.** Its authors archived the source in May 2026; the last release is 3.53.0
- **An active alternative.** hitechcloud-cline offers the same tools for Cline
- **Leave alwaysAllow empty.** Roo then asks you before each tool call

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-roo-en.pdf)
