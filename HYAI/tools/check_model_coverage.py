#!/usr/bin/env python3
"""Проверка полноты справочника цен и согласованности карты задач.

- llm-pricing.yaml содержит запись для КАЖДОЙ модели llm-models-canonical.yaml;
- cost_class записи объявлен в routing.yaml (или null, пока цена неизвестна) — null даёт предупреждение;
- каждая запись llm-classification.yaml имеет pricing_ref на существующий ключ;
- task-model-map.yaml ссылается на типы из task-types.yaml с тем же уровнем и на модели из llm-pricing.yaml.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import yaml

FIELDS = {"input_per_1m_usd", "output_per_1m_usd", "cached_input_per_1m_usd",
          "cost_class", "source", "checked_at", "notes"}


def load(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def main() -> int:
    parser = argparse.ArgumentParser(description="Покрытие моделей ценами")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()
    hyai = Path(args.root).resolve()
    reference = hyai / "meta" / "reference"
    models_dir = hyai / "meta" / "models"

    canonical = [str(item) for item in (load(reference / "llm-models-canonical.yaml").get("models") or [])]
    pricing = dict(load(reference / "llm-pricing.yaml").get("models") or {})
    classification = dict(load(reference / "llm-classification.yaml").get("models") or {})
    classes = set((load(models_dir / "routing.yaml").get("cost_classes") or {}).keys())

    problems: list[str] = []
    warnings: list[str] = []
    for name in canonical:
        if name not in pricing:
            problems.append(f"llm-pricing.yaml: нет записи для {name!r}")
    for name, entry in pricing.items():
        entry = entry or {}
        extra = set(entry) - FIELDS
        if extra:
            problems.append(f"llm-pricing.yaml: {name!r}: неизвестные поля {sorted(extra)}")
        cost = entry.get("cost_class")
        if cost is None:
            warnings.append(f"llm-pricing.yaml: {name!r}: cost_class не определён (нет цены)")
        elif classes and cost not in classes:
            problems.append(f"llm-pricing.yaml: {name!r}: cost_class {cost!r} не объявлен в routing.yaml")
    for name, entry in classification.items():
        ref = (entry or {}).get("pricing_ref")
        if not ref:
            problems.append(f"llm-classification.yaml: {name!r}: нет pricing_ref")
        elif ref not in pricing:
            problems.append(f"llm-classification.yaml: {name!r}: pricing_ref {ref!r} отсутствует в llm-pricing.yaml")

    task_types = dict(load(models_dir / "task-types.yaml").get("types") or {})
    for name, entry in dict(load(models_dir / "task-model-map.yaml").get("types") or {}).items():
        entry = entry or {}
        declared = (task_types.get(name) or {}).get("level")
        if not declared:
            problems.append(f"task-model-map.yaml: тип {name!r} отсутствует в task-types.yaml")
        elif str(entry.get("level")) != str(declared):
            problems.append(
                f"task-model-map.yaml: {name!r}: level {entry.get('level')!r} != {declared!r} в task-types.yaml")
        referenced = [str((entry.get(key) or {}).get("model"))
                      for key in ("primary", "fallback") if (entry.get(key) or {}).get("model")]
        referenced += [str(item) for item in entry.get("preferred_models") or []]
        for model in referenced:
            if model not in pricing:
                problems.append(f"task-model-map.yaml: {name!r}: модель {model!r} отсутствует в llm-pricing.yaml")

    for warning in warnings[:20]:
        print(f"  warning: {warning}")
    if len(warnings) > 20:
        print(f"  warning: … ещё {len(warnings) - 20}")
    for problem in problems:
        print(f"  {problem}")
    print(f"\nмоделей в canonical: {len(canonical)}; в pricing: {len(pricing)}; "
          f"в classification: {len(classification)}; проблем: {len(problems)}; предупреждений: {len(warnings)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
