#!/usr/bin/env python3
"""Классификация действия агента для opencode review plugin.

Режимы (stdin → stdout, JSON):
  --hook            payload действия → вердикт {decision, trigger_class, task_type, task_level,
                    model_constraints, reason, required_action};
  --classify-text   {"text": "..."} → {task_type, task_level};
  --pick-model      {"task_level": "L3", "role": "planner"} → {model, cost_class, allowed_cost_classes}.

Пороги и уровни не зашиты в код: cost_classes, task_level_policy и role_requirements
читаются из HYAI/meta/models/routing.yaml, уровни типов — из task-types.yaml и task-levels.yaml.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HYAI_ROOT = Path(__file__).resolve().parent.parent


def load_yaml(path: Path) -> dict:
    import yaml

    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def load_roles(hyai_root: Path) -> dict:
    return load_yaml(hyai_root / "core" / "agents" / "roles.yaml")


def load_trigger_classes(hyai_root: Path) -> dict:
    return (load_roles(hyai_root).get("review_trigger_classes") or {})


def load_skip_conditions(hyai_root: Path) -> list:
    return (load_roles(hyai_root).get("review_skip_conditions") or [])


def models_dir(hyai_root: Path, project_root: Path | None = None) -> Path:
    """Каталог данных: сначала проект (./meta/models), затем шаблон каркаса."""
    if project_root and (project_root / "meta" / "models").is_dir():
        return project_root / "meta" / "models"
    return hyai_root / "meta" / "models"


def load_routing(hyai_root: Path, project_root: Path | None = None) -> dict:
    base = models_dir(hyai_root, project_root)
    routing = load_yaml(base / "routing.yaml") if (base / "routing.yaml").exists() else {}
    levels = load_yaml(base / "task-levels.yaml") if (base / "task-levels.yaml").exists() else {}
    if levels.get("levels"):
        routing["task_levels"] = levels["levels"]
    return routing


def load_task_types(hyai_root: Path, project_root: Path | None = None) -> dict:
    path = models_dir(hyai_root, project_root) / "task-types.yaml"
    return (load_yaml(path).get("types") or {}) if path.exists() else {}


def level_from_type(task_type: str, types: dict) -> str | None:
    entry = types.get(task_type) or {}
    return str(entry["level"]) if entry.get("level") else None


def classify_task(tool: str, args: dict, contract: dict | None, types: dict) -> dict:
    """Возвращает {'task_type': str, 'task_level': 'L0'|'L1'|'L2'|'L3'|'L4'}."""
    # Явная пометка в контракте — приоритет.
    if contract:
        if contract.get("task_type"):
            task_type = str(contract["task_type"])
            level = contract.get("task_level") or level_from_type(task_type, types)
            if level:
                return {"task_type": task_type, "task_level": str(level)}
        if contract.get("task_level"):
            return {"task_type": str(contract.get("task_type") or "unspecified"),
                    "task_level": str(contract["task_level"])}

    def result(task_type: str, fallback: str) -> dict:
        return {"task_type": task_type, "task_level": level_from_type(task_type, types) or fallback}

    if tool in ("read", "glob", "grep", "list"):
        return result("inspect", "L0")
    if tool == "bash":
        cmd = str(args.get("command") or "").lower()
        if any(k in cmd for k in ("cat ", "ls ", "grep ", "find ", "head ", "tail ")):
            return result("inspect", "L0")
        if any(k in cmd for k in ("prettier", "eslint --fix", "ruff format", "black ")):
            return result("format", "L0")
        if any(k in cmd for k in ("rm ", "mv ", "drop ", "push --force", "publish")):
            return result("irreversible", "L4")
    if tool in ("edit", "write"):
        path = str(args.get("filePath") or "").lower()
        if "meta/policies" in path or "roles.yaml" in path or "principles.md" in path:
            return result("policy_change", "L4")
        if path.endswith((".md", ".txt")) or "readme" in path:
            return result("docs_touch", "L0")
        if "/tests/" in path or path.startswith("tests/"):
            return result("test_add", "L1")
    if args.get("uncertain"):
        return result("research", "L3")
    return result("feature_impl", "L2")


def resolve_model_constraints(role: str, task_level: str, routing: dict) -> dict:
    """Требования к модели для уровня задачи: классы стоимости и минимум по осям."""
    policy = ((routing.get("task_level_policy") or {}).get("rules") or {}).get(task_level) or {}
    allowed = list(policy.get("allowed_cost_classes") or ["low"])
    role_req = (routing.get("role_requirements") or {}).get(role) or {}
    min_axes = dict(role_req.get("min_axes") or {})
    level_cfg = (routing.get("task_levels") or {}).get(task_level) or {}
    for axis, value in (level_cfg.get("max_axes_needed") or {}).items():
        min_axes[axis] = min(int(min_axes.get(axis, value)), int(value))
    return {
        "allowed_cost_classes": allowed,
        "fallback_cost_class": policy.get("fallback_cost_class", "low"),
        "min_axes": min_axes,
        "review_required": bool(policy.get("review_required", False)),
        "guard_required": bool(policy.get("guard_required", False)),
    }


def load_state(hyai_root: Path, session_id: str) -> set:
    state_file = hyai_root / ".opencode" / "hyai-review-state.json"
    if not state_file.exists():
        return set()
    data = json.loads(state_file.read_text(encoding="utf-8"))
    return set(data.get(session_id, []))


def load_task_model_map(hyai_root: Path, project_root: Path | None = None) -> dict:
    path = models_dir(hyai_root, project_root) / "task-model-map.yaml"
    return load_yaml(path) if path.exists() else {}


def orchestrator_config(hyai_root: Path, project_root: Path | None = None) -> dict:
    return load_task_model_map(hyai_root, project_root).get("orchestrator_fallback") or {}


def _matches_tool(name: str, pattern: str) -> bool:
    return name.startswith(pattern[:-1]) if pattern.endswith("*") else name == pattern


def detect_orchestrator(tool_names: list[str], hyai_root: Path = HYAI_ROOT) -> str | None:
    """Возвращает имя доступного оркестратора или None. Детекция по инструментам среды."""
    names = [str(name) for name in tool_names or []]
    for candidate in orchestrator_config(hyai_root).get("candidates") or []:
        detect = [str(item) for item in (candidate.get("detect_tools") or [])]
        if detect and all(any(_matches_tool(name, pattern) for name in names) for pattern in detect):
            return str(candidate.get("id"))
    return None


def role_requires_orchestrator(role: str, hyai_root: Path) -> bool:
    for item in load_roles(hyai_root).get("roles") or []:
        if item.get("orchestrator_required") and str(item.get("id") or "").startswith(role):
            return True
    return False


def _model_price(entry: dict) -> float:
    known = [float(v) for v in (entry.get("input_per_1m_usd"), entry.get("output_per_1m_usd"))
             if v is not None]
    return sum(known) if known else float("inf")


def resolve_model(task_type: str, routing: dict, pricing: dict) -> dict:
    """Модель по task_type: primary → preferred → минимум цены по осям → fallback → null.

    Порядок из task-model-map.yaml: primary.model приоритетнее класса стоимости,
    preferred_models приоритетнее общего правила, оси уровня отсекают остальных.
    """
    mapping = load_task_model_map(HYAI_ROOT)
    types = mapping.get("types") or {}
    entry = types.get(task_type) or types.get("feature_impl") or {}
    level = str(entry.get("level") or "L2")
    policy = ((routing.get("task_level_policy") or {}).get("rules") or {}).get(level) or {}
    allowed = list(policy.get("allowed_cost_classes") or ["low"])
    models = pricing.get("models") or {}
    candidates = [name for name, item in models.items() if (item or {}).get("cost_class") in allowed]

    base = {"level": level, "allowed_cost_classes": allowed}
    primary = (entry.get("primary") or {}).get("model")
    if primary and primary in candidates:
        return {**base, "model": primary, "via": "primary"}

    preferred = [name for name in (entry.get("preferred_models") or []) if name in candidates]
    if preferred:
        best = min(preferred, key=lambda name: _model_price(models.get(name) or {}))
        return {**base, "model": best, "via": "preferred"}

    axes = load_yaml(HYAI_ROOT / "meta" / "reference" / "llm-classification.yaml").get("models") or {}
    needed = ((routing.get("task_levels") or {}).get(level) or {}).get("max_axes_needed") or {}

    def passes(name: str) -> bool:
        values = axes.get(name) or {}
        for axis, need in needed.items():
            value = values.get(axis.upper(), values.get(axis))
            if value is None or int(value) < int(need):
                return False
        return True

    qualified = [name for name in candidates if passes(name)]
    if qualified:
        best = min(qualified, key=lambda name: _model_price(models.get(name) or {}))
        return {**base, "model": best, "via": "axes"}

    fallback = (entry.get("fallback") or {}).get("model")
    if fallback:
        return {**base, "model": fallback, "via": "fallback"}
    return {**base, "model": None, "via": "none"}


def hook(payload: dict) -> dict:
    hyai_root = Path(payload.get("hyai_root") or HYAI_ROOT)
    project_root = Path(payload.get("directory") or hyai_root)
    session_id = str(payload.get("sessionID", "default"))
    role = str(payload.get("role") or "executor")
    tool = str(payload.get("tool") or "")
    trigger_classes = load_trigger_classes(hyai_root)
    routing = load_routing(hyai_root, project_root)
    task = classify_task(tool, payload.get("args") or {},
                         payload.get("contract"), load_task_types(hyai_root, project_root))
    task_type, task_level = task["task_type"], task["task_level"]
    trigger = task_type if task_type in trigger_classes else None
    constraints = resolve_model_constraints(role, task_level, routing)
    tool_names = [str(name) for name in (payload.get("tool_names") or [])] or [tool]
    orchestrator = detect_orchestrator(tool_names, hyai_root)
    base = {"trigger_class": trigger, "task_type": task_type, "task_level": task_level,
            "orchestrator": orchestrator, "model_constraints": constraints}

    # GUARD: политики безопасности проекта не заданы, а действие критичное.
    policies_file = project_root / "meta" / "policies" / "security.md"
    if not policies_file.exists() and task_level == "L4":
        return {**base, "decision": "deny",
                "reason": "Политики безопасности не заданы (meta/policies/security.md отсутствует).",
                "required_action": "Спросите пользователя о политиках безопасности и запишите их перед выполнением."}

    # Оркестратор: на L2+ координатор/планировщик работает только через инструменты команды.
    orch = orchestrator_config(hyai_root, project_root)
    candidate = next((item for item in (orch.get("candidates") or [])
                      if str(item.get("id")) == str(orchestrator)), {}) if orchestrator else {}
    prefix = candidate.get("allowed_prefix")
    levels = list((routing.get("task_levels") or {}).keys())
    enforce_from = str(orch.get("enforce_from_level") or "")
    contract = payload.get("contract") or {}
    if (orchestrator and prefix and not tool.startswith(str(prefix))
            and enforce_from in levels and task_level in levels
            and levels.index(task_level) >= levels.index(enforce_from)
            and role_requires_orchestrator(role, hyai_root)
            and not contract.get("orchestrator_inline_reason")):
        return {**base, "decision": "deny",
                "reason": f"HYAI-ORCH: задача уровня {task_level} должна выполняться через {orchestrator}.",
                "required_action": (f"Прямой вызов '{tool}' запрещён. Используйте team_create → "
                                    "team_tasks_add → team_spawn (claim_task). Если задача действительно "
                                    "одиночная — понизьте её до L1 с обоснованием в отчёте.")}

    needs_review = bool(constraints["review_required"] or trigger)
    if not needs_review:
        return {**base, "decision": "allow", "reason": f"уровень {task_level} не требует ревью"}
    if task_level in load_state(hyai_root, session_id):
        return {**base, "decision": "allow", "reason": "pre_approved в сессии"}
    return {**base, "decision": "ask",
            "reason": f"Уровень {task_level} ({task_type}) требует подтверждения.",
            "required_action": ("Запустите субагента HYAI/Reviewer/Self с чек-листом "
                                "skills/principle-check/SKILL.md и приложите его verdict. "
                                "Или спросите пользователя.")}


def classify_text(text: str, hyai_root: Path) -> dict:
    """Эвристика по тексту сообщения: тип из task-types.yaml, уровень оттуда же."""
    lowered = text.strip().lower()
    if lowered.startswith(("read", "list", "grep", "find", "cat", "ls", "show", "what is", "where is")) and len(text) < 200:
        task_type = "inspect"
    elif any(k in lowered for k in ("rename", "format", "prettier", "lint")):
        task_type = "format"
    elif any(k in lowered for k in ("add test", "write test")):
        task_type = "test_add"
    elif any(k in lowered for k in ("documentation", "readme")):
        task_type = "docs_touch"
    elif any(k in lowered for k in ("refactor", "architecture", "migrate", "research")):
        task_type = "refactor_multi"
    elif any(k in lowered for k in ("delete", "drop", "publish", "force push", "policy", "principles")):
        task_type = "irreversible"
    else:
        task_type = "feature_impl"
    return {"task_type": task_type,
            "task_level": level_from_type(task_type, load_task_types(hyai_root)) or "L2"}


def main() -> int:
    argv = sys.argv[1:]
    if "--classify-text" in argv:
        payload = json.load(sys.stdin)
        print(json.dumps(classify_text(str(payload.get("text") or ""), HYAI_ROOT), ensure_ascii=False))
        return 0
    if "--pick-model" in argv or "--resolve-model" in argv:
        payload = json.load(sys.stdin)
        routing = load_routing(HYAI_ROOT, Path(payload["directory"]) if payload.get("directory") else None)
        pricing = load_yaml(HYAI_ROOT / "meta" / "reference" / "llm-pricing.yaml")
        task_type = str(payload.get("task_type") or payload.get("task_level") or "feature_impl")
        if not payload.get("task_type") and payload.get("task_level"):
            # Уровень без типа: берём тип-представитель уровня из task-types.yaml.
            types = load_task_types(HYAI_ROOT)
            task_type = next((name for name, item in types.items()
                              if str((item or {}).get("level")) == str(payload["task_level"])),
                             "feature_impl")
        print(json.dumps(resolve_model(task_type, routing, pricing), ensure_ascii=False))
        return 0
    payload = json.load(sys.stdin)
    print(json.dumps(hook(payload), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
