import type { Plugin } from "@opencode-ai/plugin"
import { spawnSync } from "node:child_process"
import { existsSync, readFileSync } from "node:fs"
import { join } from "node:path"

/**
 * HYAI review plugin for opencode.
 *
 * - tool.execute.before: классифицирует действие через classify_action.py --hook
 *   и при необходимости блокирует вызов (в opencode нет "ask" на уровне хука —
 *   эмулируется через throw).
 * - chat.message: определяет task_type/task_level входящего сообщения, кладёт
 *   их в metadata (hyai_task_level, hyai_task_type) и журналирует рекомендованную
 *   модель (hyai_task_model). Хука выбора модели в API плагинов нет.
 *
 * Разбор YAML и все пороги живут в classify_action.py: данные (routing.yaml,
 * task-levels.yaml, task-types.yaml, llm-pricing.yaml) не дублируются в TS.
 */
export const HyaiReviewPlugin: Plugin = async ({ directory, worktree, client }) => {
  return {
    "tool.execute.before": async (input, output) => {
      const hyaiRoot = resolveHyaiRoot(directory, worktree)
      if (!hyaiRoot) {
        // HYAI не найден — плагин не должен ломать работу.
        await client.app.log({
          level: "warn",
          message: "HYAI root not found; review plugin skipped.",
        })
        return
      }

      const script = join(hyaiRoot, "tools/classify_action.py")
      if (!existsSync(script)) {
        await client.app.log({
          level: "warn",
          message: `HYAI classify_action.py not found at ${script}`,
        })
        return
      }

      const payload = {
        tool: input.tool,
        args: output.args,
        sessionID: input.sessionID,
        callID: input.callID,
        directory,
        worktree,
        hyai_root: hyaiRoot,
        role: (input as any).role ?? process.env.HYAI_AGENT_ROLE ?? "executor",
        // Список инструментов среды: HYAI_TOOL_NAMES (через запятую) + текущий вызов.
        tool_names: [
          ...(process.env.HYAI_TOOL_NAMES?.split(",").map((s) => s.trim()).filter(Boolean) ?? []),
          input.tool,
        ],
      }

      const res = spawnSync("python3", [script, "--hook"], {
        input: JSON.stringify(payload),
        encoding: "utf8",
        timeout: 10_000,
      })

      if (res.error) {
        await client.app.log({
          level: "warn",
          message: `HYAI classify_action failed: ${res.error.message}`,
        })
        return
      }

      let verdict: {
        decision?: "allow" | "deny" | "ask"
        trigger_class?: string | null
        task_type?: string
        task_level?: string
        reason?: string
        required_action?: string
        model_constraints?: {
          allowed_cost_classes?: string[]
          fallback_cost_class?: string
          min_axes?: Record<string, number>
        }
      } = {}

      try {
        verdict = JSON.parse(res.stdout || "{}")
      } catch {
        await client.app.log({
          level: "warn",
          message: `HYAI classify_action non-JSON: ${res.stdout?.slice(0, 200)}`,
        })
        return
      }

      if (verdict.decision === "deny") {
        throw new Error(
          `HYAI-GUARD: действие заблокировано (класс: ${verdict.trigger_class ?? "unknown"}).\n` +
          `Причина: ${verdict.reason ?? "не указана"}.\n` +
          `Что делать: ${verdict.required_action ?? "исправьте действие или эскалируйте пользователю."}`
        )
      }

      if (verdict.decision === "ask") {
        const constraints = verdict.model_constraints
        const modelLine = constraints
          ? `Модель: cost_class из ${JSON.stringify(constraints.allowed_cost_classes ?? [])} (fallback ${constraints.fallback_cost_class ?? "low"}), оси не ниже ${JSON.stringify(constraints.min_axes ?? {})} (llm-classification.yaml + llm-pricing.yaml).\n`
          : ""
        throw new Error(
          `HYAI-GUARD: требуется подтверждение (уровень: ${verdict.task_level ?? "?"}, тип: ${verdict.task_type ?? verdict.trigger_class ?? "unknown"}).\n` +
          `Спросите пользователя и повторите действие после явного разрешения.\n` +
          `Альтернатива: запустите субагента HYAI/Reviewer/Self и приложите его verdict.\n` +
          modelLine +
          `Причина: ${verdict.reason ?? "не указана"}`
        )
      }

      // allow — пропускаем
    },

    "chat.message": async (_input, output) => {
      const hyaiRoot = resolveHyaiRoot(directory, worktree)
      if (!hyaiRoot) return
      const script = join(hyaiRoot, "tools/classify_action.py")
      if (!existsSync(script)) return

      const parts = (output as any).parts ?? []
      const text = parts
        .filter((p: any) => p.type === "text")
        .map((p: any) => p.text)
        .join("\n")
      const task = runClassifier(script, "--classify-text", { text })
      if (!task) return
      ;(output as any).metadata = {
        ...((output as any).metadata ?? {}),
        hyai_task_level: task.task_level,
        hyai_task_type: task.task_type,
      }

      // Рекомендация модели для уровня: журнал и metadata. Назначить модель здесь нельзя:
      // в API плагинов V1 нет хука выбора модели (chat.model не существует).
      const picked = runClassifier(script, "--resolve-model", {
        task_type: task.task_type,
        task_level: task.task_level,
        directory,
        hyai_root: hyaiRoot,
      })
      if (picked?.model) {
        ;(output as any).metadata = {
          ...((output as any).metadata ?? {}),
          hyai_task_model: picked.model,
        }
        await client.app.log({
          level: "info",
          message: `HYAI: task_type=${task.task_type}, task_level=${task.task_level}, allowed=${JSON.stringify(picked.allowed_cost_classes ?? [])}, model=${picked.model} (${picked.via})`,
        })
      }
    },
  }
}

function runClassifier(script: string, mode: string, payload: unknown): any | null {
  const res = spawnSync("python3", [script, mode], {
    input: JSON.stringify(payload),
    encoding: "utf8",
    timeout: 10_000,
  })
  if (res.error || !res.stdout) return null
  try {
    return JSON.parse(res.stdout)
  } catch {
    return null
  }
}

function resolveHyaiRoot(directory: string, worktree?: string): string | null {
  // 1. Явная переменная окружения — приоритет.
  if (process.env.HYAI_ROOT) return process.env.HYAI_ROOT

  // 2. Маркер-файл в проекте.
  const markerCandidates = [
    join(directory, ".hyai-root"),
    worktree ? join(worktree, ".hyai-root") : null,
  ].filter(Boolean) as string[]

  for (const m of markerCandidates) {
    if (existsSync(m)) {
      const raw = readFileSync(m, "utf8").trim()
      if (raw) return raw
    }
  }

  // 3. Подкаталог HYAI в проекте (типичный сабмодуль).
  const subdirCandidates = [
    join(directory, "HYAI"),
    worktree ? join(worktree, "HYAI") : null,
  ].filter(Boolean) as string[]

  for (const c of subdirCandidates) {
    if (existsSync(join(c, "tools", "classify_action.py"))) {
      return c
    }
  }

  return null
}

export default HyaiReviewPlugin
