# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-27

### Added

1. Project configuration for Roo Code: `.roo/mcp.json` (customer MCP server, token from
   `${env:HITECHCLOUD_TOKEN}`), `.roo/rules/hitechcloud.md`, `.roo/skills/` (hitechcloud-skills v0.1.2,
   unchanged) and the read-only custom mode **HiTechCloud Ops** in `.roomodes`.
2. `examples/mcp_settings.json` for the global settings and `scripts/install.py` (project, global,
   uninstall; safe JSON merge, never writes a secret).
3. CI: official `.roomodes` JSON Schema, MCP file schema, installer smoke test, vendored skills check,
   Agent Skills validator, public-content scan and gitleaks.

[Unreleased]: https://github.com/hitechcloudvn/hitechcloud-roo/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/hitechcloudvn/hitechcloud-roo/releases/tag/v0.1.0
