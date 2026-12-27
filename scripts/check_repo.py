#!/usr/bin/env python3
"""Repository checks for hitechcloud-roo.

1. .roomodes validates against Roo Code's official JSON Schema (schemas/roomodes.json in RooCodeInc/Roo-Code)
   and the HiTechCloud Ops mode is read-only (groups read + mcp only).
2. .roo/mcp.json and examples/*.json validate against schemas/roo-mcp.schema.json, use the customer MCP URL
   and read the token from ${env:HITECHCLOUD_TOKEN} (no literal secret).
3. VERSION and CHANGELOG.md agree; skills folders match their names.
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
ROOMODES_SCHEMA = "https://raw.githubusercontent.com/RooCodeInc/Roo-Code/main/schemas/roomodes.json"
URL = "https://mcp.hitechcloud.vn/mcp"
AUTH = "Bearer ${env:HITECHCLOUD_TOKEN}"
errors: list[str] = []


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        errors.append(f"{path.relative_to(ROOT)}: {err}")
        return None


def validate(instance, schema: dict, label: str) -> None:
    cls = jsonschema.validators.validator_for(schema)
    for err in cls(schema).iter_errors(instance):
        errors.append(f"{label}: {err.json_path}: {err.message}")


def main() -> int:
    req = urllib.request.Request(ROOMODES_SCHEMA, headers={"User-Agent": "hitechcloud-ci"})
    with urllib.request.urlopen(req, timeout=30) as r:
        roomodes_schema = json.loads(r.read())
    modes = load(ROOT / ".roomodes")
    if modes is not None:
        validate(modes, roomodes_schema, ".roomodes")
        for mode in modes.get("customModes", []):
            if mode.get("slug") == "hitechcloud-ops" and sorted(mode.get("groups", [])) != ["mcp", "read"]:
                errors.append(".roomodes: hitechcloud-ops must only have the read and mcp groups")

    schema = load(ROOT / "schemas" / "roo-mcp.schema.json")
    for path in [ROOT / ".roo" / "mcp.json", *sorted((ROOT / "examples").glob("*.json"))]:
        data = load(path)
        if data is None or schema is None:
            continue
        validate(data, schema, str(path.relative_to(ROOT)))
        entry = data.get("mcpServers", {}).get("hitechcloud", {})
        if entry.get("url") != URL or entry.get("headers", {}).get("Authorization") != AUTH:
            errors.append(f"{path.relative_to(ROOT)}: hitechcloud must use {URL} and {AUTH}")

    version = (ROOT / "VERSION").read_text().strip()
    if f"## [{version}]" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md has no entry for {version}")
    for skill in sorted((ROOT / ".roo" / "skills").iterdir()):
        if f"\nname: {skill.name}\n" not in (skill / "SKILL.md").read_text(encoding="utf-8"):
            errors.append(f".roo/skills/{skill.name}/SKILL.md: name does not match folder")
    for doc in ("README.md", "README.vi.md"):
        if URL not in (ROOT / doc).read_text(encoding="utf-8"):
            errors.append(f"{doc} does not mention {URL}")

    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if not errors:
        print("All repository checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
