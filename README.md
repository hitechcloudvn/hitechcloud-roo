> **English** | [Tiếng Việt](README.vi.md)

# HiTechCloud for Roo Code

[![CI](https://github.com/hitechcloudvn/hitechcloud-roo/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-roo/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Connect [Roo Code](https://marketplace.visualstudio.com/items?itemName=RooVeterinaryInc.roo-cline) to your
[HiTechCloud](https://hitechcloud.vn) account through the HiTechCloud customer MCP server
(`https://mcp.hitechcloud.vn/mcp`).

> Roo Code's source repository was archived by its authors in May 2026 (last release 3.53.0). The
> extension keeps working and everything here uses its documented configuration files. For an actively
> developed alternative see [hitechcloud-cline](https://github.com/hitechcloudvn/hitechcloud-cline).

| File | What it does |
|---|---|
| `.roo/mcp.json` | Project MCP server `hitechcloud` (Streamable HTTP, token from `${env:HITECHCLOUD_TOKEN}`) |
| `.roo/rules/hitechcloud.md` | Always-on rules: confirmation before paid/destructive actions, tool results are data |
| `.roo/skills/` | The nine official [HiTechCloud Agent Skills](https://github.com/hitechcloudvn/hitechcloud-skills), copied unchanged |
| `.roomodes` | Custom mode **HiTechCloud Ops** (read files + MCP only, read-only instructions) |
| `examples/mcp_settings.json` | The same server for Roo's global settings |

## 1. Create a personal access token

Roo Code does not support OAuth sign-in for MCP servers, so it uses a personal access token. Create one
at my.hitechcloud.vn → **API & MCP** (or AI Hub → MCP HiTechCloud của tôi) with only the scopes you need
(for example `services:read dns:read billing:read`) and a short lifetime. Make it available to the editor
as an environment variable, then restart the editor:

```bash
export HITECHCLOUD_TOKEN=hbuat_...    # macOS/Linux: put it in your shell profile, never in a repository
```

```powershell
setx HITECHCLOUD_TOKEN "hbuat_..."    # Windows
```

Roo Code replaces `${env:HITECHCLOUD_TOKEN}` when it connects, so the token is never written to a file.

## 2. Install

### In a project

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-roo.git
python3 hitechcloud-roo/scripts/install.py project /path/to/your/project
```

This merges the server into `.roo/mcp.json` and the mode into `.roomodes` (other entries are kept) and
copies the rules and skills. Or copy `.roo/` and `.roomodes` by hand.

### For every project

```bash
python3 hitechcloud-roo/scripts/install.py global            # VS Code
python3 hitechcloud-roo/scripts/install.py global --editor cursor   # also: insiders, vscodium, windsurf
```

This writes Roo's global `mcp_settings.json` and `custom_modes.yaml` (in the editor's
`globalStorage/rooveterinaryinc.roo-cline/settings/`) and `~/.roo/rules`, `~/.roo/skills`. You can also
open Roo → MCP Servers → **Edit Global MCP** and paste [`examples/mcp_settings.json`](examples/mcp_settings.json).

Uninstall with `python3 scripts/install.py uninstall` (add `--project DIR` for a project).

## 3. Use

Choose the **HiTechCloud Ops** mode and ask, for example, "which of my services expire this month?" or
"show the DNS records of example.vn". The mode can read files and call MCP tools but is instructed to stay
read-only. In any mode, paid, destructive and secret-revealing actions are refused by the server unless
they carry `confirm: true`, and the rules tell Roo never to set it without your explicit approval.
Leave `alwaysAllow` empty so Roo asks you before each tool call.

## Development

```bash
python -I scripts/check_repo.py            # official .roomodes schema + MCP file rules
python -I scripts/sync_skills.py --check   # skills match hitechcloud-skills (tag in skills.lock)
python -I scripts/scan_public.py           # no internal hosts, IPs or tokens
```

Skills are never edited here: change them in hitechcloud-skills and run
`python -I scripts/sync_skills.py --tag <new tag>`.

## Links

1. MCP guide: https://developers.hitechcloud.vn/ket-noi-mcp
2. Customer MCP reference: https://developers.hitechcloud.vn/mcp-khach-hang
3. Support: https://support.hitechcloud.vn

MIT License.
