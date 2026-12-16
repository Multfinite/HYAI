#!/usr/bin/env python3
"""Проверка захардкоженных логических констант в движках.

- `if` / `match` с числовыми константами-порогами, не вынесенными в YAML.
- Список доменов или путей в коде (значение присваивания), не покрытый `check_domains.py`.

Возвращается 0, если нарушений нет; 1 — если есть.
"""
from __future__ import annotations

import argparse
import ast
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _shared as sh


def load_domains(root: Path) -> set[str]:
    man = sh.manifest(root)
    return {str(name) for name, _ in (man.get("domains") or {}).items() if len(name) > 2}


def is_numeric_constant(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool)


ORDERING_OPS = (ast.Gt, ast.GtE, ast.Lt, ast.LtE)


def check_compare_constants(tree: ast.AST, problems: list[str], rel: str) -> None:
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            ordered = any(isinstance(op, ORDERING_OPS) for op in node.ops)
            if not ordered:
                continue
            for comparator in node.comparators:
                if is_numeric_constant(comparator):
                    problems.append(
                        f"{rel}: упорядоченное сравнение с числовой константой {comparator.value!r} в условии (порог должен быть в YAML)")
                    break


def check_match_constants(tree: ast.AST, problems: list[str], rel: str) -> None:
    for node in ast.walk(tree):
        if isinstance(node, ast.Match):
            for case in node.cases:
                for pattern in case.patterns:
                    if isinstance(pattern, ast.MatchValue) and is_numeric_constant(pattern.value):
                        problems.append(
                            f"{rel}: match с числовой константой {pattern.value.value!r} (значение должно быть в YAML)")


def looks_like_path(value: str, root_dirs: set[str]) -> bool:
    if "://" in value or value.startswith(("http:", "https:", "ftp:")):
        return False
    if "/" not in value:
        return False
    return value.split("/", 1)[0] in root_dirs


def check_domain_path_lists(tree: ast.AST, problems: list[str], rel: str,
                            domains: set[str], root_dirs: set[str]) -> None:
    assigned: list[ast.expr] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            value = getattr(node, "value", None)
            if isinstance(value, (ast.List, ast.Tuple, ast.Set)):
                assigned.append(value)
    for node in assigned:
        for element in node.elts:
            if isinstance(element, ast.Constant) and isinstance(element.value, str):
                value = element.value
                if value in domains or looks_like_path(value, root_dirs):
                    problems.append(
                        f"{rel}: домен или путь {value!r} захардкожен в коде (должно быть в YAML)")


def check_file(path: Path, domains: set[str], root_dirs: set[str]) -> list[str]:
    problems: list[str] = []
    rel = sh.rel_posix(Path.cwd(), path)
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except SyntaxError as error:
        problems.append(f"{rel}: синтаксическая ошибка: {error}")
        return problems
    check_compare_constants(tree, problems, rel)
    check_match_constants(tree, problems, rel)
    check_domain_path_lists(tree, problems, rel, domains, root_dirs)
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка захардкоженных логических констант")
    parser.add_argument("--root", default=str(sh.DEFAULT_ROOT))
    args = parser.parse_args()
    root = Path(args.root).resolve()
    domains = load_domains(root)
    root_dirs = {p.name for p in root.iterdir() if p.is_dir() and p.name not in {".git"}}
    tools_dir = root / "HYAI" / "tools"
    problems: list[str] = []
    for path in sorted(tools_dir.glob("*.py")):
        problems.extend(check_file(path, domains, root_dirs))
    if problems:
        for problem in problems:
            print(f"  {problem}")
        print(f"\nзахардкоженные константы: {len(problems)}")
        return 1
    print("\nзахардкоженных констант: 0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
