#!/usr/bin/env python3
"""Развёртывание HYAI в проект или глобально (opencode).

Проект: копии плагина, агентов и скиллов в `<project>/.opencode`, маркер `.hyai-root`,
шаблон политики безопасности `meta/policies/security.md`.
Глобально: симлинки в `~/.config/opencode` на источники HYAI (при невозможности
симлинка на Windows — копия с предупреждением).
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

HYAI_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = HYAI_ROOT.parent
PLUGIN_SRC = HYAI_ROOT / "integrations" / "opencode" / "plugins" / "hyai-review.ts"
AGENTS_SRC = REPO_ROOT / ".opencode" / "agents"
SKILLS_SRC = REPO_ROOT / ".opencode" / "skills"
SECURITY_TEMPLATE = HYAI_ROOT / "meta" / "policies" / "security.md"


def target_dir(scope: str, project_root: Path | None) -> Path:
    if scope == "project":
        return (project_root or Path.cwd()) / ".opencode"
    return Path.home() / ".config" / "opencode"


def link_or_copy(src: Path, dst: Path, scope: str) -> None:
    if dst.exists() and dst.resolve() == src.resolve():
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink() or dst.exists():
        if dst.is_dir() and not dst.is_symlink():
            shutil.rmtree(dst)
        else:
            dst.unlink()
    if scope == "global":
        try:
            dst.symlink_to(src, target_is_directory=src.is_dir())
            return
        except OSError as error:
            print(f"[warn] симлинк недоступен ({error}); копирую {dst}")
    if src.is_dir():
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)


def deploy_plugin(target: Path, scope: str) -> int:
    if not PLUGIN_SRC.exists():
        print(f"[warn] источник плагина не найден: {PLUGIN_SRC}", file=sys.stderr)
        return 0
    link_or_copy(PLUGIN_SRC, target / "plugins" / "hyai-review.ts", scope)
    return 1


def deploy_agents(target: Path, scope: str, locale: str | None) -> int:
    if not AGENTS_SRC.exists():
        print(f"[warn] нет проекции агентов: {AGENTS_SRC}; сначала build_agents.py --write", file=sys.stderr)
        return 0
    import build_agents

    try:
        files = build_agents.build(REPO_ROOT, locale) if locale else {}
    except build_agents.BuildError as error:
        print(f"[warn] рендер агентов: {error}; беру готовые проекции", file=sys.stderr)
        files = {}
    agents_dir = target / "agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    if files:
        for rel, text in files.items():
            if not rel.startswith(".opencode/agents/"):
                continue
            dst = agents_dir / Path(rel).name
            dst.write_text(text, encoding="utf-8")
            count += 1
    else:
        for src in sorted(AGENTS_SRC.glob("*.md")):
            link_or_copy(src, agents_dir / src.name, scope)
            count += 1
    return count


def deploy_skills(target: Path, scope: str) -> int:
    if not SKILLS_SRC.exists():
        return 0
    count = 0
    for skill in sorted(SKILLS_SRC.iterdir()):
        if not skill.is_dir():
            continue
        link_or_copy(skill, target / "skills" / skill.name, scope)
        count += 1
    return count


def ensure_security_policy(project_root: Path) -> bool:
    dst = project_root / "meta" / "policies" / "security.md"
    if dst.exists() or not SECURITY_TEMPLATE.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SECURITY_TEMPLATE, dst)
    return True


def ensure_marker(project_root: Path) -> Path:
    marker = project_root / ".hyai-root"
    if not marker.exists():
        marker.write_text(str(HYAI_ROOT) + "\n", encoding="utf-8")
    return marker


def main() -> int:
    parser = argparse.ArgumentParser(description="Развёртывание HYAI (opencode)")
    parser.add_argument("--scope", choices=["project", "global"], required=True)
    parser.add_argument("--project-root", type=Path, default=None)
    parser.add_argument("--locale", default=os.environ.get("HYAI_LOCALE") or None)
    args = parser.parse_args()

    project_root = (args.project_root or Path.cwd()).resolve()
    target = target_dir(args.scope, project_root)

    plugin = deploy_plugin(target, args.scope)
    agents = deploy_agents(target, args.scope, args.locale)
    skills = deploy_skills(target, args.scope)

    extra: list[str] = []
    if args.scope == "project":
        if ensure_security_policy(project_root):
            extra.append("meta/policies/security.md: шаблон создан")
        extra.append(f"маркер: {ensure_marker(project_root)}")

    print(f"HYAI deployed ({args.scope}) → {target}")
    print(f"locale: {args.locale or 'default'}; plugin: {plugin}; agents: {agents}; skills: {skills}")
    for line in extra:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
