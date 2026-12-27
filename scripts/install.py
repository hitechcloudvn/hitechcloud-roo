#!/usr/bin/env python3
"""Install HiTechCloud for Roo Code (standard library only, Python 3.9+).

Subcommands:
  project DIR   Add the MCP server to DIR/.roo/mcp.json, the rules to DIR/.roo/rules, the skills to
                DIR/.roo/skills and the "HiTechCloud Ops" mode to DIR/.roomodes.
  global        Add the MCP server to Roo's global mcp_settings.json, the rules to ~/.roo/rules, the skills
                to ~/.roo/skills and the mode to the global custom_modes.yaml.
  uninstall     Remove what `project` (with --project DIR) or `global` added.

The MCP entry reads the personal access token from ${env:HITECHCLOUD_TOKEN} at runtime (Roo Code expands
it), so no secret is ever written to disk. Roo Code has no OAuth sign-in for MCP servers.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "hitechcloud"
MODE_SLUG = "hitechcloud-ops"
EXTENSION_ID = "rooveterinaryinc.roo-cline"
EDITORS = {
    "code": "Code",
    "insiders": "Code - Insiders",
    "vscodium": "VSCodium",
    "cursor": "Cursor",
    "windsurf": "Windsurf",
}


def home() -> Path:
    return Path(os.environ.get("HOME") or Path.home())


def global_storage(editor: str) -> Path:
    app = EDITORS[editor]
    system = platform.system()
    if system == "Darwin":
        base = home() / "Library" / "Application Support"
    elif system == "Windows":
        base = Path(os.environ.get("APPDATA") or home() / "AppData" / "Roaming")
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME") or home() / ".config")
    return base / app / "User" / "globalStorage" / EXTENSION_ID / "settings"


def repo_entry() -> dict:
    return json.loads((ROOT / ".roo" / "mcp.json").read_text(encoding="utf-8"))["mcpServers"][NAME]


def repo_mode() -> dict:
    modes = json.loads((ROOT / ".roomodes").read_text(encoding="utf-8"))["customModes"]
    return next(m for m in modes if m["slug"] == MODE_SLUG)


def load_json(path: Path, what: str) -> dict:
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as err:
        raise SystemExit(f"{path} is not plain JSON ({err}); add the {what} by hand (see README).") from err
    if not isinstance(data, dict):
        raise SystemExit(f"{path} does not contain a JSON object; fix it by hand first.")
    return data


def write_json(path: Path, data: dict, dry: bool) -> None:
    print(f"  write {path}")
    if dry:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    backup = path.with_name(path.name + ".before-hitechcloud")
    if path.exists() and not backup.exists():
        shutil.copy2(path, backup)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def merge_mcp(path: Path, dry: bool, remove: bool = False) -> None:
    data = load_json(path, "MCP server")
    servers = data.setdefault("mcpServers", {})
    if not isinstance(servers, dict):
        raise SystemExit(f"'mcpServers' in {path} is not an object; fix it by hand first.")
    if remove:
        if servers.pop(NAME, None) is not None:
            write_json(path, data, dry)
        return
    servers[NAME] = repo_entry()
    write_json(path, data, dry)


def merge_modes(path: Path, dry: bool, remove: bool = False) -> None:
    # JSON is valid YAML, so a JSON custom_modes.yaml is accepted by Roo Code.
    data = load_json(path, "HiTechCloud Ops mode")
    modes = [m for m in data.get("customModes", []) if isinstance(m, dict) and m.get("slug") != MODE_SLUG]
    if not remove:
        modes.append(repo_mode())
    elif len(modes) == len(data.get("customModes", [])):
        return
    data["customModes"] = modes
    write_json(path, data, dry)


def copy_tree(src: Path, dst: Path, dry: bool) -> None:
    print(f"  copy {src.relative_to(ROOT)} -> {dst}")
    if dry:
        return
    if dst.is_dir():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def copy_rules_and_skills(roo_dir: Path, dry: bool) -> None:
    rules = roo_dir / "rules" / f"{NAME}.md"
    print(f"  copy .roo/rules/{NAME}.md -> {rules}")
    if not dry:
        rules.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / ".roo" / "rules" / f"{NAME}.md", rules)
    for skill in sorted((ROOT / ".roo" / "skills").iterdir()):
        copy_tree(skill, roo_dir / "skills" / skill.name, dry)


def remove_rules_and_skills(roo_dir: Path, dry: bool) -> None:
    targets = [roo_dir / "rules" / f"{NAME}.md"] + [
        roo_dir / "skills" / s.name for s in (ROOT / ".roo" / "skills").iterdir()
    ]
    for target in targets:
        if target.exists():
            print(f"  remove {target}")
            if not dry:
                shutil.rmtree(target) if target.is_dir() else target.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["project", "global", "uninstall"])
    parser.add_argument("directory", nargs="?", help="project: the project directory")
    parser.add_argument("--project", help="uninstall: project directory (default: global)")
    parser.add_argument("--editor", choices=sorted(EDITORS), default="code", help="global: editor running Roo Code")
    parser.add_argument("--no-skills", action="store_true", help="skip rules and skills")
    parser.add_argument("--dry-run", action="store_true", help="show what would change")
    args = parser.parse_args(argv)

    if args.command == "project":
        if not args.directory:
            parser.error("project needs a directory")
        project = Path(args.directory).resolve()
        print(f"Installing HiTechCloud into {project}")
        merge_mcp(project / ".roo" / "mcp.json", args.dry_run)
        merge_modes(project / ".roomodes", args.dry_run)
        if not args.no_skills:
            copy_rules_and_skills(project / ".roo", args.dry_run)
    elif args.command == "global":
        settings = global_storage(args.editor)
        print(f"Installing HiTechCloud globally ({EDITORS[args.editor]})")
        merge_mcp(settings / "mcp_settings.json", args.dry_run)
        merge_modes(settings / "custom_modes.yaml", args.dry_run)
        if not args.no_skills:
            copy_rules_and_skills(home() / ".roo", args.dry_run)
    else:
        if args.project:
            project = Path(args.project).resolve()
            merge_mcp(project / ".roo" / "mcp.json", args.dry_run, remove=True)
            merge_modes(project / ".roomodes", args.dry_run, remove=True)
            remove_rules_and_skills(project / ".roo", args.dry_run)
        else:
            settings = global_storage(args.editor)
            merge_mcp(settings / "mcp_settings.json", args.dry_run, remove=True)
            merge_modes(settings / "custom_modes.yaml", args.dry_run, remove=True)
            remove_rules_and_skills(home() / ".roo", args.dry_run)
        return 0

    if not os.environ.get("HITECHCLOUD_TOKEN"):
        print(
            "\nNext: create a personal access token at my.hitechcloud.vn -> API & MCP, set it as the\n"
            "environment variable HITECHCLOUD_TOKEN for the editor, then restart the editor."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
