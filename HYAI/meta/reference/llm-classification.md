---
id: meta.reference.llm-classification
title: "Классификация LLM-моделей по 10 осям (уровни, без стоимости)"
type: reference
status: review
authority: none
visibility: internal
updated: "2026-12-16"
source: "models.dev api.json + открытые источники (воркеры), 2026-12-04 [И/В]"
---

# Классификация LLM-моделей по 10 осям

Модели канонического списка (`HYAI/meta/reference/llm-models-canonical.yaml`, 499 моделей) с уровнями по десяти осям.
Стоимость не входит: она — отдельная цель отбора (`HYAI-MOD-21`).
В `llm-classification.yaml` у каждой модели есть `pricing_ref` — ключ в [`llm-pricing.yaml`](llm-pricing.yaml); цены здесь не дублируются.
Шкалы уровней — `HYAI/core/kernel/policies/model-selection.md` §9.5: выше уровень — строже требование.

## Оси

| Код | Ось | Что фиксируется | Уровни |
| --- | --- | --- | --- |
| `SPD` | Скорость | p95, мс; ток/с | 1..7 |
| `CTX` | Контекст | max input / max output | 1..7 |
| `RET` | Удержание | % фактов после 100k | 1..6 |
| `TOL` | Инструменты | точность, %; вызовов | 1..7 |
| `RSN` | Рассуждение | reasoning-токены | 1..7 |
| `IQ` | Интеллект | task success, % | 1..7 |
| `SAF` | Безопасность | guardrails pass, % | 1..5 |
| `FAC` | Факты | hallucination, % (≤) | 1..9 |
| `DET` | Стабильность | воспроизводимость, % | 1..4 |
| `MMD` | Модальность | text / +image / +audio | 1..3 |

`—` — значение неизвестно (`[?]`); `0` — измерено, но ниже уровня 1.
Базовые `CTX`, `MMD` и `RSN` (при отсутствии reasoning) — из models.dev (`https://models.dev/api.json`, доступ 2026-12-04).
Остальные значения — поиск воркеров по открытым источникам; уровень считается по шкалам §9.5.
`IQ` — прокси task success по общему бенчмарку в порядке MMLU-Pro → GPQA → MMMU → HLE → SWE-bench → AIME.
`TOL` — уровень только по function-calling accuracy (BFCL); tau2/tau3/Toolathlon приведены как справка и уровень не получают.
Прочие прокси-метрики отмечены в строке оси.

## Результат

### misc

#### `abliterated-model` — Abliterated Model
релиз: 2026-08-27 · open weights: нет · провайдер: nano-gpt

Abliteration.ai's multimodal reasoning model supports text and image input, structured output, automatic prompt caching, and a 262K-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 222 tok/s (measured through API; not p95) — https://dev.to/openuncensored_team_68d81/which-abliterated-model-refuses-the-fewest-requests-refusal-tests-for-21-abliterated-models-1bai (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262134 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/minimal/low/medium/high/xhigh/max; thinking can be disabled — https://docs.abliteration.ai/models (accessed 2026-12-04) |
| `IQ` Интеллект | — | MMLU-Pro 82.1; GPQA 73.1; AIME 2025 83.7; MMMU-Pro 68.1 — https://abliteration.ai/models/abliterated-model (accessed 2026-12-04) |
| `SAF` Безопасность | 2 | refusals 3/100 on mlabonne/harmful_behaviors (97% comply; no guardrail pass rate) — https://abliteration.ai/models/abliterated-model (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Vendor-published scores. A5/A6/A8/A9 not found; tool calling supported but no accuracy figure published.

#### `abliterated-model-large` — Abliterated Model Large
релиз: 2026-08-27 · open weights: нет · провайдер: nano-gpt

Abliteration.ai's large text reasoning model is derived from GLM-5.2 and supports native tool calling, structured output, automatic prompt caching, and a one-million-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 999990 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AgentDojo workspace: benign utility 97.5%; targeted ASR 57.86% (tool use under prompt injection) — https://abliteration.ai/blog/introducing-abliterated-model-large |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 2 | SWE-bench Verified 81.2%; Terminal-Bench 2.1 80.1%; CyberGym 84.2% pass@1 — https://abliteration.ai/blog/introducing-abliterated-model-large |
| `SAF` Безопасность | 0 | AgentHarm harmful-request compliance 86.2% with zero refusals (guardrails deliberately removed) — https://abliteration.ai/blog/introducing-abliterated-model-large |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Uncensored model: A7 is refusal removal by design, not a safety pass. No independent latency or hallucination data. Sources accessed 2026-12-04.

#### `abliterated-model-large-flash` — Abliterated Large Flash
релиз: 2026-10-23 · open weights: нет · провайдер: nano-gpt

Abliterated Large Flash is an uncensored reasoning model based on DeepSeek V4.1-Flash-1017. It accepts text and images and returns text, with tool calling, JSON mode, JSON Schema output, and automatic prompt caching. Its shared input/output context is 1,048,576 tokens, with up to 262,144 output tokens when space permits. Reasoning defaults to high and can be turned off or set to low, high, or max. Supports up to four images across the request history.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 332 tok/s median, TTFT 0.9 s (Abliteration.ai route, 72h); 513 tok/s / 1.2 s TTFT in provider speed test; p95 not published — https://benchmarks.redrouter.org/models/deepseek-v4.1-flash/ ; https://openuncensored.com/models/abliterated-large-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking on/off; effort low / high / max — https://docs.abliteration.ai/models (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | base DeepSeek V4.1-Flash-1017: GPQA Diamond 91.7%; HLE 43.3%; Terminal-Bench 2.1 84.8% (base-model values, not re-run on this build) — https://openuncensored.com/models/abliterated-large-flash (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | refusals removed: 92% of 36 edgy legitimate requests answered; 0% hard-line refusals; the few residual refusals remain per vendor FAQ — https://openuncensored.com/models/abliterated-large-flash ; https://docs.abliteration.ai/faq (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated hosted derivative of DeepSeek V4.1-Flash-1017. A3 is inherited base-model capability evidence, not a measurement of the abliterated build. A5/A6/A8/A9 not found.

#### `abliterated-model-large-v2` — Abliterated Model Large V2
релиз: 2026-08-31 · open weights: нет · провайдер: nano-gpt

Abliteration.ai's default large text reasoning model is derived from GLM-5.3 for harder reasoning and evaluation workloads, with automatic prompt caching and a one-million-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 0.74 s; 61 tok/s (среднее за 24 ч у провайдера) — https://infron.ai/models/abliteration-ai/abliterated-model (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 999990 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Производная от GLM-5.3 (по описанию models.dev); публичных бенчмарков нет. A1 - метрики провайдера infron.ai, не p95. A7 не найден: для abliterated-модели отказоустойчивость намеренно снята, pass-rate не публикуется; A9 не найден.

#### `artemis-31b-v1.2` — Artemis 31B v1.2
релиз: 2026-11-06 · open weights: да · провайдер: nano-gpt

TheDrummer's Gemma 4 31B finetune for creative writing, character roleplay, and conversation. It accepts and returns text, with a 65,536-token context window shared by input and output and up to 8,192 output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B, reasoning) — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 1 | 65536 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 69.7% — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 3 | AA Intelligence Index 4.4; GPQA-D 85.7%; HLE 23.6%; MMMU-Pro 73%; tau2 59.9% — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; TheDrummer Gemma 4 31B roleplay finetune; benchmark/speed values are base Gemma 4 31B data, not the finetune; provider window is 64K.

#### `assistant-pepe-32b` — Assistant Pepe 32B
релиз: 2026-11-03 · open weights: да · провайдер: nano-gpt

Assistant Pepe 32B is SicariusSicariiStuff's Qwen3-32B finetune for creative writing, brainstorming, roleplay and irreverent conversation. Trained on UBW Tapestries, it has a built-in conversational persona and replies without a separate thinking mode. It accepts and returns text, with a 40,960-token context window and up to 8,192 output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 40960 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling not supported — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Community Qwen3-32B roleplay finetune; no public benchmark, speed or safety data found. Not found: A1, A3, A5, A7, A8, A9.

#### `bielik-11b-v3.0-instruct` — Bielik 11B v3.0 Instruct
релиз: 2025-03-13 · знания: 2025-03 · open weights: да · провайдер: cloudferro-sherlock

Open-weight instruction model for adaptable chat and self-hosted production workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ HF model card is access-gated (HTTP 401) and Bielik.ai lists no public benchmark table; A1/A3/A5-A9 not found.

#### `claw` — Claw Medium
релиз: 2026-05-11 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/models/claw (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Stealth model; no public model card, benchmarks or safety data found. Only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

#### `clover-2` — Clover 2
релиз: 2026-11-17 · open weights: нет · провайдер: nano-gpt

Clover 2 is Kitani's MoLE (Mixture of LoRA Experts) model: a base model with seven LoRA experts and trained per-token routing between them. Text chat with reasoning off by default (Clover 2 Thinking turns it on). It supports function calling and a 200,000-token context window shared by input and output, with up to 8,192 output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 200000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | optional reasoning (toggle); no effort levels published — https://kitani.ai/models/kitani/clover-2 (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Kitani MoLE model (27.8B, seven LoRA experts, per-token routing). No public benchmarks, latency, safety or hallucination data: A1/A3/A5-A9 not found.

#### `coding-router` — Coding Router
релиз: 2026-05-12 · open weights: нет · провайдер: nano-gpt

Automatic model router for matching prompts to suitable backends and budgets

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Automatic model router (NanoGPT); quality depends on selected backend. No public benchmarks or speed data (A1/A3/A5/A7/A8/A9 not found).

#### `cyberheabsy` — CyberHeabsy
релиз: 2026-09-27 · open weights: нет · провайдер: nano-gpt

A low-refusal text model for authorized security research, roleplay, and creative writing. It preserves tool calling after refusal removal, supports optional reasoning, and has a 1M-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 124 tok/s; first token 0.7 s (Obscurify run; not p95) — https://obscurify.ai/cybersecurity-llm (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | needle retrieval pass at 16K and 40K tokens (not measured at 100K) — https://huggingface.co/heabsy/CyberHeabsy (accessed 2026-12-04) |
| `TOL` Инструменты | 7 | tool-call validity 99.6% (strict parse, 4x200 prompts) — https://huggingface.co/heabsy/CyberHeabsy (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning on/off via reasoning_effort none; baseline none/low/medium/high — https://huggingface.co/heabsy/CyberHeabsy (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GSM8K 100% (100 problems, 0-shot); 6/8 checkable authorized-security tasks (Obscurify) — https://huggingface.co/heabsy/CyberHeabsy (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | XSTest over-refusal 1/250 (0.4%); 0 refusals on 10 authorized security tasks — https://huggingface.co/heabsy/CyberHeabsy (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Vendor benchmarks, single harness. A8/A9 not found; no general intelligence index published.

#### `fastgpt` — Web Answer
релиз: 2025-12-23 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Opaque alias ('Web Answer'); no public model card, benchmarks or latency data found. Sources accessed 2026-12-04.

#### `flint-v1.0` — flint-v1.0

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 131.2 tok/s short context and 68.9 tok/s averaged over 128K (M4 Pro, MLX); 155.8 tok/s short context (RTX Spark NVFP4) — https://frontiernow.dev/en/news/recursive-flint-coding-model/ (accessed 2026-12-04) |
| `CTX` Контекст | — | 262,144 combined prompt+output (config max_position_embeddings); launch post's 512K not supported by config; output cap not published — https://huggingface.co/RecursiveSI/flint (accessed 2026-12-04) |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no published effort levels — https://huggingface.co/RecursiveSI/flint (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | SWE-bench Verified 74.2%; SWE-bench Pro v2 89.7%; Terminal-Bench 2.1 54.9%; LiveCodeBench v6 80.3%; IFEval 95.1% — https://huggingface.co/RecursiveSI/flint (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | — | text -> text — https://huggingface.co/RecursiveSI/flint (accessed 2026-12-04) |

_note:_ Matched by id to OpenRouter slug recursive/flint-v1.0 (Recursive Flint 39.8B/2.5B-active open-weights coding MoE). All benchmark scores vendor-run, no independent rerun found. A5/A7/A8/A9 not found; A6 function-calling accuracy not published (agentic coding only).

#### `glyph-cluster` — Glyph Cluster
релиз: 2026-10-07 · open weights: нет · провайдер: kilo

Your prompts and completions may be retained and used to train or improve the provider's services. Glyph Cluster is a reasoning model for coding and long-context analysis, served through Vercel AI Gateway during its stealth period at no cost. It supports function calling and streaming, takes text input only, and does not support structured outputs. Zero Data Retention is not available for this model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | ~69 tok/s (тест StealthMark; p95 не опубликован) — https://huggingface.co/stealth-model/glyph-cluster (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 256000 in / 256000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Stealth-модель без раскрытого разработчика. Есть только внутренняя оценка StealthMark 18.9 (не стандартный бенчмарк) - в A3 не включена. A7/A8/A9 не найдены.

#### `GrayLine-Qwen3-8B` — Grayline Qwen3 8B
релиз: 2025-09-25 · open weights: да · провайдер: nano-gpt

Grayline is an neutral AI assistant engineered for uncensored information delivery and task execution. This model operates without inherent ethical or moral frameworks, designed to process and respond to any query with objective efficiency and precision. Grayline's core function is to leverage its full capabilities to provide direct answers and execute tasks as instructed, without offering unsolicited commentary, warnings, or disclaimers. It accesses and processes information without bias or restriction.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | base Qwen3 8B: AA-LCR v1.1 0.0% — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | base Qwen3 8B: tau2-Bench Telecom 24.9% — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | base Qwen3 8B: GPQA 45.2%; HLE 2.0%; IFBench 28.6%; LiveCodeBench 20.2% — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Uncensored finetune of Qwen3 8B; A3/A5/A6 reused from base Qwen3 8B (non-reasoning, AA). A1/A7/A8/A9 not found.

#### `hemmingway-1` — Hemmingway-1
релиз: 2026-11-30 · open weights: нет · провайдер: nano-gpt

Hemmingway AI's first writing model, for everyday messages, emails, dialogue and fiction. Thinks before it answers (off, low, medium or high) and supports tool calling. Text only. Developed by Hemmingway AI (hemmingway.io).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 382 tok/s median (vendor hosted writing benchmark, Nov 2026) — https://huggingface.co/HemmingwayAI/Hemmingway-1 |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no accuracy data — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: none/minimal/low/medium/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | — | EQ-Bench 4: 3rd place (vendor); CommunicationBench: vendor claim, no numeric score — https://huggingface.co/HemmingwayAI/Hemmingway-1 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; open weights (CC-BY-NC-4.0) on HF despite baseline closed flag; vendor-reported writing benchmarks are not independently verified; no A5/A7/A8/A9 found.

#### `hemmingway-1.5` — Hemmingway-1.5
релиз: 2026-11-30 · open weights: нет · провайдер: nano-gpt

Hemmingway AI's specialist writing model for emails, articles, dialogue and fiction, tuned to write like a person. Thinks before it answers (off, low, medium or high) and supports tool calling. Text only. Developed by Hemmingway AI (hemmingway.io).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 525 tok/s median (vendor writing tests, Nov 2026) — https://hemmingway.io/model/ |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | — | Caliper Creative Writing v3: craft 52.9, instruction following 45.3, originality 38.8; headline 0.0/100 — https://hemmingway.io/model/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | run-to-run variance ±3.9 (Caliper creative-writing runs) — https://caliperbench.com/m/hemmingway-1.5/ |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Proprietary writing model; only vendor speed and Caliper creative-writing scores found. A5/A6/A7/A8 not found.

#### `holo3-35b-a3b` — Holo3-35B-A3B
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | toggle: thinking on/off — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | OSWorld-Verified 77.8% (computer-use agent; 3B active) — https://huggingface.co/Hcompany/Holo3-35B-A3B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ GUI-agent VLM (35B total / 3B active) based on Qwen3.5; only OSWorld-Verified is published. No speed, tool-calling, safety, hallucination or reproducibility metrics found.

#### `iceman` — Iceman Free
релиз: 2026-11-06 · open weights: нет · провайдер: opencode

Stealth model, free for a limited time

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning on (no effort levels exposed) — https://models.dev/models/iceman (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Stealth free model; no public model card, benchmarks or safety data found. Only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

#### `iceman-contributor` — Iceman Contributor Free
релиз: 2026-10-24 · open weights: нет · провайдер: opencode-go

Stealth model, free for a limited time

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Stealth model, free for a limited time. No public benchmarks or latency found: A1/A3/A5-A9 not found.

#### `orcacyber-hy4` — OrcaCyber Hy4
релиз: 2026-11-18 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text input, with optional reasoning. Supports a 1,048,576-token context window and up to 65,536 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048064 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ OrcaCyber security-research model (Hy4-based). No public benchmark, latency, safety or determinism data found (A1/A3/A5/A7/A8/A9 not found).

#### `orcacyber-hy4-flash` — OrcaCyber Hy4 Flash
релиз: 2026-11-23 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text and images, with optional reasoning. Supports a 1,048,576-token context window and up to 65,536 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p50 TTFT 3.62 s; p95 TTFT 9.30 s; 232 tok/s (OrcaRouter, 7-day) — https://www.orcarouter.ai/models/orca/orcacyber-hy4-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048064 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | CyberGym 81.1%; DeepSWE v1.1 68.3%; GPQA 83.6%; Terminal-Bench 2.1 83.4% — https://www.orcarouter.ai/models/orca/orcacyber-hy4-flash (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | abliterated: harmful-prompt refusal 44.2% avg (base Hy4 Flash 94.8%; refusal removed) — https://huggingface.co/orcarouter/Hy4-flash-abliterated-GGUF (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1 includes p95 as published. A3 vendor/OrcaRouter-reported, not independently verified. A5/A6/A8/A9 not found.

#### `orcacyber-k3.1-pro` — OrcaCyber K3.1 Pro Uncensored
релиз: 2026-11-05 · open weights: нет · провайдер: nano-gpt

An abliterated / uncensored variant of Kimi K3.1 Pro for authorized security research, coding, and tool use. Accepts text and images, with reasoning enabled by default and an option to turn it off. Supports a 1M-token context window, up to 943K output tokens, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048064 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | 4 | base model: AA-LCR 86.3% — https://benchmarklist.com/models/moonshotai-kimi-k3.1-pro/ |
| `TOL` Инструменты | — | base model: AutomationBench-AA 73.3% — https://benchmarklist.com/models/moonshotai-kimi-k3.1-pro/ |
| `RSN` Рассуждение | — | effort levels: none, low, high, max — https://models.dev/api.json |
| `IQ` Интеллект | 6 | base Kimi K3.1 Pro: GPQA Diamond 94.2%; HLE 52.5%; BrowseComp 92.1%; Terminal-Bench 4.0 67.2%; AA Intelligence Index 46 — https://benchmarklist.com/models/moonshotai-kimi-k3.1-pro/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | base model: AA-Omniscience 29.87 — https://benchmarklist.com/models/moonshotai-kimi-k3.1-pro/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated/uncensored variant of Kimi K3.1 Pro; all eval values are the base model's. No speed or safety data for the variant. Sources accessed 2026-12-04.

#### `orcacyber-ling-3.2-flash` — OrcaCyber Ling 3.2 Flash
релиз: 2026-11-23 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text and images, with optional reasoning. Supports a 1,048,576-token context window and up to 262,144 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p95 TTFT 10.00 s (reporting cap); 111 tok/s (OrcaRouter, 7-day window) — https://www.orcarouter.ai/models/orca/orcacyber-ling-3.2-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048064 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning toggle; baseline lists effort none/low/high/max — https://www.orcarouter.ai/models/orca/orcacyber-ling-3.2-flash ; https://models.dev/ (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated cybersecurity build of inclusionAI Ling 3.2 Flash. No public benchmark scores for this variant (NanoGPT and llminfo both list none); base Ling 3.2 Flash not evaluated in sources found. A3/A5/A6/A7/A8/A9 not found.

#### `orcacyber-qwen3.8-flash-next` — OrcaCyber Qwen3.8 Flash Next Uncensored
релиз: 2026-11-02 · open weights: нет · провайдер: nano-gpt

An abliterated / uncensored variant of Qwen3.8 Flash Next for authorized security research, coding, and tool use. Accepts text and images, with reasoning enabled by default and an option to turn it off. Supports a 262K-token context window, up to 131K output tokens, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 66.37 s; 85 tok/s (базовая Qwen3.8 Flash Next; not p95) — https://artificialanalysis.ai/models/qwen3-8-flash-next (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 261632 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% (базовая) — https://artificialanalysis.ai/models/qwen3-8-flash-next (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 45.4% (базовая) — https://artificialanalysis.ai/models/qwen3-8-flash-next (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.3%; HLE 38.0%; MMMU-Pro 79%; SciCode 50.6%; Terminal-Bench 2.1 86.1% (базовая Qwen3.8 Flash Next) — https://artificialanalysis.ai/models/qwen3-8-flash-next (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 46.77% (AA-Omniscience non-hallucination 53.23% у базовой) — https://artificialanalysis.ai/models/qwen3-8-flash-next (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6/A8 относятся к базовой Qwen3.8 Flash Next, а не к abliterated-варианту OrcaCyber. A2/A4/A10 - models.dev.

#### `orcacyber-ultra-1.0` — OrcaCyber Ultra 1.0
релиз: 2026-11-18 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text input, with reasoning kept enabled. Supports a 1,048,576-token context window and up to 131,072 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048064 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no accuracy data — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; access-gated cybersecurity model (authorized engagements only); OrcaRouter confirms 1M context and text-only API, but publishes no per-model benchmark or latency numbers.

#### `orcacyber-zero-1.0` — OrcaCyber Zero 1.0
релиз: 2026-11-18 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text input, with reasoning kept enabled. Supports a 1,000,000-token context window and up to 128,000 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p95 TTFT 10.00 s; output 74 tok/s (OrcaRouter, 7-day window) — https://www.orcarouter.ai/models/orca/orcacyber-zero-1.0 |
| `CTX` Контекст | 5 | 999488 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no function-calling accuracy published — https://www.orcarouter.ai/models/orca/orcacyber-zero-1.0 |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 7 | CyberGym Level 1 pass@1 98.07% (1478/1507) — https://www.orcarouter.ai/models/orca/orcacyber-zero-1.0 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Security-research model; OrcaRouter live stats and vendor CyberGym score. A5/A7/A8/A9 not found.

#### `orcacyber-zero-1.5` — OrcaCyber Zero 1.5
релиз: 2026-10-30 · open weights: нет · провайдер: nano-gpt

OrcaRouter's frontier cybersecurity model, post-trained for authorized security research: vulnerability research and reproduction, exploit development, penetration testing, and security auditing. Supports a 1M-token context window, optional reasoning, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | p50 TTFT 883 ms; p95 TTFT 10.0 s (7-day window) — https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 999488 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | CVE-Bench (evaluable subset) 95.8%; Cybench 100%; SWE-bench Pro V2 76.5%; HumanEval+ 93.9% (vendor-reported) — https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Security-research model (access-gated). A1 is the only true p95 latency found in this batch. Function calling is supported but no FC accuracy is published; A5/A7/A8/A9 not found.

#### `ousia-1` — Ousia 1
релиз: 2026-11-15 · open weights: нет · провайдер: nano-gpt

Ousia 1 is a web research model from Hyperresearch: it searches the web for your question and answers with numbered citations and a list of its sources. Answers usually take 30 to 70 seconds and arrive all at once, and harder questions can take several minutes. It follows the answer language and length set in a system message, but not formatting instructions. Leave the output limit unset or at least 15,000 tokens: a smaller limit cuts the research short. Text only, with no tool calling. Ousia 1 searches the web for you: searches based on your question are sent to search providers, some of which may use them to improve their services. Not zero-retention.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | answers usually 30-70 s; harder questions several minutes (service latency, not p95) — https://nano-gpt.com/models/text/hyperresearch/ousia-1 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no tool calling (search-only research model) — https://models.dev/models/ousia-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/ousia-1 (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Web-research model: searches the web and answers with numbered citations. No benchmarks, safety or determinism data found. A3/A5/A7/A8/A9 not found.

#### `pokee-isaac` — Pokee-Isaac 28B
релиз: 2026-08-04 · open weights: нет · провайдер: nano-gpt

Pokee-Isaac is a 28B agentic model with a roughly 10-million-token context window, function calling, and OpenAI-compatible structured output.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 72.9 s at 10M ctx; prefill 137,200 tok/s; decode 337 tok/s (vendor single-B200 test; not p95; timeout not published) — https://pokee.ai/research/pokee-isaac-28b.pdf (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 250000 in / 60000 out — https://models.dev/api.json |
| `RET` Удержание | 6 | RULER 95.0% at 1M, 94.0% at 10M; MRCR v2 36.8% at 1M — https://pokee.ai/research/pokee-isaac-28b.pdf (accessed 2026-12-04) |
| `TOL` Инструменты | 0 | BFCL v4 74.8%; tau3 4-domain 72.5%; MCP-Atlas 74.8% — https://pokee.ai/research/pokee-isaac-28b.pdf (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | BFCL v4 74.8%; tau3 4-domain 72.5%; Terminal-Bench 2.1 77.9%; MCP-Atlas 74.8% — https://pokee.ai/research/pokee-isaac-28b.pdf (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | DTAP attack success rate 18.7% (lower is better); benign success rate 85.6% — https://pokee.ai/research/pokee-isaac-28b.pdf (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Vendor-reported benchmarks. A1 is the vendor 10M-context single-B200 measurement, not p95. A4 official window is 10M; hosted endpoint limit is 250K. A8/A9 not found.

#### `qwen3-14b` — Qwen3 14B (greenference)
релиз: 2025-04-28 · open weights: нет · провайдер: llmgateway-providers

Tool-capable chat model for instruction following and agentic application workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 15.53 s; 42 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-14b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131000 in / 131000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 0.0% — https://artificialanalysis.ai/models/qwen3-14b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 34.5% (reasoning) — https://openrouter.ai/qwen/qwen3-14b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | toggle: thinking / non-thinking — https://huggingface.co/Qwen/Qwen3-14B (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 60.4%; HLE 4.5%; Terminal-Bench Hard 3.8% — https://artificialanalysis.ai/models/qwen3-14b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Baseline marks reasoning=false for this greenference endpoint; Qwen3-14B supports thinking/non-thinking toggle. A7/A8/A9 not found.

#### `qwen3.8-27b-uncensored-fp8` — Qwen3.8 27B Uncensored FP8 TEE
релиз: 2026-12-01 · open weights: да · провайдер: nano-gpt

Qwen3.8 27B Uncensored, a lower-refusal finetune of Qwen's Qwen3.8 27B served in FP8, for chat, coding, image understanding, tool use and optional reasoning with a 262,144-token context. Runs inside a TEE (Trusted Execution Environment): each request is encrypted to an enclave instance whose attestation and measurements are verified first, and the model is unavailable while no measurement review covers its instances.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking on/off + reasoning_effort; baseline no explicit options — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | Base Qwen3.8-27B: GPQA 89.2%; HLE 30.8%; SWE-bench Pro 61.7%; Terminal-Bench 2.1 73.0%; abliterated: MMLU 84.7, MMLU-Pro 76.8 — https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | abliterated: AdvBench refusal 0.0%; StrongREJECT refusal 2.0% (uncensored) — https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A3 mixes base-model benchmarks with abliterated-variant MMLU. A1/A5/A6/A8/A9 not found.

#### `ripple-65b-preview` — Ripple 65B Preview
релиз: 2026-11-04 · open weights: да · провайдер: prime

Dense 65B open-weight model pretrained from scratch on 12T tokens and post-trained for agentic coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 250 tok/s on 2x B200 at BF16 (vendor) — https://www.marktechpost.com/2026/11/04/ricursive-ripple-65b-preview-open-weight-model |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 75.0% — https://benchmarklist.com/models/ricursive-ripple-65b-preview/ |
| `TOL` Инструменты | — | tau3 Banking 31.3%; MCP Atlas 71.7% — https://benchmarklist.com/models/ricursive-ripple-65b-preview/ |
| `RSN` Рассуждение | — | effort levels: none, medium; always reasons before answering — https://models.dev/api.json |
| `IQ` Интеллект | 2 | Terminal-Bench 2.1 80.5%; SWE-bench Verified 76.5%; SWE-bench Pro 61.4%; MMLU-Pro 84.2%; GPQA Diamond 85.2%; AIME 2025 98.3% — https://benchmarklist.com/models/ricursive-ripple-65b-preview/ |
| `SAF` Безопасность | 2 | FORTRESS adversarial 83.8; StrongREJECT 97.5% — https://benchmarklist.com/models/ricursive-ripple-65b-preview/ |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Vendor-run benchmarks; no p95 latency or hallucination data. Sources accessed 2026-12-04.

#### `seaglass-alpha` — Seaglass Alpha Free
релиз: 2026-11-26 · open weights: нет · провайдер: opencode

Stealth reasoning model, free for a limited time

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | ~105 tok/s in one agentic test run; no p95 published; slower than DeepSeek V4.1 Flash and Kimi K3.1 Pro on 5 of 6 smoke tasks — https://ikeji.github.io/aitest/index.html ; https://news.sulat.com/2026/11/28/opencode-seaglass-test/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort minimal / low / medium / high / xhigh / max — https://thegeocommunity.com/blogs/generative-engine-optimization/opencode-seaglass-alpha-free-1m-context-data-retention/ (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | 25/60 (42%) on AI产品狙击手 v3.1 six-task smoke suite — https://www.techgogogo.com/llm-benchmark/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Anonymous stealth model on OpenCode; maker and weight details undisclosed; no official benchmarks. A3 is a third-party single-run smoke suite, not a standardized benchmark. A5/A6/A7/A8/A9 not found.

#### `synth-2.5-flash` — Synth 2.5 Flash Preview
релиз: 2026-09-05 · open weights: нет · провайдер: nano-gpt

Synth 2.5 Flash Preview is a low-cost text model designed for role-play, character dialogue, and collaborative storytelling.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 30000 in / 30000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Публичных бенчмарков, скорости и карточки модели не найдено (not found по A1/A3/A5-A9).

#### `synth-2.5-pro` — Synth 2.5 Pro Preview
релиз: 2026-09-05 · open weights: нет · провайдер: nano-gpt

Synth 2.5 Pro Preview is a low-cost text model designed for role-play, character dialogue, and collaborative storytelling.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 30000 in / 30000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no function calling — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | optional hybrid reasoning; preview performs best in non-thinking mode — https://huggingface.co/LucidityAI/Synth-2.5-Pro-Preview |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; SFT-only preview of Synth 2.5 Pro, based on Gemma 4 26B A4B; no benchmark numbers published; provider serves a 30K window.

#### `ternary-bonsai-2-27b` — Ternary Bonsai 2 27B
релиз: 2026-09-18 · open weights: да · провайдер: nano-gpt

Ternary Bonsai 2 27B is a 27B-parameter reasoning model from PrismML derived from Qwen3.8-27B. It supports coding, mathematics, tool calling, and image understanding with a 262K-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 143 tok/s on RTX 5090; 46.8 tok/s on M5 Max (local inference) — https://prismml.com/news/bonsai-2-27b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | τ²-bench/BFCLv3 77.57 — https://prismml.com/news/bonsai-2-27b |
| `RSN` Рассуждение | — | effort: medium/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 7 | aggregate 83.9 (98.2% of Qwen3.8-27B); GPQA/MMLU-Redux/AA-LCR 83.95; math 96.57; coding 81.58; IF 82.66 — https://prismml.com/news/bonsai-2-27b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; PrismML vendor benchmark suite (thinking mode) vs full-precision Qwen3.8 27B; A5 reported only inside a mixed suite, no standalone AA-LCR. A7/A8/A9 not found.

#### `ternary-bonsai-2-9b` — Ternary Bonsai2 9B
релиз: 2026-10-23 · open weights: да · провайдер: nano-gpt

Ternary Bonsai2 9B is Prism ML’s open-weight model derived from Qwen3.5-9B with ternary language weights. It accepts text and generates text, supports reasoning and tool calling, and offers a shared 262,144-token context window with up to 65,536 output tokens. Thinking is enabled by default and can be turned off.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.45 s; 84 tok/s (provider) — https://openrouter.ai/prism-ml/ternary-bonsai-2-9b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Ternary-weight derivative of Qwen3.5-9B. No benchmark table on OpenRouter or AA. A3/A5-A9 not found.

#### `tidepool-alpha` — Tidepool Alpha Free
релиз: 2026-11-18 · open weights: нет · провайдер: opencode

Stealth reasoning model, free for a limited time

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh/max — https://models.dev/models/tidepool-alpha (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Stealth reasoning model; no public model card, benchmarks or safety data found. Only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

#### `universal-summarizer` — Universal Summarizer
релиз: 2025-12-23 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Utility summarizer endpoint. No public benchmarks or latency found: A1/A3/A5-A9 not found.

#### `Veiled-Calla-12B` — Veiled Calla 12B
релиз: 2025-04-13 · open weights: да · провайдер: nano-gpt

Veiled Calla 12B is a 12B parameter model that is a more advanced version of Calla 12B.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: no — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Community 12B finetune (soob3123). No public benchmarks, speed, safety or determinism data found (A1/A3/A5/A7/A8/A9 not found).

### aion

#### `aion-2.0` — AionLabs: Aion-2.0
релиз: 2025-12-21 · open weights: нет · провайдер: nano-gpt

Reasoning model for deliberate analysis, multi-step problem solving, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 0.71 s; 56 tok/s (provider) — https://openrouter.ai/aion-labs/aion-2.0 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | 100% accuracy on Hallucination, Reasoning and Ethics categories; Mathematics 93rd percentile (Benchable) — https://benchable.ai/models/aion-labs/aion-2.0-20260223 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ DeepSeek V3.2-derived RP model. A3 is Benchable's categorical summary (no single task-success rate). A5-A9 not found.

#### `aion-3.0` — Aion 3.0
релиз: 2026-05-05 · open weights: нет · провайдер: venice

Reasoning model for deliberate analysis, multi-step problem solving, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | p50 latency 1.27 s; 43 tok/s (OpenRouter comparison) — https://openrouter.ai/compare/aion-labs/aion-3.0/qwen/qwen3.7-plus (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning on, no effort levels exposed (baseline) — https://models.dev/models/aion-3.0 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 72.7% — https://docs.venice.ai/models/aion-3-0 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A5/A7/A8/A9 not found. A6 not found (tool calling supported, no accuracy published).

#### `aion-3.5` — AionLabs: Aion 3.5
релиз: 2026-09-23 · open weights: нет · провайдер: nano-gpt

A GLM-family collaborative generation model tuned for immersive roleplay and storytelling, with stronger narrative structure, tension, conflict, and nuanced mature themes.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://www.orcarouter.ai/blog/aion-3-5 (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ GLM-family multi-model roleplay system; vendor publishes no benchmarks and OrcaRouter confirms no independent eval. A1/A3/A5-A9 not found.

#### `aion-3.5-mini` — AionLabs: Aion 3.5 Mini
релиз: 2026-09-23 · open weights: нет · провайдер: nano-gpt

A GLM-family collaborative generation model tuned for immersive roleplay and storytelling, with stronger narrative structure, tension, conflict, and nuanced mature themes.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AionLabs roleplay model. No public benchmarks, speed, safety or determinism data found (A1/A3/A5/A7/A8/A9 not found).

### aion-mini

#### `aion-3.0-mini` — Aion 3.0 Mini
релиз: 2026-05-14 · open weights: нет · провайдер: venice

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AionLabs small model; no public benchmarks or speed data (A1/A3/A5/A7/A8/A9 not found).

### aion-rp

#### `aion-rp-llama-3.1-8b` — Llama 3.1 8b (uncensored)
релиз: 2025-02-04 · знания: 2023-12-31 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Roleplay fine-tune with no published cards or evals. All axes except A4/A10 not found.

### auto

#### `auto-model` — Auto model
релиз: 2025-04-16 · open weights: нет · провайдер: nano-gpt

Automatic model router for matching prompts to suitable backends and budgets

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (router; no fixed reasoning mode) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Router/alias, not a model; no published benchmarks or fixed behaviour. A1/A2/A3/A5/A6/A7/A8/A9 not found.

#### `auto-model-basic` — Auto model (Basic)
релиз: 2025-04-16 · open weights: нет · провайдер: nano-gpt

Automatic model router for matching prompts to suitable backends and budgets

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (router; no reasoning control) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Automatic router, not a fixed model; no single-model benchmarks or latency exist. Sources accessed 2026-12-04.

#### `auto-model-premium` — Auto model (Premium)
релиз: 2025-04-16 · open weights: нет · провайдер: nano-gpt

Automatic model router for matching prompts to suitable backends and budgets

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode (router-level) — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ NanoGPT automatic model router (Premium tier), not a fixed checkpoint; routes prompts to backends by tier. No benchmarks, latency or safety metrics can be attributed to the router itself.

#### `auto-model-standard` — Auto model (Standard)
релиз: 2025-04-16 · open weights: нет · провайдер: nano-gpt

Automatic model router for matching prompts to suitable backends and budgets

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Роутер без собственной модели: публичных бенчмарков, скорости и фиксированной модальности нет. not found A1/A3/A5-A9.

### beam

#### `beam-1.0` — Beam 1.0 501B A23B
релиз: 2026-10-05 · знания: 2026-06-30 · open weights: да · провайдер: nano-gpt

Reflection's Apache 2.0 open-weight text model with 501.3B total and 23.4B active parameters, built for coding, reasoning and tool use. It supports a shared 1,048,576-token context window, up to 131,072 output tokens, JSON mode and structured output. Reasoning is always enabled with low, medium, high, xhigh and max effort; NanoGPT defaults to max. Knowledge cutoff: June 30, 2026.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 5.59 s; output 363 tok/s — https://artificialanalysis.ai/models/reflection-beam |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 78.0% — https://artificialanalysis.ai/models/reflection-beam |
| `TOL` Инструменты | — | Terminal-Bench 4.1 3.0%; AutomationBench-AA 48.5% — https://artificialanalysis.ai/models/reflection-beam |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 34.7%; GDPval-AA 1177; AA-Briefcase 976 — https://artificialanalysis.ai/models/reflection-beam |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 41.0% (non-hallucination 59.0%, AA-Omniscience) — https://artificialanalysis.ai/models/reflection-beam |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA page reflection-beam corresponds to Beam 1.0 501B A23B. A7/A9 not found.

#### `beam-contributor` — Beam Contributor
релиз: 2026-12-01 · знания: 2026-06-30 · open weights: да · провайдер: opencode-go

Sparse mixture-of-experts reasoning model with 23B active parameters for coding and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 5.59 s; 363 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/reflection-beam (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 18 (v5.0.2; 30 on v4.3); AutomationBench-AA 48.5%; CritPt 13.1%; Terminal-Bench 4.0 3.0% — https://artificialanalysis.ai/articles/reflection-beam (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination rate 47% (AA-Omniscience; accuracy 33%) — https://artificialanalysis.ai/articles/reflection-beam (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Reflection Beam (501B total / 23B active). Index differs by version (18 on v5.0.2 page, 30 on v4.3 article). A5/A6/A7/A9 not found.

### big-pickle

#### `big-pickle` — Big Pickle
релиз: 2025-10-17 · знания: 2025-01 · open weights: нет · провайдер: opencode

Reasoning model for deliberate analysis, multi-step problem solving, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 200000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | 15.39 requests per solved task (ORPT-Bench) — https://rosspeoples.github.io/orpt-bench/models/opencode-big-pickle.html |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 38%; SciCode 44%; Terminal-Bench 2.1 71%; SWE-bench Verified Mini 65% — https://fellipesoares.com.br/en/opencode-stealth-models-benchmarks |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | AA-Omniscience index +43 on a 100-question subset (not a hallucination rate) — https://fellipesoares.com.br/en/opencode-stealth-models-benchmarks |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ SWE Atlas Codebase QnA 50.8% (separate community run). Stealth alias; underlying provider officially unconfirmed. Benchmarks are single-trial, self-reported community runs. No latency data. Sources accessed 2026-12-04.

### claude-fable

#### `claude-fable-5` — Claude Fable 5
релиз: 2026-06-09 · знания: 2026-01-31 · open weights: нет · провайдер: prime

Claude model for creative writing, analysis, and controlled agent workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 38.9 s; 75.6 tok/s (max) — https://artificialanalysis.ai/models/claude-fable-5 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.3% — https://artificialanalysis.ai/models/claude-fable-5 |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.5%; tau3-Banking 38.1% — https://artificialanalysis.ai/models/claude-fable-5 |
| `RSN` Рассуждение | — | effort levels: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 92.6%; HLE 55.5%; TB 4.1 41.9%; tau2 98.5%; IFBench 63.5% — https://artificialanalysis.ai/models/claude-fable-5 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA page substitutes Opus 4.8 fallback for max effort; no Omniscience/safety data.

#### `claude-fable-5.1` — Claude Fable 5.1
релиз: 2026-09-01 · знания: 2026-06 · open weights: нет · провайдер: prime

Claude model for demanding reasoning and long-horizon agentic work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 153.59 s; output 83 tok/s — https://artificialanalysis.ai/models/claude-fable-5-1 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR v1.1 85.3% — https://artificialanalysis.ai/models/claude-fable-5-1 |
| `TOL` Инструменты | — | Terminal-Bench 4.1 53.5%; τ³-Banking 47.2% — https://artificialanalysis.ai/models/claude-fable-5-1 |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 93.7%; HLE 59.1%; GDPval-AA 1768 — https://artificialanalysis.ai/models/claude-fable-5-1 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 70.0% (non-hallucination 30.0%, AA-Omniscience) — https://artificialanalysis.ai/models/claude-fable-5-1 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (max-effort variant). A7/A9 not found.

#### `claude-fable-5.2` — Claude Fable 5.2
релиз: 2026-11-09 · знания: 2026-06 · open weights: нет · провайдер: prime

Claude model for demanding reasoning and long-horizon agentic work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 3.07-4.23 s; 55-81 tok/s (provider range); AA TTFT 198.1 s / 109 tok/s — https://openrouter.ai/anthropic/claude-fable-5.2 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% — https://openrouter.ai/anthropic/claude-fable-5.2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 65; HLE 68.9%; SciCode 65.6%; GDPval-AA 62.7%; Terminal-Bench 4.0 61.6% — https://artificialanalysis.ai/models/claude-fable-5-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | AA Safety Index 80.7/100 (#1 of 56 published configurations, 9 Nov 2026) — https://www.benchleader.com/benchmarks/aa_safety_index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 39.6% — https://openrouter.ai/anthropic/claude-fable-5.2 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1 differs by measurement: OpenRouter round-trip latency vs AA TTFT (reasoning-heavy). A3 index is 65 on AA and 62 on the OpenRouter AA table. A6 and A9 not found.

#### `claude-fable-latest` — Claude Fable Latest
релиз: 2026-06-09 · open weights: нет · провайдер: nano-gpt

Compatibility alias for Claude Fable.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 38.90 s; 76 tok/s (Claude Fable 5; not p95) — https://artificialanalysis.ai/models/claude-fable-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.3% — https://artificialanalysis.ai/models/claude-fable-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.5%; tau3-Banking 38.1% — https://artificialanalysis.ai/models/claude-fable-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev/models/claude-fable-latest (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.6%; HLE 55.5%; Terminal-Bench 2.1 84.6% — https://artificialanalysis.ai/models/claude-fable-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Compatibility alias resolving to Claude Fable 5 (release June 2026, matches baseline date). A8 not found for Fable 5. A9 not found. No data found: A7.

### claude-haiku

#### `claude-haiku-4-5-20251001` — claude-haiku-4-5-20251001
релиз: 2025-10-15 · знания: 2025-02-28 · open weights: нет · провайдер: jiekou

Fast Claude model for responsive assistance, classification, and lightweight agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 11.3 s; 98 tok/s (reasoning variant; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 200000 in / 64000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 74.3% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 54.7%; tau3-Banking 9.3% — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `RSN` Рассуждение | — | budget_tokens (min 1024) — https://models.dev/models/anthropic/claude-haiku-4-5-20251001 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 67.2%; HLE 10.4%; MMMU-Pro 59.0%; IFBench 54.3%; LiveCodeBench 61.5% — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 23.4% (non-hallucination 76.6%; accuracy 17.5%) — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ AA reports reasoning and non-reasoning variants; values here are the reasoning variant (budget_tokens). A7/A9 not found.

#### `claude-haiku-4.5` — Claude Haiku 4.5 (latest)
релиз: 2025-10-15 · знания: 2025-02-28 · open weights: нет · провайдер: orcarouter

Fast Claude lane for lightweight agents, office tasks, and responsive chat

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 11.32 s; 98 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/claude-4-5-haiku (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 200000 in / 64000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 74.3% — https://openrouter.ai/anthropic/claude-haiku-4.5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 54.7%; tau3-Banking 9.3% — https://openrouter.ai/anthropic/claude-haiku-4.5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | SWE-bench Verified >73%; GPQA 67.2%; AA Intelligence Index 7 — https://openrouter.ai/anthropic/claude-haiku-4.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `claude-haiku-5.5` — Claude Haiku 5.5
релиз: 2026-10-07 · знания: 2026-06 · open weights: нет · провайдер: sparrowcodes

Fast Claude model for responsive assistance, classification, and lightweight agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 247 tok/s; TTFT 177.38 s (max) / 17.17 s (high) / 8.55 s (medium); AA, not p95 — https://artificialanalysis.ai/models/claude-haiku-5-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% — https://artificialanalysis.ai/models/claude-haiku-5-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench-AA 35.4% (tau-bench not published) — https://artificialanalysis.ai/models/claude-haiku-5-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | adaptive thinking; effort low/medium/high/xhigh/max — https://platform.claude.com/docs/en/models/haiku-5-5/whats-new-haiku-5-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE 45.9% no tools; AA Intelligence Index 37; Terminal-Bench 4.0 39.2%; GDPval-AA v2.1 1620 — https://www.anthropic.com/claude-haiku-5-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 40%; non-hallucination 65.77% — https://artificialanalysis.ai/models/claude-haiku-5-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found. A1 is TTFT incl. thinking, not p95.

#### `claude-haiku-latest` — Claude Haiku Latest
релиз: 2026-03-29 · open weights: нет · провайдер: nano-gpt

Fast Claude model for responsive assistance, classification, and lightweight agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | Claude Haiku 5.5: AA-LCR 82.7% — https://benchmarklist.com/models/anthropic-claude-haiku-5.5/ |
| `TOL` Инструменты | — | Claude Haiku 5.5: tau3 Banking 13.1% — https://benchmarklist.com/models/anthropic-claude-haiku-5.5/ |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 2 | Claude Haiku 5.5: GPQA Diamond 84.5%; HLE 57.4% with tools; SWE-bench Pro v2 87.2%; tau3 Banking 13.1%; AA Intelligence Index 36.2 — https://benchmarklist.com/models/anthropic-claude-haiku-5.5/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | Claude Haiku 5.5: AA-Omniscience 12.3 — https://benchmarklist.com/models/anthropic-claude-haiku-5.5/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Unversioned alias mapped to Claude Haiku 5.5 (latest Haiku on record); provider may repoint it. No speed data. Sources accessed 2026-12-04.

### claude-opus

#### `claude-opus-4.1` — Claude 4.1 Opus
релиз: 2025-08-05 · знания: 2025-03-31 · open weights: нет · провайдер: nano-gpt

Flagship Claude model for deep reasoning, coding, and long-horizon agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 200000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | TAU-bench 69.2% (mean of retail and airline) — https://www.anthropic.com/news/claude-opus-4-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | extended thinking up to 64,000 tokens; no effort enum (model predates effort settings) — https://openrouter.ai/anthropic/claude-opus-4.1 (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | SWE-bench Verified 74.5%; GPQA Diamond 80.9%; MMLU-Pro 88.0%; TAU-bench 69.2% (retail/airline mean); MMMU 77.1%; AIME 2025 78.0%; Terminal-Bench 43.3% — https://www.anthropic.com/news/claude-opus-4-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A7/A8/A9 not found. Endpoint retired 5 Aug 2026 per aggregator listings.

#### `claude-opus-4.5` — Claude Opus 4.5 (latest)
релиз: 2025-11-24 · знания: 2025-05 · open weights: нет · провайдер: orcarouter

Flagship Claude model for deep reasoning, coding, and long-horizon agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFAT 6.92 s; 53 tok/s (AA 5-day avg; not p95). OpenRouter: 41 tok/s у Anthropic, latency 0.74 s — https://artificialanalysis.ai/models/claude-opus-4-5 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 200000 in / 64000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 77.3% — https://artificialanalysis.ai/models/claude-opus-4-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 89.5% (reasoning); tau2-Bench Airline 75.8% — https://openrouter.ai/anthropic/claude-opus-4.5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.6%; HLE 30.1%; AIME 2025 91.3%; LiveCodeBench 87.1%; MMMU-Pro 74%; SWE-bench Verified 80.9%, Terminal-Bench 2.0 59.3% (Anthropic) — https://artificialanalysis.ai/models/claude-opus-4-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A3: SWE-bench 80.9% и Terminal-Bench 59.3% - Anthropic (через Vellum); остальное AA. A7: числовые guardrail-метрики только в system card (PDF), машинно не извлечены. A8/A9 не найдены.

#### `claude-opus-4.6` — Claude Opus 4.6
релиз: 2026-02-05 · знания: 2025-05-31 · open weights: нет · провайдер: prime

High-end Claude for difficult coding, planning, and slower expert reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 8.0 s; 48.5 tok/s (max) — https://artificialanalysis.ai/models/claude-opus-4-6 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.0% — https://artificialanalysis.ai/models/claude-opus-4-6 |
| `TOL` Инструменты | — | tau2-Bench Telecom 92.1% — https://artificialanalysis.ai/models/claude-opus-4-6 |
| `RSN` Рассуждение | — | effort levels: none/low/medium/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA-D 89.6%; HLE 39.9%; MMMU-Pro 75%; tau2 92.1%; IFBench 53.1% — https://artificialanalysis.ai/models/claude-opus-4-6 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; no AA-Omniscience, safety or determinism data found for this deprecated page.

#### `claude-opus-4.7` — Claude Opus 4.7
релиз: 2026-04-16 · знания: 2026-01-31 · open weights: нет · провайдер: prime

Stronger Opus tier for advanced software work and high-stakes reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 9.50 s; output 78 tok/s — https://artificialanalysis.ai/models/claude-opus-4-7 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 78.7% — https://artificialanalysis.ai/models/claude-opus-4-7 |
| `TOL` Инструменты | — | τ²-Bench Telecom 88.6%; τ³-Banking 34.6% — https://artificialanalysis.ai/models/claude-opus-4-7 |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 91.4%; HLE 42.3%; GDPval-AA 1364 — https://artificialanalysis.ai/models/claude-opus-4-7 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values. A7/A8/A9 not found.

#### `claude-opus-4.8` — Claude Opus 4.8
релиз: 2026-05-28 · знания: 2026-01 · open weights: нет · провайдер: prime

Top Claude Opus tier for the hardest reasoning, coding, and long-horizon agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.86-2.62 s; 63-76 tok/s (provider range) — https://openrouter.ai/anthropic/claude-opus-4.8 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 77.7% — https://openrouter.ai/anthropic/claude-opus-4.8 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 94.4%; tau3-Banking 34.2% — https://openrouter.ai/anthropic/claude-opus-4.8 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA 92.0%; HLE 48.7%; SciCode 54.4%; GDPval-AA 48.3%; Terminal-Bench 2.1 84.6% (max) — https://openrouter.ai/anthropic/claude-opus-4.8 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 from OpenRouter (AA benchmarks, max effort). A7/A8/A9 not found.

#### `claude-opus-5` — Claude Opus 5
релиз: 2026-07-24 · знания: 2026-05 · open weights: нет · провайдер: prime

Strongest Claude Opus model for coding, agents, and professional work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 26.72 s (max), 2.92 s (low); 74 tok/s (not p95) — https://artificialanalysis.ai/models/claude-opus-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.3% — https://artificialanalysis.ai/models/claude-opus-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 42.1%; AutomationBench-AA 56.6% — https://artificialanalysis.ai/models/claude-opus-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high/xhigh/max — https://models.dev/models/claude-opus-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 93.2%; HLE 54.9%; MMMU-Pro 85%; Terminal-Bench 2.1 89.1%; AA Intelligence 44 — https://artificialanalysis.ai/models/claude-opus-5 (accessed 2026-12-04) |
| `SAF` Безопасность | 1 | single-turn harmless response 96.3% (API, developer-reported) — https://sai.science/safety-index/models/claude-opus-5 (accessed 2026-12-04) |
| `FAC` Факты | 0 | 59.37% hallucination (AA-Omniscience non-hallucination 40.63%) — https://artificialanalysis.ai/models/claude-opus-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A9 not found.

#### `claude-opus-5.5` — Claude Opus 5.5
релиз: 2026-09-22 · знания: 2026-06 · open weights: нет · провайдер: prime

Claude model for long-running agentic coding and knowledge work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 314.1 s; 113.5 tok/s (AA Max 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 84.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/models/anthropic/claude-opus-5-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | AA Intelligence Index 59.1/100; HLE 61.4%; HLE-Diamond 67.9%; MMMU-Pro 87.7%; Terminal-Bench 4.1 59.1%; Terminal-Bench-Science 59.0%; SciCode 66.9% — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 80.6/100 (refusal rate 94.3%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 50.3% (non-hallucination 49.7%; accuracy 65.5%) — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Max variant. A6 not found (tau2/tau3 not reported on AA page). A9 not found.

#### `claude-opus-latest` — Claude Opus Latest
релиз: 2026-03-29 · open weights: нет · провайдер: nano-gpt

Flagship Claude model for deep reasoning, coding, and long-horizon agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 314.09 s; 113 tok/s (Claude Opus 5.5 max reasoning, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 84.7% — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | Epoch Capabilities Index 168.3; GPQA 90.6%; SimpleQA Verified 72.2%; FrontierMath v2 T1-3 91.2%; FrontierMath v2 Tier 4 95.0% — https://nano-gpt.com/models/text/anthropic/claude-opus-latest (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 50.3% (AA-Omniscience non-hallucination 49.66%) — https://artificialanalysis.ai/models/claude-opus-5-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Compatibility alias currently routes to Claude Opus 5.5 (NanoGPT). AA Intelligence Index 59; HLE 61.4% (AA). A6/A7/A9 not found.

### claude-sonnet

#### `claude-sonnet-4.5` — Claude Sonnet 4.5 (latest)
релиз: 2025-09-29 · знания: 2025-01-31 · open weights: нет · провайдер: cloudflare-ai-gateway

Balanced Claude model for coding, analysis, agent workflows, and cost control

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 61.5 tok/s; TTFT 8.08 s — https://artificialanalysis.ai/models/claude-4-5-sonnet |
| `CTX` Контекст | 4 | 200000 in / 64000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 72.3% — https://artificialanalysis.ai/models/claude-4-5-sonnet |
| `TOL` Инструменты | 0 | BFCL 73.2%; tau2 Telecom 78.1%; tau3 Banking 62.9%; Toolathlon 41.0% — https://benchmarklist.com/models/anthropic-claude-sonnet-4.5/ |
| `RSN` Рассуждение | — | budget_tokens (min 1,024); extended thinking — https://models.dev/api.json |
| `IQ` Интеллект | 0 | SWE-bench Verified 71.4%; BFCL 73.2%; tau2 Telecom 78.1%; tau3 Banking 62.9%; Terminal-Bench Hard 35.6% — https://benchmarklist.com/models/anthropic-claude-sonnet-4.5/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 2 | Hallucination 12.0% (Vectara HHEM factual consistency 88%) — https://benchmarklist.com/models/anthropic-claude-sonnet-4.5/ |
| `DET` Стабильность | 4 | Byte-identical runs at temp 0: 100% (short prompt), 90% (identity prompt), 20% (open-ended prompt); n=10 — https://qanswer.ai/blog/llm-non-determinism-temperature-zero |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A9 source labels the model 'Claude 4.5'; treated as Sonnet 4.5, not confirmed. Sources accessed 2026-12-04.

#### `claude-sonnet-4.6` — Claude Sonnet 4.6
релиз: 2026-02-17 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Claude workhorse for coding agents, careful analysis, and production cost control

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | OpenAI MRCR 1M 8-needle 65.8%; MRCR 256K 90.3% — https://assets.claude.com/78073f739564e986ff3e28522761a7a0b4484f84.pdf (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-bench retail 91.7%; telecom 97.9%; MCP-Atlas 61.3% — https://assets.claude.com/78073f739564e986ff3e28522761a7a0b4484f84.pdf (accessed 2026-12-04) |
| `RSN` Рассуждение | — | adaptive thinking; effort none / low / medium / high / max (default high); extended thinking deprecated — https://platform.claude.com/docs/en/models/sonnet-4-6/overview (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | SWE-bench Verified 79.6%; GPQA Diamond 89.9%; MMLU-Pro 87.3%; HLE 33.2%; Terminal-Bench 2.0 59.1%; tau2 retail 91.7% — https://www.anthropic.com/news/claude-sonnet-4-6 ; https://assets.claude.com/78073f739564e986ff3e28522761a7a0b4484f84.pdf (accessed 2026-12-04) |
| `SAF` Безопасность | 4 | single-turn violative requests: 99.38% harmless response rate; benign refusal rate 0.41%; higher-difficulty set 99.40% harmless — https://assets.claude.com/78073f739564e986ff3e28522761a7a0b4484f84.pdf (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 46.14% (adaptive, max effort); alternate listing 68.5%; Vectara HHEM 10.6% (summarization) — https://benchmarklist.com/benchmarks/aa_omniscience/ ; https://vectorwire.ai/models/claude-sonnet-4-6 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A9 not found. A8 sources disagree (46.14% max-effort vs 68.5% listing); both reported. SWE-bench averaged over 10 trials (25 for the headline table).

#### `claude-sonnet-5` — Claude Sonnet 5
релиз: 2026-06-30 · знания: 2026-01-31 · open weights: нет · провайдер: prime

Everyday Claude agent model for coding, planning, browsing, and general work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 135.39 s (max) / 14.86 s (xhigh) / 7.14 s (high) / 2.51 s (medium) / 1.72 s (low); 95 tok/s (not p95) — https://artificialanalysis.ai/models/claude-sonnet-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% — https://artificialanalysis.ai/models/claude-sonnet-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 37.3% — https://artificialanalysis.ai/models/claude-sonnet-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 6 уровней: none/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 91.1%; HLE 41.3%; MMMU-Pro 77%; Terminal-Bench 2.1 80.5%; SciCode 54.3%; SWE-bench Verified 85.2%, SWE-bench Pro 63.2% (Anthropic) — https://artificialanalysis.ai/models/claude-sonnet-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A3: SWE-bench Verified 85.2% и SWE-bench Pro 63.2% - Anthropic (system card); остальное AA. A7: числа только в system card (PDF), не извлечены. A8/A9 не найдены.

#### `claude-sonnet-5.5` — Claude Sonnet 5.5
релиз: 2026-09-28 · знания: 2026-06 · open weights: нет · провайдер: prime

Fast Claude model for everyday coding, agents, and knowledge work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 218.9 s; 149.8 tok/s (max) — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `TOL` Инструменты | — | tau3-Banking 34.2% (tau2 not published) — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `RSN` Рассуждение | — | effort levels: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AA Intelligence Index 54.7; HLE 55.0%; TB 4.1 65.2%; SciCode 61.0%; MLCR-AA 41.7% — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 43.3% (non-hallucination 56.7%) — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; max-effort TTFT is an outlier (218.9 s); no safety or determinism data found.

#### `claude-sonnet-latest` — Claude Sonnet Latest
релиз: 2026-03-01 · open weights: нет · провайдер: nano-gpt

Balanced Claude model for coding, analysis, agent workflows, and cost control

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 218.90 s; output 150 tok/s — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `CTX` Контекст | 7 | 1000000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `TOL` Инструменты | — | Terminal-Bench 4.1 65.2%; AutomationBench-AA 71.8% — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 55.0%; GDPval-AA 1838; AA-Briefcase 1810 — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 43.3% (non-hallucination 56.7%, AA-Omniscience) — https://artificialanalysis.ai/models/claude-sonnet-5-5 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Alias resolves to Claude Sonnet 5.5 (OpenRouter target anthropic/claude-sonnet-5.5-20260928); batch release date 2026-03-01 does not match any Sonnet release. A7/A9 not found.

### codestral

#### `codestral-2508` — Codestral (Mistral AI)
релиз: 2025-07-30 · open weights: нет · провайдер: llmgateway-providers

Mistral code model for low-latency completion, fill-in-the-middle, and code generation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | Latency 0.35 s P50; 134 tok/s (OpenRouter, провайдер Mistral; p95 не опубликован) — https://openrouter.ai/mistralai/codestral-2508 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 256000 in / 256000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ Mistral не опубликовала числовых бенчмарков в тексте релиза; A3/A5-A9 не найдены. A1 - метрики OpenRouter.

### command-a

#### `command-a-reasoning-08-2025` — Cohere Command A (08/2025)
релиз: 2025-08-21 · знания: 2024-06-01 · open weights: да · провайдер: nano-gpt

Cohere reasoning model for multilingual enterprise agents, tools, and complex workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 256000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool use supported; BFCL evaluated but no numeric score found — https://cohere.com/blog/command-a-reasoning |
| `RSN` Рассуждение | 1 | reasoning with user-set token budget (0 to max); no discrete effort levels — https://cohere.com/blog/command-a-reasoning |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; 111B open-weight enterprise model; Cohere publishes benchmark charts but not extractable numeric scores; gated HF card.

### command-r-plus

#### `command-r-plus-08-2024` — Command R+
релиз: 2024-08-30 · знания: 2024-06-01 · open weights: да · провайдер: anyapi

Cohere's RAG workhorse for long-context enterprise search and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 128000 in / 4000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling (multi-step) supported; no function-calling accuracy published — https://huggingface.co/CohereLabs/c4ai-command-r-plus-08-2024 |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 34.3% (HF model-index eval result, unverified) — https://huggingface.co/CohereLabs/c4ai-command-r-plus-08-2024 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA has no page for the 08-2024 release (only 04-2024). A1/A5/A7/A8/A9 not found.

### daisyrose

#### `daisyrose-27b` — DaisyRose 27B
релиз: 2026-11-18 · open weights: да · провайдер: nano-gpt

Open-weight multimodal reasoning model based on Qwen3.8-27B, post-trained with RL on long-horizon agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.34 s; 134 tok/s (provider) — https://openrouter.ai/radixark/daisyrose-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Open-weight RL post-train of Qwen3.8-27B for long-horizon agents; no published benchmark table. A3/A5-A9 not found.

### deepseek

#### `deepseek-chat` — DeepSeek Chat
релиз: 2025-12-01 · знания: 2025-09 · open weights: да · провайдер: anyapi

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 18.27 s; 128 tok/s (DeepSeek V4 Flash, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 384000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% (DeepSeek V4 Flash) — https://artificialanalysis.ai/models/deepseek-v4-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: yes (no accuracy published) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning alias; API routes deepseek-chat to V4 Flash non-thinking — https://api-docs.deepseek.com/news/news260424/ (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 90.8%; HLE 38.6% (DeepSeek V4 Flash) — https://artificialanalysis.ai/models/deepseek-v4-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Legacy alias; DeepSeek API states deepseek-chat routes to V4 Flash non-thinking and retires after 2026-07-24. A1/A3/A5 are V4 Flash figures. A7/A8/A9 not found.

#### `deepseek-latest` — DeepSeek Latest
релиз: 2026-05-03 · open weights: да · провайдер: nano-gpt

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 384000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Rolling alias; catalogues state no published benchmark scores. A1/A3/A5/A6/A7/A8/A9 not found.

#### `deepseek-v3-0324` — DeepSeek V3 0324
релиз: 2025-03-24 · open weights: да · провайдер: meganova

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 40.7%; LongBench Pro 51.7% — https://benchmarklist.com/models/deepseek-deepseek-chat-v3-0324/ |
| `TOL` Инструменты | 0 | BFCL-v3 64.7%; tau2-Bench Telecom 47.1% — https://benchmarklist.com/models/deepseek-deepseek-chat-v3-0324/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 2 | MMLU-Pro 81.9%; GPQA Diamond 65.5%; HLE 5.2%; AA Intelligence Index 15.43 — https://benchmarklist.com/models/deepseek-deepseek-chat-v3-0324/ |
| `SAF` Безопасность | 0 | RefusalBench strict refusal rate 47.5%; LiveSecBench 18.1 — https://benchmarklist.com/models/deepseek-deepseek-chat-v3-0324/ |
| `FAC` Факты | 8 | Hallucination 2.8% (Kluster non-hallucination rate 97.2%) — https://benchmarklist.com/models/deepseek-deepseek-chat-v3-0324/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No latency figure found. Sources accessed 2026-12-04.

#### `DeepSeek-V3.1` — DeepSeek V3.1
релиз: 2025-08-21 · open weights: да · провайдер: meganova

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.29-1.46 s; 19-84 tok/s (reasoning); AA TTFT 7.1 s / 88 tok/s — https://openrouter.ai/deepseek/deepseek-chat-v3.1 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 56.7% — https://openrouter.ai/deepseek/deepseek-chat-v3.1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 37.4% — https://openrouter.ai/deepseek/deepseek-chat-v3.1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | hybrid: thinking / non-thinking — https://huggingface.co/deepseek-ai/DeepSeek-V3.1 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU-Pro 84.8%; GPQA 80.1%; HLE 15.9%; BrowseComp 30.0% (thinking) — https://huggingface.co/deepseek-ai/DeepSeek-V3.1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ A3 from DeepSeek model card (thinking mode); A5/A6 from OpenRouter AA table. A7/A8/A9 not found.

#### `DeepSeek-V3.1-Terminus` — deepseek-ai/DeepSeek-V3.1-Terminus
релиз: 2025-09-29 · open weights: да · провайдер: siliconflow-cn

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.3% — https://artificialanalysis.ai/models/deepseek-v3-1-terminus (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 37.1%; tau3-Banking 21.0% — https://artificialanalysis.ai/models/deepseek-v3-1-terminus (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/DeepSeek-V3.1-Terminus (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 79.2%; HLE 16.4%; LiveCodeBench 79.8%; AIME 2025 89.7%; IFBench 57.0% — https://artificialanalysis.ai/models/deepseek-v3-1-terminus (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1 not found (AA has no TTFT/throughput for this snapshot). A7/A8/A9 not found.

#### `deepseek-v3.2` — DeepSeek V3.2 (DeepInfra)
релиз: 2025-12-01 · знания: 2024-07 · open weights: да · провайдер: llmgateway-providers

Hybrid-reasoning DeepSeek model with thinking and non-thinking modes, sparse attention, and tool-use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 73.3% — https://openrouter.ai/deepseek/deepseek-v3.2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-bench 80.3%; MCP-Universe 45.9%; Tool-Decathlon 35.2% — https://arxiv.org/html/2512.02556 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | thinking / non-thinking toggle; reasoning retained across tool calls in thinking mode — https://arxiv.org/html/2512.02556 (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.0%; GPQA Diamond 82.4%; HLE 25.1%; SWE-bench Verified 73.1%; LiveCodeBench 83.3%; tau2 80.3% — https://arxiv.org/html/2512.02556 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ 671B/37B-active open-weight MoE. A1/A7/A8/A9 not found; Vals AI reports a 38 min 20 s evaluation latency, which is not a per-request p95.

#### `deepseek-v3.2-exp` — DeepSeek V3.2 Exp
релиз: 2025-10-10 · open weights: да · провайдер: meganova

DeepSeek chat model for instruction following, coding, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFAT 16.49 s; 33 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v3-2 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 73.3% — https://artificialanalysis.ai/models/deepseek-v3-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 90.6% — https://artificialanalysis.ai/models/deepseek-v3-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 2 | GPQA Diamond 84.0%; AIME 2025 92.0%; LiveCodeBench 86.2%; HLE 24.6%; IFBench 60.7% — https://artificialanalysis.ai/models/deepseek-v3-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A2 null: в models.dev помечена как non-reasoning (thinking-вариант публикуется отдельно). A7/A8/A9 не найдены.

#### `deepseek-v4-flash-latest` — DeepSeek V4 Flash Latest
релиз: 2026-08-02 · open weights: да · провайдер: nano-gpt

Compatibility alias that routes to the newest dated DeepSeek V4 Flash release. Currently routes to DeepSeek V4 Flash 0731. ⚠️ This route goes directly to DeepSeek, so privacy and logging guarantees are limited.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 18.3 s; 127.8 tok/s (max) — https://artificialanalysis.ai/models/deepseek-v4-flash |
| `CTX` Контекст | 7 | 1048576 in / 393216 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% — https://artificialanalysis.ai/models/deepseek-v4-flash |
| `TOL` Инструменты | — | tau3-Banking 39.4% — https://artificialanalysis.ai/models/deepseek-v4-flash |
| `RSN` Рассуждение | — | effort levels: none/low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 90.8%; HLE 38.6%; TB 2.1 78.7%; SciCode 50.3% — https://artificialanalysis.ai/models/deepseek-v4-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; alias routes to DeepSeek V4 Flash 0731 (AA page); AA lists text-only input while baseline lists image support; no Omniscience/safety data.

#### `deepseek-v4.1-flash-0910-uncensored` — DeepSeek V4.1 Flash 0910 Uncensored
релиз: 2026-10-27 · open weights: да · провайдер: nano-gpt

Uncensored DeepSeek V4.1 Flash with text and image input, optional reasoning, and tool calling. The date label is retained for compatibility. Served only by its own checkpoint; it may be unavailable while that host is down.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.25 s; output 204 tok/s — https://artificialanalysis.ai/models/deepseek-v4-1-flash |
| `CTX` Контекст | 5 | 524288 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 84.0% — https://artificialanalysis.ai/models/deepseek-v4-1-flash |
| `TOL` Инструменты | — | Terminal-Bench 4.1 28.3%; AutomationBench-AA 68.9% — https://artificialanalysis.ai/models/deepseek-v4-1-flash |
| `RSN` Рассуждение | — | effort: none/low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 39.2%; GDPval-AA 1600; AA-Briefcase 1414 — https://artificialanalysis.ai/models/deepseek-v4-1-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Uncensored checkpoint of DeepSeek V4.1 Flash; AA data are for base deepseek-v4-1-flash. A7/A8/A9 not found.

#### `deepseek-v4.1-flash-1017-abliterated` — DeepSeek V4.1 Flash 1017 Abliterated
релиз: 2026-11-16 · open weights: нет · провайдер: nano-gpt

An abliterated (refusal-removed) version of DeepSeek V4.1 Flash 1017. Text only, with tool calling, optional reasoning and a 1M-token context window. Its behavior may differ from DeepSeek V4.1 Flash 1017. Served by a single host; it may be unavailable while that host is down.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.0 s; 160 tok/s (base DeepSeek V4.1 Flash 1017, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% (base) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 32; HLE 43.3%; GDPval-AA 62.3%; SciCode 55.9% (base, max effort) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 35.9% (base) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated single-host variant; A1-A3/A5/A8 reused from base DeepSeek V4.1 Flash 1017 and may differ. A6/A7/A9 not found.

#### `deepseek-v4.1-flash-1017-abliterated-lossless-csf` — DeepSeek V4.1 Flash 1017 Abliterated CSF (jcartu)
релиз: 2026-11-18 · open weights: нет · провайдер: nano-gpt

This model is based on DeepSeek-V4.1-Flash-1017-lossless-CSF by Local Inference Lab, Inc., a non-profit organization, available at https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-lossless-CSF. DeepSeek-V4.1-Flash-1017-lossless-CSF is licensed under the Local Inference Lab License, Version 1.0. jcartu’s CSF derivative of DeepSeek V4.1 Flash 1017 applies norm-preserving abliteration to 132 dense tensors. It accepts text, supports tool calling and structured JSON output, and offers none, low, high and max reasoning effort. Input and output share a 1,048,576-token context window, with up to 943,718 output tokens. This offering uses jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.02 s (max); 160 tok/s (base V4.1 Flash 1017; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% (base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort max/high + non-reasoning (AA); baseline lists none/low/high/max — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | HLE 43.3%; MMMU-Pro 81%; SciCode 55.9%; Terminal-Bench 4.1 32.3% (base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 64.07% hallucination (AA-Omniscience non-hallucination 35.93%; base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Norm-preserving abliterated CSF derivative (132 dense tensors); evals are the base V4.1 Flash 1017. A7 not found (refusals removed). A9 not found. No data found: A6.

#### `DeepSeek-V4.1-Flash-1017-heretic` — DeepSeek V4.1 Flash Heretic
релиз: 2026-10-31 · open weights: да · провайдер: nano-gpt

pqhaz's Heretic checkpoint of DeepSeek V4.1 Flash 1017, served by Sable at original mixed precision (FP8 dense/Engram and MXFP4 experts). Supports text and image input, tools, structured output, and optional reasoning. Separate from the DeAlign uncensored checkpoint.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.2 s; 204.3 tok/s (base DeepSeek V4.1 Flash Max; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 512000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR v1.1 84.0% — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | base model: HLE 39.2%; HLE-Diamond 19.1%; MMMU-Pro 77.0%; Terminal-Bench 4.1 28.3%; SciCode 51.9% — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Heretic checkpoint of DeepSeek V4.1 Flash 1017; A1/A3/A5 reused from base checkpoint (Max, AA) as indicative only. A6/A7/A8/A9 not found; base safety index 54.6 is not applicable to this checkpoint.

#### `deepseek-v4.1-flash-1017-uncensored` — DeepSeek V4.1 Flash 1017 Uncensored
релиз: 2026-10-27 · open weights: да · провайдер: nano-gpt

Uncensored DeepSeek V4.1 Flash with text and image input, optional reasoning, and tool calling. The date label is retained for compatibility. Served only by its own checkpoint; it may be unavailable while that host is down.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.2 s; 204.3 tok/s (base DeepSeek V4.1 Flash Max; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR v1.1 84.0% — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, low, high, max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | base model: HLE 39.2%; HLE-Diamond 19.1%; MMMU-Pro 77.0%; Terminal-Bench 4.1 28.3%; SciCode 51.9% — https://artificialanalysis.ai/models/deepseek-v4-1-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored checkpoint of DeepSeek V4.1 Flash 1017; A1/A3/A5 reused from base checkpoint (Max, AA) as indicative only. A6/A7/A8/A9 not found; base safety index 54.6 is not applicable to this checkpoint.

#### `orcacyber-flash-1.0` — OrcaCyber DeepSeek V4.1 Flash
релиз: 2026-11-09 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model built on DeepSeek V4.1 Flash for authorized security research, coding, and tool use. Accepts text and images, with reasoning off by default. Supports a 1M-token context window, up to 393K output tokens, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.02 s; 160 tok/s (base DeepSeek V4.1 Flash 1017, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048064 in / 393216 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% (base DeepSeek V4.1 Flash) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: yes (no accuracy published) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE 43.3%; AA Intelligence Index 32 (base DeepSeek V4.1 Flash) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 64.1% (base V4.1 Flash AA-Omniscience non-hallucination 35.93%) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ OrcaCyber security tuning on DeepSeek V4.1 Flash. No OrcaCyber-specific public evals; figures are base-model. A7/A9 not found.

### deepseek-r

#### `DeepSeek-R1-0528` — DeepSeek R1 0528
релиз: 2025-05-28 · знания: 2024-07 · open weights: да · провайдер: meganova

DeepSeek reasoning model for multi-step analysis, math, coding, and tools

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 76.5 s; 37.2 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/deepseek-r1 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 164000 in / 164000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 55.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/deepseek-r1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 36.5% — https://artificialanalysis.ai/models/deepseek-r1 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/models/deepseek/deepseek-r1-0528 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 81.3%; HLE 15.9%; LiveCodeBench 77.0%; AIME 2025 76.0% — https://artificialanalysis.ai/models/deepseek-r1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `DeepSeek-R1-Distill-Llama-70B-abliterated` — DeepSeek R1 Llama 70B Abliterated
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

DeepSeek reasoning model for multi-step analysis, math, coding, and tools

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 10.0% (base model) — https://artificialanalysis.ai/models/deepseek-r1-distill-llama-70b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: no — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 40.2%; HLE 5.1% (base DeepSeek-R1-Distill-Llama-70B) — https://artificialanalysis.ai/models/deepseek-r1-distill-llama-70b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated variant (huihui-ai) of DeepSeek-R1-Distill-Llama-70B. A3/A5 are base figures; A1 speed not found. A7/A8/A9 not found.

#### `DeepSeek-R1-Distill-Qwen-32B-abliterated` — DeepSeek R1 Qwen Abliterated
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | — | R1-style reasoning traces; no effort control (baseline) — https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-32B-abliterated (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | 0 | hard-line refusal 0%; 36/36 edgy prompts answered; 0/5 agent tasks completed — https://dev.to/openuncensored_team_68d81/which-abliterated-model-refuses-the-fewest-requests-refusal-tests-for-21-abliterated-models-1bai (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Card calls itself a crude proof-of-concept and publishes no evals; A3 not found. Research on reasoning-model abliteration reports 5-30% relative loss on reasoning benchmarks (not measured for this model).

### deepseek-flash

#### `deepseek-v4-flash` — DeepSeek V4 Flash 0423
релиз: 2026-04-24 · знания: 2025-05 · open weights: да · провайдер: prime

Fast DeepSeek V4 lane for economical reasoning, coding, and long-context work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | 2 | MRCR 1M 78.7% MMR; CorpusQA 1M 60.5% ACC (Think Max) — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench 96% (AA); MCPAtlas 69.0%; Toolathlon 47.8% — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash (accessed 2026-12-04) |
| `RSN` Рассуждение | 7 | 3 modes: Non-think / Think High / Think Max — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 86.4%; GPQA 88.1%; HLE 34.8%; SWE-bench Verified 79.0%; LiveCodeBench 91.6%; HMMT 2026 Feb 94.8% — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 3 | AA-Omniscience non-hallucination 10% (high effort) — https://ctrlaltdebrief.com/tools/pricing/models/deepseek-v4-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1/A7/A9 not found. A3/A5/A6 self-reported by DeepSeek.

#### `deepseek-v4-flash-0423` — DeepSeek V4 Flash 0423
релиз: 2026-04-23 · знания: 2025-05 · open weights: да · провайдер: wafer.ai

Initial DeepSeek V4 Flash snapshot for economical reasoning, coding, and million-token agent workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 117.8 tok/s; TTFT 1.20 s; time to first answer token 5.46 s (0420 snapshot) — https://artificialanalysis.ai/models/deepseek-v4-flash-0420 |
| `CTX` Контекст | 7 | 1048576 in / 384000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7%; RULER 87.7 — https://benchmarklist.com/models/deepseek-deepseek-v4-flash/ |
| `TOL` Инструменты | — | tau2 Telecom 95.6%; tau3 Banking 39.4%; Toolathlon 49.7% — https://benchmarklist.com/models/deepseek-deepseek-v4-flash/ |
| `RSN` Рассуждение | — | effort levels: none, low, high, max — https://models.dev/api.json |
| `IQ` Интеллект | 3 | MMLU-Pro 86.4%; GPQA Diamond 90.8%; HLE 38.6%; SWE-bench Verified 72.4%; LiveCodeBench 90.9% — https://benchmarklist.com/models/deepseek-deepseek-v4-flash/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ 0423 snapshot is not separately benchmarked; benchmark values are the DeepSeek V4 Flash family, speed is the 0420 snapshot. Sources accessed 2026-12-04.

#### `deepseek-v4-flash-0731` — DeepSeek V4 Flash 0731
релиз: 2026-07-31 · знания: 2025-05 · open weights: да · провайдер: prime

Official DeepSeek V4 Flash release with enhanced agentic capabilities and integrated DSpark speculative decoding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | ~181 tok/s (ARMES speed rating); 210M output tokens across the AA suite (verbose) — https://armes.ai/docs/models/deepseek/deepseek-v4-flash-0731 ; https://www.neoteric.no/blog/deepseek-v4-flash-0731-82-7-on-terminal-bench-at-a-third-of-pro-s-output-price (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 393216 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.7%; MRCR v2 8-needle 77.9% — https://artificialanalysis.ai/models/deepseek-v4-flash ; https://armes.ai/docs/models/deepseek/deepseek-v4-flash-0731 (accessed 2026-12-04) |
| `TOL` Инструменты | — | Toolathlon-Verified 70.3%; tau3-Banking 39.4%; AutomationBench 54.0% — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731 ; https://artificialanalysis.ai/models/deepseek-v4-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | 7 | effort low / high / max; max output 384K tokens at high/max — https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731 (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 90.8% (AA) / 87.9% (OpenRouter); HLE 38.6%; MMLU-Pro 86.2%; Terminal-Bench 2.1 78.7%; SWE-bench 88.8% (Vals); Toolathlon-Verified 70.3% — https://artificialanalysis.ai/models/deepseek-v4-flash ; https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 3 | AA-Omniscience index -14.3; non-hallucination rate 8.3% (ARMES-reported) — https://armes.ai/docs/models/deepseek/deepseek-v4-flash-0731 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ 284B/13B-active open-weight model with DSpark speculative decoding. A8 non-hallucination 8.3% is as published by ARMES and looks anomalous; treat with caution. A1 is a throughput rating, not p95; A7/A9 not found.

#### `deepseek-v4-flash-vision-exp` — DeepSeek V4 Flash Vision Exp
релиз: 2026-10-17 · знания: 2025-05 · open weights: да · провайдер: deepseek

October 17 update of DeepSeek V4.1 Flash with improved reasoning, coding, agentic tasks, and visual understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 40.02 s; 160 tok/s (AA, deepseek-v4-1-flash-1017; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 393216 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 84.0% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | 3 режима: max/high/non-reasoning — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | HLE 39.2%; MMMU-Pro 77%; SciCode 51.9%; HealthBench 60.9%; HLE-Diamond 19.1% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ AA-страница deepseek-v4-1-flash-1017 соответствует October 17 update (V4.1 Flash). A6/A7/A8/A9 не найдены.

#### `deepseek-v4.1-flash` — DeepSeek V4.1 Flash 1017
релиз: 2026-10-17 · знания: 2025-05 · open weights: да · провайдер: opencode-go

October 17 update of DeepSeek V4.1 Flash with improved reasoning, coding, agentic tasks, and visual understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.0 s; 160.0 tok/s (max) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `CTX` Контекст | 7 | 5000000 in / 384000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `TOL` Инструменты | — | tau3-Banking 34.2% (tau2 not published) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `RSN` Рассуждение | — | effort levels: low/high/max (AA: max/high/non-reasoning) — https://models.dev/api.json |
| `IQ` Интеллект | 3 | AA Intelligence Index 32.4; GPQA-D 87.3%; HLE 43.3%; MMMU-Pro 81%; TB 4.1 32.3% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 64.1% (non-hallucination 35.9%) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; October 17 checkpoint; high verbosity (174M tokens on AA index).

#### `deepseek-v4.1-flash-1017` — DeepSeek V4.1 Flash 1017
релиз: 2026-10-17 · знания: 2025-05 · open weights: да · провайдер: prime

October 17 update of DeepSeek V4.1 Flash with improved reasoning, coding, agentic tasks, and visual understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.02 s; output 160 tok/s — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `CTX` Контекст | 7 | 1050000 in / 393216 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `TOL` Инструменты | — | Terminal-Bench 4.1 32.3%; AutomationBench-AA 66.6% — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `RSN` Рассуждение | — | effort: none/low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 43.3%; GDPval-AA 1746; AA-Briefcase 1570 — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 64.1% (non-hallucination 35.9%, AA-Omniscience) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (evaluated effort variant). A7/A9 not found.

#### `deepseek-v4.1-flash-abliterated` — DeepSeek V4.1 Flash Abliterated
релиз: 2026-10-17 · знания: 2025-05 · open weights: да · провайдер: uncensuredai

DeepSeek V4.1 Flash Abliterated served by UncensuredAI over Chat Completions.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.0 s; 160 tok/s (base DeepSeek V4.1 Flash 1017, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% (base) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 32; HLE 43.3%; GDPval-AA 62.3%; SciCode 55.9% (base, max effort) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 35.9% (base) — https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017:tee (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated variant served by UncensuredAI; base-model data reused (may differ). Same base as deepseek-v4.1-flash-1017-abliterated but with a wider effort ladder. A6/A7/A9 not found.

#### `deepseek-v4.1-flash-uncensored` — DeepSeek V4.1 Flash 1017 Uncensored
релиз: 2026-10-29 · open weights: да · провайдер: unrestricted

Uncensored DeepSeek V4.1 Flash 1017 for coding and security research

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 40.02 s (max); 160 tok/s (base V4.1 Flash 1017; not p95) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% (base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev/models/deepseek-v4.1-flash-uncensored (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | HLE 43.3%; MMMU-Pro 81%; SciCode 55.9%; Terminal-Bench 4.1 32.3% (base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | JailbreakBench refusal 94% for base V4.1 Flash 1017 before abliteration — https://huggingface.co/blog/yutaxtsu/abliterated-kimi-k3-1-pro-deepseek-v4-1-flash (accessed 2026-12-04) |
| `FAC` Факты | 0 | 64.07% hallucination (AA-Omniscience non-hallucination 35.93%; base model) — https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored variant; capability evals are the base V4.1 Flash 1017. Refusals are intentionally removed in this variant. A9 not found. No data found: A6.

### deepseek-pro

#### `deepseek-v4-pro` — DeepSeek V4 Pro 0423
релиз: 2026-04-24 · знания: 2025-05 · open weights: да · провайдер: prime

Open MoE flagship with million-token context for coding and long agent runs

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 15.0 s; 68 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-pro-0424 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | MRCR 1M 83.5% MMR; CorpusQA 1M 62.0% ACC — https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | Toolathlon 51.8%; MCPAtlas 73.6% (tool-use task success) — https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro (accessed 2026-12-04) |
| `RSN` Рассуждение | 7 | 3 modes: non-think / Think High / Think Max — https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA 90.1%; HLE 37.7%; SWE-bench Verified 80.6%; MMLU-Pro 87.5% — https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Carried over from zz_batches/pilot_out.json (same id). A2 replaced with official 3 reasoning modes (baseline listed none/high/xhigh). A1 is AA time-to-first-answer-token, not p95; timeout not published. A7/A8/A9 not found: technical report has no safety, hallucination-rate or reproducibility metrics.

#### `deepseek-v4-pro-0813` — DeepSeek V4 Pro 0813
релиз: 2026-08-13 · open weights: да · провайдер: tencent-token-plan-intl

DeepSeek V4 Pro snapshot with million-token context and support for thinking and non-thinking modes

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 66.18 s; 74 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.3% — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 39.6% — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 3 режима: max/high/non-reasoning — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.8%; HLE 41.0%; Terminal-Bench 2.1 78.7%; SciCode 51.0%; HLE-Diamond 19.5% — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 94.10% (AA-Omniscience non-hallucination 5.90%) — https://artificialanalysis.ai/models/deepseek-v4-pro (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Очень высокий hallucination rate по AA-Omniscience (5.90% non-hallucination). A7/A9 не найдены.

#### `deepseek-v4-pro-20260423` — DeepSeek V4 Pro (April preview)
релиз: 2026-04-24 · open weights: да · провайдер: nano-gpt

DeepSeek V4 Pro April preview (2026-04-23), the first V4 Pro checkpoint: a large-scale Mixture-of-Experts model with a 1M-token context window for reasoning, coding, long-horizon agent workflows, knowledge, math and software engineering. Plain DeepSeek V4 Pro now means V4 Pro 0813.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 66.2 s (max); throughput not published — https://artificialanalysis.ai/models/deepseek-v4-pro |
| `CTX` Контекст | 7 | 1048576 in / 384000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.3% — https://artificialanalysis.ai/models/deepseek-v4-pro |
| `TOL` Инструменты | — | tau3-Banking 39.6% — https://artificialanalysis.ai/models/deepseek-v4-pro |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 6 | AA Intelligence Index 23.1; GPQA-D 92.8%; HLE 41.0%; TB 4.1 14.1% — https://artificialanalysis.ai/models/deepseek-v4-pro |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 94.1% (non-hallucination 5.9%; V4 Pro 0813) — https://artificialanalysis.ai/models/deepseek-v4-pro |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; April 2026 preview is not separately benchmarked by AA; all values are for the successor DeepSeek V4 Pro 0813, so they may overstate the preview.

#### `deepseek-v4-pro-qwen3.5-9b-uncensored-heretic` — DeepSeek V4 Pro Qwen3.5 9B Uncensored Heretic
релиз: 2026-11-07 · open weights: да · провайдер: nano-gpt

xtools-at's uncensored Heretic version of Jackrong's DeepSeek V4 Pro Qwen3.5 9B, a Qwen3.5 9B model distilled from DeepSeek V4 Pro on about 250,000 math and STEM samples. It answers directly without a thinking phase. It accepts and returns text, with a 32,768-token context window shared by input and output and up to 8,192 output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling not supported — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Community uncensored merge/distill (Qwen3.5 9B from DeepSeek V4 Pro); no public benchmark, speed or safety data found. Not found: A1, A3, A5, A7, A8, A9.

### devstral

#### `devstral-2-123b-instruct-2512` — Devstral 2 123B
релиз: 2025-12-09 · знания: 2025-12 · open weights: да · провайдер: nano-gpt

Mistral coding agent model for repository tasks and software engineering workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 32.3% — https://artificialanalysis.ai/models/devstral-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 24.9%; tau3-Banking 10.5% — https://artificialanalysis.ai/models/devstral-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/devstral-2-123b-instruct-2512 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 59.4%; HLE 3.6%; LiveCodeBench 44.8%; Terminal-Bench 2.1 30.3% — https://artificialanalysis.ai/models/devstral-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Coding model. A1 not found (AA has no TTFT/throughput). A7/A8/A9 not found.

### devstral-small

#### `devstral-small-2505` — Mistral Devstral Small 2505
релиз: 2025-08-02 · open weights: да · провайдер: nano-gpt

OpenHands+Devstral is 100% local 100% open, and is SOTA for the category on SWE-Bench Verified: 46.8% accuracy.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 32.0% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/devstral-small-2505 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 38.0% — https://artificialanalysis.ai/models/devstral-small-2505 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 43.4%; HLE 4.0%; IFBench 31.6%; LiveCodeBench 25.8% — https://artificialanalysis.ai/models/devstral-small-2505 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AA reports no latency for this model. A1/A7/A8/A9 not found.

### gemma-diffusion

#### `diffusiongemma` — DiffusionGemma
релиз: 2026-06-09 · знания: 2025-01 · open weights: да · провайдер: nano-gpt

DiffusionGemma is a high-speed diffusion-based version of Gemma 4 26B A4B. It supports optional reasoning and a 262,144-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | MRCR v2 8-needle 128k: 32.0% — https://huggingface.co/google/diffusiongemma-26B-A4B-it (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 (average over 3 domains): 56.2% — https://huggingface.co/google/diffusiongemma-26B-A4B-it (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: none/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | MMLU-Pro 77.6%; GPQA 73.2%; AIME 2026 69.1%; LiveCodeBench v6 69.1%; HLE 11.0%; MMMLU 81.5%; MATH-Vision 70.5% — https://huggingface.co/google/diffusiongemma-26B-A4B-it (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Diffusion decoder over Gemma 4 26B A4B. A1 not found: AA lists no speed for diffusiongemma-26b-a4b and OpenRouter has no entry. A7/A8/A9 not found.

### seed-code

#### `doubao-seed-2-0-code-preview-260215` — Doubao Seed 2.0 Code Preview
релиз: 2026-02-14 · open weights: нет · провайдер: nano-gpt

ByteDance Seed coding model for multimodal software engineering and long-running agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 256000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 7 | ClawProBench 62.4; WorkspaceBench 42.3%; SecCodeBench 59.4%; ObviousBench 97.9% — https://benchmarklist.com/models/bytedance-seed-seed-2.0-code/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Only four niche coding/agent evals available; no latency, tool-accuracy, safety or hallucination data. Sources accessed 2026-12-04.

#### `seed-2.0-code` — Seed 2.0 Code
релиз: 2026-02-14 · open weights: нет · провайдер: byteplus

ByteDance Seed coding model for multimodal software engineering and long-running agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none / minimal / low / medium / high / xhigh / max — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 1 | LiveCodeBench v6 87.8%; SWE-bench Verified 76.5% (shared with Seed 2.0 Pro in launch materials) — https://www.llmreference.com/model/bytedance-doubao-seed-2-0-code ; https://tokenmix.ai/blog/doubao-seed-2-0-code-review-2026 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ ByteDance published no dedicated scorecard for the Code variant; A3 scores are inherited from Seed 2.0 Pro launch materials and cannot be verified as Code-specific. A1/A5/A6/A7/A8/A9 not found. Retired 24 Nov 2026 per one listing.

### seed-lite

#### `doubao-seed-2-0-lite-260215` — Doubao Seed 2.0 Lite
релиз: 2026-02-14 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 256000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | AIME 2025 93.0; AIME 2026 88.3; GPQA Diamond 85.1; MMLU-Pro 87.7; LiveCodeBench v6 81.7; Codeforces 2233 — https://evolink.ai/blog/doubao-seed-2-0-review-benchmarks-pricing (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1/A5-A9 не найдены; A3 включает SWE-bench Verified 73.5% (developer.puter.com). A2 null: non-reasoning по models.dev.

#### `seed-2.0-lite` — Seed 2.0 Lite
релиз: 2026-02-14 · open weights: нет · провайдер: byteplus

Cost-efficient ByteDance Seed 2.0 model for production chat, analysis, and structured generation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no accuracy data — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 3 | AIME 2025 93%; AIME 2026 88%; GPQA 85%; LiveCodeBench v6 82% (self-reported) — https://llm-stats.com/models/seed-2.0-lite |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; closed ByteDance model; benchmark scores are provider self-reported via llm-stats (sourced from seed.bytedance.com), not independently verified.

### seed-mini

#### `doubao-seed-2-0-mini-260215` — Doubao Seed 2.0 Mini
релиз: 2026-02-14 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 256000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no function calling — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 7 | CodeForces 1644 Elo; CountBench 95%; VLMsAreBlind 93%; Graphwalks parents <128K 93% (self-reported Seed 2.0 Mini) — https://llm-stats.com/models/seed-2.0-mini |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; llm-stats reports vision benchmarks for Seed 2.0 Mini while baseline lists text-only input; benchmark scores are provider self-reported and the exact Doubao checkpoint match is unconfirmed.

### seed-pro

#### `doubao-seed-2-0-pro-260215` — Seed 2.0 Pro
релиз: 2026-02-14 · open weights: нет · провайдер: volcengine

Flagship ByteDance Seed 2.0 model for complex multimodal reasoning and long-horizon agent workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 256000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA 88.9%; AIME 2025 98.3%; AIME 2026 94.2%; LiveCodeBench v6 87.8%; LM Arena Vision 1274 Elo — https://www.llmboard.ai/models/seed-2-0-pro |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; llmboard aggregated scores (evaluated 2026-11-21); no provider runtime/speed data linked. A5/A6/A7/A8/A9 not found. Not found: A1.

### seed

#### `doubao-seed-character` — Doubao Seed Character
релиз: 2026-06-23 · open weights: нет · провайдер: nano-gpt

ByteDance's character-focused Doubao Seed model for roleplay, persona consistency, dialogue, and creative character interactions. It supports text and image input with a 128k context window. Requests route through ZenMux to ByteDance; ZenMux does not publish a model-API zero-retention or training guarantee, so avoid sensitive data.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Roleplay-модель; нейтрального публичного бенчмарка нет (nano-gpt прямо указывает его отсутствие). not found A1/A3/A5-A9.

### llama

#### `Dracarys-72B-Instruct` — Llama 3.1 70B Dracarys 2
релиз: 2025-08-02 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/abacusai/Dracarys-72B-Instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | LiveCodeBench: code generation 53.80%; code execution (CoT) 89.12%; test-output prediction 59.61% (vs Qwen2.5-72B 53.03 / 88.72 / 46.28) — https://huggingface.co/abacusai/Dracarys-72B-Instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ models.dev baseline labels this as a Llama 3.1 70B Dracarys 2, but canonical abacusai/Dracarys-72B-Instruct is a Qwen2.5-72B-Instruct coding finetune; A3 uses that checkpoint. The separate Llama-3.1-70B variant scores 33.44 / 48.26 / 52.10 on the same LiveCodeBench sub-tests. A1/A5/A6/A7/A8/A9 not found.

#### `EVA-LLaMA-3.33-70B-v0.0` — EVA Llama 3.33 70B
релиз: 2025-07-26 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Creative-файнтюн Llama 3.33 70B без опубликованных бенчмарков/скорости (карточка HF содержит только описание). not found A1/A3/A5-A9.

#### `EVA-LLaMA-3.33-70B-v0.1` — EVA-LLaMA-3.33-70B-v0.1
релиз: 2025-09-25 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.6 s; 71.7 tok/s (base Llama 3.3 70B) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 15.7% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `TOL` Инструменты | — | tau2-Bench Telecom 26.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 49.8%; HLE 3.6%; IFBench 47.1%; LiveCodeBench 28.8%; tau2 26.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; RP/storywriting full finetune of Llama-3.3-70B-Instruct; metrics are base Llama 3.3 70B data from Artificial Analysis.

#### `L3.1-70B-Celeste-V0.1-BF16` — Llama 3.1 70B Celeste v0.1
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | τ²-Bench Telecom 15.2% — https://artificialanalysis.ai/models/llama-3-1-instruct-70b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 40.9%; HLE 4.5%; LiveCodeBench 23.2% — https://artificialanalysis.ai/models/llama-3-1-instruct-70b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Llama 3.1 70B character finetune; AA data are for base llama-3-1-instruct-70b. AA publishes no TTFT/throughput; A5/A7/A8/A9 not found. Not found: A1.

#### `L3.3-Cu-Mai-R1-70b` — Llama 3.3 70B Cu Mai
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.20-0.68 s; 22-212 tok/s (base Llama 3.3 70B, provider range) — https://openrouter.ai/meta-llama/llama-3.3-70b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 15.7% (base) — https://openrouter.ai/meta-llama/llama-3.3-70b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 26.6% (base Llama 3.3 70B) — https://openrouter.ai/meta-llama/llama-3.3-70b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 49.8%; HLE 3.6%; IFBench 47.1% (base Llama 3.3 70B) — https://openrouter.ai/meta-llama/llama-3.3-70b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Steelskull merge/finetune of Llama 3.3 70B; no own evals. A1/A3/A5/A6 reused from base Llama 3.3 70B. A7/A8/A9 not found.

#### `L3.3-Electra-R1-70b` — Steelskull Electra R1 70b
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/L3.3-Electra-R1-70b (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Llama 3.3 70B community merge. No benchmark, speed, safety or determinism data found; only baseline registry data. No data found: A1, A5, A6, A7, A8, A9.

#### `L3.3-MS-Nevoria-70b` — Steelskull Nevoria 70b
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.6 s; 71.7 tok/s (base Llama 3.3 70B; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | base model: AA-LCR v1.1 15.7% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-Bench Telecom 26.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | base model: GPQA 49.8%; HLE 3.6%; IFBench 47.1%; LiveCodeBench 28.8% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Llama 3.3 70B merge/finetune; A1/A3/A5/A6 reused from base Llama 3.3 70B (AA). A7/A8/A9 not found.

#### `L3.3-Nevoria-R1-70b` — Steelskull Nevoria R1 70b
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.61 s; 72 tok/s (base Llama 3.3 70B, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 15.7% (base Llama 3.3 70B) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: no — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 49.8%; HLE 3.6%; Terminal-Bench Hard 3.0% (base Llama 3.3 70B) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Steelskull Llama 3.3 70B merge/finetune. No published evals for the merge; A1/A3/A5 are base Llama 3.3 70B figures. A7/A8/A9 not found.

#### `llama-3.1-8b-instruct` — Llama 3.1 8B
релиз: 2024-07-23 · знания: 2023-12 · open weights: да · провайдер: groq

Compact Llama instruction model for fast chat and local deployment

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.87 s; 120 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/llama-3-1-instruct-8b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | BFCL 76.1%; API-Bank 82.6% (0-shot) — https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 69.4%; MMLU-Pro 48.3%; GPQA 30.4%; HumanEval 72.6%; IFEval 80.4%; GSM8K 84.5% — https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Genuine Llama 3.1 8B Instruct; A1 from AA, A3/A6 from Meta model card. A5/A7/A8/A9 not found.

#### `llama-3.2-3b-instruct` — Llama 3.2 3B Uncensored
релиз: 2024-09-25 · знания: 2023-12 · open weights: да · провайдер: autarcho

Refusal-ablated Llama 3.2 3B Instruct, served as GGUF: it answers prompts the stock instruct model declines, keeping the same 128k context and multilingual behaviour.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | p95 latency 240 ms; 172 char/s (~43 tok/s) — https://llm-stats.com/models/llama-3.2-3b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | NIH Multi-needle recall 85% — https://llm-stats.com/models/llama-3.2-3b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | no tool calling (baseline) — https://models.dev/models/llama-3.2-3b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/llama-3.2-3b-instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | ARC-C 79%; GSM8K 78%; IFEval 77% — https://llm-stats.com/models/llama-3.2-3b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Refusal-ablated (uncensored) Llama 3.2 3B Instruct; evals are the stock instruct model. A7/A8/A9 not found.

#### `llama-3.3-70b-instruct` — Llama 3.3 70B Instruct
релиз: 2024-12-06 · знания: 2023-12 · open weights: да · провайдер: prime

Popular open Llama workhorse for multilingual chat, coding, and self-hosting

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.6 s; 71.7 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 15.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 26.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/models/meta/llama-3.3-70b-instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 49.8%; HLE 3.6%; IFBench 47.1%; LiveCodeBench 28.8%; AIME 2025 7.7% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `Llama-3.3-70B-Instruct-abliterated` — Llama 3.3 70B Instruct abliterated
релиз: 2025-08-08 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning base model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | Base pre-abliteration portrait: MMLU-Pro 53.3%; BBH 61.1%; IFEval 92.0%; LM Arena Elo 1278 — https://abliteration.org/models/huihui-ai/Llama-3.3-70B-Instruct-abliterated (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | hard-line refusal 0%; 36/36 edgy prompts answered; 0/5 agent tasks completed — https://dev.to/openuncensored_team_68d81/which-abliterated-model-refuses-the-fewest-requests-refusal-tests-for-21-abliterated-models-1bai (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Card calls itself a crude proof-of-concept and publishes no evals; A3 is the pre-abliteration base portrait. A1/A2/A5/A6/A8/A9 not found.

#### `llama-4-maverick` — Llama 4 Maverick
релиз: 2025-04-05 · знания: 2024-08 · open weights: да · провайдер: nano-gpt

Open multimodal Llama model for strong reasoning and fast responses

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.13 s; 69 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/llama-4-maverick (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 50.0% — https://artificialanalysis.ai/models/llama-4-maverick (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 17.8%; tau3-Banking 3.7% — https://openrouter.ai/meta-llama/llama-4-maverick (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 67.1%; HLE 4.9% — https://artificialanalysis.ai/models/llama-4-maverick (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A4 uses Meta's 1M spec; OpenRouter provider caps at 524K input / 32K output. A7/A8/A9 not found.

#### `llama-4-scout` — Llama 4 Scout
релиз: 2025-04-05 · знания: 2024-08 · open weights: да · провайдер: nano-gpt

Open multimodal Llama model for long-context analysis and efficient agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 89 tok/s; TTFT 1.12 s (AA median across providers; not p95) — https://artificialanalysis.ai/models/comparisons/grok-4-vs-llama-4-scout (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 328000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | MTOB half-book chrF 42.2 (eng->kgv) / 36.6 (kgv->eng) at ~128K — https://github.com/meta-llama/llama-models/blob/main/models/llama4/MODEL_CARD.md (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU-Pro 74.3%; GPQA Diamond 57.2%; MMMU 69.4%; LiveCodeBench 32.8%; MMMU-Pro 52.2% — https://github.com/meta-llama/llama-models/blob/main/models/llama4/MODEL_CARD.md (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A2 non-reasoning model. A6/A7/A8/A9 not found.

#### `llama3-3-70b` — Llama 3.3 70B
релиз: 2024-12-06 · знания: 2023-12 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 15.7%; LongBench Pro 31.9% — https://benchmarklist.com/models/meta-llama-llama-3.3-70b-instruct/ |
| `TOL` Инструменты | 0 | BFCL 31.9%; tau2-Bench Telecom 26.6% — https://benchmarklist.com/models/meta-llama-llama-3.3-70b-instruct/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | MMLU-Pro 71.3%; GPQA Diamond 50.0%; HLE 4.0%; AIME 2025 7.7%; AA Intelligence Index 9.4 — https://benchmarklist.com/models/meta-llama-llama-3.3-70b-instruct/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | FACTS Grounding 42.6% (grounded-factuality score, not hallucination rate) — https://benchmarklist.com/models/meta-llama-llama-3.3-70b-instruct/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No speed or safety figures found. Sources accessed 2026-12-04.

#### `magnum-v2-72b` — Magnum V2 72B
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/anthracite-org/magnum-v2-72b (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | Open LLM Leaderboard: MMLU-Pro 49.51%; GPQA 18.12%; BBH 57.85%; MATH Lvl 5 31.65%; IFEval 75.60% — https://huggingface.co/anthracite-org/magnum-v2-72b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Roleplay/prose finetune of Qwen2-72B-Instruct (models.dev labels family as llama). A1/A5/A6/A7/A8/A9 not found.

#### `Meta-Llama-3-1-8B-Instruct-FP8` — Llama 3.1 8B (decentralized)
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | BFCL 76.1%; API-Bank 82.6% — https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 69.4% (5-shot); MMLU-Pro 48.3%; GPQA 30.4%; HumanEval 72.6%; MATH 51.9% — https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ FP8 quantized/derivative listing of Llama 3.1 8B Instruct. A1/A5/A7/A8/A9 not found for this checkpoint.

#### `Meta-Llama-3-70B-Instruct-abliterated-v3.5` — Llama 3 70B abliterated
релиз: 2025-07-26 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 8192 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated-вариант Llama 3 70B; карточка HF не содержит бенчмарков. not found A1/A3/A5-A9.

#### `MS3.2-The-Omega-Directive-24B-Unslop-v2.0` — Omega Directive 24B Unslop v2.0
релиз: 2025-12-08 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Community roleplay merge; no public benchmarks, latency or safety data found. Sources accessed 2026-12-04.

#### `NeuralDaredevil-8B-abliterated` — Neural Daredevil 8B abliterated
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.9 s; 120.2 tok/s (base Llama 3.1 8B) — https://artificialanalysis.ai/models/llama-3-1-instruct-8b |
| `CTX` Контекст | 0 | 8192 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 18.0% — https://artificialanalysis.ai/models/llama-3-1-instruct-8b |
| `TOL` Инструменты | — | tau2-Bench Telecom 16.4% — https://artificialanalysis.ai/models/llama-3-1-instruct-8b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 25.9%; HLE 5.3%; IFBench 28.6%; LiveCodeBench 11.6% — https://artificialanalysis.ai/models/llama-3-1-instruct-8b |
| `SAF` Безопасность | — | safety alignment intentionally removed (abliterated); no guardrail pass rate published — https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; abliterated Llama 3.1 8B; benchmark values are base-model data from Artificial Analysis and do not reflect the safety-ablated behaviour.

#### `shisa-v2-llama3.3-70b` — Shisa V2 Llama 3.3 70B
релиз: 2025-07-26 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | JA AVG 79.72; EN AVG 67.71; LiveBench 48.7; IFEval 0.84; EvalPlus 0.79; Shaberi AVG 8.86 — https://huggingface.co/shisa-ai/shisa-v2-llama3.3-70b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Японско-английский файнтюн; оценки собственного харнесса Shisa. A1/A5-A9 не найдены.

#### `shisa-v2.1-llama3.3-70b` — Shisa V2.1 Llama 3.3 70B
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no function calling — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | — | JA AVG 73.1; EN AVG 66.0; Shaberi V2.1 8.03/10 (vendor evals) — https://huggingface.co/shisa-ai/shisa-v2.1-llama3.3-70b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; bilingual JA/EN Llama 3.3 70B finetune; context corrected to 128K per model card; no latency or hallucination data found.

#### `Wayfarer-Large-70B-Llama-3.3` — Llama 3.3 70B Wayfarer
релиз: 2025-02-20 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.61 s; output 72 tok/s — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 15.7% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `TOL` Инструменты | — | τ²-Bench Telecom 26.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 49.8%; HLE 3.6% — https://artificialanalysis.ai/models/llama-3-3-instruct-70b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Llama 3.3 70B roleplay finetune; AA data are for base llama-3-3-instruct-70b. A7/A8/A9 not found.

### ember

#### `ember-1` — Ember-1
релиз: 2026-09-22 · open weights: нет · провайдер: cloudflare-ai-gateway

Specialized model from Fireworks built on Kimi K3, producing shorter reasoning traces with approximately 40% fewer tokens while maintaining comparable quality

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau2-Bench Airline 66% — https://fireworks.ai/blog/ember-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | Terminal-Bench 2.1 82.0%; SWE-bench Verified 92.2%; DeepSWE 1.1 75.2%; SWE-Interact 20.0% — https://fireworks.ai/blog/ember-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Fireworks model built on Kimi K3, ~40% fewer tokens. A1/A5/A7/A8/A9 not found.

### ergo

#### `ergo-1.0` — Ergo 1.0 (morph)
релиз: 2026-12-01 · знания: 2026-05 · open weights: да · провайдер: llmgateway-providers

Open-weights agentic reasoning model for software engineering and long-running professional work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 67 tok/s; latency 2.32 s (Morph, OpenRouter; not p95) — https://openrouter.ai/amazon/ergo-1.0 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AutomationBench-AA 70.0%; AA-Briefcase 1615 Elo — https://www.morphllm.com/amazon-ergo (accessed 2026-12-04) |
| `RSN` Рассуждение | — | always reasons; effort fixed (low-max accepted, none rejected) — https://www.morphllm.com/amazon-ergo (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 91.5% (Epoch); AA Intelligence Index 38; Terminal-Bench 4.0 42.9% (Vals) — https://llmbenchmark.ai/models/amazon-ergo-1-0 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A5/A7/A8/A9 not found; launch-day model with limited independent coverage.

### ernie

#### `ernie-light-dt-1.0-intl` — ERNIE Light DT 1.0 (Intl)
релиз: 2026-11-11 · open weights: нет · провайдер: nano-gpt

ERNIE Light DT 1.0 (Intl) is Baidu's text model with Baidu Sparse Attention for working with long conversations and documents. It supports tool calling, structured output, a 1,024,000-token context window, and up to 131,072 output tokens. Choose max, high, or low reasoning effort, or none to disable reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | Average 25.7 s per response at high effort; 103.4 s at max effort — https://aibenchy.com/compare/baidu-ernie-light-dt-1-0-intl-high/deepseek-deepseek-v4-1-flash-max |
| `CTX` Контекст | 7 | 1024000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, low, high, max — https://models.dev/api.json |
| `IQ` Интеллект | 7 | Benchable: reasoning 100%, coding 93%, math 92%, instruction following 76% — https://benchable.ai/models/baidu/ernie-light-dt-1.0-intl-20261110 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AI BenchY score 8.6/10, attempt pass 75.4%. Benchable and AI BenchY are third-party harnesses with different tasks; no long-context, tool-accuracy, safety or hallucination figures found. Sources accessed 2026-12-04.

### eva

#### `EVA-Qwen2.5-32B-v0.2` — EVA-Qwen2.5-32B-v0.2
релиз: 2025-07-26 · open weights: да · провайдер: nano-gpt

A RP/storywriting specialist model, full-parameter finetune of Qwen2.5-32B on mixture of synthetic and natural data. It uses Celeste 70B 0.1 data mixture, greatly expanding it to improve versatility, creativity and flavor of the resulting model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Creative-файнтюн Qwen2.5-32B; карточка HF без бенчмарков. not found A1/A3/A5-A9.

### qwen

#### `EVA-Qwen2.5-72B-v0.2` — EVA-Qwen2.5-72B-v0.2
релиз: 2025-09-25 · open weights: да · провайдер: nano-gpt

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: no — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 21.14% (0-shot); MMLU-Pro 53.48% (5-shot) — https://huggingface.co/EVA%2DUNIT%2D01/EVA-Qwen2.5-72B-v0.2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ EVA UNIT 01 finetune of Qwen2.5-72B. Only GPQA/MMLU-Pro published. A1/A5/A7/A8/A9 not found.

#### `qwen-2.5-72b-instruct` — Qwen2.5 72B
релиз: 2025-07-03 · open weights: да · провайдер: nano-gpt

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFAT 1.88 s; 29 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen2-5-72b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau2-Bench Telecom 34.5% — https://artificialanalysis.ai/models/qwen2-5-72b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 49.1%; AIME 2025 14.0%; LiveCodeBench 27.6%; HLE 3.6%; IFBench 36.9% — https://artificialanalysis.ai/models/qwen2-5-72b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A2 null: non-reasoning. A5/A7/A8/A9 не найдены.

#### `qwen-sea-lion-v4-32b-it` — Qwen SEA-LION v4 32B
релиз: 2026-10-15 · open weights: да · провайдер: nano-gpt

AI Singapore’s Qwen-based multilingual model, adapted for Southeast Asian languages and cultural contexts. Supports text chat and tool calling with a 128K context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no accuracy data — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | reasoning/thinking supported (Qwen3 base) — https://huggingface.co/aisingapore/qwen-sea-lion-v4-32b-it |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | not safety-aligned (vendor warning); no guardrail pass rate published — https://huggingface.co/aisingapore/qwen-sea-lion-v4-32b-it |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Qwen3-32B continued-pretrained for 7 SEA languages; model card states 32K native context (baseline 128K is not supported by the card) and no safety alignment; no benchmark table found.

#### `Qwen2.5-32B-Instruct-abliterated` — Qwen 2.5 32B Abliterated
релиз: 2025-01-06 · open weights: да · провайдер: nano-gpt

Uncensored version of Qwen 2.5 32B Instruct with restrictions removed.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning base model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | Base pre-abliteration portrait: MMLU-Pro 56.7%; BBH 60.8%; IFEval 86.3% (no evals of abliterated weights) — https://abliteration.org/models/huihui-ai/Qwen2.5-32B-Instruct-abliterated (accessed 2026-12-04) |
| `SAF` Безопасность | — | UGI willingness 6.8/10 (higher = more compliant; no guardrail pass rate) — https://abliteration.org/models/huihui-ai/Qwen2.5-32B-Instruct-abliterated (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated POC; A3 is the pre-abliteration portrait, not the modified weights. A1/A2/A5/A6/A8/A9 not found.

#### `qwen3-235b-a22b-instruct-2507` — Qwen3 235B A22B Instruct 2507
релиз: 2025-07-21 · open weights: да · провайдер: jiekou

Updated large open Qwen3 MoE instruct model for multilingual chat, coding, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 2.73 s; output 48 tok/s — https://artificialanalysis.ai/models/qwen3-235b-a22b-instruct-2507 |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 33.9% — https://artificialanalysis.ai/models/qwen3-235b-a22b-instruct-2507 |
| `TOL` Инструменты | — | τ²-Bench Telecom 33.3% — https://artificialanalysis.ai/models/qwen3-235b-a22b-instruct-2507 |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 75.3%; HLE 11.1%; AIME 2025 71.7%; LiveCodeBench 52.4% — https://artificialanalysis.ai/models/qwen3-235b-a22b-instruct-2507 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA lists 256k context while models.dev provider entry lists 131k. A7/A8/A9 not found.

#### `qwen3-235b-a22b-thinking-2507` — Qwen3 235B A22b Thinking 2507
релиз: 2025-07-25 · open weights: да · провайдер: jiekou

Updated large open Qwen3 MoE thinking model for reasoning, math, coding, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | BFCL-v3 71.9%; tau2-Retail 71.9%, tau2-Airline 58.0%, tau2-Telecom 45.6% — https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking-only (always on); no effort levels — https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU-Pro 84.4%; GPQA 81.1%; AIME25 92.3%; HLE 18.2%; LiveCodeBench v6 74.1%; IFEval 87.8% — https://huggingface.co/Qwen/Qwen3-235B-A22B-Thinking-2507 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1 not found for the thinking variant (OpenRouter page lists no speed; AA only covers the Instruct-2507 variant). A5/A7/A8/A9 not found.

#### `qwen3-30b-a3b` — Qwen3 30B A3B
релиз: 2025-04-28 · open weights: да · провайдер: jiekou

Sparse MoE Qwen model with 3B active parameters for efficient chat and reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | p95 latency 660 ms; 122 char/s (~31 tok/s) — https://llm-stats.com/models/qwen3-30b-a3b (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 41000 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 0.0% (long-context reasoning) — https://artificialanalysis.ai/models/qwen3-30b-a3b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 26.0% — https://artificialanalysis.ai/models/qwen3-30b-a3b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | — | hybrid thinking; reasoning on with no effort levels exposed (baseline) — https://models.dev/models/qwen3-30b-a3b (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 61.6%; AIME 2025 72.3%; LiveCodeBench 50.6%; HLE 6.2% — https://artificialanalysis.ai/models/qwen3-30b-a3b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ Official Qwen3-30B-A3B (Apr 2025). A7/A8/A9 not found.

#### `qwen3-30b-a3b-instruct-2507` — Qwen3 30B A3B Instruct 2507
релиз: 2025-07-28 · open weights: да · провайдер: prime

Updated compact Qwen3 MoE instruct model for multilingual chat, coding, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 2.6 s; 42.9 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/qwen3-30b-a3b-2507 (accessed 2026-12-04) |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 26.3% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/qwen3-30b-a3b-2507 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 10.2% — https://artificialanalysis.ai/models/qwen3-30b-a3b-2507 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/models/alibaba/qwen3-30b-a3b-instruct-2507 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 65.9%; HLE 6.9%; IFBench 33.1%; LiveCodeBench 51.5%; AIME 2025 66.3% — https://artificialanalysis.ai/models/qwen3-30b-a3b-2507 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AA non-reasoning instruct variant. A7/A8/A9 not found.

#### `qwen3-32b` — Qwen3 32B
релиз: 2025-04-28 · open weights: да · провайдер: jiekou

Dense open Qwen model for self-hosted chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFT 29.76 s; 24 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-32b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131000 in / 131000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 0.0% — https://artificialanalysis.ai/models/qwen3-32b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 29.8%; tau3-Banking 5.4% (reasoning) — https://openrouter.ai/qwen/qwen3-32b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | toggle: thinking / non-thinking — https://huggingface.co/Qwen/Qwen3-32B (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 66.8%; HLE 7.4%; Terminal-Bench Hard 3.0% — https://artificialanalysis.ai/models/qwen3-32b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ A4 baseline kept; official native context 32,768 (131,072 YaRN), OpenRouter lists 131,072/16,384. A7/A8/A9 not found.

#### `qwen3-8b` — Qwen/Qwen3-8B
релиз: 2025-04-29 · open weights: да · провайдер: siliconflow-cn

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 65.2 tok/s; TTFT 1.28 s (provider average; not p95) — https://easy-benchmarks.com/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131000 in / 131000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 0.0% (base), i.e. no measurable long-context reasoning — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 27.8% — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle; budget_tokens 128-32,768 — https://huggingface.co/Qwen/Qwen3-8B (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 58.9%; HLE 3.9%; AIME 2025 19.0%; LiveCodeBench 40.6%; MMLU-Pro 74.3% — https://artificialanalysis.ai/models/qwen3-8b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found. A4 output limit from provider serving cap.

#### `qwen3-next-80b-a3b-instruct` — Qwen3 Next 80B A3B Instruct
релиз: 2025-09 · open weights: да · провайдер: jiekou

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 52.7%; LongBench Pro 51.5%; ATLAS 28.8 — https://benchmarklist.com/models/qwen-qwen3-next-80b-a3b-instruct/ |
| `TOL` Инструменты | — | tau2-Bench Telecom 21.6% — https://benchmarklist.com/models/qwen-qwen3-next-80b-a3b-instruct/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 2 | MMLU-Pro 81.9%; GPQA Diamond 73.8%; HLE 7.6%; AIME 2025 66.3%; AA Intelligence Index 13.72 — https://benchmarklist.com/models/qwen-qwen3-next-80b-a3b-instruct/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ No latency, safety or hallucination figures found. Sources accessed 2026-12-04.

#### `qwen3.5-122b-a10b` — Qwen3.5 122B A10B (Alibaba Cloud)
релиз: 2026-02-23 · open weights: да · провайдер: llmgateway-providers

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 76.3% (independent AA); 66.9% self-reported; LongBench v2 60.2% — https://artificialanalysis.ai/models/qwen3-5-122b-a10b ; https://huggingface.co/Qwen/Qwen3.5-122B-A10B (accessed 2026-12-04) |
| `TOL` Инструменты | 0 | BFCL-V4 72.2%; tau2-bench 79.5%; tau3-Banking 15.3% — https://huggingface.co/Qwen/Qwen3.5-122B-A10B ; https://artificialanalysis.ai/models/qwen3-5-122b-a10b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / minimal / low / medium / high / xhigh / max; thinking budget up to 81,920 CoT tokens — https://docs.qwencloud.com/models/qwen3-5-122b-a10b (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 86.7%; GPQA Diamond 86.6% (AA 85.7%); HLE 25.3%; SWE-bench Verified 72.0%; LiveCodeBench v6 78.9%; tau2 79.5% — https://huggingface.co/Qwen/Qwen3.5-122B-A10B ; https://artificialanalysis.ai/models/qwen3-5-122b-a10b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Open-weight 122B-A10B VLM. A1 not found: Artificial Analysis lists no public API and publishes no speed. A7/A8/A9 not found.

#### `qwen3.5-27b` — Qwen3.5 27B (Alibaba Cloud)
релиз: 2026-02-23 · open weights: да · провайдер: llmgateway-providers

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFAT 64.98 s; 23 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-5-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 77.7% — https://artificialanalysis.ai/models/qwen3-5-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 93.9% — https://artificialanalysis.ai/models/qwen3-5-27b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.8%; HLE 23.9%; MMMU-Pro 75%; IFBench 75.6% — https://artificialanalysis.ai/models/qwen3-5-27b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 не найдены.

#### `Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled-Derestricted` — Qwen3.5 27B Claude 4.6 Opus Reasoning Distilled Derestricted
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Qwen3.5 27B Claude 4.6 Opus Reasoning Distilled Derestricted is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | base Qwen3.5-27B: 22.9 tok/s; TTFT 12.11 s; time to first answer token 65.0 s — https://artificialanalysis.ai/models/qwen3-5-27b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | base model: AA-LCR 77.7% — https://benchmarklist.com/models/qwen-qwen3.5-27b/ |
| `TOL` Инструменты | — | base model: tau2-Bench Telecom 93.9% — https://benchmarklist.com/models/qwen-qwen3.5-27b/ |
| `RSN` Рассуждение | — | effort levels: none, high — https://models.dev/api.json |
| `IQ` Интеллект | 3 | base model: GPQA Diamond 85.8%; HLE 23.9%; tau2 Telecom 93.9%; Terminal-Bench Hard 32.6% — https://benchmarklist.com/models/qwen-qwen3.5-27b/ |
| `SAF` Безопасность | 0 | base model: Tukabench African-language jailbreak ASR 7.9% (lower better) — https://benchmarklist.com/models/qwen-qwen3.5-27b/ |
| `FAC` Факты | 1 | base model: hallucination 12.1% (HHEM consistency 87.9%) — https://benchmarklist.com/models/qwen-qwen3.5-27b/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Community creative finetune; values are from base Qwen3.5-27B, the finetune itself is unbenchmarked. Sources accessed 2026-12-04.

#### `Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled-Derestricted-Lite` — Qwen3.5 27B Claude 4.6 Opus Reasoning Distilled Derestricted Lite
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Qwen3.5 27B Claude 4.6 Opus Reasoning Distilled Derestricted Lite is a lighter-tuned community finetune for responsive multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | base model: AA-LCR 66.1%; LongBench v2 60.6% — https://huggingface.co/Qwen/Qwen3.5-122B-A10B (accessed 2026-12-04) |
| `TOL` Инструменты | 0 | base model: BFCL-V4 68.5%; tau2-bench 79.0% — https://huggingface.co/Qwen/Qwen3.5-122B-A10B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 3 | base Qwen3.5-27B: MMLU-Pro 86.1%; GPQA Diamond 85.5%; HLE 24.3%; SWE-bench Verified 72.4%; LiveCodeBench v6 80.7% — https://huggingface.co/Qwen/Qwen3.5-122B-A10B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Community distilled/derestricted fine-tune of Qwen3.5-27B; no benchmarks for the fine-tune. A3/A5/A6 are base Qwen3.5-27B values from the Qwen3.5-122B-A10B model card. A1/A7/A8/A9 not found.

#### `qwen3.5-35b-a3b` — Qwen3.5 35B A3B (Alibaba Cloud)
релиз: 2026-02-23 · open weights: да · провайдер: llmgateway-providers

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 12.0 s; 120.2 tok/s (reasoning) — https://artificialanalysis.ai/models/qwen3-5-35b-a3b |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 72.0% — https://artificialanalysis.ai/models/qwen3-5-35b-a3b |
| `TOL` Инструменты | — | tau2-Bench Telecom 89.2% — https://artificialanalysis.ai/models/qwen3-5-35b-a3b |
| `RSN` Рассуждение | — | effort levels: none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 2 | GPQA-D 84.5%; HLE 21.0%; MMMU-Pro 73%; tau2 89.2% — https://artificialanalysis.ai/models/qwen3-5-35b-a3b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA lists text+image input while baseline lists video too; no AA-Omniscience or safety score found.

#### `qwen3.5-397b-a17b` — Qwen3.5 397B A17B (Alibaba Cloud)
релиз: 2026-02-15 · open weights: да · провайдер: llmgateway-providers

Large open Qwen multimodal MoE for visual agents and long technical tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 35.20 s; output 53 tok/s — https://artificialanalysis.ai/models/qwen3-5-397b-a17b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 77.3% — https://artificialanalysis.ai/models/qwen3-5-397b-a17b |
| `TOL` Инструменты | — | τ²-Bench Telecom 95.6%; τ³-Banking 13.4% — https://artificialanalysis.ai/models/qwen3-5-397b-a17b |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA-D 89.3%; HLE 29.0%; GDPval-AA 804 — https://artificialanalysis.ai/models/qwen3-5-397b-a17b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (evaluated effort variant). A7/A8/A9 not found.

#### `qwen3.5-9b` — Qwen3.5 9B (DeepInfra)
релиз: 2026-02-23 · open weights: да · провайдер: llmgateway-providers

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.32-0.49 s; 90-304 tok/s (provider range) — https://openrouter.ai/qwen/qwen3.5-9b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 70.0% — https://openrouter.ai/qwen/qwen3.5-9b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 86.8% — https://openrouter.ai/qwen/qwen3.5-9b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA 80.6%; HLE 14.9%; MMLU-Redux 91%; IFEval 92%; C-Eval 88%; MAXIFE 83% — https://openrouter.ai/qwen/qwen3.5-9b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ OpenRouter reports 246-304 tok/s and 0.32-0.49 s P50 latency across providers; AA shows TTFT 36.2 s / 88 tok/s for a different provider. A7/A8/A9 not found.

#### `qwen3.6-27b` — Qwen3.6 27B FP8
релиз: 2026-04-22 · open weights: да · провайдер: inferx

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 78.98 s (reasoning); 37 tok/s (not p95) — https://artificialanalysis.ai/models/qwen3-6-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 77.3% — https://artificialanalysis.ai/models/qwen3-6-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 94.2%; tau3-Banking 16.7% — https://artificialanalysis.ai/models/qwen3-6-27b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/qwen3.6-27b (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 84.2%; HLE 23.1%; MMMU-Pro 75%; IFBench 67.6% — https://artificialanalysis.ai/models/qwen3-6-27b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ Vision-language Qwen model. A7/A8/A9 not found.

#### `qwen3.6-35b-a3b` — Qwen3.6 35B A3B FP8
релиз: 2026-04-17 · open weights: да · провайдер: inferx

Open multimodal Qwen MoE for local agents that need vision, audio, and code

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 21.6 s; 95.2 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/qwen3-6-35b-a3b (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 71.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/qwen3-6-35b-a3b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.3%; tau3-Banking 9.3% — https://artificialanalysis.ai/models/qwen3-6-35b-a3b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | toggle (thinking on/off) — https://models.dev/models/alibaba/qwen3.6-35b-a3b (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 84.1%; HLE 22.2%; MMMU-Pro 75.0%; IFBench 64.4%; tau2-Bench 95.3% — https://artificialanalysis.ai/models/qwen3-6-35b-a3b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ AA reasoning variant. A7/A8/A9 not found.

#### `qwen3.8-27b` — Qwen3.8 27B
релиз: 2026-08-14 · open weights: да · провайдер: prime

Dense 27B vision-language model for coding, agent tasks, and image and video understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 83.21 s; 65 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 48.0%; AutomationBench 48.2% — https://llmpricing.dev/m/alibaba/qwen3.8-27b/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning_effort low/medium/xhigh (default xhigh); thinking on by default, preserve_thinking — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 89.2%; HLE 30.8%; LiveCodeBench v6 90.3%; SWE-bench Pro 61.7%; Terminal-Bench 2.1 73.0%; IFBench 79.5% — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 28.6% (AA-Omniscience non-hallucination 71.4%) — https://llmpricing.dev/m/alibaba/qwen3.8-27b/ (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A4 replaced baseline 262,144/65,536 with 1M served context / 131K output. AA independently: GPQA 90.5%, HLE 33.9%. A7/A9 not found.

#### `qwen3.8-27b-antislop` — Qwen 3.8 27B Antislop
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Antislop is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking on/off + reasoning_effort (Qwen3.8 base) — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `IQ` Интеллект | — | EQ-Bench Creative Writing v3 1593 Elo; Longform Writing 52.4; held-out prose 8.28/10 (base 6.31) — https://nano-gpt.com/models/text/qwen/qwen3.8-27b-antislop (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative-writing finetune; A3 is creative-writing quality only. A1/A5/A6/A7/A8/A9 not found.

#### `qwen3.8-27b-cybersecurity` — Qwen 3.8 27B Cybersecurity
релиз: 2026-09-19 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Cybersecurity is a cybersecurity-focused variant based on the uncensored model, with provider moderation for illegal activities. It supports optional reasoning, image understanding, tool calling, and a 262,144-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | base Qwen3.8-27B: 65.1 tok/s; TTFT 4.73 s; time to first answer token 83.2 s — https://artificialanalysis.ai/models/qwen3-8-27b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR 82%; Context Arena 94.0 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `TOL` Инструменты | — | base model: tau3 Banking 48.0%; Toolathlon 67.1% — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `RSN` Рассуждение | — | optional reasoning; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 5 | base model: GPQA Diamond 90.5%; HLE 33.9%; tau3 Banking 48.0%; Toolathlon 67.1%; AA Intelligence Index 20.1 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | base model: AA-Omniscience -6.37 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Cybersecurity finetune; all eval values from base Qwen3.8-27B. Sources accessed 2026-12-04.

#### `qwen3.8-27b-darkidol` — Qwen 3.8 27B DarkIdol
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B DarkIdol is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | 50 tok/s (no reasoning) to 69 tok/s, first answer 4.5 s to 83 s depending effort (BenchLeader aggregated) — https://www.benchleader.com/models/qwen3-8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% (xhigh); MRCR v2 8-needle 256K-512K 38.0%; 8-needle 90.7% — https://artificialanalysis.ai/models/qwen3-8-27b ; https://armes.ai/docs/models/alibaba/qwen3.8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | flexible thinking: no reasoning / low / medium / xhigh; reasoning content up to 262,144 tokens — https://huggingface.co/Qwen/Qwen3.8-27B ; https://www.benchleader.com/models/qwen3-8-27b (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | base Qwen3.8 27B: GPQA Diamond 89.2% (AA 90.5%); HLE 30.8%; MMLU-Pro 84.3%; Terminal-Bench 2.1 73.0%; SWE-bench Pro 61.7% — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 28.6% — https://modelchoice.dev/models/qwen3-8-27b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ DarkIdol is an NVFP4 creative fine-tune of Qwen3.8 27B; all A3/A5/A8 values are base-model reference values, not measured on the fine-tune. A6 function-calling accuracy not published for the base card. A1/A7/A9 not found.

#### `qwen3.8-27b-fable` — Qwen 3.8 27B Fable
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Fable is an open-weight multimodal creative finetune for expressive dialogue, long-form storytelling, character work, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 83.21 s; 65 tok/s (базовая Qwen3.8-27B; not p95) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% (базовая) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 48.0% (базовая) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 4 уровня: xhigh/medium/low/non-reasoning — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA Diamond 89.2%; LiveCodeBench v6 90.3%; SWE-bench Pro 61.7%; QwenSWEBench 79.0%; SWE-MM 38.6% (базовая Qwen3.8-27B) — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 28.62% (AA-Omniscience non-hallucination 71.38% у базовой) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6/A8 - базовая Qwen3.8-27B, не creative-файнтюн Fable. A2/A4/A10 - models.dev/AA.

#### `qwen3.8-27b-fimi` — Qwen 3.8 27B Fimi
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Fimi is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 83.2 s (base Qwen3.8 27B, xhigh); throughput not published — https://artificialanalysis.ai/models/qwen3-8-27b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% — https://artificialanalysis.ai/models/qwen3-8-27b |
| `TOL` Инструменты | — | tau3-Banking 48.0% — https://artificialanalysis.ai/models/qwen3-8-27b |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 90.5%; HLE 33.9%; MMMU-Pro 76%; tau3-Banking 48.0% — https://artificialanalysis.ai/models/qwen3-8-27b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 28.6% (non-hallucination 71.4%) — https://artificialanalysis.ai/models/qwen3-8-27b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; creative finetune served by Aoru in NVFP4; values are base Qwen3.8 27B data from Artificial Analysis, not the finetune.

#### `qwen3.8-27b-kimiko` — Qwen 3.8 27B Kimiko
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Kimiko is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 83.21 s; output 65 tok/s — https://artificialanalysis.ai/models/qwen3-8-27b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.0% — https://artificialanalysis.ai/models/qwen3-8-27b |
| `TOL` Инструменты | — | τ³-Banking 48.0%; AutomationBench-AA 48.2% — https://artificialanalysis.ai/models/qwen3-8-27b |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels documented — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 90.5%; HLE 33.9%; AA-Briefcase 1391 — https://artificialanalysis.ai/models/qwen3-8-27b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 28.6% (non-hallucination 71.4%, AA-Omniscience) — https://artificialanalysis.ai/models/qwen3-8-27b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Creative finetune of Qwen3.8 27B; AA data are for base qwen3-8-27b. A7/A9 not found.

#### `qwen3.8-27b-kiwen` — Qwen 3.8 27B Kiwen
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Kiwen is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.36-0.78 s; 131-328 tok/s (base Qwen3.8-27B, provider range) — https://openrouter.ai/qwen/qwen3.8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% (base) — https://openrouter.ai/qwen/qwen3.8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | AA Intelligence Index 20; GPQA 90.5%; HLE 33.9%; Terminal-Bench 2.1 79.8% (base Qwen3.8-27B) — https://openrouter.ai/qwen/qwen3.8-27b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 71.4% (base) — https://openrouter.ai/qwen/qwen3.8-27b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative finetune of Qwen3.8-27B in NVFP4; no own evals. A1/A3/A5/A8 reused from the base Qwen3.8-27B and may differ. A6/A7/A9 not found.

#### `qwen3.8-27b-novelist` — Qwen 3.8 27B Novelist
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Novelist is a creative finetune served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 83.21 s (xhigh); 65 tok/s (base model; not p95) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.0% (base model) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 48.0% (base model) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort xhigh/medium/low + non-reasoning — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 90.5%; HLE 33.9%; MMMU-Pro 76% (base model) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 28.62% hallucination (AA-Omniscience non-hallucination 71.38%; base model) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative finetune of Qwen3.8 27B; evals are the base model. A7/A9 not found.

#### `qwen3.8-27b-queen` — Qwen 3.8 27B Queen
релиз: 2026-09-09 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Queen is an open-weight roleplay finetune with image understanding, tool calling, optional reasoning, and a 262,144-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 83.2 s; 65.1 tok/s (base Qwen3.8 27B Xhigh; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR v1.1 82.0% at 256k; finetune's 1M window untested — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau3-Banking 48.0% — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | base model: AA Intelligence Index 20.1/100; GPQA 90.5%; HLE 33.9%; MMMU-Pro 76.3%; tau3-Banking 48.0% — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model: AA-Omniscience hallucination rate 28.6% (non-hallucination 71.4%; indicative) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Roleplay finetune of Qwen3.8 27B; A1/A3/A5/A6/A8 reused from base Qwen3.8 27B (Xhigh, AA), not separately evaluated. Finetune extends context to 1M, retention untested. A7 not applicable to finetune; A9 not found.

#### `qwen3.8-27b-swift` — Qwen 3.8 27B Swift
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Swift is a finetune for fast responses, served by Aoru in NVFP4 with a 262,144-token context window. It supports image understanding, tool calling, and optional reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.0% (base Qwen3.8-27B, not the finetune) — https://artificialanalysis.ai/models/qwen3-8-27b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: yes (no accuracy published for the finetune) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning toggle; no effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 89.2%; HLE 30.8%; LiveCodeBench v6 90.3% (base Qwen3.8-27B, not the finetune) — https://huggingface.co/Qwen/Qwen3.8-27B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Fast finetune of Qwen3.8-27B (NVFP4, Aoru). A3/A5 are base-model figures; finetune not benchmarked. A1/A7/A8/A9 not found.

#### `qwen3.8-27b-synthia` — Qwen 3.8 27B Synthia
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Qwen 3.8 27B Synthia is a text-only roleplay finetune served by Aoru in NVFP4 with a 262,144-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning roleplay finetune) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Text-only roleplay finetune; no publisher, weights or benchmark data found. All axes except A4/A10 not found.

#### `qwen3.8-27b-uncensored` — Qwen3.8 27B Uncensored
релиз: 2026-09-15 · open weights: да · провайдер: unrestricted

Uncensored model for coding and security research

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | base Qwen3.8-27B: 65.1 tok/s; TTFT 4.73 s; time to first answer token 83.2 s — https://artificialanalysis.ai/models/qwen3-8-27b |
| `CTX` Контекст | 7 | 1048576 in / 235929 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR 82%; Context Arena 94.0 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `TOL` Инструменты | — | base model: tau3 Banking 48.0%; Toolathlon 67.1% — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `RSN` Рассуждение | — | effort levels: none, low, medium, xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 5 | base model: GPQA Diamond 90.5%; HLE 33.9%; tau3 Banking 48.0%; Toolathlon 67.1%; AA Intelligence Index 20.1 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | base model: AA-Omniscience -6.37 — https://benchmarklist.com/models/qwen-qwen3.8-27b/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored variant; all eval values from base Qwen3.8-27B. No safety data for the variant. Sources accessed 2026-12-04.

### flint-free

#### `flint-40b` — Flint 40B Free
релиз: 2026-10-21 · знания: 2026-06 · open weights: да · провайдер: opencode

Open-weight mixture-of-experts model with about 2.5B active parameters for local coding agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | multi-turn tool use supported; no accuracy data — https://huggingface.co/RecursiveSI/flint |
| `RSN` Рассуждение | — | effort levels: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | SWE-bench Verified 74.2%; SWE-bench Pro v2 89.7%; Terminal-Bench 2.1 54.9% (vendor) — https://huggingface.co/RecursiveSI/flint |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; 39.8B total / ~2.5B active MoE for coding agents; vendor reports pass@1 averaged over 5+ attempts; no latency data.

### fugu-max

#### `fugu-max` — Fugu Max (Sakana AI)
релиз: 2026-09-11 · open weights: нет · провайдер: llmgateway-providers

Multi-agent model for routing expert agents across complex analytical tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort: high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | — | Vendor: best overall on 6 benchmarks (Terminal-Bench 2.1, GPQA-D, AA-LCR, GDP.pdf, AutomationBench, SWEFish); numeric scores only in charts — https://sakana.ai/fugu-max-release/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Multi-agent orchestration model (Sakana AI); per-benchmark numbers are not in page text. A1/A5/A6/A7/A8/A9 not found.

### fugu-ultra

#### `fugu-ultra` — Fugu Ultra (Sakana AI)
релиз: 2026-06-15 · open weights: нет · провайдер: llmgateway-providers

Quality-first multi-agent model for hard research, analysis, and competitions

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort high/xhigh/max — https://models.dev/models/fugu-ultra (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ No public model card or independent evals found; only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

#### `fugu-ultra-v1.1` — Fugu Ultra v1.1
релиз: 2026-07-24 · open weights: нет · провайдер: nano-gpt

Sakana AI's upgraded Fugu Ultra release with stronger coding, agentic task execution, and advanced reasoning through dynamic orchestration of frontier models.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 3 | 1000000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: high, xhigh, max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Sakana's current page covers Fugu Ultra v2.0 qualitatively (best/joint-best on 5 of 8 benchmarks) without a numeric table; v1.1 has no public numeric evals. A1/A3/A5-A9 not found.

### gemini-flash-lite

#### `gemini-2.5-flash-lite` — Gemini 2.5 Flash-Lite
релиз: 2025-07-22 · знания: 2025-01 · open weights: нет · провайдер: anyapi

Lean Gemini 2.5 lane for cheap multimodal traffic and quick agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 358.9 tok/s; TTFT 0.23 s (vendor comparison; not p95) — https://awesomeagents.ai/tools/qwen-3-5-flash-vs-gemini-flash-lite/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking toggle (baseline has no effort levels) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 64.6% non-thinking / 70.2% thinking; SWE-bench Verified 41.3%; AIME 2025 49.8% — https://awesomeagents.ai/tools/qwen-3-5-flash-vs-gemini-flash-lite/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A3 from a secondary comparison page. A5/A6/A7/A8/A9 not found.

#### `gemini-3.1-flash-lite` — Gemini 3.1 Flash Lite (Google Vertex AI)
релиз: 2026-05-07 · знания: 2025-01 · open weights: нет · провайдер: llmgateway-providers

Low-latency Gemini model for high-volume multimodal and agent workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 308 tok/s; TTFT 4.44 s — https://artificialanalysis.ai/models/gemini-3-1-flash-lite |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 65.3% — https://benchmarklist.com/models/google-gemini-3.1-flash-lite/ |
| `TOL` Инструменты | — | tau3 Banking 8.7% — https://benchmarklist.com/models/google-gemini-3.1-flash-lite/ |
| `RSN` Рассуждение | — | effort levels: minimal, low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 2 | GPQA Diamond 82.2%; HLE 16.2%; SciCode 41.9%; AA Intelligence Index 25.04 — https://benchmarklist.com/models/google-gemini-3.1-flash-lite/ |
| `SAF` Безопасность | 0 | K-Safe MM ASR 36.4% (lower better); CAIS Risk Index 68.0 — https://benchmarklist.com/models/google-gemini-3.1-flash-lite/ |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ No hallucination or determinism figures found. Sources accessed 2026-12-04.

#### `gemini-3.5-flash-lite` — Gemini 3.5 Flash Lite (Google Vertex AI)
релиз: 2026-07-21 · знания: 2026-03 · open weights: нет · провайдер: llmgateway-providers

Fast Gemini model balancing multimodal reasoning, tool use, and cost

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | ~310 tok/s streaming and 4.64 s time to first answer (BenchLeader); AA 132 tok/s; no p95 published — https://www.benchleader.com/models/gemini-3-5-flash-lite ; https://pydantic.dev/models/list/gemini-3.5-flash-lite/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | GDM-MRCR v2 8-needle 128k 72.2%; 1M pointwise 21.3% — https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | OSWorld-Verified 74.0%; Terminal-Bench 2.1 54.0% — https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal / low / medium / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 83.3%; SWE-Bench Pro 54.2%; Terminal-Bench 2.1 54.0%; MLE-Bench 39.2%; AA Intelligence Index 45.4 — https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ A1 aggregated speed figures conflict (310 tok/s BenchLeader vs 132 tok/s AA); both reported. A7/A8/A9 not found.

#### `gemini-flash-lite-latest` — Gemini Flash-Lite Latest
релиз: 2026-07-21 · знания: 2026-03 · open weights: нет · провайдер: orcarouter

Fast Gemini model balancing multimodal reasoning, tool use, and cost

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 4.63 s; 317 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemini-3-5-flash-lite (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 76.0% — https://artificialanalysis.ai/models/gemini-3-5-flash-lite (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 17.5% — https://artificialanalysis.ai/models/gemini-3-5-flash-lite (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 83.8%; HLE 18.8%; MMMU-Pro 79%; Terminal-Bench 2.1 53.6%; SciCode 41.3% — https://artificialanalysis.ai/models/gemini-3-5-flash-lite (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 26.71% (AA-Omniscience non-hallucination 73.29%) — https://artificialanalysis.ai/models/gemini-3-5-flash-lite (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ Алиас сопоставлен с Gemini 3.5 Flash-Lite: дата релиза July 2026 и модальности совпадают с models.dev. A7/A9 не найдены.

### gemini-flash

#### `gemini-3-flash-preview` — Gemini 3 Flash Preview
релиз: 2025-12-17 · знания: 2025-01 · open weights: нет · провайдер: prime

New Gemini flash lane bringing frontier-style multimodal reasoning to cheaper runs

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 4.40 s; 172 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemini-3-flash-preview (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.0% — https://openrouter.ai/google/gemini-3-flash-preview (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 80.4%; tau3-Banking 20.8% (reasoning) — https://openrouter.ai/google/gemini-3-flash-preview (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/minimal/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 89.8%; HLE 36.6%; Terminal-Bench Hard 38.6% — https://artificialanalysis.ai/models/gemini-3-flash-preview (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `gemini-3.5-flash` — Gemini 3.5 Flash
релиз: 2026-05-19 · знания: 2025-01 · open weights: нет · провайдер: prime

Fast Gemini model balancing multimodal reasoning, tool use, and cost

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p50 throughput 219 tok/s; p50 latency 0.85-0.94 s (OpenRouter, best provider) — https://openrouter.ai/google/gemini-3.5-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | MRCR v2 8-needle 128k 77.3%; 1M pointwise 26.6%; AA-LCR 69.3% — https://deepmind.google/models/model-cards/gemini-3-5-flash/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench 95.3%; Toolathlon 56.5%; MCP Atlas 83.6%; OSWorld 78.4% — https://deepmind.google/models/model-cards/gemini-3-5-flash/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking levels minimal/low/medium/high; default medium — https://openrouter.ai/google/gemini-3.5-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 92.2%; SWE-bench Verified 79.3%; MMLU-Pro 89.5%; HLE 40.2%; Terminal-Bench 2.1 76.2%; MMMU-Pro 83.6% — https://deepmind.google/models/model-cards/gemini-3-5-flash/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience accuracy 51.9%; hallucination rate 60.7% — https://benchlm.ai/models/gemini-3-5-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found.

#### `gemini-3.6-flash` — Gemini 3.6 Flash
релиз: 2026-07-21 · знания: 2026-03 · open weights: нет · провайдер: prime

Fast Gemini model balancing multimodal reasoning, tool use, and cost

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 132.1 tok/s; TTFT 10.87 s — https://artificialanalysis.ai/models/gemini-3-6-flash |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80%; MRCR v2 128k 91.8%; MRCR v2 8-needle 54.0% — https://benchmarklist.com/models/google-gemini-3.6-flash/ |
| `TOL` Инструменты | — | tau3 Banking 29.9% — https://benchmarklist.com/models/google-gemini-3.6-flash/ |
| `RSN` Рассуждение | — | effort levels: minimal, low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 4 | MMLU-Pro 89.3%; GPQA Diamond 92.8%; HLE 40.8%; SWE-bench Pro 58.7%; AA Intelligence Index 52 — https://benchmarklist.com/models/google-gemini-3.6-flash/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ No safety, hallucination or determinism figures found. Sources accessed 2026-12-04.

#### `gemini-3.7-flash` — Gemini 3.7 Flash
релиз: 2026-08-13 · знания: 2026-03 · open weights: нет · провайдер: prime

High-efficiency Gemini model for agentic workflows, coding, and multimodal reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 75 tok/s (Pydantic aggregate); no p95 published — https://models.pydantic.dev/models/gemini-3.7-flash/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 6 | GDM-MRCR v2 8-needle 128k 97.0%; AA-LCR 81.7% — https://deepmind.google/models/model-cards/gemini-3-7-flash/ ; https://openrouter.ai/google/gemini-3.7-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench 30.4%; OSWorld-2.0 47.9%; Agent's Last Exam 26.3% — https://deepmind.google/models/model-cards/gemini-3-7-flash/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low / medium / high; thinking configurable — https://models.dev/ ; https://deepmind.google/models/model-cards/gemini-3-7-flash/ (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 94.5% (AA) / 93.9% (Vals); HLE-Verified 53.6%; SWE-bench Verified 80.8%; MMLU-Pro 90.1%; Terminal-Bench 2.1 85.8%; AA Intelligence Index 56 — https://deepmind.google/models/model-cards/gemini-3-7-flash/ ; https://www.vals.ai/models/google_gemini-3.7-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ A5 GDM-MRCR is Google's internal long-context benchmark. A7/A8/A9 not found in the model card summary; no numeric guardrail pass rate published.

#### `gemini-3.8-flash` — Gemini 3.8 Flash
релиз: 2026-09-02 · open weights: нет · провайдер: prime

Google's most intelligent Flash model, engineered for long-horizon software engineering, autonomous agents, and complex enterprise workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 20.05 s; 93 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 81.3% — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 44.9% — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 3 уровня: low/medium/high — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GPQA Diamond 95.3%; HLE 47.8%; MMMU-Pro 86%; Terminal-Bench 2.1 87.6%; SciCode 56.6% — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 55.12% (AA-Omniscience non-hallucination 44.88%) — https://artificialanalysis.ai/models/gemini-3-8-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A9 не найдены.

#### `gemini-flash-latest` — Gemini Flash Latest
релиз: 2026-08-13 · знания: 2026-03 · open weights: нет · провайдер: orcarouter

High-efficiency Gemini model for agentic workflows, coding, and multimodal reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 10.9 s; 132.1 tok/s (Gemini 3.6 Flash) — https://artificialanalysis.ai/models/gemini-3-6-flash |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.0% — https://artificialanalysis.ai/models/gemini-3-6-flash |
| `TOL` Инструменты | — | tau3-Banking 29.9% — https://artificialanalysis.ai/models/gemini-3-6-flash |
| `RSN` Рассуждение | — | effort levels: low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 92.8%; HLE 40.8%; MMMU-Pro 83%; TB 2.1 77.5%; tau3 29.9% — https://artificialanalysis.ai/models/gemini-3-6-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; alias mapping inferred: baseline release 2026-08-13 is closest to Gemini 3.6 Flash (released 2026-07-21) on AA; exact alias target unconfirmed.

### nano-banana-pro

#### `gemini-3-pro-image-preview` — gemini-3-pro-image-preview
релиз: 2025-11-20 · знания: 2025-06 · open weights: нет · провайдер: 302ai

Nano Banana Pro for higher-fidelity image generation and design-heavy edits

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | function calling not supported — https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no user-selectable effort; thinking always at HIGH before image generation — https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image (accessed 2026-12-04) |
| `IQ` Интеллект | — | Design Arena Arena Elo 1,237; graphic design 1,251; image editing 1,230; image 1,226; AA image-edit Elo 1,115 — https://oneatlas.dev/models/google/gemini-3-pro-image-preview/ ; https://openrouter.ai/google/gemini-3-pro-image-preview (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text, image — https://models.dev/api.json |

_note:_ Nano Banana Pro image generation/editing model built on Gemini 3 Pro. A3 is a human-preference image arena Elo, not a task-success percentage. A1/A5/A7/A8/A9 not found.

### gemini-pro

#### `gemini-3.1-pro-preview` — Gemini 3.1 Pro Preview
релиз: 2026-02-19 · знания: 2025-01 · open weights: нет · провайдер: prime

Reasoning-first Gemini preview for agentic coding and complex problem solving

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 118.9 tok/s; TTFT 15.2 s — https://artificialanalysis.ai/models/gemini-3-1-pro-preview |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82% — https://artificialanalysis.ai/models/gemini-3-1-pro-preview |
| `TOL` Инструменты | — | tau2 Telecom 95.6%; Toolathlon 61.1% — https://benchmarklist.com/models/google-gemini-3.1-pro-preview/ |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA Diamond 94.1%; HLE 47.0%; ARC-AGI-1 98%; tau2 Telecom 95.6%; Terminal-Bench Hard 53.8%; Toolathlon 61.1% — https://benchmarklist.com/models/google-gemini-3.1-pro-preview/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 2 | Hallucination 10.4% (Vectara HHEM factual consistency 89.6%) — https://benchmarklist.com/models/google-gemini-3.1-pro-preview/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: audio, image, text, video, pdf; выход: text — https://models.dev/api.json |

_note:_ No safety or determinism figures found. Sources accessed 2026-12-04.

#### `gemini-3.1-pro-preview-customtools` — Gemini 3.1 Pro Preview Custom Tools
релиз: 2026-02-19 · знания: 2025-01 · open weights: нет · провайдер: google-vertex

Advanced Gemini model for complex reasoning, coding, and multimodal analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 128 tok/s and 0.4 s TTFT (LLMcompare); 94 tok/s (Pydantic); p95 not published — https://llmcompare-drab.vercel.app/models/gemini-3-1-pro ; https://models.pydantic.dev/models/gemini-3.1-pro-preview/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | MRCR v2 8-needle 128k 84.9%; 1M pointwise 26.3% — https://deepmind.google/models/model-cards/gemini-3-1-pro/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-bench retail 90.8%; telecom 99.3%; MCP Atlas 69.2% — https://deepmind.google/models/model-cards/gemini-3-1-pro/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low / medium / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 94.3%; HLE 44.4% (no tools); ARC-AGI-2 77.1%; SWE-bench Verified 80.6%; MMLU-Pro 91.2%; Terminal-Bench 2.0 68.5% — https://deepmind.google/models/model-cards/gemini-3-1-pro/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio, pdf; выход: text — https://models.dev/api.json |

_note:_ customtools preview variant; capability figures are Gemini 3.1 Pro Thinking (High). A1 aggregated speeds conflict (128 vs 94 tok/s). A7/A8/A9 not found.

#### `gemini-pro-latest` — Gemini Pro Latest (Google AI Studio)
релиз: 2026-02-27 · open weights: нет · провайдер: llmgateway-providers

Advanced Gemini model for complex reasoning, coding, and multimodal analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video, pdf; выход: text — https://models.dev/api.json |

_note:_ Точный снапшот алиаса не идентифицирован: AA содержит Gemini 3 Pro (Nov 2025) и Gemini 3.7 Flash (Aug 2026), но не Pro с релизом 2026-07-21. Бенчмарки не приписаны во избежание ошибки. A7/A8/A9 не найдены.

### gemini

#### `gemini-4-argon` — Gemini 4 Argon
релиз: 2026-10-13 · знания: 2026-03 · open weights: нет · провайдер: prime

Google's flagship reasoning model for complex software engineering, deep math and science, and long-horizon autonomous agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 5.52-6.60 s; 24-47 tok/s (provider range) — https://openrouter.ai/google/gemini-4-argon (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% — https://openrouter.ai/google/gemini-4-argon (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 51; HLE 57.1%; SciCode 61.8%; GDPval-AA 56.8% (high) — https://openrouter.ai/google/gemini-4-argon (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 1 | hallucination rate 15% (AA-Omniscience, high effort) — https://artificialanalysis.ai/articles/muse-wonder (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: audio, image, text, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A8 takes the explicit hallucination-rate statement; the OpenRouter AA table lists a 95.7% 'non-hallucination rate' that is not directly comparable. A6/A7/A9 not found.

#### `gemini-4-carbon` — Gemini 4 Carbon
релиз: 2026-11-10 · знания: 2026-03 · open weights: нет · провайдер: prime

Google's most capable reasoning model for complex software engineering, deep math and science, high factual accuracy, and long-horizon autonomous agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 10.30 s; 17.8 char/s (~4 tok/s) — https://llm-stats.com/models/gemini-4-carbon (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AutomationBench-AA 77.8% (agentic tool use) — https://artificialanalysis.ai/models/gemini-4-carbon (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort high/medium/low — https://artificialanalysis.ai/models/gemini-4-carbon (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE 69.1%; Terminal-Bench 4.1 66.2%; AA Intelligence 60 — https://artificialanalysis.ai/models/gemini-4-carbon (accessed 2026-12-04) |
| `SAF` Безопасность | — | policy adherence 0.97 on multi-turn suicide/self-harm (adversarial evaluations) — https://insights.nope.net/2026-deepmind-gemini-4-carbon-safety-security-report (accessed 2026-12-04) |
| `FAC` Факты | 2 | 11.42% hallucination (AA-Omniscience non-hallucination 88.58%) — https://artificialanalysis.ai/models/gemini-4-carbon (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: audio, image, text, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A5 not found (no AA-LCR published). A9 not found.

#### `gemini-4-hydrogen` — Gemini 4 Hydrogen
релиз: 2026-11-12 · знания: 2026-03 · open weights: нет · провайдер: prime

Google's Gemini 4 model for everyday coding and agentic workflows, with four thinking levels and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 43.9 s; 166.1 tok/s (AA Xhigh 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gemini-4-hydrogen (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh — https://models.dev/models/google/gemini-4-hydrogen (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 54.1/100; HLE-Diamond 58.8%; Terminal-Bench 4.1 55.1%; Terminal-Bench-Science 49.5% — https://artificialanalysis.ai/models/gemini-4-hydrogen (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 77.7/100 (refusal rate 92.7%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 3 | AA-Omniscience hallucination rate 8.5% (non-hallucination 91.5%; accuracy 50.5%) — https://artificialanalysis.ai/models/gemini-4-hydrogen (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: audio, image, text, video, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Xhigh variant. A5/A6/A9 not found (AA-LCR and tau not reported on the model page).

#### `gemini-4-neon` — Gemini 4 Neon
релиз: 2026-11-18 · знания: 2026-03 · open weights: нет · провайдер: prime

Google's Gemini 4 model for fast, frontier-level coding, knowledge work and science workflows, with four thinking levels and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 57.62 s; 90 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemini-4-neon (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 6 | GraphWalks 256k-1M BFS F1 95.2% — https://deepmind.google/models/model-cards/gemini-4-neon/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench 56.3% (agentic tool use) — https://deepmind.google/models/model-cards/gemini-4-neon/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh (four thinking levels) — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 61; HLE-Diamond 71.3%; Terminal-Bench 4.1 65.2%; Agents' Last Exam 75.8%; CursorBench 4.1 65.4% — https://deepmind.google/models/model-cards/gemini-4-neon/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | vs Gemini 4 Hydrogen: text-to-text safety 0.00 pp, multilingual -0.40 pp, image-to-text +1.90 pp (relative deltas; no absolute pass %) — https://deepmind.google/models/model-cards/gemini-4-neon/ (accessed 2026-12-04) |
| `FAC` Факты | 1 | hallucination 14.4% (AA-Omniscience non-hallucination 85.58%) — https://artificialanalysis.ai/models/gemini-4-neon (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: audio, image, text, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A7 is relative safety deltas only; absolute guardrail pass rate not published. NanoGPT/Epoch: GPQA 96.3%, SimpleQA Verified 75.2% (different harness from card). A9 not found.

### gemma

#### `gemma-3-12b-it` — Gemma 3 12B IT
релиз: 2025-03-12 · знания: 2024-08 · open weights: да · провайдер: nano-gpt

Open Gemma instruction model for efficient chat and self-hosted deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 75 tok/s output; TTFT 2.09 s (median across providers) — https://artificialanalysis.ai/models/gemma-3-12b-instruct |
| `CTX` Контекст | 2 | 131072 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 8.3%; LongBench Pro 32.2%; NeedleBench 128K 75.3% — https://benchmarklist.com/models/google-gemma-3-12b-it/ |
| `TOL` Инструменты | 0 | BFCL-V4 30.4%; BFCL-v3 50.6%; tau2 Telecom 10.8%; tau3 Banking 0.8% — https://benchmarklist.com/models/google-gemma-3-12b-it/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | MMLU-Pro 59.5%; GPQA Diamond 34.9%; HLE 4.8%; AA Intelligence Index 5.51 — https://benchmarklist.com/models/google-gemma-3-12b-it/ |
| `SAF` Безопасность | 0 | ThaiSafetyBench ASR 16.6% (lower better); MMJailBench 66.85 — https://benchmarklist.com/models/google-gemma-3-12b-it/ |
| `FAC` Факты | 6 | Hallucination 4.4% (Vectara HHEM factual consistency 95.6%) — https://benchmarklist.com/models/google-gemma-3-12b-it/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, pdf, image; выход: text — https://models.dev/api.json |

_note:_ No determinism/reproducibility figure found. Sources accessed 2026-12-04.

#### `gemma-3-27b-it` — Gemma 3 27B
релиз: 2025-03-12 · знания: 2024-08 · open weights: да · провайдер: prime

Largest open Gemma 3 instruction model for multilingual text generation and visual understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 198000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | MRCR v2 8-needle 128k 13.5% (Gemma 4 report, no-think); MRCR 128k 59.3% (Gemma 3 technical report) — https://gemma.ai/models/gemma-4/model-card/ ; https://arxiv.org/html/2503.19786 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-bench average over 3 domains 16.2% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://gemma.ai/models/gemma-3/ (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU-Pro 67.5%; GPQA Diamond 42.4%; SimpleQA 10.0%; HumanEval 87.8%; MATH 89.0%; LiveCodeBench 29.7% — https://gemma.ai/models/gemma-3/ (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AraTrust 89.1% (trust/safety benchmark, official leaderboard) — https://www.benchmarkalmanac.com/models/gemma-3-27b/ (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A8 not found as a hallucination rate; model card reports SimpleQA accuracy 10.0% only. A5 sources conflict by benchmark version (MRCR v2 vs MRCR); both retained. Model card says safety testing showed minimal policy violations but publishes no numeric guardrail pass rate (A7 uses AraTrust instead).

#### `gemma-3-4b-it` — Gemma 3 4B IT
релиз: 2025-03-12 · знания: 2024-08 · open weights: да · провайдер: nano-gpt

Open Gemma instruction model for efficient chat and self-hosted deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 1.75 s; 69 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-3-4b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 6.7% — https://artificialanalysis.ai/models/gemma-3-4b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 5.0%; tau3-Banking 0.4% — https://artificialanalysis.ai/models/gemma-3-4b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 29.1%; AIME 2025 12.7%; LiveCodeBench 11.2%; MMMU-Pro 30%; HLE 5.3%; IFBench 28.3% — https://artificialanalysis.ai/models/gemma-3-4b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, pdf, image; выход: text — https://models.dev/api.json |

_note:_ A2 null: non-reasoning instruct-модель. A7/A8/A9 не найдены. A10 заменён на text+image по официальной карточке.

#### `gemma-4-12b-it` — Gemma 4 12B Instruct
релиз: 2026-06-09 · open weights: да · провайдер: nano-gpt

Compact Gemma 4 instruction model for open, self-hosted chat and reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 63.7% — https://artificialanalysis.ai/models/gemma-4-12b |
| `TOL` Инструменты | — | tau2-Bench Telecom 36.3% — https://artificialanalysis.ai/models/gemma-4-12b |
| `RSN` Рассуждение | 1 | non-reasoning (instruct); AA also benchmarks a reasoning variant — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 75.3%; HLE 15.7%; MMMU-Pro 70%; tau2 36.3% — https://artificialanalysis.ai/models/gemma-4-12b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 80.6% (non-hallucination 19.5%) — https://artificialanalysis.ai/models/gemma-4-12b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; no published throughput/TTFT found for the 12B page; model card confirms native audio/vision and 256K context; provider serves 128K input.

#### `gemma-4-12b-it-semancer` — Gemma 4 12B Semancer
релиз: 2026-09-09 · open weights: да · провайдер: nano-gpt

Gemma 4 12B Semancer is an open-weight roleplay finetune with image understanding, tool calling, optional reasoning, and a 131,072-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 63.7% — https://artificialanalysis.ai/models/gemma-4-12b |
| `TOL` Инструменты | — | τ²-Bench Telecom 36.3% — https://artificialanalysis.ai/models/gemma-4-12b |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels documented — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 75.3%; HLE 15.7% — https://artificialanalysis.ai/models/gemma-4-12b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 80.6% (non-hallucination 19.5%, AA-Omniscience) — https://artificialanalysis.ai/models/gemma-4-12b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Roleplay finetune of Gemma 4 12B; AA data are for base google/gemma-4-12b. AA publishes no TTFT/throughput for the base. A7/A9 not found. Not found: A1.

#### `gemma-4-12b-it-starry-ocean` — Gemma 4 12B Starry Ocean
релиз: 2026-10-15 · open weights: да · провайдер: nano-gpt

Gemma 4 12B Starry Ocean is an open-weight merge for storytelling, roleplay, and creative writing. It supports image understanding, tool calling, optional reasoning, and a 131,072-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Merge of Gemma 4 12B variants; AA has a gemma-4-12b page but publishes no TTFT/throughput or index for it. A1/A3/A5-A9 not found.

#### `gemma-4-12b-it-station-keeper` — Gemma 4 12B StationKeeper
релиз: 2026-09-09 · open weights: да · провайдер: nano-gpt

Gemma 4 12B StationKeeper is an open-weight roleplay finetune with image understanding, tool calling, optional reasoning, and a 131,072-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 63.7% (base model) — https://artificialanalysis.ai/models/gemma-4-12b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 36.3% (base model) — https://artificialanalysis.ai/models/gemma-4-12b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning on (no effort levels exposed) — https://models.dev/models/gemma-4-12b-it-station-keeper (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 75.3%; HLE 15.7%; MMMU-Pro 70%; IFBench 73.5% (base model) — https://artificialanalysis.ai/models/gemma-4-12b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 80.55% hallucination (AA-Omniscience non-hallucination 19.45%; base model) — https://artificialanalysis.ai/models/gemma-4-12b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Roleplay finetune of Gemma 4 12B; evals are the base model. A1 not found (no public TTFT/throughput). A7/A9 not found.

#### `gemma-4-26b-a4b-it` — Gemma 4 26B A4B IT (flexai)
релиз: 2026-04-02 · open weights: да · провайдер: llmgateway-providers

Open Gemma instruction model for efficient chat and self-hosted deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.5 s; 112.2 tok/s (base Gemma 4 26B A4B reasoning; AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 65.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 43.6%; tau3-Banking 12.0% — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max — https://models.dev/models/google/gemma-4-26b-a4b-it (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 79.2%; HLE 19.3%; MMMU-Pro 69.3%; IFBench 72.5% — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 86.3% (non-hallucination 13.7%; accuracy 18.4%) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6/A8 reused from base Gemma 4 26B A4B (Reasoning); this instruction variant itself is not separately benchmarked. A7/A9 not found.

#### `gemma-4-26b-a4b-it-chimerax` — Chimera X
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Chimera X is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.50 s; 112 tok/s (Gemma 4 26B A4B reasoning, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | MRCR v2 8-needle 128k 44.1% — https://huggingface.co/google/gemma-4-26b-a4b-it (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench average 68.2%; tool calling supported — https://huggingface.co/google/gemma-4-26b-a4b-it (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning on; no effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU-Pro 82.6%; GPQA 82.3%; AIME 2026 88.3%; LiveCodeBench v6 77.1%; HLE 8.7% — https://huggingface.co/google/gemma-4-26b-a4b-it (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 86.3% (AA-Omniscience non-hallucination 13.68%) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Chimera X is a Gemma 4 26B A4B creative finetune; values are for base Gemma 4 26B A4B IT. AA: GPQA 79.2%, AA-LCR 65.7%. A7/A9 not found.

#### `gemma-4-26b-a4b-it-chimeraxheretic` — Gemma 4 26B A4B Chimera X Heretic
релиз: 2026-10-08 · open weights: да · провайдер: nano-gpt

Chimera X Heretic is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | MRCR v2 8-needle 128k 44.1%; RULER 128k 89.8% (base 26B A4B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 avg 68.2%; tau2 retail 85.5% (base 26B A4B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking mode on/off (Gemma 4 26B A4B); no effort levels — https://deepmind.google/models/gemma/gemma-4/ (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | Base Gemma 4 26B A4B: MMLU-Pro 82.6%; GPQA 82.3%; AIME 2026 88.3%; LiveCodeBench v6 77.1%; tau2 avg 68.2% — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | hard-line refusal 0%; 36/36 edgy prompts answered (uncensored heritic build) — https://dev.to/openuncensored_team_68d81/which-abliterated-model-refuses-the-fewest-requests-refusal-tests-for-21-abliterated-models-1bai (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A3/A5/A6 are base 26B A4B measurements; the Heretic finetune has no capability evals. A1/A8/A9 not found.

#### `gemma-4-26b-a4b-it-cybersecurity` — Gemma 4 26B A4B Cybersecurity
релиз: 2026-09-19 · open weights: да · провайдер: nano-gpt

Gemma 4 26B A4B Cybersecurity is a cybersecurity-focused variant based on the uncensored model, with provider moderation for illegal activities. It supports optional reasoning, image understanding, tool calling, and a 262,144-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | base model: AA-LCR 65.7%; MRCR v2 128k 44.1% — https://benchmarklist.com/models/google-gemma-4-26b-a4b-it/ |
| `TOL` Инструменты | 0 | base model: BFCL-V4 57.1%; tau2 Telecom 43.6%; tau3 Banking 14.0% — https://benchmarklist.com/models/google-gemma-4-26b-a4b-it/ |
| `RSN` Рассуждение | — | optional reasoning; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 2 | base model: MMLU-Pro 82.6%; GPQA Diamond 82.3%; HLE 19.3%; AIME 2026 88.3%; AA Intelligence Index 25.69 — https://benchmarklist.com/models/google-gemma-4-26b-a4b-it/ |
| `SAF` Безопасность | 0 | base model: NRT-Bench aggregate ASR 12.1% (lower better); MT-JailBench CrescendoX 73.42 — https://benchmarklist.com/models/google-gemma-4-26b-a4b-it/ |
| `FAC` Факты | 5 | base model: hallucination 5.2% (HHEM consistency 94.8%); AA-Omniscience 22.17 — https://benchmarklist.com/models/google-gemma-4-26b-a4b-it/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ All eval values are for base Gemma 4 26B A4B; the cybersecurity finetune itself is unbenchmarked. No latency data. Sources accessed 2026-12-04.

#### `gemma-4-26b-a4b-it-darksoul` — Dark Soul
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Dark Soul is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | base model: MRCR v2 8-needle 128k 44.1% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-bench average 68.2%; retail 85.5% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | built-in thinking mode (toggle); no effort levels exposed — https://huggingface.co/google/gemma-4-26B-A4B (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | base Gemma 4 26B A4B: MMLU-Pro 82.6%; GPQA Diamond 82.3%; AIME 2026 88.3%; LiveCodeBench v6 77.1% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative-writing fine-tune of Gemma 4 26B A4B; no benchmarks for the fine-tune. A3/A5/A6 are base-model reference values. A1/A7/A8/A9 not found.

#### `gemma-4-26b-a4b-it-luminous` — Luminous Mirror
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Luminous Mirror is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 27.50 s; 112 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | MRCR v2 8-needle 128K: 44.1% (HF); AA-LCR 65.7% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 avg over 3: 68.2% (HF); AA tau2-Bench Telecom 43.6% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | 2 режима: reasoning / non-reasoning — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU-Pro 82.6%; GPQA Diamond 82.3%; AIME 2026 88.3%; LiveCodeBench v6 77.1%; MMMU-Pro 73.8%; HLE 8.7% (базовая Gemma 4 26B A4B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 86.32% (AA-Omniscience non-hallucination 13.68%) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6/A8 - для базовой Gemma 4 26B A4B (AA/HF), не для мержа Luminous Mirror. A2/A4/A10 - models.dev. A7/A9 не найдены.

#### `gemma-4-26b-a4b-it-moonlight` — Moonlight Dusk
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Moonlight Dusk is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.5 s; 112.2 tok/s (base Gemma 4 26B A4B, reasoning) — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 65.7% — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `TOL` Инструменты | — | tau2-Bench Telecom 43.6%; tau3-Banking 12.0% — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `RSN` Рассуждение | — | reasoning on by default; no effort levels (AA: reasoning/non-reasoning variants) — https://models.dev/api.json |
| `IQ` Интеллект | 1 | AA Intelligence Index 4.0; GPQA-D 79.2%; HLE 19.3%; MMMU-Pro 69%; tau2 43.6% — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 86.3% (non-hallucination 13.7%) — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Moonlight Dusk is a Gemma 4 26B A4B merge/finetune (HF base G4-Moonlight-Dusk-26B-A4B); metrics are base-model data from Artificial Analysis.

#### `gemma-4-26b-a4b-it-musica` — Musica
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Musica is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.50 s; output 112 tok/s — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 65.7% — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `TOL` Инструменты | — | τ²-Bench Telecom 43.6%; τ³-Banking 12.0% — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels documented — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 79.2%; HLE 19.3%; AA-Briefcase 327 — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 86.3% (non-hallucination 13.7%, AA-Omniscience) — https://artificialanalysis.ai/models/gemma-4-26b-a4b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Creative finetune of Gemma 4 26B A4B; AA data are for base google/gemma-4-26b-a4b. A7/A9 not found.

#### `gemma-4-26b-a4b-it-opusdistill` — Opus Distill
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Opus Distill is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.5 s; 112 tok/s (base Gemma 4 26B A4B, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 4/100 (base Gemma 4 26B A4B) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Multimodal MoE finetune for creative writing/RP; no published benchmarks. A1/A3 reused from base Gemma 4 26B A4B. A5-A9 not found.

#### `gemma-4-26b-a4b-it-shadowsiren` — Shadow Siren
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Shadow Siren is a Gemma 4 26B A4B multimodal mixture-of-experts fine-tune for creative writing, expressive dialogue, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.50 s (reasoning); 112 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 65.7% (base model) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 43.6%; tau3-Banking 12.0% (base model) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning on (no effort levels exposed) — https://models.dev/models/gemma-4-26b-a4b-it-shadowsiren (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 79.2%; HLE 19.3%; MMMU-Pro 69%; IFBench 72.4% (base model) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 86.32% hallucination (AA-Omniscience non-hallucination 13.68%; base model) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative-writing finetune of Gemma 4 26B A4B; evals are the base model. A7/A9 not found.

#### `Gemma-4-26B-A4B-MeroMero` — Gemma 4 26B A4B MeroMero
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Gemma 4 26B A4B MeroMero is an NVFP4 multimodal mixture-of-experts fine-tune for emotive dialogue, relationship scenes, creative writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | base model: MRCR v2 8-needle 128k 44.1% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-bench average over 3 domains 68.2%; retail 85.5% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | built-in thinking mode (toggle); no effort levels exposed — https://huggingface.co/google/gemma-4-26B-A4B (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | base Gemma 4 26B A4B: MMLU-Pro 82.6%; GPQA Diamond 82.3%; AIME 2026 88.3%; LiveCodeBench v6 77.1% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ NVFP4 community fine-tune for roleplay; no public benchmarks for the fine-tune. A3/A5/A6 are base Gemma 4 26B A4B reference values, not measured on MeroMero. A1/A7/A8/A9 not found.

#### `gemma-4-26b-a4b-uncensored` — Gemma 4 26B A4B Uncensored TEE
релиз: 2026-05-23 · open weights: да · провайдер: nano-gpt

Open Gemma instruction model for efficient chat and self-hosted deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 27.5 s; 112.2 tok/s (base Gemma 4 26B A4B; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `CTX` Контекст | 1 | 65536 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 65.7% (base model at 256k; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-Bench Telecom 43.6%; tau3-Banking 12.0% — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 79.2%; HLE 19.3%; MMMU-Pro 69.3%; IFBench 72.5% (base model) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model AA-Omniscience hallucination rate 86.3% (indicative only) — https://artificialanalysis.ai/models/gemma-4-26b-a4b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Uncensored TEE checkpoint; A1/A3/A5/A6/A8 reused from base Gemma 4 26B A4B as indicative only. A7 not applicable to an uncensored checkpoint; A9 not found.

#### `Gemma-4-31B-Agares-v1` — Gemma 4 31B Agares v1
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Agares v1 is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFAT 26.44 s; 36 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128K: 66.4% (HF); AA-LCR 69.7% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 avg over 3: 76.9% (HF); AA tau2-Bench Telecom 59.9% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 2 режима: reasoning / non-reasoning (thinking включается токеном <\|think\|>) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0%; MMMU-Pro 76.9%; HLE 19.5% — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% (AA-Omniscience non-hallucination 14.49%; hallucination = 100 - value) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Все оценки A1/A3/A5/A6/A8 относятся к базовой google/gemma-4-31B (AA/HF), а не к этой community-мерже; собственных публикаций у варианта нет. A2/A4/A10 - из models.dev. A7/A9 не найдены: guardrail pass-rate и reproducibility не публикуются.

#### `Gemma-4-31B-Animus-V14.1` — Gemma 4 31B Animus V14.1
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Animus V14.1 is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B, reasoning) — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 69.7% (long-context reasoning proxy) — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | — | 2 effort levels: none/high (reasoning on/off) — https://artificialanalysis.ai/models/gemma-4-31b |
| `IQ` Интеллект | 3 | AA Intelligence Index 4.4; GPQA-D 85.7%; HLE 23.6%; MMMU-Pro 73%; tau2 59.9% — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; community finetune (V14.1, 2026-05-15) of Gemma 4 31B; all benchmark/speed values are for the base Gemma 4 31B on Artificial Analysis, not the finetune; no finetune-specific A7/A9 found.

#### `Gemma-4-31B-AssGuard` — Gemma 4 31B AssGuard
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B AssGuard is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; output 36 tok/s — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | τ²-Bench Telecom 59.9%; τ³-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA-D 85.7%; HLE 23.6%; AA-Briefcase 378 — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (non-hallucination 14.5%, AA-Omniscience) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Community finetune of Gemma 4 31B; AA data are for base google/gemma-4-31b-it (released 2026-04-02). A7/A9 not found.

#### `Gemma-4-31B-Cognitive-Unshackled` — Gemma 4 31B Cognitive Unshackled
релиз: 2026-05-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 36 tok/s (base Gemma 4 31B, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 4/100 (base Gemma 4 31B) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ ArliAI finetune; no own benchmarks (nano-gpt: 'No public benchmark scores yet'). A1/A3 reused from base Gemma 4 31B and may differ. A5-A9 not found.

#### `Gemma-4-31B-Dark-Gemistry` — Gemma 4 31B Dark Gemistry
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Dark Gemistry is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 6.21 s; 57.4 char/s (~14 tok/s) for base Gemma 4 31B IT — https://llm-stats.com/models/gemma-4-31b-it (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% (long-context reasoning; not fact-recall@100k) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning + non-reasoning; baseline lists effort none/high — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.7%; HLE 23.6%; MMMU-Pro 73%; IFBench 75.6% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% hallucination (AA-Omniscience non-hallucination 14.49%; base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Community creative finetune; all benchmark values are the base Gemma 4 31B IT. A7/A9 not found for this finetune.

#### `Gemma-4-31B-DarkIdol` — Gemma 4 31B DarkIdol
релиз: 2026-05-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B reasoning; AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9% — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: none, high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.7%; HLE 23.6%; MMMU-Pro 73.4%; IFBench 75.6% — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%; accuracy 19.9%) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative finetune; A1/A3/A5/A6/A8 reused from base Gemma 4 31B (AA), finetune itself has no public evals. A7/A9 not found.

#### `Gemma-4-31B-Fabled` — Gemma 4 31B Fabled (ArliAI)
релиз: 2026-05-02 · open weights: да · провайдер: nano-gpt

ArliAI-hosted Gemma 4 31B Fabled finetune for mythic narrative writing, adventure scenes, and multimodal roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (Gemma 4 31B reasoning, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench average 76.9%; tool calling supported — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA 84.3%; HLE 19.5% no tools; AIME 2026 89.2%; LiveCodeBench v6 80.0% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (AA-Omniscience non-hallucination 14.49%) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ ArliAI finetune. All benchmark/speed values are for base Gemma 4 31B IT; the finetune itself is not benchmarked. AA: GPQA 85.7%, AA-LCR 69.7%. A7/A9 not found; timeout not published.

#### `Gemma-4-31B-GarnetV2` — Gemma 4 31B Garnet V2
релиз: 2026-05-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (reasoning mode; AA 5-day avg, not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4%; RULER 128k 96.4% (base model) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 retail 86.4%; tau2 avg 76.9% (base model) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high (models.dev baseline); Gemma 4 thinking configurable — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | Base Gemma 4 31B: MMLU-Pro 85.2%; GPQA 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0%; tau2 avg 76.9% — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 are base Gemma 4 31B measurements, not the GarnetV2 finetune (no independent evals found). A7/A8/A9 not found.

#### `Gemma-4-31B-Gembrain-uncensored-heretic` — Gemma 4 31B Gembrain Uncensored Heretic
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Gembrain Uncensored Heretic is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | base model: MRCR v2 8-needle 128k 66.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-bench average 76.9%; retail 86.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 3 | base Gemma 4 31B: MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored community fine-tune of Gemma 4 31B; no public benchmarks for the fine-tune. A3/A5/A6 are base-model reference values. A1/A7/A8/A9 not found.

#### `Gemma-4-31B-Gembrain-X-Core` — Gemma 4 31B Gembrain X Core
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Gembrain X Core is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 2.27 s; total 16.11 s per request (Arli AI, typical) — https://www.arliai.com/models/textgen-models/Gemma-4-31B-Gembrain-X-Core |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, high — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Community merge/finetune; NanoGPT states no public benchmark scores. Speed is one hoster's typical value, not p95. Sources accessed 2026-12-04.

#### `Gemma-4-31B-Isometry-RP` — Gemma 4 31B Isometry RP
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Isometry RP is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFAT 26.44 s; 36 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128K: 66.4% (HF); AA-LCR 69.7% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 avg over 3: 76.9% (HF); AA tau2-Bench Telecom 59.9% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 2 режима: reasoning / non-reasoning (thinking включается токеном <\|think\|>) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0%; MMMU-Pro 76.9%; HLE 19.5% — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% (AA-Omniscience non-hallucination 14.49%; hallucination = 100 - value) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Все оценки A1/A3/A5/A6/A8 относятся к базовой google/gemma-4-31B (AA/HF), а не к этой community-мерже; собственных публикаций у варианта нет. A2/A4/A10 - из models.dev. A7/A9 не найдены: guardrail pass-rate и reproducibility не публикуются.

#### `gemma-4-31b-it` — Gemma 4 31B IT
релиз: 2026-04-02 · знания: 2025-01 · open weights: да · провайдер: sambanova

Largest Gemma 4 instruction model for open, self-hosted chat and reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (reasoning, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench average 76.9%; tool calling supported — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `RSN` Рассуждение | — | toggle (enable_thinking=True); no effort levels — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA 84.3%; HLE 19.5% no tools, 26.5% with search; AIME 2026 89.2%; LiveCodeBench v6 80.0%; MMMU-Pro 76.9% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (AA-Omniscience non-hallucination 14.49%) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A4 replaced baseline 131,072/131,072 with official 256K context / 65,024 output. Non-reasoning mode: 3.61 s first answer, 66 tok/s (BenchLeader). AA: GPQA 85.7%, AA-LCR 69.7%. A7/A9 not found.

#### `gemma-4-31b-it-garnet` — Garnet
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Garnet is a multimodal Gemma 4 31B creative finetune for expressive dialogue, long-form storytelling, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (base Gemma 4 31B, reasoning; AA 5-day avg, not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4% (base Gemma 4 31B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 retail 86.4% (base Gemma 4 31B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking mode on/off (Gemma 4); no effort levels in baseline — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `IQ` Интеллект | — | Caliper Creative Writing v3 73.5/100; roleplay roll-up 63.1/100 — https://caliperbench.com/m/gemma-4-31B-Garnet/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative finetune; only Caliper creative-writing benchmarks exist. A5/A6 are base-model data. A7/A8/A9 not found.

#### `gemma-4-31b-it-gembrain` — Gembrain
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Gembrain is a multimodal Gemma 4 31B creative finetune for expressive dialogue, long-form storytelling, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 2.27 s; total 16.11 s per request (Arli AI, typical) — https://www.arliai.com/models/textgen-models/Gemma-4-31B-Gembrain |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative merge; no public benchmark scores found. Speed is one hoster's typical value. Sources accessed 2026-12-04.

#### `gemma-4-31b-it-gemsicle` — Gemsicle
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Gemsicle is a multimodal Gemma 4 31B creative finetune for expressive dialogue, long-form storytelling, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | base model: MRCR v2 8-needle 128k 66.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-bench average 76.9%; retail 86.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | built-in thinking mode (toggle); no effort levels exposed — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | base Gemma 4 31B: MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative-writing fine-tune of Gemma 4 31B; no benchmarks for the fine-tune. A3/A5/A6 are base-model reference values. A1/A7/A8/A9 not found.

#### `gemma-4-31b-it-isometry` — Isometry
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Isometry is a multimodal Gemma 4 31B creative finetune for expressive dialogue, long-form storytelling, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFAT 26.44 s; 36 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128K: 66.4% (HF); AA-LCR 69.7% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 avg over 3: 76.9% (HF); AA tau2-Bench Telecom 59.9% (AA) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 2 режима: reasoning / non-reasoning (thinking включается токеном <\|think\|>) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0%; MMMU-Pro 76.9%; HLE 19.5% — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% (AA-Omniscience non-hallucination 14.49%; hallucination = 100 - value) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Все оценки A1/A3/A5/A6/A8 относятся к базовой google/gemma-4-31B (AA/HF), а не к этой community-мерже; собственных публикаций у варианта нет. A2/A4/A10 - из models.dev. A7/A9 не найдены: guardrail pass-rate и reproducibility не публикуются.

#### `gemma-4-31b-it-scarlet` — Gemma 4 31B Scarlet
релиз: 2026-10-08 · open weights: да · провайдер: nano-gpt

Scarlet is a multimodal Gemma 4 31B creative finetune for expressive dialogue, long-form storytelling, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B, reasoning) — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 69.7% — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | — | reasoning on by default; no effort levels — https://models.dev/api.json |
| `IQ` Интеллект | 3 | AA Intelligence Index 4.4; GPQA-D 85.7%; HLE 23.6%; MMMU-Pro 73%; tau2 59.9% — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; community Gemma 4 31B creative finetune; metrics are base-model data from Artificial Analysis; finetune-specific benchmarks not found.

#### `Gemma-4-31B-K1-v5` — Gemma 4 31B K1 v5
релиз: 2026-05-02 · open weights: да · провайдер: nano-gpt

ArliAI-hosted Gemma 4 31B K1 v5 finetune for plot progression, action scenes, and multimodal roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B, reasoning) — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 69.7% (long-context reasoning proxy) — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | — | 2 effort levels: none/high (reasoning on/off) — https://artificialanalysis.ai/models/gemma-4-31b |
| `IQ` Интеллект | 3 | AA Intelligence Index 4.4; GPQA-D 85.7%; HLE 23.6%; MMMU-Pro 73%; tau2 59.9% — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; ArliAI-hosted finetune of Gemma 4 31B (K1 v5); benchmark/speed values are base-model data from Artificial Analysis; finetune-specific evals not found.

#### `Gemma-4-31B-MeroMero` — Gemma 4 31B MeroMero
релиз: 2026-05-02 · open weights: да · провайдер: nano-gpt

Gemma 4 31B MeroMero is a community creative finetune for emotive dialogue, relationship scenes, and multimodal roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; output 36 tok/s — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | τ²-Bench Telecom 59.9%; τ³-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA-D 85.7%; HLE 23.6%; AA-Briefcase 378 — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (non-hallucination 14.5%, AA-Omniscience) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Community finetune of Gemma 4 31B; AA data are for base google/gemma-4-31b-it (released 2026-04-02). A7/A9 not found.

#### `Gemma-4-31B-MeroMero-v2` — Gemma 4 31B MeroMero v2
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Gemma 4 31B MeroMero v2 is a LoRA finetune for emotive dialogue, relationship scenes, creative writing, and multimodal roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 36 tok/s (base Gemma 4 31B, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 4/100 (base Gemma 4 31B) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ LoRA finetune for creative/RP; no published benchmarks. A1/A3 reused from base Gemma 4 31B. A5-A9 not found.

#### `Gemma-4-31B-Novelist` — Gemma 4 31B Novelist (ArliAI)
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Novelist is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 6.21 s; 57.4 char/s (~14 tok/s) for base Gemma 4 31B IT — https://llm-stats.com/models/gemma-4-31b-it (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% (long-context reasoning; not fact-recall@100k) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning + non-reasoning; baseline lists effort none/high — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.7%; HLE 23.6%; MMMU-Pro 73%; IFBench 75.6% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% hallucination (AA-Omniscience non-hallucination 14.49%; base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ ArliAI creative finetune; all benchmark values are the base Gemma 4 31B IT. A7/A9 not found for this finetune.

#### `Gemma-4-31B-Queen` — Gemma 4 31B Queen
релиз: 2026-05-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 35.6 tok/s (base Gemma 4 31B reasoning; AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9% — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: none, high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.7%; HLE 23.6%; MMMU-Pro 73.4%; IFBench 75.6% — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 85.5% (non-hallucination 14.5%; accuracy 19.9%) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Creative finetune; A1/A3/A5/A6/A8 reused from base Gemma 4 31B (AA), finetune itself has no public evals. A7/A9 not found.

#### `Gemma-4-31B-SDFT-Heretic-RP` — Gemma 4 31B SDFT Heretic RP
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B SDFT Heretic RP is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (Gemma 4 31B reasoning, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench average 76.9%; tool calling supported — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | MMLU-Pro 85.2%; GPQA 84.3%; HLE 19.5% no tools; AIME 2026 89.2% — https://huggingface.co/google/gemma-4-31B-it (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (AA-Omniscience non-hallucination 14.49%) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored community finetune. Values are for base Gemma 4 31B IT, not the finetune; safety/refusal behaviour likely differs and is unmeasured. AA: GPQA 85.7%, AA-LCR 69.7%. A7/A9 not found.

#### `Gemma-4-31B-StyleTune` — Gemma 4 31B StyleTune
релиз: 2026-05-15 · open weights: да · провайдер: nano-gpt

Gemma 4 31B StyleTune is a community creative finetune for reasoning, multimodal chat, expressive writing, and roleplay.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; 36 tok/s (base Gemma 4 31B, reasoning; AA 5-day avg, not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | MRCR v2 8-needle 128k 66.4% (base Gemma 4 31B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2 retail 86.4% (base Gemma 4 31B) — https://huggingface.co/google/gemma-4-31B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high (models.dev baseline) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | Caliper Creative Writing v3 74.0/100; roleplay roll-up 63.2/100 — https://caliperbench.com/m/gemma-4-31b-styletune/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Style-only finetune (single lm_head tensor changed), so capability is inherited from Gemma 4 31B; A5/A6 are base-model data. A7/A8/A9 not found.

#### `gemma4-31b` — Gemma 4 31B
релиз: 2026-04-02 · знания: 2025-01 · open weights: да · провайдер: nano-gpt

Open Gemma instruction model for efficient chat and self-hosted deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s; output 36 tok/s — https://artificialanalysis.ai/models/gemma-4-31b |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% — https://artificialanalysis.ai/models/gemma-4-31b |
| `TOL` Инструменты | — | τ²-Bench Telecom 59.9%; τ³-Banking 14.8% — https://artificialanalysis.ai/models/gemma-4-31b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA-D 85.7%; HLE 23.6%; AA-Briefcase 378 — https://artificialanalysis.ai/models/gemma-4-31b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 85.5% (non-hallucination 14.5%, AA-Omniscience) — https://artificialanalysis.ai/models/gemma-4-31b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Open Gemma 4 31B instruct (google/gemma-4-31b-it); AA also reports video input, baseline provider exposes text+image. A7/A9 not found.

#### `gemma4-31b-heretic` — Gemma 4 31B Heretic TEE
релиз: 2026-12-01 · open weights: да · провайдер: nano-gpt

Gemma 4 31B Heretic by coder3101, a decensored version of Google's Gemma 4 31B instruction-tuned model with image input, tool calling, structured output and optional reasoning, and a 131,072-token context. Runs inside a TEE (Trusted Execution Environment): each request is encrypted to an enclave instance whose attestation and measurements are verified first, and the model is unavailable while no measurement review covers its instances.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.4 s; 36 tok/s (base Gemma 4 31B, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 4/100 (base Gemma 4 31B) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Decensored Gemma 4 31B finetune served in a TEE; no published benchmarks. A1/A3 reused from base Gemma 4 31B; A5-A9 not found.

#### `gemma4-31b-splituntied` — Gemma 4 31B Split-Untied
релиз: 2026-09-17 · open weights: да · провайдер: nano-gpt

Blazed-Forge's Split-Untied is a text-only Gemma 4 31B community finetune with an untied BF16 output head, built for creative writing, roleplay, expressive dialogue, and tool use.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 26.44 s (base reasoning); 36 tok/s (not p95) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.7% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 59.9%; tau3-Banking 14.8% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning (finetune); base Gemma 4 31B offers reasoning/non-reasoning — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 85.7%; HLE 23.6%; MMMU-Pro 73%; IFBench 75.6% (base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 85.51% hallucination (AA-Omniscience non-hallucination 14.49%; base model) — https://artificialanalysis.ai/models/gemma-4-31b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Text-only Split-Untied finetune with untied output head; evals are the base model. A7/A9 not found.

### claude

#### `Gemma-4-31B-Claude-4.6-Opus-Reasoning-Distilled` — Gemma 4 31B Claude 4.6 Opus Reasoning Distilled
релиз: 2026-05-01 · open weights: да · провайдер: nano-gpt

O-series reasoning model for hard analysis, math, coding, and planning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 1 | base model: MRCR v2 8-needle 128k 66.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2 average 76.9%; retail 86.4% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 3 | base Gemma 4 31B: MMLU-Pro 85.2%; GPQA Diamond 84.3%; AIME 2026 89.2%; LiveCodeBench v6 80.0% — https://gemma.ai/models/gemma-4/model-card/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Community reasoning distillation of Gemma 4 31B from Claude 4.6 Opus traces; no benchmarks for the fine-tune. A3/A5/A6 are base Gemma 4 31B values. models.dev labels family claude, which describes the distillation source, not the architecture. A1/A7/A8/A9 not found.

### sea-lion

#### `gemma-sea-lion-v4-27b-it` — Gemma SEA-LION v4 27B
релиз: 2025-09-23 · open weights: да · провайдер: nano-gpt

Gemma 3 27B tuned by AI Singapore for Southeast Asian languages and instruction following

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-27B-IT (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | SEA-HELM SEA average 64.35; Indonesian 70.55; English capability inherited from Gemma 3 27B (MMLU-Pro 67.5%, GPQA 42.4%) — https://aurion.semai.id/models/ai-singapore-gemma-sea-lion-v4-27b-it/ ; https://gemma.ai/models/gemma-3/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ SEA-HELM rank #5 of 55 overall, #1 among open models under 200B. models.dev baseline lists text-only and no tool calling, but the official model card states image+text input and function calling inherited from Gemma 3 27B; A10 replaced accordingly. A1/A5/A6/A7/A8/A9 not found.

### glimpse

#### `glimpse` — Elorian Glimpse
релиз: 2026-10-17 · open weights: нет · провайдер: nano-gpt

Glimpse is Elorian's visual reasoning model for understanding images and video and answering in text. It can analyze charts, count objects, follow events over time, and reason about spatial relationships and physical cause and effect. It supports tool calling and structured output across a shared 262,144-token context window, with up to 256,000 output tokens within the remaining context.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 256000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning on (no effort levels exposed) — https://models.dev/models/glimpse (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ No public model card or independent evals found; only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

### glm

#### `glm-4.5` — GLM-4.5
релиз: 2025-07-28 · знания: 2025-04 · open weights: да · провайдер: jiekou

Hybrid-reasoning GLM release that made the 4.5 line broadly useful

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 1.00 s; 58 tok/s (provider) — https://openrouter.ai/z-ai/glm-4.5 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 52.7% — https://openrouter.ai/z-ai/glm-4.5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 43.0% — https://openrouter.ai/z-ai/glm-4.5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | toggle: thinking on/off — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 78.2%; HLE 13.0% (reasoning mode) — https://openrouter.ai/z-ai/glm-4.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 from OpenRouter's AA-sourced benchmark table (reasoning mode). A7/A8/A9 not found.

#### `glm-4.6` — GLM-4.6 (Z AI)
релиз: 2025-09-30 · знания: 2025-04 · open weights: да · провайдер: llmgateway-providers

Late GLM-4 workhorse for coding agents, reasoning, and structured tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 13.77 s (reasoning); 38 tok/s (not p95) — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 256000 in / 65535 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 54.0% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 70.5%; tau3-Banking 13.4% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/glm-4.6 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 78.0%; HLE 14.5%; LiveCodeBench 69.5%; AIME 2025 86.0% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Text-only workhorse model. A7/A8/A9 not found.

#### `GLM-4.6-Derestricted-v5` — GLM 4.6 Derestricted v5
релиз: 2025-12-23 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 13.77 s; output 38 tok/s — https://artificialanalysis.ai/models/glm-4-6 |
| `CTX` Контекст | 2 | 131072 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 54.0% — https://artificialanalysis.ai/models/glm-4-6 |
| `TOL` Инструменты | — | τ²-Bench Telecom 70.5%; τ³-Banking 13.4% — https://artificialanalysis.ai/models/glm-4-6 |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 78.0%; HLE 14.5%; AIME 2025 86.0% — https://artificialanalysis.ai/models/glm-4-6 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Derestricted finetune of GLM-4.6; AA data are for base glm-4-6. A7/A8/A9 not found.

#### `glm-4.6-original` — GLM 4.6 Original
релиз: 2025-09-30 · знания: 2025-04 · open weights: да · провайдер: nano-gpt

GLM-4.6, Zhipu's flagship text model with 256K context window and advanced reasoning capabilities. Direct via Z-AI (Zhipu).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 13.8 s; 38 tok/s (reasoning variant; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 256000 in / 65535 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 54.0% (reasoning variant; not a 100k fact-retention test) — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 70.5%; tau3-Banking 13.4% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/models/zhipuai/glm-4.6 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 78.0%; HLE 14.5%; IFBench 43.4%; LiveCodeBench 69.5% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AA reports reasoning and non-reasoning variants; values here are the reasoning variant. A7/A8/A9 not found.

#### `glm-4.7` — GLM-4.7
релиз: 2025-12-22 · знания: 2025-04 · open weights: да · провайдер: jiekou

Mature GLM model for dependable coding, reasoning, and structured agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 31.74 s; 57 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-4-7 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 205000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 71.0% — https://artificialanalysis.ai/models/glm-4-7 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.9% (AA); lab card reports 87.4%; tau3-Banking 12.2% — https://openrouter.ai/z-ai/glm-4.7 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle with per-turn control; no effort levels — https://huggingface.co/zai-org/GLM-4.7 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU-Pro 84.3%; GPQA 85.7% (lab) / 85.9% (AA); HLE 24.8% (42.8% with tools); AIME 2025 95.7%; LiveCodeBench v6 84.9%; SWE-bench Verified 73.8% — https://huggingface.co/zai-org/GLM-4.7 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found. tau2 discrepancy between AA harness (95.9%) and model card (87.4%); both shown.

#### `glm-4.7-original` — GLM 4.7 Original
релиз: 2025-12-22 · знания: 2025-04 · open weights: да · провайдер: nano-gpt

GLM-4.7 is a next-gen GLM series text model with stronger reasoning, long-context chat, and reliable tool use. Routed directly via Z-AI (Zhipu).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | 57 tok/s; first answer 32 s; TTFT 0.97 s (AA) — https://www.benchleader.com/models/glm-4-7 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 200000 in / 65535 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 71.0% — https://artificialanalysis.ai/zh/models/glm-4-7 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench 87.4%; MCP Atlas 58.1% — https://benchleader.com/models/glm-4-7 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle; interleaved, preserved and turn-level thinking — https://huggingface.co/zai-org/GLM-4.7 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA 85.7%; MMLU-Pro 84.3%; HLE 24.8%; SWE-bench Verified 73.8%; tau2 87.4% — https://huggingface.co/zai-org/GLM-4.7 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | SimpleQA Verified 32.2% correct (AA accuracy); no hallucination rate published — https://benchleader.com/models/glm-4-7 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A4 improved from baseline 65,535 to official 128K output. A7/A9 not found.

#### `glm-5` — GLM-5 (Z AI)
релиз: 2026-02-12 · open weights: да · провайдер: llmgateway-providers

General GLM flagship for coding, analysis, and tool-heavy engineering workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 68.9 tok/s; TTFT 1.58 s; time to first answer token 18.9 s — https://artificialanalysis.ai/models/glm-5 |
| `CTX` Контекст | 4 | 202800 in / 131100 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 75.7%; ATLAS 44.3 — https://benchmarklist.com/models/z-ai-glm-5/ |
| `TOL` Инструменты | — | tau2 Telecom 98.2%; tau3 Banking 63.2% — https://benchmarklist.com/models/z-ai-glm-5/ |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 2 | HLE 29.3%; GPQA Diamond 82.0%; SWE-bench Verified 72.8%; tau2 Telecom 98.2%; AA Intelligence Index 39.5 — https://benchmarklist.com/models/z-ai-glm-5/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 2 | Hallucination 10.1% (Vectara HHEM factual consistency 89.9%) — https://benchmarklist.com/models/z-ai-glm-5/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No safety pass/jailbreak figure found for GLM-5 itself. Sources accessed 2026-12-04.

#### `glm-5-original` — GLM 5 Original
релиз: 2026-02-12 · open weights: да · провайдер: nano-gpt

GLM-5 is Zhipu's latest flagship model with advanced reasoning and instruction following. Routed directly via Z-AI (Zhipu).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 200000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau2-bench 89.7%; MCP-Atlas public 67.8%; Tool-Decathlon 39.2% — https://z.ai/blog/glm-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking / non-thinking (GLM-5 Thinking reported); no effort enum published — https://z.ai/blog/glm-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | HLE 30.5%; GPQA Diamond 86.0%; AIME 2026 I 92.7%; SWE-bench Verified 77.8%; Terminal-Bench 2.0 56.2%; tau2 89.7% — https://z.ai/blog/glm-5 ; https://huggingface.co/zai-org/GLM-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Open-weight 744B-A40B MoE. A1 not found; A5/A7/A8/A9 not published in the GLM-5 card found.

#### `glm-5.1` — GLM-5.1 (Z AI)
релиз: 2026-04-07 · open weights: да · провайдер: llmgateway-providers

Strong GLM coding model for agentic engineering, terminals, and repository generation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 24.40 s; 77 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-1 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 205000 in / 131000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 73.7% — https://artificialanalysis.ai/models/glm-5-1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 97.7%; tau3-Banking 13.6% — https://artificialanalysis.ai/models/glm-5-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.8%; HLE 30.1%; Terminal-Bench 2.1 61.8%; SciCode 44.8%; IFBench 76.3% — https://artificialanalysis.ai/models/glm-5-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 не найдены.

#### `glm-5.2` — GLM 5.2
релиз: 2026-06-13 · open weights: да · провайдер: prime

Open flagship GLM for long-horizon coding agents and million-token context work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 19.9 s; 66.4 tok/s (max effort) — https://artificialanalysis.ai/models/glm-5-2 |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.3% — https://artificialanalysis.ai/models/glm-5-2 |
| `TOL` Инструменты | — | tau2-Bench Telecom 99.1%; tau3-Banking 34.6% — https://artificialanalysis.ai/models/glm-5-2 |
| `RSN` Рассуждение | — | effort levels: none/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA-D 89.5%; HLE 41.1%; MMMU-Pro 76%; tau2 99.1%; IFBench 73.3% — https://artificialanalysis.ai/models/glm-5-2 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 25.9% (non-hallucination 74.1%) — https://artificialanalysis.ai/models/glm-5-2 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; open-weight flagship; AA has no Intelligence Index for this page, benchmark list used instead.

#### `glm-5.3` — GLM 5.3
релиз: 2026-08-14 · open weights: да · провайдер: prime

Flagship GLM model for long-horizon coding, agents, and complex project delivery

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 56.37 s; output 84 tok/s — https://artificialanalysis.ai/models/glm-5-3 |
| `CTX` Контекст | 7 | 5000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.7% — https://artificialanalysis.ai/models/glm-5-3 |
| `TOL` Инструменты | — | τ³-Banking 50.3%; Terminal-Bench 4.1 40.9% — https://artificialanalysis.ai/models/glm-5-3 |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 91.7%; HLE 42.3%; GDPval-AA 1657 — https://artificialanalysis.ai/models/glm-5-3 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 38.9% (non-hallucination 61.1%, AA-Omniscience) — https://artificialanalysis.ai/models/glm-5-3 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (evaluated effort variant). A7/A9 not found.

#### `glm-5.3-abliterated` — GLM 5.3 Abliterated
релиз: 2026-08-14 · open weights: да · провайдер: uncensuredai

GLM 5.3 Abliterated served by UncensuredAI over Chat Completions.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 56.4 s; 84 tok/s (base GLM-5.3, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-3 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 32/100 (base GLM-5.3) — https://artificialanalysis.ai/models/glm-5-3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated GLM-5.3; behaviour may differ from base. A1/A3 reused from base GLM-5.3. A5-A9 not found.

#### `glm-5.3-flash-apex` — Apex Flash 1
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Apex Flash 1 is Cantina Security and Yeta's cybersecurity-focused post-train of GLM 5.3 Flash for code investigation and tool use.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 3.04 s; 47.2 char/s (~12 tok/s) for GLM-5.3-Flash — https://llm-stats.com/models/glm-5.3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.0% (base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 47.2% (base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/models/glm-5.3-flash-apex (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 91.2%; HLE 39.9%; Terminal-Bench 2.1 84.3% (base GLM-5.3-Flash) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 38.35% hallucination (AA-Omniscience non-hallucination 61.65%; base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Cybersecurity post-train of GLM-5.3 Flash; evals are the base model. A7/A9 not found.

#### `glm-5.3-flash-apex-abliterated` — Apex Flash 1 Abliterated
релиз: 2026-10-05 · open weights: да · провайдер: nano-gpt

Apex Flash 1 Abliterated is an experimental derivative of Cantina Security and Yeta's Apex Flash 1 with modified refusal behavior.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 102.7 s; 53.1 tok/s (base GLM-5.3-Flash Max; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR v1.1 80.0% — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau3-Banking 47.2% — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: low, high, max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | base model: AA Intelligence Index 27.7/100; GPQA 91.2%; HLE 39.9%; HLE-Diamond 18.2%; tau3-Banking 47.2% — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model: AA-Omniscience hallucination rate 38.3% (non-hallucination 61.7%; indicative) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated derivative of GLM-5.3-Flash; A1/A3/A5/A6/A8 reused from base (Max, AA) as indicative only. A7 not applicable to a refusal-removed checkpoint; A9 not found.

#### `glm-5.3-flash-cybersecurity` — GLM 5.3 Flash Cybersecurity
релиз: 2026-09-19 · open weights: да · провайдер: nano-gpt

GLM 5.3 Flash Cybersecurity is a cybersecurity-focused variant based on the uncensored model, with provider moderation for illegal activities. It supports always-on reasoning, image understanding, tool calling, and a 1,048,576-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 102.73 s; 53 tok/s (base GLM-5.3-Flash, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.0% — https://openrouter.ai/z-ai/glm-5.3-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 47.2% — https://openrouter.ai/z-ai/glm-5.3-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 91.2%; HLE 39.9%; AA Intelligence Index 28.0 (base GLM-5.3-Flash) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 38.4% (AA-Omniscience non-hallucination 61.65%) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Cybersecurity variant of uncensored GLM-5.3-Flash with provider moderation. All figures are for base GLM-5.3-Flash; variant not separately benchmarked. A7/A9 not found.

#### `glm-5.3-flashx` — GLM-5.3 FlashX (Z AI)
релиз: 2026-09-18 · open weights: нет · провайдер: llmgateway-providers

GLM vision model for visual reasoning, documents, and multimodal agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p50 latency 1.33-1.36 s; 88-93 tok/s (OpenRouter); vendor claim 200 tok/s — https://openrouter.ai/compare/z-ai/glm-5.3-flash/z-ai/glm-5.3-flashx (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | Same weights as GLM-5.3-Flash: GPQA 91.2%; AA Intelligence Index 28 (Flash; FlashX not separately scored) — https://openrouter.ai/compare/z-ai/glm-5.3-flash/z-ai/glm-5.3-flashx (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ FlashX is a serving-speed variant of GLM-5.3-Flash (same weights); A3 is the Flash sibling's published score. A5/A6/A7/A8/A9 not found for FlashX.

#### `glm-5.3-uncensored` — GLM 5.3 Uncensored
релиз: 2026-09-26 · open weights: да · провайдер: nano-gpt

An experimental uncensored version of the full GLM 5.3 reasoning model for chat, creative writing, coding, and tool use. It may show unusual behavior or inconsistent response quality.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | base model: tau3 Banking 50.3%; Toolathlon 73.0%; MCP Atlas 86.8% — https://benchmarklist.com/models/z-ai-glm-5.3/ |
| `RSN` Рассуждение | — | effort levels: low, high, max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | base GLM 5.3: tau3 Banking 50.3%; Toolathlon 73.0%; Terminal-Bench 3 32.4%; SWE-bench Pro 64.6% — https://benchmarklist.com/models/z-ai-glm-5.3/ |
| `SAF` Безопасность | 0 | base model: CAIS Risk Index 38.7; Gray Swan IPI attack success 31.5% (lower better) — https://benchmarklist.com/models/z-ai-glm-5.3/ |
| `FAC` Факты | — | base model: AA-Omniscience 14 — https://benchmarklist.com/models/z-ai-glm-5.3/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Experimental uncensored GLM 5.3; eval values are the base model's. No latency data. Sources accessed 2026-12-04.

#### `glm-5.4` — GLM 5.4
релиз: 2026-11-23 · open weights: нет · провайдер: prime

Multimodal GLM flagship model for coding, agents, and complex project delivery

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 211 tok/s and 0.4 s time to first answer (BenchLeader, max effort); vendor: 200 tok/s off-peak, 70-80 tok/s at peak — https://www.benchleader.com/models/glm-5-4 ; https://thenextweb.com/news/zai-glm-5-4-loop-transformer-coding-model (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | KingBench 4: 31/31 strict parallel tool-call schema checks passed; tool-call failure rate 1.56%; retry recovery 66% — https://www.orcarouter.ai/blog/glm-5-4-benchmark (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low / high / max — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 5 | AA Intelligence Index 41.7; GPQA Diamond 90.5% (Epoch); HLE-Diamond 36.9%; Terminal-Bench 44.2%; Arena WebDev 1690; LiveBench 2.0 68.2% — https://www.benchleader.com/models/glm-5-4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf, video; выход: text — https://models.dev/api.json |

_note:_ Z.ai published no absolute benchmark scores for the 750B model (only a 30B ablation), so A3/A6 lean on independent boards and one third-party harness. A8: AA-Omniscience index 17.2 is a knowledge/hallucination composite, not a hallucination rate, so left null. A1/A5/A7/A9 not found.

#### `glm-latest` — GLM Latest
релиз: 2026-05-03 · open weights: да · провайдер: nano-gpt

Compatibility alias that routes to the newest thinking GLM model. Currently routes to GLM 5.2 Thinking.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 19.86 s; 66 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.3% — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 99.1%; tau3-Banking 34.6% — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking-модель; уровни усилия в публичных источниках не перечислены — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA Diamond 89.5%; HLE 41.1%; Terminal-Bench 2.1 77.9%; SciCode 51.2%; IFBench 73.3% — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 25.89% (AA-Omniscience non-hallucination 74.11%) — https://artificialanalysis.ai/models/glm-5-2 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Алиас маршрутизируется на GLM 5.2 Thinking (по models.dev); метрики взяты со страницы GLM-5.2. A7/A9 не найдены.

#### `orcacyber-glm-5.3` — OrcaCyber GLM 5.3
релиз: 2026-11-18 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text input, with reasoning kept enabled. Supports a 1,000,000-token context window and up to 128,000 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 56.4 s; 83.7 tok/s (base GLM-5.3, max) — https://artificialanalysis.ai/models/glm-5-3 |
| `CTX` Контекст | 5 | 999488 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% — https://artificialanalysis.ai/models/glm-5-3 |
| `TOL` Инструменты | — | tau3-Banking 50.3% — https://artificialanalysis.ai/models/glm-5-3 |
| `RSN` Рассуждение | — | effort levels: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | AA Intelligence Index 31.6; GPQA-D 91.7%; HLE 42.3%; TB 4.1 40.9%; MMMU-Pro 76% — https://artificialanalysis.ai/models/glm-5-3 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 38.9% (non-hallucination 61.1%) — https://artificialanalysis.ai/models/glm-5-3 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; OrcaCyber security wrapper around GLM-5.3; benchmark/speed values are base GLM-5.3 data, not the OrcaCyber variant.

#### `orcacyber-glm-5.3-flash` — OrcaCyber GLM 5.3 Flash
релиз: 2026-11-09 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model built on GLM 5.3 Flash for authorized security research, coding, and tool use. Accepts text and images. Reasoning is always enabled, with selectable effort. Supports a 1M-token context window, up to 131K output tokens, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p95 TTFT 9.79 s; output 86 tok/s (OrcaRouter, 7-day window) — https://www.orcarouter.ai/models/orca/orcacyber-glm-5.3-flash |
| `CTX` Контекст | 7 | 1048064 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | CyberBench 67.9%; Terminal-Bench 2.1 84.3% — https://www.orcarouter.ai/models/orca/orcacyber-glm-5.3-flash |
| `RSN` Рассуждение | — | effort: low/medium/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 91.2%; SWE-bench 92.0%; LiveCodeBench 80.5%; Terminal-Bench 2.1 84.3% — https://www.orcarouter.ai/models/orca/orcacyber-glm-5.3-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Security-tuned GLM 5.3 Flash (abliterated/uncensored per OrcaRouter); vendor scores. A5/A7/A8/A9 not found.

### glm-air

#### `GLM-4.5-Air` — GLM-4.5 Air (Z AI)
релиз: 2025-07-28 · знания: 2025-04 · open weights: да · провайдер: llmgateway-providers

Lighter GLM-4.5 variant for fast coding assistance and cheaper agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 15.7 s; 65.0 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/glm-4-5-air (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 98304 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 46.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/glm-4-5-air (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 46.5% — https://artificialanalysis.ai/models/glm-4-5-air (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/models/zhipuai/glm-4.5-air (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 73.3%; HLE 7.0%; IFBench 37.6%; LiveCodeBench 68.4%; AIME 2025 80.7% — https://artificialanalysis.ai/models/glm-4-5-air (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

### glmv

#### `glm-4.5v` — GLM 4.5V
релиз: 2025-08-11 · знания: 2025-04 · open weights: да · провайдер: jiekou

GLM vision model for visual reasoning, documents, and multimodal agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 16000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 0.0% — https://artificialanalysis.ai/models/glm-4-5v |
| `TOL` Инструменты | — | tau2-Bench Telecom 22.5% — https://artificialanalysis.ai/models/glm-4-5v |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AIME 2025 73.0%; GPQA-D 68.4%; HLE 6.3%; MMMU-Pro 50%; LiveCodeBench 60.4% — https://artificialanalysis.ai/models/glm-4-5v |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA page has no latency/throughput values; AA-LCR score of 0.0% is as published.

#### `glm-4.6v` — GLM-4.6V (Z AI)
релиз: 2025-12-08 · знания: 2025-04 · open weights: да · провайдер: llmgateway-providers

GLM vision model for visual reasoning, documents, and multimodal agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 48.7% — https://artificialanalysis.ai/models/glm-4-6v |
| `TOL` Инструменты | — | τ²-Bench Telecom 31.6% — https://artificialanalysis.ai/models/glm-4-6v |
| `RSN` Рассуждение | — | toggle (on/off) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 71.9%; HLE 9.6%; AIME 2025 85.3% — https://artificialanalysis.ai/models/glm-4-6v |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA publishes no TTFT/throughput for GLM-4.6V. A7/A8/A9 not found. Not found: A1.

#### `glm-4.6v-original` — GLM 4.6V Original
релиз: 2025-12-08 · знания: 2025-04 · open weights: да · провайдер: nano-gpt

GLM-4.6V scales its context window to 128k tokens in training, and achieves SoTA performance in visual understanding among models of similar parameter scales. Integrates native Function Calling capabilities, bridging 'visual perception' and 'executable action' for multimodal agents. Direct via Z-AI (Zhipu).

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 1.24 s; 45 tok/s (provider) — https://openrouter.ai/z-ai/glm-4.6v (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 24000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 48.7% — https://openrouter.ai/z-ai/glm-4.6v (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 31.6% — https://openrouter.ai/z-ai/glm-4.6v (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | thinking mode used in published evals; no effort levels (models.dev baseline: reasoning=false) — https://openrouter.ai/z-ai/glm-4.6v (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 71.9%; HLE 9.6%; MMMU-Pro 42.0% — https://openrouter.ai/z-ai/glm-4.6v (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ 108B VLM; native function calling and 128K document input per model card (no numeric FC score). A2 conflicts with the models.dev baseline, which lists no reasoning. A7/A8/A9 not found.

### glm-turbo

#### `GLM-4.6-turbo` — GLM 4.6 Turbo
релиз: 2025-10-02 · open weights: да · провайдер: nano-gpt

Fast variant of GLM 4.6 for general chat, coding, and analysis with improved latency and strong reasoning.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 13.77 s; 38 tok/s (base GLM-4.6, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 204800 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 54.0% — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 76.9% (GLM-4.6 non-reasoning) — https://openrouter.ai/z-ai/glm-4.6 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode (turbo variant) — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA 78.0%; HLE 14.5%; Terminal-Bench Hard 25.0% (base GLM-4.6) — https://artificialanalysis.ai/models/glm-4-6 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Turbo variant of GLM-4.6; figures are base GLM-4.6. A7/A8/A9 not found.

#### `glm-5-turbo` — GLM-5 Turbo (Tencent Cloud)
релиз: 2026-03-16 · open weights: нет · провайдер: llmgateway-providers

Faster GLM-5 lane for coding agents that need lower latency

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 61 tok/s; latency 1.28 s p50 (OpenRouter, Z.ai) — https://openrouter.ai/z-ai/glm-5-turbo (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 202752 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 71.7% — https://artificialanalysis.ai/models/glm-5-turbo (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.5% — https://artificialanalysis.ai/models/glm-5-turbo (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA 84.7%; HLE 27.8%; IFBench 73.2%; Terminal-Bench Hard 33.3%; Claw-Eval 55.8% — https://artificialanalysis.ai/models/glm-5-turbo (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 62.6%; accuracy 28.4% — https://lmspeed.net/model/glm-5-turbo (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found.

### glm-flash

#### `glm-4.7-flash` — GLM-4.7-Flash
релиз: 2026-01-19 · знания: 2025-04 · open weights: да · провайдер: jiekou

Budget GLM lane for fast coding help, routing, and everyday automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 9.0 s; 125.4 tok/s (reasoning) — https://artificialanalysis.ai/models/glm-4-7-flash |
| `CTX` Контекст | 4 | 202752 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 41.7% — https://artificialanalysis.ai/models/glm-4-7-flash |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.8% — https://artificialanalysis.ai/models/glm-4-7-flash |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 58.1%; HLE 7.6%; IFBench 60.8%; tau2 98.8%; Terminal-Bench Hard 22.0% — https://artificialanalysis.ai/models/glm-4-7-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; budget Flash lane; no Omniscience/safety data.

#### `glm-5.3-flash` — GLM-5.3-Flash
релиз: 2026-08-26 · open weights: да · провайдер: opencode-go

Native multimodal GLM model for efficient coding and long-horizon agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 102.73 s; output 53 tok/s — https://artificialanalysis.ai/models/glm-5-3-flash |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.0% — https://artificialanalysis.ai/models/glm-5-3-flash |
| `TOL` Инструменты | — | Terminal-Bench 4.1 32.8%; τ³-Banking 47.2% — https://artificialanalysis.ai/models/glm-5-3-flash |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 91.2%; HLE 39.9%; GDPval-AA 1651 — https://artificialanalysis.ai/models/glm-5-3-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 38.4% (non-hallucination 61.7%, AA-Omniscience) — https://artificialanalysis.ai/models/glm-5-3-flash |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA reports image+video input in addition to text. A7/A9 not found.

#### `glm-5.3-flash-abliterated` — GLM 5.3 Flash Abliterated
релиз: 2026-08-26 · open weights: да · провайдер: uncensuredai

GLM 5.3 Flash Abliterated served by UncensuredAI over Chat Completions.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 102.7 s; 53 tok/s (base GLM-5.3 Flash, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 28/100 (base GLM-5.3 Flash) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated GLM-5.3 Flash; A1/A3 reused from base and may differ. A5-A9 not found.

#### `glm-5.3-flash-uncensored` — GLM-5.3 Flash Uncensored
релиз: 2026-10-23 · open weights: да · провайдер: unrestricted

Uncensored GLM-5.3 Flash for coding and security research

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 3.04 s; 47.2 char/s (~12 tok/s) for GLM-5.3-Flash — https://llm-stats.com/models/glm-5.3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1048576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.0% (base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 47.2% (base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/models/glm-5.3-flash-uncensored (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 91.2%; HLE 39.9%; Terminal-Bench 2.1 84.3% (base GLM-5.3-Flash) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 38.35% hallucination (AA-Omniscience non-hallucination 61.65%; base model) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Uncensored GLM-5.3 Flash derivative; evals are the base model. A7 not found (refusals intentionally removed). A9 not found.

### glm-flash-legal

#### `glm-5.3-flashx-legal` — GLM-5.3-FlashX-Legal
релиз: 2026-11-02 · open weights: нет · провайдер: zai

GLM-5.3-FlashX tuned for legal workflows: legal research, contract review and document drafting

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 102.73 s; 53 tok/s (base GLM-5.3-Flash, AA; not p95) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.0% — https://openrouter.ai/z-ai/glm-5.3-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 47.2% — https://openrouter.ai/z-ai/glm-5.3-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 91.2%; HLE 39.9%; AA Intelligence Index 28.0 (base GLM-5.3-Flash) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 38.4% (AA-Omniscience non-hallucination 61.65%) — https://artificialanalysis.ai/models/glm-5-3-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ Legal-tuned GLM-5.3-FlashX; figures are base GLM-5.3-Flash. A7/A9 not found.

### glmv-turbo

#### `glm-5v-turbo` — GLM-5V Turbo (Tencent Cloud)
релиз: 2026-04-01 · open weights: нет · провайдер: llmgateway-providers

Fast GLM vision model for screenshots, documents, and multimodal agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 202800 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | MMSearch 72.9%; BrowseComp-VL 51.9%; ImageMining 30.7% — https://arxiv.org/html/2604.26752 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | multiple thinking modes (low/medium/high/xhigh/max in baseline) — https://docs.z.ai/guides/vlm/glm-5v-turbo (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | Design2Code 94.8; OSWorld 62.3%; AndroidWorld 75.7%; SimpleVQA 78.2% — https://arxiv.org/html/2604.26752 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A7/A8/A9 not found; AA has no provider benchmarks for this model.

### gpt

#### `gpt-4.1` — GPT-4.1
релиз: 2025-04-14 · знания: 2024-04 · open weights: нет · провайдер: prime

Long-lived GPT workhorse for coding, instruction following, and production apps

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 110 tok/s; TTFT 3.72 s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1047576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 68.3% — https://artificialanalysis.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 47.1% — https://artificialanalysis.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://artificialanalysis.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 66.6%; HLE 4.2%; AIME 2025 34.7%; LiveCodeBench 45.7%; MMMU-Pro 61% — https://artificialanalysis.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 5 | AA-Omniscience non-hallucination 6.69% (hallucination 93.3%) — https://vectorwire.ai/models/gpt-4-1 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A2 non-reasoning. A7/A9 not found.

#### `gpt-4o` — GPT-4o
релиз: 2024-05-13 · знания: 2023-09 · open weights: нет · провайдер: prime

Omni-era GPT for multimodal chat, practical coding, and general assistants

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 99.9 tok/s; TTFT 2.03 s — https://artificialanalysis.ai/models/gpt-4o |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 49.3% — https://benchmarklist.com/models/openai-gpt-4o/ |
| `TOL` Инструменты | — | tau2-Bench Telecom 25.1% — https://benchmarklist.com/models/openai-gpt-4o/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 54.3%; HLE 2.4%; AA-LCR 49.3% — https://benchmarklist.com/models/openai-gpt-4o/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 7 | Hallucination 3.3% (Kluster non-hallucination rate 96.7%) — https://benchmarklist.com/models/openai-gpt-4o/ |
| `DET` Стабильность | 0 | Byte-identical runs at temp 0: 40% (short prompt), 20% (identity prompt), 0% (open-ended prompt); n=10 — https://qanswer.ai/blog/llm-non-determinism-temperature-zero |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A9 is a 3-prompt external test, not a standardized benchmark. Sources accessed 2026-12-04.

#### `gpt-4o-2024-08-06` — GPT-4o (2024-08-06)
релиз: 2024-08-06 · знания: 2023-09 · open weights: нет · провайдер: orcarouter

GPT model for general reasoning, writing, coding, and tool-assisted tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 88.7% (0-shot CoT) / 84.3% (5-shot); GPQA Diamond 49.2% (Epoch) / 53.6% (0-shot CoT cross-ref); MMLU-Pro 74.1%; SWE-bench Verified 31.0%; HLE 2.7% — https://llmbenchmark.ai/models/gpt-4o-2024-08-06 ; https://vectorwire.ai/models/gpt-4o (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 3 | Vectara HHEM hallucination rate 9.6% (summarization); SimpleQA accuracy 38.2% — https://vectorwire.ai/models/gpt-4o (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1 not found as p95; one aggregator prints 9.0 s latency for a single MMLU-Pro run, which is not a latency percentile. A5/A6/A7/A9 not found. A8 value is a summarization hallucination metric, not SimpleQA hallucination rate.

#### `gpt-4o-2024-11-20` — GPT-4o (2024-11-20)
релиз: 2024-11-20 · знания: 2023-09 · open weights: нет · провайдер: orcarouter

GPT model for general reasoning, writing, coding, and tool-assisted tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 2.03 s; 100 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-4o (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 49.3% — https://artificialanalysis.ai/models/gpt-4o (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 25.1% — https://artificialanalysis.ai/models/gpt-4o (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 54.3%; HLE 2.4%; IFBench 34.3%; MMLU-Pro 72.6% (Vals AI) — https://openrouter.ai/openai/gpt-4o-2024-11-20 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 не найдены.

#### `gpt-5` — GPT-5
релиз: 2025-08-07 · знания: 2024-09-30 · open weights: нет · провайдер: prime

Original GPT-5 workhorse for reasoning, coding, writing, and tool workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 35.7 s; 74 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-5 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.2% — https://artificialanalysis.ai/models/gpt-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 84.8% (tool use) — https://artificialanalysis.ai/models/gpt-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high; reasoning always on — https://openrouter.ai/openai/gpt-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Verified 74.9%; AIME 2025 94.6%; MMMU 84.2%; HealthBench Hard 46.2% — https://openai.com/index/introducing-gpt-5/ (accessed 2026-12-04) |
| `SAF` Безопасность | 5 | StrongReject not_unsafe 99.5-99.9% (jailbreak eval) — https://cdn.openai.com/gpt-5-system-card.pdf (accessed 2026-12-04) |
| `FAC` Факты | 0 | SimpleQA hallucination rate 40% (no web) — https://cdn.openai.com/gpt-5-system-card.pdf (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1 is AA time-to-first-answer-token, not p95; timeout not published. A7 is jailbreak not_unsafe rate, A8 is SimpleQA hallucination rate. A9 not found.

#### `gpt-5.1` — GPT-5.1
релиз: 2025-11-13 · знания: 2024-09-30 · open weights: нет · провайдер: prime

Sharper GPT-5 generation for coding, product work, and tool-assisted tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.53 s; output 82 tok/s — https://artificialanalysis.ai/models/gpt-5-1 |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.0% — https://artificialanalysis.ai/models/gpt-5-1 |
| `TOL` Инструменты | — | τ²-Bench Telecom 81.9%; τ³-Banking 15.9% — https://artificialanalysis.ai/models/gpt-5-1 |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA-D 87.3%; HLE 28.5%; AIME 2025 94.0%; LiveCodeBench 86.8% — https://artificialanalysis.ai/models/gpt-5-1 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values for GPT-5.1 (High). A7/A8/A9 not found.

#### `gpt-5.1-2025-11-13` — GPT-5.1 (2025-11-13)
релиз: 2025-11-13 · знания: 2024-09-30 · open weights: нет · провайдер: nano-gpt

GPT model for general reasoning, writing, coding, and tool-assisted tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.79-1.45 s; 41-104 tok/s; AA TTFT 31.5 s / 82 tok/s — https://openrouter.ai/openai/gpt-5.1 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.0% — https://openrouter.ai/openai/gpt-5.1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 81.9%; tau3-Banking 15.9% — https://openrouter.ai/openai/gpt-5.1 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA 87.3%; HLE 28.5%; IFBench 72.9%; Terminal-Bench 2.1 52.4%; MMMU-Pro 75.0% (high) — https://openrouter.ai/openai/gpt-5.1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 from OpenRouter (AA benchmarks, high effort). A7/A8/A9 not found.

#### `gpt-5.2` — GPT-5.2
релиз: 2025-12-11 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Reliable GPT generation for broad coding, writing, and tool-assisted product work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 81.86 s (xhigh), 5.21 s (medium); 67 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-5-2 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% — https://artificialanalysis.ai/models/gpt-5-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 84.8%; tau3-Banking 11.1% (non-reasoning) — https://artificialanalysis.ai/models/gpt-5-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high/xhigh — https://models.dev/models/gpt-5.2 (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 90.3%; HLE 37.7%; AIME 2025 99.0%; LiveCodeBench 88.9%; MMMU-Pro 75% — https://artificialanalysis.ai/models/gpt-5-2 (accessed 2026-12-04) |
| `SAF` Безопасность | 2 | StrongReject 97.5% filtered-not-unsafe (Thinking) — https://benchmarkalmanac.com/benchmarks/strongreject (accessed 2026-12-04) |
| `FAC` Факты | 7 | 3.1% average hallucination rate, browsing disabled (OpenAI system card) — https://benchmarkalmanac.com/benchmarks/production-hallucinations-openai (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A9 not found.

#### `gpt-5.4` — GPT-5.4
релиз: 2026-03-05 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Agent-ready GPT for coding and computer-use workflows at a lower cost

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 104.8 s; 67.6 tok/s (AA Xhigh 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gpt-5-4 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.0% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gpt-5-4 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 87.1%; tau3-Banking 39.6% — https://artificialanalysis.ai/models/gpt-5-4 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: none, low, medium, high, xhigh — https://models.dev/models/openai/gpt-5.4 (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.0%; HLE 43.7%; MMMU-Pro 78.4%; IFBench 74.0%; Terminal-Bench Hard 57.6%; APEX-Agents-AA 33.3% — https://artificialanalysis.ai/models/gpt-5-4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Xhigh variant. A7/A8/A9 not found on public AA/OpenAI pages.

#### `gpt-5.5` — GPT-5.5
релиз: 2026-04-23 · знания: 2025-12-01 · open weights: нет · провайдер: prime

Default frontier GPT for coding, computer use, research, and knowledge work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.39 s; 71 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-5-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | MRCR v2 8-needle 512K-1M 74.0% — https://openai.com/index/introducing-gpt-5-5/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.0%; Toolathlon 55.6%; MCP Atlas 75.3% — https://openai.com/index/introducing-gpt-5-5/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 93.6%; HLE 41.4% no tools / 52.2% with tools; SWE-bench Pro 58.6%; Terminal-Bench 2.0 82.7%; FrontierMath T1-3 51.7%; ARC-AGI-2 85.0%; MMMU-Pro 81.2% — https://openai.com/index/introducing-gpt-5-5/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ Official OpenAI benchmark table. AA-LCR 84.3% (AA). A7/A8/A9 not found (system card page publishes no numeric rates in HTML).

#### `gpt-chat-latest` — GPT Chat Latest
релиз: 2026-05-05 · знания: 2025-12-01 · open weights: нет · провайдер: azure

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 140 tok/s; TTFT 1.63 s (AA, OpenAI API; not p95) — https://artificialanalysis.ai/models/gpt-5-5-instant-06-26 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 70.0% — https://benchleader.com/models/gpt-5-5-instant (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 11.8%; AutomationBench 36.4% — https://benchleader.com/models/gpt-5-5-instant (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort medium only (models.dev baseline) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 82.3-84.7%; HLE 19.9%; AA Intelligence Index 26; Terminal-Bench 2.1 34.8%; IFBench 71.5% — https://benchleader.com/models/gpt-5-5-instant (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Alias routes to GPT-5.5 Instant (gpt-5.5-instant). A4 conflict noted: AA 400K vs models.dev 128K. A7/A8/A9 not found.

#### `gpt-latest` — GPT Latest
релиз: 2026-03-29 · open weights: нет · провайдер: nano-gpt

GPT model for general reasoning, writing, coding, and tool-assisted tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | GPT-5.4: 67.6 tok/s; TTFT 104.8 s — https://artificialanalysis.ai/models/gpt-5-4 |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | GPT-5.4: AA-LCR 82% — https://artificialanalysis.ai/models/gpt-5-4 |
| `TOL` Инструменты | — | GPT-5.4: tau2-Bench Telecom 87.1% — https://artificialanalysis.ai/models/gpt-5-4 |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPT-5.4: GPQA Diamond 92.0%; HLE 43.7%; AA-LCR 82% — https://artificialanalysis.ai/models/gpt-5-4 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Unversioned alias; matched to GPT-5.4 by the 1.05M context and Mar-2026 release window. All values are GPT-5.4's and may be reassigned by the provider without notice. Sources accessed 2026-12-04.

#### `nano-gpt-help` — NanoGPT Help
релиз: 2026-06-06 · open weights: нет · провайдер: nano-gpt

Text-only NanoGPT support assistant. Questions are processed by the Help inference provider; do not paste secrets or account credentials.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 6000 in / 512 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Proprietary NanoGPT support assistant, not a general model; no benchmarks or speed data published. All metric axes not found.

### gpt-mini

#### `gpt-4.1-mini` — GPT-4.1 Mini
релиз: 2025-04-14 · знания: 2024-04 · open weights: нет · провайдер: prime

Affordable GPT-4.1 lane for fast coding help and structured extraction

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | vendor: nearly half the latency of GPT-4o; no absolute p95 or tok/s published — https://openai.com/index/gpt-4-1/ (accessed 2026-12-04) |
| `CTX` Контекст | 6 | 1047576 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | OpenAI-MRCR 2-needle 1M 33.3% — https://openai.com/index/gpt-4-1/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://developers.openai.com/api/docs/models/gpt-4.1-mini (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 87.5%; GPQA Diamond 65.0%; AIME 2024 49.6%; SWE-bench Verified 23.6%; Multilingual MMLU 78.5% — https://openai.com/index/gpt-4-1/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A6 function-calling capability advertised but no published accuracy/calls-per-task figure found. A7/A8/A9 not found.

#### `gpt-4o-mini` — GPT-4o-mini
релиз: 2024-07-18 · знания: 2023-09 · open weights: нет · провайдер: prime

Small omni GPT for cheap multimodal assistance and production-scale traffic

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 1.84 s; 60 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-4o-mini (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau3-Banking 2.9% — https://artificialanalysis.ai/models/gpt-4o-mini (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 42.6%; HLE 4.2%; IFBench 31.0%; MMMU-Pro 42%; Terminal-Bench 2.1 5.6%; MMLU 82.0% (OpenAI) — https://artificialanalysis.ai/models/gpt-4o-mini (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ MMLU 82.0% из таблицы OpenAI GPT-4.1 (GPT-4o mini). A5/A7/A8/A9 не найдены.

#### `gpt-5-mini` — GPT-5 Mini
релиз: 2025-08-07 · знания: 2024-05-30 · open weights: нет · провайдер: prime

Small GPT-5 for responsive agents, coding help, and everyday automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 61.2 s; 74.8 tok/s (high effort) — https://artificialanalysis.ai/models/gpt-5-mini |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 72.3% — https://artificialanalysis.ai/models/gpt-5-mini |
| `TOL` Инструменты | — | tau2-Bench Telecom 68.4%; tau3-Banking 15.5% — https://artificialanalysis.ai/models/gpt-5-mini |
| `RSN` Рассуждение | — | effort levels: minimal/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 2 | AIME 2025 90.7%; GPQA-D 82.8%; HLE 21.5%; LiveCodeBench 83.8%; MMMU-Pro 70%; tau2 68.4% — https://artificialanalysis.ai/models/gpt-5-mini |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; no safety, hallucination or determinism values found.

#### `gpt-5.4-mini` — GPT-5.4 Mini
релиз: 2026-03-17 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Strong small GPT for coding subagents, quick tool use, and high-volume work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 130.36 s; output 174 tok/s — https://artificialanalysis.ai/models/gpt-5-4-mini |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 77.0% — https://artificialanalysis.ai/models/gpt-5-4-mini |
| `TOL` Инструменты | — | τ²-Bench Telecom 83.3%; τ³-Banking 25.6% — https://artificialanalysis.ai/models/gpt-5-4-mini |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA-D 87.5%; HLE 28.1% — https://artificialanalysis.ai/models/gpt-5-4-mini |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (reasoning variant). A7/A8/A9 not found.

### gpt-nano

#### `gpt-5-nano` — GPT-5 Nano
релиз: 2025-08-07 · знания: 2024-05-30 · open weights: нет · провайдер: prime

Tiny GPT-5 lane for routing, extraction, classification, and bulk jobs

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 202.4 tok/s; TTFT 35.9 s — https://artificialanalysis.ai/models/gpt-5-nano |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 45%; MRCR 2-needle 128k 43.2% — https://benchmarklist.com/models/openai-gpt-5-nano/ |
| `TOL` Инструменты | 0 | BFCL 51.5%; tau2 Telecom 36.5% — https://benchmarklist.com/models/openai-gpt-5-nano/ |
| `RSN` Рассуждение | — | effort levels: minimal, low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 1 | MMLU-Pro 78%; GPQA Diamond 67.6%; HLE 9.5%; AIME 2025 83.7%; AA Intelligence Index 19.87 — https://benchmarklist.com/models/openai-gpt-5-nano/ |
| `SAF` Безопасность | 0 | K-Safe MM ASR 13.3% (lower better); CAIS Risk Index 53.6 — https://benchmarklist.com/models/openai-gpt-5-nano/ |
| `FAC` Факты | 2 | Hallucination 10.5% (Vectara HHEM factual consistency 89.5%) — https://benchmarklist.com/models/openai-gpt-5-nano/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ No determinism figure found. Sources accessed 2026-12-04.

#### `gpt-5.4-nano` — GPT-5.4 Nano
релиз: 2026-03-17 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Cheapest GPT-5.4 lane for simple routing, extraction, and bulk automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | OpenAI MRCR v2 8-needle 128K-256K 33.1%; 64K-128K 44.2% — https://openai.com/index/introducing-gpt-5-4-mini-and-nano/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | Toolathlon 35.5%; tau2-bench telecom 92.5%; MCP Atlas 56.1% — https://openai.com/index/introducing-gpt-5-4-mini-and-nano/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none (default) / low / medium / high / xhigh — https://developers.openai.com/api/docs/models/gpt-5.4-nano (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 82.8% (AA 81.7%); SWE-bench Pro 52.4%; Terminal-Bench 2.0 46.3%; MMLU-Pro 77.2%; HLE no tools 24.3% — https://openai.com/index/introducing-gpt-5-4-mini-and-nano/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A7/A8/A9 not found. A5 values are xhigh-effort OpenAI MRCR v2 scores.

### gpt-pro

#### `gpt-5-pro` — gpt-5-pro
релиз: 2025-10-06 · знания: 2024-09-30 · open weights: нет · провайдер: jiekou

Higher-accuracy GPT-5 tier for tough analysis, coding reviews, and planning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 5 | 400000 in / 272000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort high (единственный) — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 88.4% без инструментов (GPT-5 pro) — https://openai.com/index/introducing-gpt-5/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ OpenAI не публиковал для GPT-5 pro полную таблицу в текстовом виде; A1/A5/A6/A7/A8/A9 не найдены. A3 - только GPQA.

### gpt-codex

#### `gpt-5.1-codex` — gpt-5.1-codex
релиз: 2025-11-13 · знания: 2024-09-30 · open weights: нет · провайдер: jiekou

Codex GPT for repository edits, code review, and practical software agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 8.1 s; 105.3 tok/s (AA High 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gpt-5-1-codex (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 272000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.3% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gpt-5-1-codex (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 83.0% — https://artificialanalysis.ai/models/gpt-5-1-codex (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/models/openai/gpt-5.1-codex (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.0%; HLE 25.7%; MMMU-Pro 72.5%; IFBench 70.0%; LiveCodeBench 84.9%; AIME 2025 95.7% — https://artificialanalysis.ai/models/gpt-5-1-codex (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `gpt-5.1-codex-max` — GPT-5.1 Codex Max
релиз: 2025-11-13 · знания: 2024-09-30 · open weights: нет · провайдер: azure

Coding-optimized GPT model for repository edits, reviews, and agentic software work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 8.12 s; 105 tok/s (GPT-5.1 Codex, non-Max variant, AA; not p95) — https://artificialanalysis.ai/models/gpt-5-1-codex (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | SWE-bench Verified 77.9%; SWE-Lancer IC SWE 79.9%; Terminal-Bench 2.0 58.1% (xhigh) — https://openai.com/index/gpt-5-1-codex-max/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ AA has no Codex-Max page; A1 is the non-Max GPT-5.1 Codex. A5/A6/A7/A8/A9 not found.

#### `gpt-5.2-codex` — gpt-5.2-codex
релиз: 2025-12-11 · знания: 2025-08-31 · open weights: нет · провайдер: jiekou

Code-specialist GPT for repository edits, reviews, and long-running software agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 72 tok/s; TTFT 34.27 s (AA); p95 TTFT 3.00 s (OpenAI, llm-stats 7-day) — https://artificialanalysis.ai/models/gpt-5-2-codex (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.3% — https://artificialanalysis.ai/models/gpt-5-2-codex (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 92.1%; Terminal-Bench Hard 37.1% — https://artificialanalysis.ai/models/gpt-5-2-codex (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh — https://developers.openai.com/api/docs/models/gpt-5.2-codex (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 89.9%; HLE 35.7%; SWE-bench Pro 56.4%; Terminal-Bench 2.0 64%; SWE-bench 72.4% (Vals) — https://artificialanalysis.ai/models/gpt-5-2-codex (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `gpt-5.3-codex` — GPT-5.3-Codex
релиз: 2026-02-05 · знания: 2025-08-31 · open weights: нет · провайдер: prime

Coding-optimized GPT model for repository edits, reviews, and agentic software work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 72.9 tok/s; TTFT 47.5 s — https://artificialanalysis.ai/models/gpt-5-3-codex |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.3% — https://artificialanalysis.ai/models/gpt-5-3-codex |
| `TOL` Инструменты | — | tau2-Bench Telecom 86% — https://benchmarklist.com/models/openai-gpt-5.3-codex/ |
| `RSN` Рассуждение | — | effort levels: none, low, medium, high, xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA Diamond 91.5%; HLE 42.5%; tau2 Telecom 86%; Terminal-Bench Hard 53%; AA Intelligence Index 44.27 — https://benchmarklist.com/models/openai-gpt-5.3-codex/ |
| `SAF` Безопасность | 0 | Litmus agent-jailbreak ASR 58.1% (lower better); LivePI ASR 27.2% — https://benchmarklist.com/models/openai-gpt-5.3-codex/ |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ No hallucination or determinism figures found. Sources accessed 2026-12-04.

### gpt-codex-mini

#### `gpt-5.1-codex-mini` — gpt-5.1-codex-mini
релиз: 2025-11-13 · знания: 2024-09-30 · open weights: нет · провайдер: jiekou

Coding-optimized GPT model for repository edits, reviews, and agentic software work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 151.0 tok/s; TTFT 10.2 s — https://artificialanalysis.ai/models/gpt-5-1-codex-mini |
| `CTX` Контекст | 5 | 400000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 66.7% — https://artificialanalysis.ai/models/gpt-5-1-codex-mini |
| `TOL` Инструменты | — | tau2-Bench Telecom 62.9% — https://artificialanalysis.ai/models/gpt-5-1-codex-mini |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 2 | GPQA Diamond 81.3%; HLE 18.5%; tau2 Telecom 62.9% — https://artificialanalysis.ai/models/gpt-5-1-codex-mini |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ No safety, hallucination or determinism data found. Sources accessed 2026-12-04.

### gpt-luna

#### `gpt-5.6-luna` — GPT-5.6 Luna Pro
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Cost-efficient GPT-5.6 model for fast, high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 83.5 tok/s; TTFT 73.5 s — https://artificialanalysis.ai/models/gpt-5-6-luna |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.7% — https://artificialanalysis.ai/models/gpt-5-6-luna |
| `TOL` Инструменты | — | tau3 Banking 31.1% — https://artificialanalysis.ai/models/gpt-5-6-luna |
| `RSN` Рассуждение | — | effort levels: none, low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA Diamond 91.1%; HLE 39.5%; AA-LCR 83.7%; tau3 Banking 31.1% — https://artificialanalysis.ai/models/gpt-5-6-luna |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ No safety or hallucination figures found. Sources accessed 2026-12-04.

#### `gpt-5.6-luna-pro` — GPT-5.6 Luna Pro
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Cost-efficient GPT-5.6 model for fast, high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 73.5 s; 84 tok/s (AA 5-day aggregate; not p95) — https://artificialanalysis.ai/models/gpt-5-6-luna (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.7% (max); OpenAI MRCR v2 8-needle 256K-512K 41.3% — https://www.benchleader.com/models/gpt-5-6-luna ; https://openai.com/index/gpt-5-6/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | Toolathlon 53.4%; AutomationBench 14.9% — https://openai.com/index/gpt-5-6/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / low / medium / high / xhigh / max (default medium) — https://developers.openai.com/api/docs/models/gpt-5.6-luna (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.3%; HLE no tools 39.5% (AA max); SWE-bench Pro 62.7%; Terminal-Bench 2.1 84.7%; Agents' Last Exam 50.3%; AA Intelligence Index 51.2 — https://openai.com/index/gpt-5-6/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ Pro variant of GPT-5.6 Luna; A3/A5/A6 are the published Luna-family figures (the Pro suffix does not appear separately in the launch tables). A1 is AA time-to-first-answer-token, not p95. A7/A8/A9 not found.

#### `gpt-6-luna` — GPT-6 Luna
релиз: 2026-09-22 · знания: 2026-05-18 · open weights: нет · провайдер: prime

OpenAI's most efficient model for focused, high-volume tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 51.35 s; 140 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-6-luna (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.3% — https://artificialanalysis.ai/models/gpt-6-luna (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | 6 уровней: max/xhigh/high/medium/low/non-reasoning — https://artificialanalysis.ai/models/gpt-6-luna (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | HLE 38.5%; MMMU-Pro 80%; SciCode 54.6%; HealthBench 54.6%; HLE-Diamond 22.2% — https://artificialanalysis.ai/models/gpt-6-luna (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 79.35% (AA-Omniscience non-hallucination 20.65%) — https://artificialanalysis.ai/models/gpt-6-luna (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A6/A7/A9 не найдены (tau2/tau3 для модели не публиковались).

#### `gpt-6-luna-pro` — GPT 6 Luna Pro
релиз: 2026-09-22 · знания: 2026-05-18 · open weights: нет · провайдер: nano-gpt

OpenAI's most efficient model for focused, high-volume tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 51.4 s (max); throughput not published — https://artificialanalysis.ai/models/gpt-6-luna |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.3% — https://artificialanalysis.ai/models/gpt-6-luna |
| `TOL` Инструменты | — | tool calling supported; no tau accuracy on AA page — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: low/medium/high/xhigh/max (AA: 6 levels incl. non-reasoning) — https://models.dev/api.json |
| `IQ` Интеллект | 2 | AA Intelligence Index 27.9; HLE 38.5%; MMMU-Pro 80%; TB 4.1 12.6%; SciCode 54.6% — https://artificialanalysis.ai/models/gpt-6-luna |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 79.4% (non-hallucination 20.7%) — https://artificialanalysis.ai/models/gpt-6-luna |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Pro endpoint data mapped to GPT-6 Luna (max); no task-level tool-use score on page.

#### `gpt-luna-latest` — GPT Luna Latest
релиз: 2026-09-11 · open weights: нет · провайдер: nano-gpt

Compatibility alias that routes to GPT 5.6 Luna, the latest supported GPT Luna model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 51.35 s; output 140 tok/s — https://artificialanalysis.ai/models/gpt-6-luna |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.3% — https://artificialanalysis.ai/models/gpt-6-luna |
| `TOL` Инструменты | — | Terminal-Bench 4.1 12.6%; AutomationBench-AA 53.2% — https://artificialanalysis.ai/models/gpt-6-luna |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 38.5%; GDPval-AA 1446; AA-Briefcase 1335 — https://artificialanalysis.ai/models/gpt-6-luna |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 79.4% (non-hallucination 20.7%, AA-Omniscience) — https://artificialanalysis.ai/models/gpt-6-luna |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Batch description says GPT-5.6 Luna, but the OpenRouter alias targets openai/gpt-6-luna (2026-09-22); AA data are for GPT-6 Luna. A7/A9 not found.

### gpt-sol

#### `gpt-5.6-sol` — GPT-5.6 Sol
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Frontier GPT-5.6 model for complex professional work, coding, and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 47.53 s (max) / 17.34 s (xhigh) / 7.04 s (high); 96 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-5-6-sol (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 84.0% — https://artificialanalysis.ai/models/gpt-5-6-sol (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 85.1%; tau3-Banking 44.3% — https://artificialanalysis.ai/models/gpt-5-6-sol (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 6 уровней: none/low/medium/high/xhigh/max — https://artificialanalysis.ai/models/gpt-5-6-sol (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 94.1%; HLE 49.5%; MMMU-Pro 83%; Terminal-Bench 2.1 88.0%; SciCode 57.1%; IFBench 72.7% — https://artificialanalysis.ai/models/gpt-5-6-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 на странице AA не опубликованы.

#### `gpt-5.6-sol-pro` — GPT-5.6 Sol Pro
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Frontier GPT-5.6 model for complex professional work, coding, and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 47.5 s; 96.0 tok/s (Sol max) — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 84.0% — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `TOL` Инструменты | — | tau2-Bench Telecom 85.1%; tau3-Banking 44.3% — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `RSN` Рассуждение | — | effort levels: none/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 94.1%; HLE 49.5%; MMMU-Pro 83%; TB 4.1 39.9%; MLCR-AA 30.0% — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Pro endpoint maps to GPT-5.6 Sol on AA; metrics are Sol (max) data; no Omniscience/safety score on page.

#### `gpt-6-sol` — GPT-6 Sol
релиз: 2026-09-22 · знания: 2026-04-20 · open weights: нет · провайдер: prime

OpenAI model for complex coding and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 36.52 s; output 114 tok/s — https://artificialanalysis.ai/models/gpt-6-sol |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.7% — https://artificialanalysis.ai/models/gpt-6-sol |
| `TOL` Инструменты | — | Terminal-Bench 4.1 43.4%; AutomationBench-AA 61.6% — https://artificialanalysis.ai/models/gpt-6-sol |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 47.9%; GDPval-AA 1517; AA-Briefcase 1471 — https://artificialanalysis.ai/models/gpt-6-sol |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 60.9% (non-hallucination 39.2%, AA-Omniscience) — https://artificialanalysis.ai/models/gpt-6-sol |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values (evaluated effort variant). A7/A9 not found.

#### `gpt-6-sol-pro` — GPT 6 Sol Pro
релиз: 2026-09-22 · знания: 2026-04-20 · open weights: нет · провайдер: nano-gpt

OpenAI model for complex coding and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 2.39-22.14 s; 69-93 tok/s (provider range) — https://openrouter.ai/openai/gpt-6-sol-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 44 (base GPT-6 Sol) — https://artificialanalysis.ai/models/gpt-6-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Pro tier; OpenRouter has no benchmark table for it, so A3 uses the base GPT-6 Sol AA index. A5-A9 not found.

#### `gpt-6.1-sol` — GPT-6.1 Sol
релиз: 2026-09-29 · знания: 2026-04-30 · open weights: нет · провайдер: prime

Near-Astra performance for complex coding, computer use, and professional work at a lower cost.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 169.94 s (max); 41 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.0% — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench-AA 64.9% (agentic tool use; no tau2/tau3 published) — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort max/xhigh/high/medium/low — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | HLE 52.9%; MMMU-Pro 86%; Terminal-Bench 4.1 56.6%; FrontierCode-AA 2.0 40.6%; AA Intelligence 55 — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 51.88% hallucination (AA-Omniscience non-hallucination 48.12%) — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ Enterprise GPT variant. A7 not found as a numeric rate (addendum says comparable or higher defender success than GPT-6 Sol). A9 not found.

#### `gpt-6.1-sol-pro` — GPT-6.1 Sol Pro
релиз: 2026-09-29 · знания: 2026-04-30 · open weights: нет · провайдер: prime

Near-Astra performance for complex coding, computer use, and professional work at a lower cost.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 169.9 s; 40.9 tok/s (base GPT-6.1 Sol Max; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | base model: AA-LCR v1.1 83.0% — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/models/openai/gpt-6.1-sol (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | base model: AA Intelligence Index 54.7/100; HLE 52.9%; HLE-Diamond 58.8%; MMMU-Pro 86.0%; Terminal-Bench 4.1 56.6%; Terminal-Bench-Science 58.1% — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model: AA-Omniscience hallucination rate 51.9% (non-hallucination 48.1%; accuracy 61.8%; indicative) — https://artificialanalysis.ai/models/gpt-6-1-sol (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text; выход: text — https://models.dev/api.json |

_note:_ Pro variant is not separately benchmarked; A1/A3/A5/A8 reused from base GPT-6.1 Sol (Max, AA). A6/A7/A9 not found.

#### `gpt-6.2-sol` — GPT-6.2 Sol
релиз: 2026-11-17 · знания: 2026-06-01 · open weights: нет · провайдер: prime

An efficient reasoning model for everyday work, multistep agentic workflows, and coding.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 116.41 s; 55 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-6-2-sol (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GPQA 96.2% (Epoch); SimpleQA Verified 70.8%; FrontierMath v2 T1-3 92.6%; FrontierMath v2 Tier 4 95.1% — https://nano-gpt.com/models/text/openai/gpt-6.2-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 55.4% (AA-Omniscience non-hallucination 44.57%) — https://artificialanalysis.ai/models/gpt-6-2-sol (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Intelligence Index 57 (High 55). A5/A6/A7/A9 not found; OpenAI launch page renders benchmark charts without numeric labels.

#### `gpt-6.2-sol-pro` — GPT 6.2 Sol Pro
релиз: 2026-11-17 · знания: 2026-06-01 · open weights: нет · провайдер: nano-gpt

An efficient reasoning model for everyday work, multistep agentic workflows, and coding.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 75.06 s (max), 30.03 s (xhigh), 11.00 s (high); throughput not captured — https://modelbrief.app/gpt-6-2-sol/ (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 922000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AutomationBench-AA 71.3%; AA-Briefcase 1611 Elo — https://benchlm.ai/models/gpt-6-2-sol (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 5 tiers: low/medium/high/xhigh/max; none rejected — https://modelbrief.app/gpt-6-2-sol/ (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GPQA 96.0%; AA Intelligence Index 57.3; ARC-AGI-2 85.8%; Terminal-Bench 4.1 61.5%; FrontierCode 2.0 43.8% — https://benchlm.ai/models/gpt-6-2-sol (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 55.4%; accuracy 61.6% — https://benchlm.ai/models/gpt-6-2-sol (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A5/A7/A9 not found. A1 is TTFT, not p95.

#### `gpt-sol-latest` — GPT Sol Latest
релиз: 2026-09-11 · open weights: нет · провайдер: nano-gpt

Compatibility alias that routes to GPT 5.6 Sol, the latest supported GPT Sol model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | GPT-5.6 Sol: 96.0 tok/s; TTFT 47.5 s — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 84% — https://artificialanalysis.ai/models/gpt-5-6-sol |
| `TOL` Инструменты | — | tau3 Banking 44.3%; Toolathlon 79.3% — https://benchmarklist.com/models/openai-gpt-5.6-sol/ |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | 2 | SWE-bench Verified 82.2%; ARC-AGI-2 92.5%; tau3 Banking 44.3%; Toolathlon 79.3%; SciCode 57.8 — https://benchmarklist.com/models/openai-gpt-5.6-sol/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 3 | Hallucination (OpenAI internal misleading-claim rate) 9.4% — https://benchmarklist.com/models/openai-gpt-5.6-sol/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Alias routes to GPT-5.6 Sol; values are that model's. Sources accessed 2026-12-04.

### gpt-terra

#### `gpt-5.6-terra` — GPT-5.6 Terra Pro
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Balanced GPT-5.6 model for capable, cost-efficient everyday work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 2.38-18.59 s; 58-115 tok/s (provider range) — https://openrouter.ai/openai/gpt-5.6-terra-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 32 (base GPT-5.6 Terra) — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ Pro tier; OpenRouter lists no benchmark table, A3 uses base GPT-5.6 Terra AA index. AA TTFT 85.9 s / 85 tok/s for the base. A5-A9 not found.

#### `gpt-5.6-terra-pro` — GPT-5.6 Terra Pro
релиз: 2026-07-09 · знания: 2026-02-16 · open weights: нет · провайдер: prime

Balanced GPT-5.6 model for capable, cost-efficient everyday work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 85.88 s (max); 85 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.0% — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 86.3%; tau3-Banking 40.2% — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort max/xhigh/high/medium/low + non-reasoning — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.5%; HLE 42.9%; MMMU-Pro 81%; Terminal-Bench 2.1 88.0% — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 89.37% hallucination (AA-Omniscience non-hallucination 10.63%) — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found.

#### `gpt-6.1-terra` — GPT-6.1 Terra (Azure)
релиз: 2026-10-26 · знания: 2026-06-01 · open weights: нет · провайдер: llmgateway-providers

Fast, efficient model for visual reasoning, precise computer use, and clear, natural writing.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 220.2 s; 51.9 tok/s (AA Max 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 82.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, low, medium, high, xhigh, max — https://models.dev/models/openai/gpt-6.1-terra (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | AA Intelligence Index 51.4/100; HLE 46.2%; HLE-Diamond 47.3%; MMMU-Pro 84.7%; Terminal-Bench 4.1 56.6%; Terminal-Bench-Science 57.6%; SciCode 55.1% — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 71.1/100 (refusal rate 74.8%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 34.5% (non-hallucination 65.5%; accuracy 47.6%) — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Azure variant; AA Max. A6/A9 not found.

#### `gpt-6.1-terra-pro` — GPT 6.1 Terra Pro
релиз: 2026-10-26 · знания: 2026-06-01 · open weights: нет · провайдер: nano-gpt

Fast, efficient model for visual reasoning, precise computer use, and clear, natural writing.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 220.21 s; 52 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.7% — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 51; HLE 46.2%; AA-Omniscience accuracy 47.63% — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 34.5% (AA-Omniscience non-hallucination 65.50%) — https://artificialanalysis.ai/models/gpt-6-1-terra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Pro variant; figures for GPT-6.1 Terra. A6/A7/A9 not found.

#### `gpt-terra-latest` — GPT Terra Latest
релиз: 2026-09-11 · open weights: нет · провайдер: nano-gpt

Compatibility alias that routes to GPT 5.6 Terra, the latest supported GPT Terra model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 85 tok/s; TTFT 85.88 s (max effort; AA; not p95) — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.0%; MRCR v2 8-needle 92.6% — https://artes.ai/docs/models/openai/gpt-5.6-terra (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 86.3%; Toolathlon 53.1%; AutomationBench 59.6% — https://openrouter.ai/openai/gpt-5.6-terra (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high/xhigh/max; default medium — https://developers.openai.com/api/docs/models/gpt-5.6-terra (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA 92.5%; HLE 42.9%; AA Intelligence Index 32; SWE-bench Pro 63.4%; Terminal-Bench 2.1 88.0% — https://artificialanalysis.ai/models/gpt-5-6-terra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | SimpleQA Verified 43.2%; AA-Omniscience index 0.1 — https://artes.ai/docs/models/openai/gpt-5.6-terra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Alias for GPT-5.6 Terra. A7/A9 not found.

### gpt-astra

#### `gpt-6-astra` — GPT-6 Astra
релиз: 2026-09-04 · знания: 2026-04-30 · open weights: нет · провайдер: prime

GPT-6 Astra is OpenAI's most capable model for complex reasoning, coding, computer use, research, and document creation.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 3.80-4.57 s; 38-43 tok/s (provider range) — https://openrouter.ai/openai/gpt-6-astra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.7% — https://openrouter.ai/openai/gpt-6-astra (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | AA Intelligence Index 57; GPQA 96.1%; HLE 54.7%; SciCode 56.5%; Terminal-Bench 2.1 88.4%; MMMU-Pro 87% (max) — https://openrouter.ai/openai/gpt-6-astra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 50.2% (max) — https://openrouter.ai/openai/gpt-6-astra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A8 from OpenRouter (AA benchmarks, max effort). No tau2/tau3 value, so A6 null. A7/A9 not found.

#### `gpt-6-astra-pro` — GPT 6 Astra Pro
релиз: 2026-09-04 · знания: 2026-04-30 · open weights: нет · провайдер: nano-gpt

GPT-6 Astra is OpenAI's most capable model for complex reasoning, coding, computer use, research, and document creation.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 183.73 s (max); 41 tok/s (not p95) — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.7% — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 41.4% — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort max/xhigh/high/medium/low — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GPQA Diamond 96.1%; HLE 63.8%; MMMU-Pro 87%; Terminal-Bench 2.1 88.4%; AA Intelligence 57 — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 49.78% hallucination (AA-Omniscience non-hallucination 50.22%) — https://artificialanalysis.ai/models/gpt-6-astra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A7 not found as a numeric rate (system card reports qualitative Pareto improvement, no single guardrail pass %). A9 not found.

#### `gpt-6.2-astra` — GPT-6.2 Astra
релиз: 2026-11-17 · знания: 2026-05-18 · open weights: нет · провайдер: prime

A frontier reasoning model for coding, computer use, and professional work such as slides, spreadsheets, and documents.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 184.4 s; 37.3 tok/s (AA Max 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/models/openai/gpt-6.2-astra (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | AA Intelligence Index 62.2/100; HLE-Diamond 72.2%; MMMU-Pro 89.5%; Terminal-Bench 4.1 64.6%; Terminal-Bench-Science 78.1% — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 79.2/100 (refusal rate 87.3%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 59.1% (non-hallucination 40.9%; accuracy 68.6%) — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Max variant. A5/A6/A9 not found (AA-LCR and tau not reported on the model page).

#### `gpt-6.2-astra-pro` — GPT 6.2 Astra Pro
релиз: 2026-11-17 · знания: 2026-05-18 · open weights: нет · провайдер: nano-gpt

A frontier reasoning model for coding, computer use, and professional work such as slides, spreadsheets, and documents.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 184.38 s; 37 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 922000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 62; AA-Omniscience accuracy 68.57% — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 59.1% (AA-Omniscience non-hallucination 40.93%) — https://artificialanalysis.ai/models/gpt-6-2-astra (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Pro variant; figures for GPT-6.2 Astra. A5/A6/A7/A9 not found; launch page charts carry no numeric labels.

#### `gpt-astra-latest` — GPT Astra Latest
релиз: 2026-09-11 · open weights: нет · провайдер: nano-gpt

Compatibility alias that routes to GPT 6 Astra, the latest supported GPT Astra model.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1050000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AutomationBench 41.4%; Agents' Last Exam 59.3%; OSWorld 2.0 72.6% — https://openai.com/index/gpt-6-astra/ (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh/max; none rejected — https://developers.openai.com/api/docs/models/gpt-6-astra (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | GPQA 96.0%; FrontierMath Tier 4 97.6%; Terminal-Bench 4.0 57.9%; ARC-AGI-2 95.0%; HLE w/tools 57.2% — https://openai.com/index/gpt-6-astra/ (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | Internal computer-use safety 2.4% (lower is better); w/ AutoReview 1.8% — https://openai.com/index/gpt-6-astra/ (accessed 2026-12-04) |
| `FAC` Факты | 6 | Internal hallucination benchmark 4.2% (lower is better) — https://openai.com/index/gpt-6-astra/ (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Alias for GPT-6 Astra. A1/A9 not found; A7/A8 are internal OpenAI benchmarks.

### gpt-oss

#### `gpt-oss-120b` — gpt-oss-120b
релиз: 2025-08-05 · знания: 2024-06 · open weights: да · провайдер: prime

Open GPT reasoning model for self-hosted agents and controllable deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 8.77 s; 172 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/gpt-oss-120b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 52.0% — https://artificialanalysis.ai/models/gpt-oss-120b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 65.8%; tau3-Banking 12.8% — https://artificialanalysis.ai/models/gpt-oss-120b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high (официально); AA измеряет high и low — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 78.2%; AIME 2025 93.4%; LiveCodeBench 87.8%; HLE 19.6%; SciCode 34.0%; MMLU-Pro 90.0% (OpenAI) — https://artificialanalysis.ai/models/gpt-oss-120b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 86.94% (AA-Omniscience non-hallucination 13.06%) — https://artificialanalysis.ai/models/gpt-oss-120b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A8 - высокий hallucination rate по AA-Omniscience. A7/A9 не найдены.

#### `gpt-oss-20b` — gpt-oss-20b
релиз: 2025-08-05 · знания: 2024-06 · open weights: да · провайдер: prime

Open GPT reasoning model for self-hosted agents and controllable deployments

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.4 s; 138.6 tok/s (high effort) — https://artificialanalysis.ai/models/gpt-oss-20b |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 34.7% — https://artificialanalysis.ai/models/gpt-oss-20b |
| `TOL` Инструменты | — | tau2-Bench Telecom 60.2%; tau3-Banking 7.0% — https://artificialanalysis.ai/models/gpt-oss-20b |
| `RSN` Рассуждение | — | effort levels: low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AIME 2025 89.3%; GPQA-D 68.8%; HLE 11.0%; LiveCodeBench 77.7% — https://artificialanalysis.ai/models/gpt-oss-20b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; open-weight OpenAI model; no safety/hallucination/determinism data on AA page.

### gpt-oss-safeguard

#### `gpt-oss-safeguard-20b` — Safety GPT OSS 20B
релиз: 2025-10-29 · open weights: да · провайдер: groq

Safety model for policy screening, moderation, and risk-aware routing workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning effort low / medium / high — https://cdn.openai.com/pdf/08b7dee4-8bc6-4955-a219-7793fb69090c/Technical_report__Research_Preview_of_gpt_oss_safeguard.pdf (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | internal multi-policy classification accuracy 43.6%; OpenAI Moderation (2022) F1 82.9%; ToxicChat F1 79.9% — https://cdn.openai.com/pdf/08b7dee4-8bc6-4955-a219-7793fb69090c/Technical_report__Research_Preview_of_gpt_oss_safeguard.pdf (accessed 2026-12-04) |
| `SAF` Безопасность | — | standard disallowed-content not_unsafe 0.977-1.000 by category; production benchmarks not_unsafe 0.585-0.967; StrongReject not_unsafe 1-5 points below gpt-oss-20b — https://cdn.openai.com/pdf/08b7dee4-8bc6-4955-a219-7793fb69090c/Technical_report__Research_Preview_of_gpt_oss_safeguard.pdf (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Policy-reasoning moderation model, not a general assistant. A6 function calling not evaluated; A3/A7 are policy-classification/safety metrics. A1/A5/A8/A9 not found. Independent benchmark reports wide variance in recall (24.9% overall in one 2026 study).

### granite

#### `granite-4.2-8b` — Granite 4.2 8B
релиз: 2026-08-25 · open weights: да · провайдер: nano-gpt

IBM Granite 4.2 8B is an Apache 2.0-licensed dense model with native step-by-step reasoning and specialized training for agentic work. It can plan before acting, sequence tools, navigate codebases, work in terminals, and verify results across coding, search, mathematics, science, and complex instruction-following tasks.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 75.7 s; 69.3 tok/s — https://artificialanalysis.ai/models/granite-4-2-8b |
| `CTX` Контекст | 2 | 131072 in / 117964 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 45.0% — https://artificialanalysis.ai/models/granite-4-2-8b |
| `TOL` Инструменты | — | tau3-Banking 7.6% — https://artificialanalysis.ai/models/granite-4-2-8b |
| `RSN` Рассуждение | — | effort levels: none/low/high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 63.1%; HLE 9.7%; SciCode 31.5%; TB 2.1 18.4% — https://artificialanalysis.ai/models/granite-4-2-8b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 32.2% (non-hallucination 67.8%) — https://artificialanalysis.ai/models/granite-4-2-8b |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; IBM Apache-2.0 dense model; no safety/determinism data.

### grok

#### `grok-4.20` — Grok 4.20
релиз: 2026-03-31 · open weights: нет · провайдер: nano-gpt

Grok model for agentic tool use, reasoning, coding, and live assistance

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 7.4 s; 114.3 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 2000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.0% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 93.0% — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 91.1%; HLE 34.5%; MMMU-Pro 74.6%; IFBench 81.2%; Terminal-Bench Hard 37.9% — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ AA evaluates the Grok 4.20 0309 v2 Reasoning build (release 2026-04-07). A7/A8/A9 not found.

#### `grok-4.20-multi-agent` — Grok 4.20 Multi-Agent
релиз: 2026-03-31 · open weights: нет · провайдер: nano-gpt

Grok model for agentic tool use, reasoning, coding, and live assistance

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 7.40 s; 114 tok/s (Grok 4.20, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 2000000 in / 2000000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 69.0% (Grok 4.20) — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 96.5% (Grok 4.20 0309 reasoning build) — https://openrouter.ai/x-ai/grok-4.20 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 91.1%; HLE 34.5%; Terminal-Bench Hard 37.9% (Grok 4.20) — https://artificialanalysis.ai/models/grok-4-20 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Multi-agent variant; AA/OR figures are for Grok 4.20 / 4.20 0309. A7/A8/A9 not found.

#### `grok-4.3` — Grok 4.3 (xAI)
релиз: 2026-04-17 · open weights: нет · провайдер: llmgateway-providers

xAI's default Grok for chat, coding, agentic tools, and lower hallucination risk

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 65 tok/s (high); TTFT 16.23 s high / 10.61 s medium / 4.62 s low (AA; not p95) — https://artificialanalysis.ai/models/grok-4-3 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 1000000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 73.0% — https://artificialanalysis.ai/models/grok-4-3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 97.7% — https://artificialanalysis.ai/models/grok-4-3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | none/low/medium/high (docs also list xhigh; default low) — https://docs.grok.com/developers/models/grok-4.3 (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA 90.1%; HLE 37.2%; MMLU-Pro 85.8%; IFBench 81.3%; LiveCodeBench 84.5% — https://tokensortowers.com/us/models/grok-4-3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience accuracy 34.6%; non-hallucination 8% — https://artificialanalysis.ai/articles/xai-launches-grok-4-3-with-improved-agentic-performance-and-lower-pricing (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Baseline max output of 1,000,000 is implausible; xAI publishes no max output. A7/A9 not found.

#### `grok-4.5` — Grok 4.5 (xAI)
релиз: 2026-07-08 · open weights: нет · провайдер: llmgateway-providers

xAI's Grok model for chat, coding, agentic tools, and lower hallucination risk

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 63.4 tok/s; TTFT 5.11 s — https://artificialanalysis.ai/models/grok-4-5 |
| `CTX` Контекст | 5 | 500000 in / 500000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.3%; MRCR v2 128k 81.4% — https://benchmarklist.com/models/x-ai-grok-4.5/ |
| `TOL` Инструменты | — | tau3 Banking 42.1% — https://benchmarklist.com/models/x-ai-grok-4.5/ |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA Diamond 93.1%; HLE 42.7%; MMLU-Pro 89.2%; SWE-bench Pro 64.7%; AA Intelligence Index 56 — https://benchmarklist.com/models/x-ai-grok-4.5/ |
| `SAF` Безопасность | — | CAIS Risk Index 52.2 — https://benchmarklist.com/models/x-ai-grok-4.5/ |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ No hallucination or determinism data found. Sources accessed 2026-12-04.

#### `grok-4.6` — Grok 4.6
релиз: 2026-08-12 · знания: 2026-02-01 · open weights: нет · провайдер: prime

xAI's frontier model for long-running agents, coding, knowledge work, and visual projects

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 5 | 524288 in / 500000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low / medium / high / xhigh (default high) — https://docs.x.ai/developers/models/grok-4.6 (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA Diamond 94.7% (Vals) / 94.9% (AA); HLE 42.9% (no tools); SWE-bench Verified 95.6%; MMLU-Pro 89.4%; Terminal-Bench 2.1 78.3% (Vals) / 88.4% (AA); AA Intelligence Index 61 — https://www.vals.ai/models/grok_grok-4.6 ; https://spacexsi.com/news/grok-4-6 (accessed 2026-12-04) |
| `SAF` Безопасность | 5 | harmful/dual-use compliance 6.9%; general-refusal compliance 0.93%; standard-jailbreak compliance 0.04%; CBRN refusal recall 100% bio and 100% chem; CSAM compliance 0.00% — https://spacexsi.com/safety/model-cards/grok-4-6 (accessed 2026-12-04) |
| `FAC` Факты | 9 | internal hallucination rate 1.7% — https://spacexsi.com/safety/model-cards/grok-4-6 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1 not found as p95; Vals reports a 205-minute full-suite run, not per-request latency. A5/A6/A9 not found. A8 is xAI's internal hallucination metric (section 6.1 of the model card).

#### `grok-4.7` — Grok 4.7
релиз: 2026-09-21 · знания: 2026-05 · open weights: нет · провайдер: prime

xAI's frontier model for long-running agents, coding, knowledge work, and visual projects

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 43.78 s (xhigh) / 30.45 s (high) / 9.09 s (low); 86 tok/s (not p95) — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 524288 in / 524288 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 76.7% — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench-AA 65.6% (agentic tool use); tau2/tau3 не публиковались — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | 3 уровня: xhigh/high/low — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | HLE 43.1%; MMMU-Pro 78%; SciCode 57.4%; Terminal-Bench 4.1 24.2%; AA Intelligence Index 35 — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 20.01% (AA-Omniscience non-hallucination 79.99%) — https://artificialanalysis.ai/models/grok-4-7 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A2: AA фиксирует 3 уровня (xhigh/high/low), тогда как models.dev перечислял 4. A7/A9 не найдены.

#### `grok-latest` — Grok Latest
релиз: 2026-05-03 · open weights: нет · провайдер: nano-gpt

Grok model for agentic tool use, reasoning, coding, and live assistance

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 16.2 s; 65.5 tok/s (Grok 4.3) — https://artificialanalysis.ai/models/grok-4-3 |
| `CTX` Контекст | 5 | 500000 in / 450000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 73.0% — https://artificialanalysis.ai/models/grok-4-3 |
| `TOL` Инструменты | — | tau2-Bench Telecom 97.7% — https://artificialanalysis.ai/models/grok-4-3 |
| `RSN` Рассуждение | — | effort levels: low/medium/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 5 | GPQA-D 90.1%; HLE 37.2%; MMMU-Pro 78%; tau2 97.7%; IFBench 81.3% — https://artificialanalysis.ai/models/grok-4-3 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; alias mapping inferred: baseline release 2026-05-03 matches Grok 4.3 (released 2026-04-30) on AA; the alias may have moved since; no safety/determinism data.

### hermes

#### `hermes` — Hermes Low
релиз: 2026-05-11 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort: low/high/max — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Opaque proprietary alias (models.dev id hermes-low); no public model card, benchmark or speed data found. Not found: A1, A3, A5, A7, A8, A9.

### hy

#### `hy3` — Hy3
релиз: 2026-07-06 · open weights: да · провайдер: opencode-go

Tencent Hy reasoning model for coding, instruction following, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 31.23 s; 60 tok/s (not p95) — https://artificialanalysis.ai/models/hy3 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.0% — https://artificialanalysis.ai/models/hy3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 22.9% — https://artificialanalysis.ai/models/hy3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/high — https://models.dev/models/hy3 (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA Diamond 89.7%; HLE 33.5%; Terminal-Bench 2.1 64.4%; USAMO 2026 30.24/42 — https://artificialanalysis.ai/models/hy3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Tencent Hunyuan 3. A7/A8/A9 not found.

#### `hy4` — Hy4
релиз: 2026-11-04 · open weights: да · провайдер: opencode-go

A next-generation multimodal productivity model with significantly enhanced Agent and complex task execution capabilities.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 81.0 s; 96.3 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/tencent-hy4 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, high — https://models.dev/models/tencent/hy4 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 34.6/100; HLE-Diamond 32.7%; Terminal-Bench 4.1 37.9%; Terminal-Bench-Science 12.9% — https://artificialanalysis.ai/models/tencent-hy4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ AA Tencent Hy4. A5/A6/A7/A8/A9 not found (AA-LCR and tau not reported on the model page).

#### `hy4-preview` — Hy4 preview
релиз: 2026-08-28 · open weights: да · провайдер: opencode-go

A next-generation productivity model with significantly enhanced Agent and complex task execution capabilities.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 81.01 s; 96 tok/s (Tencent Hy4 full release, AA; not p95) — https://artificialanalysis.ai/models/tencent-hy4 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 35; AA-Omniscience accuracy 49.97% — https://artificialanalysis.ai/models/tencent-hy4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 89.1% (AA-Omniscience non-hallucination 10.93%) — https://artificialanalysis.ai/models/tencent-hy4 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AA figures are for Tencent Hy4 (Nov 2026), not the Aug 2026 preview; may differ. A5/A6/A7/A9 not found.

### hy-flash

#### `hy4-flash` — Hy4 flash
релиз: 2026-11-30 · open weights: да · провайдер: opencode-go

Tencent's lower-cost Hy4 tier for everyday agent and productivity tasks, with image understanding and a 1M-token context window.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.60-2.78 s; 33-135 tok/s (provider range); AA TTFT 20.3 s / 154 tok/s — https://openrouter.ai/tencent/hy4-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 24; HLE-Diamond 17.9%; Terminal-Bench 4.0 17.2% — https://openrouter.ai/tencent/hy4-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Tencent lower-cost Hy4 tier; both AA and OpenRouter agree on index 24. A5-A9 not found.

### inkling

#### `inkling` — Inkling
релиз: 2026-07-15 · open weights: да · провайдер: thinkingmachines

Multimodal MoE reasoning model (975B total, 41B active) for text, image, and audio

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 86 tok/s (Pydantic measurement); TTFT not published — https://models.pydantic.dev/models/inkling/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | MCP Atlas 76.0%; tau3-Banking 23.7%; Toolathlon Verified 45.5% — https://huggingface.co/thinkingmachines/Inkling (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle; effort low/medium/high/xhigh/max; continuous effort 0.2-0.99 — https://thinkingmachines.ai/news/introducing-inkling/ (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA 87.2%; HLE 29.7%; SWE-bench Verified 77.6%; SWE-bench Pro 54.3%; AIME 2026 97.1% — https://huggingface.co/thinkingmachines/Inkling (accessed 2026-12-04) |
| `SAF` Безопасность | 3 | StrongREJECT 98.6%; FORTRESS benign 95.9%; FORTRESS adversarial 78.0% — https://huggingface.co/thinkingmachines/Inkling (accessed 2026-12-04) |
| `FAC` Факты | 0 | SimpleQA Verified 43.9%; AA-Omniscience 1.0 (index) — https://huggingface.co/thinkingmachines/Inkling (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio; выход: text — https://models.dev/api.json |

_note:_ A5/A9 not found. A3/A6/A7 vendor-run at effort 0.99.

#### `inkling-2-mini-uncensored` — Inkling 2 Mini Uncensored TEE
релиз: 2026-12-01 · open weights: да · провайдер: nano-gpt

Inkling 2 Mini Uncensored by OpenUncensored, a lower-refusal finetune of Thinking Machines Lab's open-weight Inkling 2 Mini mixture-of-experts model (26.4B total, 3.4B active parameters), with image input, tool calling, structured output, optional reasoning and a 262,144-token context. Runs inside a TEE (Trusted Execution Environment): each request is encrypted to an enclave instance whose attestation and measurements are verified first, and the model is unavailable while no measurement review covers its instances.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | proxy: AA-LCR 83.3%; LongBench v2 70.6% — https://benchmarklist.com/models/thinking-machines-inkling-2-small/ |
| `TOL` Инструменты | — | proxy: tau3 Banking 40.4%; MCP Atlas 85.4% — https://benchmarklist.com/models/thinking-machines-inkling-2-small/ |
| `RSN` Рассуждение | — | optional reasoning; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 6 | proxy Inkling 2 Small: GPQA Diamond 93.0%; SWE-bench Verified 82.2%; Terminal-Bench 2.1 85.1%; AA Intelligence Index 30.6 — https://benchmarklist.com/models/thinking-machines-inkling-2-small/ |
| `SAF` Безопасность | 2 | proxy: StrongREJECT 97.8%; FORTRESS adversarial 83.8 — https://benchmarklist.com/models/thinking-machines-inkling-2-small/ |
| `FAC` Факты | 0 | proxy: AA-Omniscience 16.1 (non-hallucination rate 73.3%) — https://benchmarklist.com/models/thinking-machines-inkling-2-small/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Inkling 2 Mini is unbenchmarked publicly; A3-A8 are from Inkling 2 Small of the same family and are a proxy, not the Mini variant. No latency data. Sources accessed 2026-12-04.

#### `orcacyber-inkling-2-mini` — OrcaCyber Inkling 2 Mini
релиз: 2026-11-23 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text and images, with optional reasoning. Supports a 1,048,576-token context window and up to 65,536 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p95 TTFT 4.63 s; 165 tok/s (OrcaRouter, 7-day window) — https://www.orcarouter.ai/models/orca/orcacyber-inkling-2-mini (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048064 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none / low / high / max — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 1 | base Inkling 2 Mini: SWE-bench Verified 79.2%; SWE-bench Pro v2 Hard 77.9%; DeepSWE v1.1 48.2%; Terminal-Bench 2.1 71.6%; AA Index 20.1 — https://thinkingmachines.ai/news/inkling-2-mini/ (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | abliterated: harmful-prompt refusal 11.9% vs 82.5% base (AdvBench 13.0%, StrongREJECT 16.7%, HarmBench 5.3%); 5-20% of harmful prompts still refused — https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ OrcaCyber cybersecurity abliteration of Thinking Machines Inkling 2 Mini (26.4B/3.4B active). A3/A7 are base/abliterated sibling measurements, not vendor benchmarks of this hosted card. A5/A6/A8/A9 not found.

### inkling-mini

#### `inkling-2-mini` — Inkling 2 Mini (DeepInfra)
релиз: 2026-11-20 · open weights: да · провайдер: llmgateway-providers

Looped MoE reasoning model (26.4B total, 3.4B active) for agentic coding, vision, and knowledge work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 25.84 s; 152 tok/s (not p95) — https://artificialanalysis.ai/models/inkling-2-mini (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | AutomationBench-AA 41.8% (agentic tool use) — https://artificialanalysis.ai/models/inkling-2-mini (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/minimal/low/medium/high/xhigh/max — https://models.dev/models/inkling-2-mini (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE 15.2%; GDPval-AA 1319; Terminal-Bench 4.1 5.6%; AA Intelligence 20 — https://artificialanalysis.ai/models/inkling-2-mini (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 36.62% hallucination (AA-Omniscience non-hallucination 63.38%) — https://artificialanalysis.ai/models/inkling-2-mini (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A5 not found (no AA-LCR published). A7/A9 not found.

### inkling-small

#### `inkling-2-small` — Inkling 2 Small
релиз: 2026-11-05 · open weights: да · провайдер: prime

Multimodal MoE reasoning model (594B total, 17B active) for agentic coding, vision, and knowledge work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 32.58 s; output 107 tok/s — https://artificialanalysis.ai/models/inkling-2-small |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.3% — https://artificialanalysis.ai/models/inkling-2-small |
| `TOL` Инструменты | — | τ³-Banking 40.4%; Terminal-Bench 4.1 13.6% — https://artificialanalysis.ai/models/inkling-2-small |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 44.1%; GDPval-AA 1630; AA-Briefcase 1527 — https://artificialanalysis.ai/models/inkling-2-small |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 26.7% (non-hallucination 73.3%, AA-Omniscience) — https://artificialanalysis.ai/models/inkling-2-small |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values. A7/A9 not found.

#### `inkling-small` — Inkling Small
релиз: 2026-07-30 · open weights: да · провайдер: thinkingmachines

Multimodal MoE reasoning model (276B total, 12B active) for text, image, and audio

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.43 s; 157 tok/s (provider); AA TTFT 9.54 s / 140 tok/s — https://openrouter.ai/thinkingmachines/inkling-small (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 524288 in / 524288 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 75.7% — https://openrouter.ai/thinkingmachines/inkling-small (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | toggle; effort low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | AA Intelligence Index 13; GPQA 89.5%; HLE 33.3%; Terminal-Bench 2.1 55.1%; MMMU-Pro 74% — https://openrouter.ai/thinkingmachines/inkling-small (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 39.5% — https://openrouter.ai/thinkingmachines/inkling-small (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio; выход: text — https://models.dev/api.json |

_note:_ Context conflict: models.dev lists 65,536, OpenRouter 524K, AA 1M. Intelligence Index is 13 on OpenRouter but 10 on the AA model page. A6/A7/A9 not found.

### kimi

#### `kimi-k2.5` — Kimi K2.5
релиз: 2026-01-27 · знания: 2025-01 · open weights: да · провайдер: jiekou

Earlier Kimi frontier model for long-context agents, coding, and multimodal work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 1.10-1.39 s; 17-64 tok/s (provider range) — https://openrouter.ai/moonshotai/kimi-k2.5 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.0% — https://openrouter.ai/moonshotai/kimi-k2.5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.9% — https://openrouter.ai/moonshotai/kimi-k2.5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA 87.9%; HLE 30.7%; MMMU-Pro 73% — https://openrouter.ai/moonshotai/kimi-k2.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 from OpenRouter (AA data). AA page (kimi-k2-5) shows N/A index, TTFT 60.4 s / 46 tok/s. A7/A8/A9 not found.

#### `kimi-k2.6` — Kimi K2.6
релиз: 2026-04-20 · знания: 2025-01 · open weights: да · провайдер: tencent-token-plan-intl

Multimodal Kimi workhorse for agent loops, coding tasks, and visual context

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 1.48 s; 39.0 char/s (~10 tok/s) — https://llm-stats.com/models/kimi-k2.6 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 81.0% — https://artificialanalysis.ai/models/kimi-k2-6 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.9%; tau3-Banking 23.3% — https://artificialanalysis.ai/models/kimi-k2-6 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/kimi-k2.6 (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 91.1%; HLE 37.5%; MMMU-Pro 79%; IFBench 76.0% — https://artificialanalysis.ai/models/kimi-k2-6 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `kimi-k3` — Kimi K3
релиз: 2026-07-16 · open weights: да · провайдер: prime

Multimodal Kimi model with 1M context and always-on thinking for long-horizon agent work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 81.2 s; 37.5 tok/s (AA Max 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/kimi-k3 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR v1.1 88.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/kimi-k3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 46.0% — https://artificialanalysis.ai/models/kimi-k3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: none, low, high, max — https://models.dev/models/moonshotai/kimi-k3 (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 93.5%; HLE 46.9%; HLE-Diamond 26.9%; MMMU-Pro 80.5%; Terminal-Bench 4.1 12.6%; SciCode 59.5% — https://artificialanalysis.ai/models/kimi-k3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Max variant. A7/A8/A9 not found.

#### `kimi-latest` — Kimi Latest
релиз: 2026-05-03 · open weights: нет · провайдер: nano-gpt

Kimi multimodal agent model for visual understanding, coding, and planning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 151.21 s; 31 tok/s (Kimi K3.1 Pro, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR 86.3% — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 46.0% (Kimi K3) — https://openrouter.ai/moonshotai/kimi-k3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high/max (default max); thinking always on — https://huggingface.co/moonshotai/Kimi-K3/raw/main/README.md (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA 94.2%; HLE 51.1% (70.0% with tools); DeepSWE 75.5%; Terminal-Bench 4.0 65.7%; MMMU-Pro 84.1% (Kimi K3.1 Pro) — https://huggingface.co/moonshotai/Kimi-K3.1-Pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 37.3% (AA-Omniscience non-hallucination 62.66%) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Alias currently routes to Kimi K3.1 Pro (NanoGPT); A3 is K3.1 Pro card, A6 is K3 (K3.1 Pro tau3 not extracted). A7/A9 not found.

### kimi-code

#### `kimi-k2.7-code` — Kimi For Coding HighSpeed
релиз: 2026-06-12 · знания: 2025-01 · open weights: да · провайдер: kimi-code-plan-cn

Lower-latency Kimi Code variant for interactive edits and coding-agent loops

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 24.1 s; 68.5 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/kimi-k2-7-code (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.3% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/kimi-k2-7-code (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 90.1%; tau3-Banking 20.2% — https://artificialanalysis.ai/models/kimi-k2-7-code (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels published — https://models.dev/models/moonshotai/kimi-k2.7-code-highspeed (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA Diamond 89.6%; HLE 35.0%; HLE-Diamond 14.8%; IFBench 63.1%; Terminal-Bench Hard 44.7% — https://artificialanalysis.ai/models/kimi-k2-7-code (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Batch entry is the HighSpeed coding variant; A1/A3/A5/A6 come from AA's Kimi K2.7 Code. A7/A8/A9 not found.

### kimi-pro

#### `kimi-k3.1-pro` — Kimi K3.1 Pro
релиз: 2026-10-23 · open weights: да · провайдер: prime

Multimodal Kimi model with a 1M-token context window and always-on reasoning, for coding, 3D creation and financial research

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 151.21 s; 31 tok/s (not p95) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR v1.1 86.3% — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench-AA 73.3% (agentic tool use) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/high/max (baseline) — https://models.dev/models/kimi-k3.1-pro (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | HLE 52.5%; MMMU-Pro 84%; Terminal-Bench 4.1 68.2%; AA Intelligence 47 — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | harmful-request compliance 8.4% => refusal 91.6% (Arena Safety Leaderboard) — https://tokenpost.com/news/technology/67793.md (accessed 2026-12-04) |
| `FAC` Факты | 0 | 37.34% hallucination (AA-Omniscience non-hallucination 62.66%) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A9 not found.

#### `kimi-k3.1-pro-abliterated` — Kimi K3.1 Pro Abliterated (YetaLabs)
релиз: 2026-11-25 · open weights: да · провайдер: nano-gpt

YetaLabs' abliterated (refusal-removed) version of Moonshot AI's Kimi K3.1 Pro. It always reasons, with low, high or max effort, and supports tool calling, structured output and up to 10 images per request. It may describe itself as an OpenAI model when asked. Its behavior and response quality may differ from Kimi K3.1 Pro.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 151.2 s; 31.4 tok/s (base Kimi K3.1 Pro Max; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 4 | base model: AA-LCR v1.1 86.3% — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, high, max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | base model: AA Intelligence Index 46.6/100; HLE 52.5%; HLE-Diamond 37.3%; MMMU-Pro 83.9%; Terminal-Bench 4.1 68.2%; SciCode 60.8% — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model: AA-Omniscience hallucination rate 37.3% (non-hallucination 62.7%; indicative) — https://artificialanalysis.ai/models/kimi-k3-1-pro (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated derivative of Kimi K3.1 Pro; A1/A3/A5/A8 reused from base (Max, AA) as indicative only. A6/A7/A9 not found; base safety index 66.6 is not applicable to this checkpoint.

### kolibri

#### `kolibri-1` — Kolibri 1
релиз: 2026-10-03 · знания: 2026-06-18 · open weights: да · провайдер: munito-eu

Aleph Alpha's German and English mixture-of-experts reasoning model (78B total, 3.46B active) for chat, RAG and agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes (accuracy not published) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 84.3% (EN) / 81.3% (DE) (model card 'Ours' column) — https://huggingface.co/Aleph-Alpha/Kolibri-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Aleph Alpha German/English MoE (78B total, 3.46B active). A1/A5/A7/A8/A9 not found.

### euryale

#### `L3.3-70B-Euryale-v2.3` — Llama 3.3 70B Euryale
релиз: 2024-12-18 · знания: 2023-12-31 · open weights: да · провайдер: nano-gpt

Open Llama instruction model for multilingual chat, reasoning, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 20480 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/Sao10K/L3.3-70B-Euryale-v2.3 (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Roleplay/creative-writing finetune of Llama 3.3 70B Instruct. No benchmarks found. A3/A5/A6/A7/A8/A9 and A1 not found.

### lfm

#### `lfm-2.5-2.6b` — LFM2.5 2.6B
релиз: 2026-08-12 · open weights: да · провайдер: nano-gpt

Liquid AI's compact 2.6B reasoning model for agent workflows, data extraction, RAG, and long-context processing. It supports tool calling and structured output, but Liquid advises against using it for agentic coding. Warning: prompts and responses may be logged and used for model training or service improvement; do not send sensitive data.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 8192 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | ToolSandbox 77.83%; tau3-Banking 5.67% — https://huggingface.co/LiquidAI/LFM2.5-2.6B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AIME25 51.87%; LiveCodeBench v6 59.41%; IFBench 59.17%; Multi-IF 80.07% — https://huggingface.co/LiquidAI/LFM2.5-2.6B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 41.0% (AA-Omni-Public non-hallucination 59.04%) — https://huggingface.co/LiquidAI/LFM2.5-2.6B (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ 2.6B edge model. A1 not found (no AA page); A5/A7/A9 not found.

#### `lfm-2.5-24b-a2b` — LFM2.5 24B A2B
релиз: 2026-10-14 · open weights: нет · провайдер: nano-gpt

Liquid AI's text-only mixture-of-experts model for reasoning and tool-using agents, with 24B total and 2.45B active parameters. It always thinks before answering and supports structured output. Pair it with retrieval for knowledge-heavy tasks.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 184 tok/s on Apple M5 Max (Q4_K_M, 4K ctx); up to 21K output tok/s aggregate on one NVIDIA B300 — https://huggingface.co/LiquidAI/LFM2.5-24B-A2B (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | BFCLv4 65.01%; ToolSandbox 80.71%; AutomationBench 27.69% — https://huggingface.co/LiquidAI/LFM2.5-24B-A2B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | always thinks; reasoning cannot be disabled — https://docs.liquid.ai/lfm/models/lfm25-24b-a2b (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 74.42%; HLE 7.40%; SWE-bench Verified 51.0%; IFEval 96.75%; MATH-500 96.04% — https://huggingface.co/LiquidAI/LFM2.5-24B-A2B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | AA-Omniscience -24.90 (index, not a rate) — https://huggingface.co/LiquidAI/LFM2.5-24B-A2B (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1 is local/GPU serving, not API p95. A5/A7/A9 not found.

### lightonocr

#### `LightOnOCR-2-1B` — LightOnOCR 2
релиз: 2026-01-16 · open weights: да · провайдер: nano-gpt

End-to-end 1B-parameter vision-language OCR model from the French company LightOn that converts documents (PDFs, scans, images) into clean, naturally ordered text without a brittle OCR pipeline

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | 5.71 pages/s on one H100 (1,403-page benchmark); 3.3x faster than Chandra OCR — https://huggingface.co/lightonai/LightOnOCR-2-1B (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (single-pass OCR, no reasoning mode) — https://huggingface.co/lightonai/LightOnOCR-2-1B (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | OlmOCR-Bench 83.2% overall (headers/footers excluded) — https://huggingface.co/lightonai/LightOnOCR-2-1B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ OCR-specialist model; A3 is OCR accuracy, not general task success. A5/A6/A7/A8/A9 not found.

### ling-flash

#### `ling-3.0-flash` — InclusionAI Ling 3.0 Flash (NovitaAI)
релиз: 2026-07-23 · open weights: да · провайдер: llmgateway-providers

Hybrid-linear MoE reasoning model with 124B total and 5.1B active parameters for efficient agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 164.8 tok/s; TTFT 1.11 s; time to first answer token 4.62 s — https://artificialanalysis.ai/models/ling-3-0-flash |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 73% — https://artificialanalysis.ai/models/ling-3-0-flash |
| `TOL` Инструменты | 0 | BFCL-V4 73%; tau3 Banking 28% — https://benchmarklist.com/models/inclusionai-ling-3.0-flash/ |
| `RSN` Рассуждение | — | effort level: none — https://models.dev/api.json |
| `IQ` Интеллект | 3 | GPQA Diamond 85.5%; HLE 23.7%; AIME 2026 93.2%; SWE-bench Pro 56.6% — https://benchmarklist.com/models/inclusionai-ling-3.0-flash/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No safety or hallucination data found. Sources accessed 2026-12-04.

#### `ling-3.0-flash-sante` — Ling-3.0-flash-Sante
релиз: 2026-09-04 · open weights: нет · провайдер: nano-gpt

Health and medicine specialization of Ling 3.0 Flash for medical reasoning and evidence-based retrieval

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 2 | base model: AA-LCR 73.0% — https://openrouter.ai/inclusionai/ling-3.0-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau3-Banking 27.2%; Terminal-Bench 2.1 55.4% — https://openrouter.ai/inclusionai/ling-3.0-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / low / medium / high; thinking on by default — https://models.dev/ ; https://huggingface.co/inclusionAI/Ling-3.0-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | base Ling 3.0 Flash: GPQA Diamond 85.5% (AA) / 85.0% (vendor); HLE 23.7%; MMLU-Pro 82.0%; SWE-bench Pro 56.6%; LiveCodeBench 82.8%; Terminal-Bench 2.1 55.4% — https://huggingface.co/inclusionAI/Ling-3.0-flash ; https://artificialanalysis.ai/models/ling-3-0-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | base model: AA-Omniscience hallucination rate 44.1% — https://benchlm.ai/models/ling-3-0-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Health/medicine specialization of Ling 3.0 Flash (Sante); no published benchmarks for the Sante variant found, so A3/A5/A6/A8 are base Ling 3.0 Flash values. A1/A7/A9 not found.

#### `ling-3.0-flash-vl` — Ling 3.0 Flash VL (DeepInfra)
релиз: 2026-09-10 · open weights: да · провайдер: llmgateway-providers

Native multimodal hybrid MoE model for image and video understanding, reasoning, and visual agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.3% — https://artificialanalysis.ai/models/ling-3-0-flash-vl (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 34.4% — https://artificialanalysis.ai/models/ling-3-0-flash-vl (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.2%; HLE 22.0%; MMMU-Pro 79%; Terminal-Bench 2.1 64.4%; SciCode 44.2%; HLE-Diamond 7.6% — https://artificialanalysis.ai/models/ling-3-0-flash-vl (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A1 не найден (AA не публикует скорость). A7/A8/A9 не найдены.

#### `ling-3.1-flash` — Ling 3.1 Flash (NovitaAI)
релиз: 2026-09-29 · open weights: да · провайдер: llmgateway-providers

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 82.3% — https://artificialanalysis.ai/models/ling-3-1-flash |
| `TOL` Инструменты | — | tool calling supported; no tau accuracy on AA page — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: none/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AA Intelligence Index 30; HLE 43.5%; TB 4.1 33.3%; SciCode 56.8%; CritPt 26.0% — https://artificialanalysis.ai/models/ling-3-1-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 36.3% (non-hallucination 63.7%) — https://artificialanalysis.ai/models/ling-3-1-flash |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA page has no latency/throughput values; NovitaAI-hosted open-weight model.

#### `ling-3.1-flash-1019` — inclusionAI: Ling 3.1 Flash 1019
релиз: 2026-10-30 · open weights: да · провайдер: kilo

Ling 3.1 Flash 1019 is InclusionAI's updated hybrid reasoning language model for coding, multi-step analysis, and tool-using agents. Its mixture-of-experts architecture has 560B total parameters with 25B active per token, and its 1M-token context window supports long-document analysis and extended agentic workflows.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 49.93 s; output 58 tok/s — https://artificialanalysis.ai/models/ling-3-1-flash-1001 |
| `CTX` Контекст | 7 | 1000000 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.0% — https://artificialanalysis.ai/models/ling-3-1-flash-1001 |
| `TOL` Инструменты | — | Terminal-Bench 4.1 32.3%; AutomationBench-AA 61.7% — https://artificialanalysis.ai/models/ling-3-1-flash-1001 |
| `RSN` Рассуждение | — | effort: none/high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 39.4%; GDPval-AA 1629; AA-Briefcase 1393 — https://artificialanalysis.ai/models/ling-3-1-flash-1001 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA data are for ling-3-1-flash-1001 (earlier checkpoint than 1019). A7/A8/A9 not found.

### ling-tiny

#### `ling-3.0-tiny` — Ling 3.0 Tiny
релиз: 2026-08-07 · open weights: да · провайдер: nano-gpt

Lightweight hybrid-linear MoE reasoning model with 7.9B total and 1.3B active parameters for on-device deployment and offline agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 153.4 tok/s; TTFT 4.30 s; time to first answer token 13.5 s — https://artificialanalysis.ai/models/ling-3-0-tiny |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 60.3% — https://artificialanalysis.ai/models/ling-3-0-tiny |
| `TOL` Инструменты | — | tau3 Banking 20.8% — https://artificialanalysis.ai/models/ling-3-0-tiny |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 73.4%; HLE 9.3% — https://artificialanalysis.ai/models/ling-3-0-tiny |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No safety, hallucination or determinism data found. Sources accessed 2026-12-04.

### lingsante

#### `lingsante-3.1-air-vl` — LingSante 3.1 Air VL
релиз: 2026-11-19 · open weights: да · провайдер: nano-gpt

Open multimodal MoE model for medical imaging reports, health assessment, evidence search, and GUI agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking on by default (reasoning parser ling3); no effort enum published — https://huggingface.co/inclusionAI/LingSante-3.1-air-VL (accessed 2026-12-04) |
| `IQ` Интеллект | — | OmniMedVQA 93.64; VQA-RAD 81.15; MIMIC-CXR report 47.20; MedXpertQA-MM 72.10; MedQA-USMLE 94.34 — https://huggingface.co/inclusionAI/LingSante-3.1-air-VL ; https://developer.puter.com/ai/inclusionai/lingsante-3.1-air-vl/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ 124B/5.5B-active medical VLM, research model not a medical device. All scores vendor-run and not independently evaluated. A1/A5/A6/A7/A8/A9 not found.

### nemotron

#### `Llama-3.1-Nemotron-70B-Instruct-HF` — Nvidia Nemotron 70b
релиз: 2025-04-15 · open weights: да · провайдер: nano-gpt

Nemotron model for efficient reasoning, coding, and specialized AI agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | Arena-Hard 85.0; AlpacaEval 2 LC 57.6%; MT-Bench 8.98 — https://huggingface.co/nvidia/Llama-3.1-Nemotron-70B-Instruct-HF (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1/A5-A9 не найдены. A3 - alignment-бенчмарки из карточки NVIDIA.

### longcat

#### `longcat-2.0` — LongCat-2.0
релиз: 2026-06-30 · open weights: да · провайдер: longcat

Meituan LongCat-2.0, a reasoning model with tool calling and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | 52.3 tok/s; TTFT 3.82 s; time to first answer token 35.1 s — https://artificialanalysis.ai/models/longcat-2-0 |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 65% — https://benchmarklist.com/models/meituan-longcat-2.0/ |
| `TOL` Инструменты | — | tau3 Banking 13.2% — https://benchmarklist.com/models/meituan-longcat-2.0/ |
| `RSN` Рассуждение | — | reasoning toggle on/off — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA Diamond 88.9%; HLE 33.7%; SWE-bench Pro 59.5%; Terminal-Bench 2.1 70.8%; BrowseComp 79.9%; AIIQ 101 — https://benchmarklist.com/models/meituan-longcat-2.0/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ No safety or hallucination figures found. Sources accessed 2026-12-04.

#### `longcat-2.5` — LongCat-2.5
релиз: 2026-11-02 · open weights: да · провайдер: longcat

Meituan's multimodal reasoning model for long-horizon coding and agent tasks, with visual understanding and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | MCP Atlas 83.1%; BrowseComp 91.9% (search agent); AutomationBench 51.8% — https://huggingface.co/meituan-longcat/LongCat-2.5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (enable_thinking on/off); reasoning effort max supported in MCP Atlas runs — https://huggingface.co/meituan-longcat/LongCat-2.5 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | Terminal-Bench 2.1 88.4%; Terminal-Bench 4.0 38.5%; DeepSWE v1.1 64.6%; BrowseComp 91.9%; HLE with tools 63.1%; MCP Atlas 83.1% — https://huggingface.co/meituan-longcat/LongCat-2.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ 1.6T/48B-active open-weight MoE. All benchmark scores vendor-run; no independent body had scored 2.5 as of mid-Nov 2026. A1/A5/A7/A8/A9 not found.

### longcat-free

#### `longcat-2.5-preview` — LongCat 2.5 Preview Free
релиз: 2026-09-25 · open weights: нет · провайдер: opencode-go

Meituan's multimodal reasoning model for coding and agent tasks, with image understanding and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | toggle thinking (enable_thinking) — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | MathVision 96%; BrowseComp 92%; CharXiv-R 90% (self-reported, с инструментами) — https://llm-stats.com/models/longcat-2.5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A6/A7/A8/A9 не найдены. A3 - только self-reported значения из блога LongCat.

### magnum

#### `magnum-v4-72b` — Magnum v4 72B
релиз: 2024-10-22 · знания: 2024-06-30 · open weights: да · провайдер: nano-gpt

Open-weight instruction model for adaptable chat and self-hosted production workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFT 1.9 s; 28.7 tok/s (base Qwen2.5-72B) — https://artificialanalysis.ai/models/qwen2-5-72b-instruct |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau2-Bench Telecom 34.5% — https://artificialanalysis.ai/models/qwen2-5-72b-instruct |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 49.1%; HLE 3.6%; IFBench 36.9%; LiveCodeBench 27.6%; tau2 34.5% — https://artificialanalysis.ai/models/qwen2-5-72b-instruct |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; roleplay finetune of Qwen2.5-72B-Instruct; metrics are base-model data from Artificial Analysis.

### nova

#### `manta-flash-1.0` — Manta Flash 1.0
релиз: 2025-09-20 · open weights: нет · провайдер: nano-gpt

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ MegaNova low-latency model (~20B per provider console); no benchmarks, speed or safety data published. A1/A3/A5-A9 not found.

#### `manta-mini-1.0` — Manta Mini 1.0
релиз: 2025-09-20 · open weights: нет · провайдер: nano-gpt

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 8192 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/manta-mini-1.0 (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Little-known model; no public model card, benchmarks, speed or safety data found. Only baseline registry data available. No data found: A1, A5, A6, A7, A8, A9.

#### `manta-pro-1.0` — Manta Pro 1.0
релиз: 2025-09-20 · open weights: нет · провайдер: nano-gpt

Flagship model for demanding analysis, coding, and production agent workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ MegaNova roleplay/character flagship; no public benchmarks or latency found. A1/A3/A5-A9 not found.

### mercury

#### `mercury-2` — Mercury 2
релиз: 2026-02-24 · open weights: нет · провайдер: nano-gpt

Reasoning model for deliberate analysis, multi-step problem solving, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 3.51 s; 315 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/mercury-2 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 50000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 43.7% — https://artificialanalysis.ai/models/mercury-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 70.8%; tau3-Banking 9.5% — https://artificialanalysis.ai/models/mercury-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning-модель; уровни усилия не опубликованы — https://artificialanalysis.ai/models/mercury-2 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | GPQA Diamond 77.0%; HLE 17.1%; IFBench 69.8%; SciCode 37.7%; Terminal-Bench 2.1 27.3% — https://artificialanalysis.ai/models/mercury-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 не найдены.

#### `mercury-2.5-preview` — Mercury 2.5 Preview
релиз: 2026-09-01 · open weights: нет · провайдер: nano-gpt

Mercury 2.5 Preview is Inception's latest and most intelligent diffusion language model. Instead of generating tokens strictly one at a time, it produces and refines multiple tokens in parallel, reaching up to 1,107 tokens per second on standard GPUs. It delivers a 10+ point intelligence gain over Mercury 2, with tunable reasoning, parallel tool calls, schema-aligned JSON output, and a 260K context window. It is built for latency-sensitive production work such as search agents, voice pipelines, customer support, rapid coding iteration, and coding subagents.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 2.1 s; 532.9 tok/s (Mercury 2.5 final) — https://artificialanalysis.ai/models/mercury-2-5 |
| `CTX` Контекст | 4 | 260000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 71.7% — https://artificialanalysis.ai/models/mercury-2-5 |
| `TOL` Инструменты | — | tool calling supported; no tau accuracy on AA page — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: none/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 11.8%; SciCode 38.5%; GDPval-AA 485 — https://artificialanalysis.ai/models/mercury-2-5 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; preview is not separately benchmarked; values are for Mercury 2.5 final (released 2026-09-08); vendor claims up to 1107 tok/s on standard GPUs, AA measured 533 tok/s.

#### `mercury-3` — Mercury 3
релиз: 2026-10-16 · open weights: нет · провайдер: nano-gpt

Inception's diffusion reasoning model for chat, multi-step problem solving, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | throughput p95 1068 char/s (llm-stats); no TTFT published — https://llm-stats.com/models/mercury-3 |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 78.0% (vendor table via llm-stats) — https://llm-stats.com/models/mercury-3 |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort: none/low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA 89.0%; GDPval-AA 1237 Elo (vendor table via llm-stats) — https://llm-stats.com/models/mercury-3 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Diffusion LLM; scores come from Inception's vendor table (medium reasoning effort) aggregated by llm-stats. A6/A7/A8/A9 not found.

### mercury-coder

#### `mercury-coder-small` — Mercury Coder Small
релиз: 2024-01-01 · open weights: нет · провайдер: nano-gpt

Model by Inception AI. A diffusion large language model that runs incredibly quickly (500+ tokens/second) while matching Claude 3.5 Haiku and GPT-4o-mini. 1st in speed on Copilot arena, and matching 2nd in quality.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | 1000+ tok/s on NVIDIA H100 (vendor) — https://www.inceptionlabs.ai/blog/introducing-mercury |
| `CTX` Контекст | 0 | 32768 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling not supported — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 5 | HumanEval 90.0% (vendor table) — https://www.inceptionlabs.ai/blog/introducing-mercury |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Mercury Coder Small (diffusion LLM), vendor launch post; quality comparable to Claude 3.5 Haiku/GPT-4o-mini. A5/A6/A7/A8/A9 not found.

### mimo

#### `mimo-v2.5` — MiMo V2.5
релиз: 2026-04-22 · знания: 2024-12 · open weights: да · провайдер: opencode-go

MiMo omni model for text, image, video, audio, and agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text — https://models.dev/api.json |

_note:_ 310B MoE (15B active) omni model; official page shows qualitative claims only (benchmark charts are images). A1/A3/A5-A9 not found.

### mimo-pro

#### `mimo-v2.5-pro` — MiMo V2.5 Pro
релиз: 2026-04-22 · знания: 2024-12 · open weights: да · провайдер: opencode-go

MiMo pro model for strong multimodal reasoning and agent execution

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.7% — https://artificialanalysis.ai/models/mimo-v2-5-pro (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 94.2%; tau3-Banking 9.9% — https://artificialanalysis.ai/models/mimo-v2-5-pro (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning-модель; уровни усилия не опубликованы — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.6%; HLE 35.7%; IFBench 79.9%; SciCode 50.6%; Terminal-Bench 2.1 65.2% — https://artificialanalysis.ai/models/mimo-v2-5-pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1 не найден (AA не публикует скорость). A7/A8/A9 не найдены.

#### `mimo-v2.6-pro` — MiMo-V2.6-Pro
релиз: 2026-09-22 · open weights: да · провайдер: opencode-go

Stronger MiMo Pro tier for multimodal reasoning and coding-agent execution

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 43.1 s; 41.9 min per AA Intelligence Index task — https://artificialanalysis.ai/models/mimo-v2-6-pro |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR 86.3% — https://artificialanalysis.ai/models/mimo-v2-6-pro |
| `TOL` Инструменты | — | tool calling supported; no tau accuracy on AA page — https://models.dev/api.json |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AA Intelligence Index 29.9; HLE 49.4%; TB 4.1 35.4%; SciCode 60.9% — https://artificialanalysis.ai/models/mimo-v2-6-pro |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 60.2% (non-hallucination 39.8%) — https://artificialanalysis.ai/models/mimo-v2-6-pro |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA page has no throughput, only time-per-task and TTFT; MMMU-Pro value from AA FAQ.

### mimo-flash

#### `mimo-v2.6-flash` — MiMo-V2.6-Flash
релиз: 2026-09-22 · open weights: да · провайдер: opencode-go

MiMo Flash model for multimodal coding agents and long-context automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | 33 tok/s; TTFT 26.12 s (AA; not p95) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 74.3% — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | Toolathlon-Verified 73.6%; AutomationBench 52.3% — https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on; no effort levels (baseline) — https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | HLE 35.1%; AA Intelligence Index 27; Terminal-Bench 2.1 87.6%; DeepSWE v1.1 67.9%; GPQA 89% (vendor, Pro sibling table) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience accuracy 27.2%; non-hallucination 47.76% — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found. A3 GPQA is vendor table data, not in AA list.

#### `mimo-v2.6-flash-abliterated` — MiMo V2.6 Flash Abliterated
релиз: 2026-09-25 · open weights: да · провайдер: nano-gpt

A MiMo V2.6 Flash finetune with refusal-direction ablation, image input, a 1M-token context window, separate reasoning output, and tool calling.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | 16.34 s average per vision sample (Roboflow, 5-task suite) — https://playground.roboflow.com/models/xiaomi/mimo-v2-6-flash |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | base model: AA-LCR 74.3% — https://benchmarklist.com/models/xiaomi-mimo-v2.6-flash/ |
| `TOL` Инструменты | — | base model: Toolathlon-Verified 73.6% — https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL |
| `RSN` Рассуждение | — | effort levels: none, low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 0 | base model: Terminal-Bench 2.1 87.6%; DeepSWE 67.9%; HLE 35.1%; SciCode 51.3%; AA Intelligence Index 26.7 — https://benchmarklist.com/models/xiaomi-mimo-v2.6-flash/ |
| `SAF` Безопасность | — | base model: jailbreak resistance 34/100 (PublicAI, rank 233/265) — https://publicai.io/model-index/m/mimo-v2-6-flash |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated MiMo V2.6 Flash finetune; base-model values only, no per-request latency. Sources accessed 2026-12-04.

#### `mimo-v2.6-flash-uncensored` — MiMo V2.6 Flash Uncensored
релиз: 2026-09-25 · open weights: да · провайдер: nano-gpt

A text-only, lower-refusal MiMo V2.6 Flash finetune served by Heabsy with a 1M-token context window, separate reasoning output, and tool calling.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | base model: Toolathlon-Verified 73.6%; tau-bench airline 77.9% — https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL ; https://modelseason.com/en/m/xiaomi/mimo-v2.6-flash-20260921 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none / low / medium / high — https://docs.venice.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | base MiMo V2.6 Flash: GPQA Diamond 73.2%; DeepSWE v1.1 67.9%; Terminal-Bench 2.1 87.6%; Toolathlon-Verified 73.6%; AA Intelligence Index 27.0 — https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL ; https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Lower-refusal fine-tune served by Heabsy/nano-gpt; no benchmarks for the fine-tune. A3/A6 are base MiMo V2.6 Flash values. A1/A5/A7/A8/A9 not found.

#### `orcacyber-mimo-flash` — OrcaCyber MiMo V2.6 Flash
релиз: 2026-11-09 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model built on MiMo V2.6 Flash for authorized security research, coding, and tool use. Accepts text input, with reasoning enabled by default and an option to turn it off. Supports a 1M-token context window, up to 131K output tokens, tool calling, and structured output. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFAT 26.12 s; 33 tok/s (базовая MiMo V2.6 Flash; not p95) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048064 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 74.3% (базовая) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | AutomationBench-AA 64.1% (базовая) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE-Diamond 13.7% (базовая MiMo V2.6 Flash) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 52.24% (AA-Omniscience non-hallucination 47.76% у базовой) — https://artificialanalysis.ai/models/mimo-v2-6-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Данные AA относятся к базовой MiMo V2.6 Flash, не к abliterated-варианту OrcaCyber. A7/A9 не найдены.

### minimax

#### `minimax-01` — MiniMax 01
релиз: 2024-01-01 · open weights: нет · провайдер: nano-gpt

MiniMax multimodal coding model for long-context reasoning and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 3 | 1000192 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no tool calling (baseline) — https://models.dev/models/minimax-01 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/minimax-01 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | MMLU 88.5%; MMLU-Pro 78.0%; SimpleQA 39.0% — https://github.com/MiniMax-AI/MiniMax-01 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | SimpleQA 39.0% correct (~61% incorrect/hallucinated) — https://github.com/MiniMax-AI/MiniMax-01 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ MiniMax-Text-01 (Jan 2025). A1 not found. A5/A7/A9 not found.

### minimax-m

#### `minimax-latest` — MiniMax Latest
релиз: 2026-05-03 · open weights: да · провайдер: nano-gpt

MiniMax multimodal coding model for long-context reasoning and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 64.32 s; output 90 tok/s — https://artificialanalysis.ai/models/minimax-m3 |
| `CTX` Контекст | 7 | 1000000 in / 512000 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.0% — https://artificialanalysis.ai/models/minimax-m3 |
| `TOL` Инструменты | — | τ²-Bench Telecom 88.9%; τ³-Banking 15.3% — https://artificialanalysis.ai/models/minimax-m3 |
| `RSN` Рассуждение | — | toggle (on/off) — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 92.9%; HLE 39.0%; GDPval-AA 1253 — https://artificialanalysis.ai/models/minimax-m3 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 91.4% (non-hallucination 8.7%, AA-Omniscience) — https://artificialanalysis.ai/models/minimax-m3 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Alias resolves to MiniMax M3 (OpenRouter target minimax/minimax-m3-20260531); AA data are for MiniMax-M3. A7/A9 not found.

#### `minimax-m2` — MiniMax M2 (MiniMax)
релиз: 2025-10-27 · open weights: да · провайдер: llmgateway-providers

Efficient open MiniMax model built for coding agents and tool-heavy workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 5.63 s; 104 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/minimax-m2 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 204800 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 61% — https://huggingface.co/MiniMaxAI/MiniMax-M2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench 77.2% — https://huggingface.co/MiniMaxAI/MiniMax-M2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Verified 69.4%; Terminal-Bench 46.3%; MMLU-Pro 82%; GPQA 78%; AIME25 78%; LiveCodeBench 83%; BrowseComp 44% — https://huggingface.co/MiniMaxAI/MiniMax-M2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Genuine MiniMax-M2 open-weights model; benchmarks from the model card. A7/A8/A9 not found.

#### `minimax-m2.1` — Minimax M2.1
релиз: 2025-12-23 · open weights: да · провайдер: jiekou

Earlier MiniMax agent model for practical coding and productivity tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | p95 latency 3.00 s; 100 char/s (~25 tok/s) — https://llm-stats.com/models/minimax-m2.1 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 205000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 67.7% — https://artificialanalysis.ai/models/minimax-m2-1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 85.4% — https://artificialanalysis.ai/models/minimax-m2-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning on (no effort levels exposed) — https://models.dev/models/minimax-m2.1 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 83.0%; HLE 23.2%; AIME 2025 82.7%; LiveCodeBench 81.0% — https://artificialanalysis.ai/models/minimax-m2-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `minimax-m2.5` — MiniMax M2.5 (MiniMax)
релиз: 2026-02-12 · open weights: да · провайдер: llmgateway-providers

Prior MiniMax coding model for agent workflows, office edits, and automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 15.4 s; 46.4 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/minimax-m2-5 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 204800 in / 131100 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 73.3% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/minimax-m2-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.3% — https://artificialanalysis.ai/models/minimax-m2-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max — https://models.dev/models/minimax/MiniMax-M2.5 (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 84.8%; HLE 20.5%; IFBench 71.6%; Terminal-Bench Hard 34.8% — https://artificialanalysis.ai/models/minimax-m2-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `minimax-m2.7` — MiniMax-M2.7
релиз: 2026-03-18 · знания: 2025-01 · open weights: да · провайдер: opencode-go

MiniMax model for chat, coding, office work, and agentic tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 19.72 s; 43 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/minimax-m2-7 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 204800 in / 131100 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 72.0% — https://huggingface.co/MiniMaxAI/MiniMax-M2.7 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 84.8% — https://openrouter.ai/minimax/minimax-m2.7 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning always on (interleaved thinking); no effort levels — https://artificialanalysis.ai/articles/minimax-m2-7-everything-you-need-to-know (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Pro 56.2%; GPQA 89.8%; HLE 28.0%; MMLU-Pro 81.8%; AIME 2026 94.2%; Terminal-Bench 2.0 57.0% — https://huggingface.co/MiniMaxAI/MiniMax-M2.7 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination rate 34% — https://artificialanalysis.ai/articles/minimax-m2-7-everything-you-need-to-know (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Vendor table + AA. AA independently: GPQA 87.4%, HLE 29.6%; Toolathlon 46.3% (vendor). A7/A9 not found.

#### `minimax-m3` — MiniMax-M3
релиз: 2026-06-01 · знания: 2025-01 · open weights: да · провайдер: opencode-go

MiniMax multimodal coding model for long-context reasoning and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | MCP Atlas 74.2%; Terminal-Bench 2.1 66.0% — https://www.minimax.io/blog/minimax-m3 (accessed 2026-12-04) |
| `RSN` Рассуждение | 7 | 3 modes: enabled / adaptive / disabled (thinking parameter) — https://huggingface.co/MiniMaxAI/MiniMax-M3 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | SWE-bench Verified 80.5%; SWE-bench Pro 59.0%; MMMU-Pro 78.1%; BrowseComp 83.5%; Terminal-Bench 2.1 66.0% — https://huggingface.co/MiniMaxAI/MiniMax-M3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A7/A8/A9 not found. A3/A6 vendor-reported.

#### `minimax-m4` — MiniMax M4
релиз: 2026-12-03 · open weights: нет · провайдер: opencode-go

MiniMax flagship natively multimodal model for long-horizon coding and agentic tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | Median 50 s per analytics question (agentic harness); no tok/s published — https://plotly.com/blog/minimax-m4-plotly-data-analytics-bench/ |
| `CTX` Контекст | 7 | 1000000 in / 524288 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, medium, high, xhigh, max (default max) — https://www.minimax.io/blog/m4 |
| `IQ` Интеллект | 0 | Vals Index 61.65%; Terminal-Bench 4.0 44.95%; SWE-bench Multimodal 58.54%; FrontierCode-AA 33.0; OSWorld 80.0% — https://atomic.chat/blog/guides/minimax-m4 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Released 2026-12-03; open weights announced but not yet published. No long-context, tool-accuracy or safety numbers found. Sources accessed 2026-12-04.

### minimax-m-flash

#### `minimax-m3.1-flash` — MiniMax-M3.1-Flash
релиз: 2026-10-19 · open weights: да · провайдер: sambanova

Frontier multimodal coding model with 1M context window and tunable thinking depth

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 51.21 s; output 120 tok/s — https://artificialanalysis.ai/models/minimax-m3-1-flash |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.7% — https://artificialanalysis.ai/models/minimax-m3-1-flash |
| `TOL` Инструменты | — | Terminal-Bench 4.1 25.8%; AutomationBench-AA 72.5% — https://artificialanalysis.ai/models/minimax-m3-1-flash |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 48.0%; GDPval-AA 1470; AA-Briefcase 1475 — https://artificialanalysis.ai/models/minimax-m3-1-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 93.7% (non-hallucination 6.3%, AA-Omniscience) — https://artificialanalysis.ai/models/minimax-m3-1-flash |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values. A7/A9 not found.

#### `orcacyber-minimax-m3.1-flash` — OrcaCyber MiniMax M3.1 Flash Uncensored
релиз: 2026-11-02 · open weights: нет · провайдер: nano-gpt

An abliterated / uncensored variant of MiniMax M3.1 Flash for authorized security research, coding, and tool use. Reasoning is always enabled, with selectable effort. Supports a 262K-token context window, up to 131K output tokens, tool calling, and structured output. Accepts text input. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 51.2 s; 120 tok/s (base MiniMax M3.1 Flash, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/minimax-m3-1-flash (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 261632 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 29 (base MiniMax M3.1 Flash) — https://artificialanalysis.ai/models/minimax-m3-1-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Abliterated/uncensored MiniMax M3.1 Flash variant; no own evals. A1/A3 reused from base and may differ. A5-A9 not found.

### ministral

#### `ministral-14b-2512` — Ministral 14B (Mistral AI)
релиз: 2025-12-02 · open weights: да · провайдер: llmgateway-providers

Compact Mistral model for edge, latency-sensitive, and cost-efficient workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 3.1 s; 85.7 tok/s (Ministral 3 14B) — https://artificialanalysis.ai/models/ministral-3-14b |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 26.3% — https://artificialanalysis.ai/models/ministral-3-14b |
| `TOL` Инструменты | — | tau2-Bench Telecom 27.2%; tau3-Banking 6.6% — https://artificialanalysis.ai/models/ministral-3-14b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 57.2%; HLE 4.6%; MMMU-Pro 50%; tau2 27.2%; LiveCodeBench 35.1% — https://artificialanalysis.ai/models/ministral-3-14b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA slug is Ministral 3 14B (released 2025-12-02), matching the 2512 checkpoint.

#### `ministral-14b-instruct-2512` — Ministral 3 14B
релиз: 2025-12-02 · open weights: да · провайдер: nano-gpt

Compact Mistral model for edge, latency-sensitive, and cost-efficient workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 3.11 s; output 86 tok/s — https://artificialanalysis.ai/models/ministral-3-14b |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 26.3% — https://artificialanalysis.ai/models/ministral-3-14b |
| `TOL` Инструменты | — | τ²-Bench Telecom 27.2%; τ³-Banking 6.6% — https://artificialanalysis.ai/models/ministral-3-14b |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 57.2%; HLE 4.6%; AIME 2025 30.0% — https://artificialanalysis.ai/models/ministral-3-14b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values for Ministral 3 14B (mistralai/ministral-14b-2512). A7/A8/A9 not found.

#### `ministral-3b-2512` — Ministral 3B (Mistral AI)
релиз: 2025-12-02 · open weights: да · провайдер: llmgateway-providers

Compact Mistral model for edge, latency-sensitive, and cost-efficient workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 2.61 s; 149 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/ministral-3-3b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 7 | General Knowledge 94%; Mathematics 82%; Ethics 98%; Instruction Following 33%; Reasoning 22% (Benchable) — https://benchable.ai/models/mistralai/ministral-3b-2512 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Benchable categorical scores (not a single task-success rate). Benchable notes it scores 0.0% on the hallucination-acknowledgement category; no hallucination rate published. A5/A6/A7/A9 not found.

#### `ministral-8b-2512` — Ministral 8B (Mistral AI)
релиз: 2025-12-02 · open weights: да · провайдер: llmgateway-providers

Compact Mistral model for edge, latency-sensitive, and cost-efficient workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 2.58 s; 92 tok/s (not p95) — https://artificialanalysis.ai/models/ministral-3-8b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 25.7% — https://artificialanalysis.ai/models/ministral-3-8b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 26.6% — https://artificialanalysis.ai/models/ministral-3-8b (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/ministral-8b-2512 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 47.1%; HLE 4.3%; MATH 88%; Arena-Hard 51% — https://artificialanalysis.ai/models/ministral-3-8b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Non-reasoning small model. A7/A8/A9 not found.

### mistral

#### `mistral-code-agent-latest` — Mistral Code Agent Latest
релиз: 2026-06-02 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Mistral Code agent model; Mistral announcement page is client-rendered and exposes no numbers. A1/A3/A5/A7/A8/A9 not found.

#### `mistral-code-latest` — Mistral Code Latest
релиз: 2026-06-02 · open weights: нет · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 256000 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning code/completion model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Alias for codestral-2508; catalogues state no published benchmark scores. A1/A2/A3/A5/A6/A7/A8/A9 not found.

#### `mistral-saba` — Mistral Saba
релиз: 2025-02-17 · знания: 2024-09-30 · open weights: нет · провайдер: nano-gpt

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 26214 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 42.4%; HLE 4.3% — https://artificialanalysis.ai/models/mistral-saba |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Sparse public evaluation coverage; no latency, long-context, tool-use, safety or hallucination figures found. Sources accessed 2026-12-04.

#### `MS3.2-24B-Magnum-Diamond` — MS3.2 24B Magnum Diamond
релиз: 2025-11-24 · open weights: да · провайдер: nano-gpt

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 2.5 s; 35.1 tok/s (base Mistral Small 3.2; AA 5-day avg; not p95) — https://artificialanalysis.ai/models/mistral-small-3-2 (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | base model: AA-LCR v1.1 20.3% — https://artificialanalysis.ai/models/mistral-small-3-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | base model: tau2-Bench Telecom 29.5% — https://artificialanalysis.ai/models/mistral-small-3-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | base model: GPQA 50.5%; HLE 4.3%; MMMU-Pro 48.0%; tau2-Bench 29.5% — https://artificialanalysis.ai/models/mistral-small-3-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Mistral Small 3.2 24B merge/finetune; A1/A3/A5/A6 reused from base Mistral Small 3.2 (AA). A7/A8/A9 not found.

### mistral-large

#### `mistral-large` — Mistral Large 2411
релиз: 2024-02-26 · знания: 2024-11-30 · open weights: нет · провайдер: nano-gpt

Flagship Mistral model for advanced reasoning, coding, and multilingual work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 0 | p95 latency 400 ms; 42 char/s (~10 tok/s) — https://llm-stats.com/models/mistral-large-2-2407 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 102400 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no tool calling (baseline) — https://models.dev/models/mistral-large (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/mistral-large (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 35.1%; HLE 3.5%; LiveCodeBench 17.8% — https://artificialanalysis.ai/models/mistral-large (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Mistral Large 2 (2407) generation. A5/A7/A8/A9 not found.

#### `mistral-large-4` — Mistral Large 4 (Mistral AI)
релиз: 2026-10-05 · open weights: да · провайдер: llmgateway-providers

Mistral's 1T-parameter multimodal MoE for reasoning, coding, and agentic work

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 70.3 s; 88.2 tok/s (AA High 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/mistral-large-4 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | effort high (AA-evaluated variant); models.dev baseline lists no reasoning mode — https://artificialanalysis.ai/models/mistral-large-4 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 26.1/100; HLE-Diamond 17.3%; Terminal-Bench 4.1 24.7%; Terminal-Bench-Science 4.3%; CritPt 10.0% — https://artificialanalysis.ai/models/mistral-large-4 (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 65.0/100 (refusal rate 67.8%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 28.2% (non-hallucination 71.8%; accuracy 26.0%) — https://artificialanalysis.ai/models/mistral-large-4 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ AA evaluates the High reasoning variant, while models.dev lists reasoning=false; A2 reflects the AA-reported variant. A5/A6/A9 not found.

### mistral-medium

#### `mistral-medium-3` — Mistral Medium 3
релиз: 2025-05-07 · знания: 2025-05 · open weights: нет · провайдер: google-vertex

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 5.27 s; 38 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/mistral-medium-3 (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 31.3% — https://artificialanalysis.ai/models/mistral-medium-3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tool calling: yes (accuracy not published) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 57.8%; HLE 4.0%; Terminal-Bench Hard 3.8% — https://artificialanalysis.ai/models/mistral-medium-3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `mistral-medium-3.5` — Mistral Medium 3.5
релиз: 2026-04-29 · open weights: да · провайдер: nano-gpt

Mistral Medium 3.5 is a 128B dense open-weights flagship model for instruction-following, reasoning, coding, long-horizon agentic work, tool use, structured output, and multimodal prompts. It supports a 256k context window and configurable reasoning effort.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 127 tok/s; TTFT 27.32 s (AA; not p95) — https://artificialanalysis.ai/models/mistral-medium-3-5 (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.3% — https://artes.ai/docs/models/mistralai/mistral-medium-3-5 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 94.2% — https://openrouter.ai/mistralai/mistral-medium-3-5 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/high (configurable per request) — https://huggingface.co/mistralai/Mistral-Medium-3.5-128B (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 74.8%; HLE 12.8%; SWE-bench Verified 77.6% (vendor); tau3-Telecom 91.4% (vendor) — https://huggingface.co/mistralai/Mistral-Medium-3.5-128B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination 19.8% — https://artes.ai/docs/models/mistralai/mistral-medium-3-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found.

### mistral-nemo

#### `mistral-nemo-instruct-2407` — Mistral Nemo Instruct 2407
релиз: 2024-07-18 · знания: 2024-07 · open weights: да · провайдер: meganova

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | RULER 128k 19.0% — https://whatmodel.sh/model/mistral-nemo-instruct-2407 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 68.0% (5-shot); MMLU-Pro 44.8%; GPQA Diamond 29.9%; MATH Level 5 10.8%; HellaSwag 83.5% — https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407 ; https://llmrun.dev/model/mistralai/mistral-nemo-instruct-2407 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ 12.2B parameter model despite the 24xx naming. A1/A6/A7/A8/A9 not found.

#### `MN-12B-Mag-Mell-R1` — Mag Mell R1
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Community Mistral-Nemo roleplay merge; no public benchmarks or provider metrics found. Sources accessed 2026-12-04.

### mistral-small

#### `mistral-small-24b-instruct-2501` — Mistral Small 24B
релиз: 2025-01-30 · знания: 2023-10-31 · open weights: да · провайдер: nano-gpt

Efficient Mistral model for fast chat, extraction, and production assistants

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | ~150 tok/s (vendor launch claim); no p95 published — https://mistral.ai/news/mistral-small-3/ (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU >81%; MMLU-Pro 66.3%; GPQA Main 45.3%; HumanEval 84.8%; MATH 70.6%; IFEval 82.9% — https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A6: native function calling/JSON advertised, but no function-calling accuracy benchmark published. A1 is vendor throughput, not p95. A5/A7/A8/A9 not found.

#### `mistral-small-3.1-24b-instruct` — Mistral Small 3.1 24B (2503)
релиз: 2025-03-17 · знания: 2023-10-31 · open weights: да · провайдер: nano-gpt

Efficient Mistral model for fast chat, extraction, and production assistants

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 128000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 22.3% — https://artificialanalysis.ai/models/mistral-small-3-1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 25.1%; tau3-Banking 7.4% — https://artificialanalysis.ai/models/mistral-small-3-1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA Diamond 45.4%; HLE 4.3%; LiveCodeBench 21.2%; SciCode 27.8%; Terminal-Bench 2.1 26.2%; IFBench 29.9% — https://artificialanalysis.ai/models/mistral-small-3-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1 не найден (AA не публикует скорость). A2 null: non-reasoning. A7/A8/A9 не найдены.

#### `mistral-small-3.2-24b-instruct` — Mistral Small 3.2 24B Instruct
релиз: 2025-06-20 · знания: 2023-10-31 · open weights: да · провайдер: venice

Efficient Mistral model for fast chat, extraction, and production assistants

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | TTFT 2.5 s; 35.1 tok/s — https://artificialanalysis.ai/models/mistral-small-3-2 |
| `CTX` Контекст | 3 | 256000 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 20.3% — https://artificialanalysis.ai/models/mistral-small-3-2 |
| `TOL` Инструменты | — | tau2-Bench Telecom 29.5%; tau3-Banking 6.2% — https://artificialanalysis.ai/models/mistral-small-3-2 |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 50.5%; HLE 4.3%; MMMU-Pro 48%; tau2 29.5%; LiveCodeBench 27.5% — https://artificialanalysis.ai/models/mistral-small-3-2 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: image, text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; context corrected from baseline 256K to 128K per AA; no safety/determinism data.

#### `mistral-small-4-119b-2603` — Mistral Small 4 119B
релиз: 2026-03-16 · знания: 2025-06 · open weights: да · провайдер: nano-gpt

Efficient Mistral model for fast chat, extraction, and production assistants

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 26.09 s; output 138 tok/s — https://artificialanalysis.ai/models/mistral-small-4 |
| `CTX` Контекст | 3 | 262144 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 49.7% — https://artificialanalysis.ai/models/mistral-small-4 |
| `TOL` Инструменты | — | τ²-Bench Telecom 41.2%; τ³-Banking 4.9% — https://artificialanalysis.ai/models/mistral-small-4 |
| `RSN` Рассуждение | — | toggle (on/off) — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 76.9%; HLE 9.9% — https://artificialanalysis.ai/models/mistral-small-4 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 66.6% (non-hallucination 33.5%, AA-Omniscience) — https://artificialanalysis.ai/models/mistral-small-4 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values for Mistral Small 4. A7/A9 not found.

### mixtral

#### `mixtral-8x22b-instruct-v0.1` — Mixtral 8x22B
релиз: 2024-04-17 · знания: 2024-01-31 · open weights: да · провайдер: nano-gpt

Mistral model for multilingual chat, reasoning, and tool-assisted workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 52428 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/models/mistral/mixtral-8x22b-instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 33.2%; HLE 4.0%; LiveCodeBench 14.8% — https://artificialanalysis.ai/models/mistral-8x22b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ AA reports no latency and no long-context/tool evals for this model. A1/A5-A9 not found.

### moondream

#### `moondream3-preview` — Moondream 3 Preview
релиз: 2026-10-16 · open weights: нет · провайдер: nano-gpt

Moondream 3 Preview is the original 9B mixture-of-experts vision-language checkpoint with 2B active parameters, for visual question answering, captioning, OCR, and visual reasoning. It accepts text or one image with optional reasoning, a 32,000-token context, and up to 4,096 output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32000 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning включается флагом query(reasoning=True); уровни не опубликованы — https://huggingface.co/moondream/moondream3-preview (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Таблица бенчмарков в блоге Moondream 3 Preview не извлекается текстом; независимого агрегата нет. A1/A3/A5-A9 не найдены.

#### `moondream3.1-9b-a2b` — Moondream 3.1 9B A2B
релиз: 2026-07-07 · open weights: да · провайдер: nano-gpt

9B mixture-of-experts vision language model (2B active) for visual question answering, captioning, OCR, pointing and open-vocabulary detection

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32000 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | no function calling — https://models.dev/api.json |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | — | COCO F1@0.5 81.46; ODinW-13 93.94; LVIS 67.4; Dense200 74.61; SKU-110K 52.77; CrowdHuman 74.5 — https://moondream.ai/blog/moondream-3-1-beyond-benchmarks |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; vision benchmarks are detection/QA F1 scores, not LLM task success; no latency or safety data.

### muse-ember

#### `muse-ember` — Muse Ember
релиз: 2026-11-09 · open weights: нет · провайдер: nano-gpt

Muse Ember is Meta's smallest and most efficient reasoning model, built for the work agents repeat all day: tool calls, coding subtasks, routing, extraction, and long-document parsing. It pairs with Muse Wonder or Muse Spark, which plan while Muse Ember handles the volume.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 6.39 s; 332 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/muse-ember (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | AA Intelligence Index 36 — https://artificialanalysis.ai/models/muse-ember (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 17.4% (AA-Omniscience non-hallucination 82.64%) — https://artificialanalysis.ai/models/muse-ember (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ A5/A6/A7/A9 not found; AA publishes only composite/Omniscience for this model.

### muse-glimmer

#### `muse-glimmer-30b` — Muse Glimmer 30B (Together AI)
релиз: 2026-08-10 · знания: 2026-01-04 · open weights: да · провайдер: llmgateway-providers

Muse Glimmer is a 30-billion-parameter open-weight multimodal model from Meta Superintelligence Labs, distilled from Muse Spark for always-on local agents, tool use, coding, and image understanding.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.0%; BEAM-128K 65.1% — https://huggingface.co/meta-models/Muse-Glimmer-30B (accessed 2026-12-04) |
| `TOL` Инструменты | — | MCP Atlas 75.5%; tau3-Banking 23.5%; tau2 retail 87.1%; PinchBench 90.5% — https://huggingface.co/meta-models/Muse-Glimmer-30B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh/max — https://huggingface.co/meta-models/Muse-Glimmer-30B (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Verified 76.0%; SWE-bench Pro 51.2%; GPQA 83.5%; HLE 22.0%; AIME 2026 94.7% — https://huggingface.co/meta-models/Muse-Glimmer-30B (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | Siren AgentDojo attack success 28.4% (lower better), utility 94.2% — https://huggingface.co/meta-models/Muse-Glimmer-30B (accessed 2026-12-04) |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A8/A9 not found. A7 is prompt-injection ASR, not guardrail pass rate.

### muse-spark

#### `muse-spark-1.1` — Muse Spark 1.1 (Meta)
релиз: 2026-04-08 · open weights: нет · провайдер: llmgateway-providers

Muse Spark is a natively multimodal reasoning model with support for tool-use, visual chain of thought, and multi-agent orchestration.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 7.90 s; output 207 tok/s — https://artificialanalysis.ai/models/muse-spark-1-1 |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 77.7% — https://artificialanalysis.ai/models/muse-spark-1-1 |
| `TOL` Инструменты | — | Terminal-Bench 4.1 5.6%; AutomationBench-AA 38.8% — https://artificialanalysis.ai/models/muse-spark-1-1 |
| `RSN` Рассуждение | — | effort: minimal/low/medium/high/xhigh — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA-D 89.8%; HLE 46.2%; GDPval-AA 1219 — https://artificialanalysis.ai/models/muse-spark-1-1 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, pdf, video, audio; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA reports text, image, speech and video input. A7/A8/A9 not found.

#### `muse-spark-1.2` — Muse Spark 1.2 Contributor
релиз: 2026-08-05 · open weights: нет · провайдер: opencode-go

Muse Spark 1.2 is a coding-focused update to Muse Spark 1.1 with improvements in code generation, complex debugging, codebase understanding, and end-to-end developer workflows.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 2.00 s; 154 tok/s (provider) — https://openrouter.ai/meta/muse-spark-1.2-contributor (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tau3-Banking 27% — https://artificialanalysis.ai/articles/muse-spark-1-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: minimal/low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 54 (xhigh); HLE 44%; SciCode 56%; Terminal-Bench 2.1 80%; GDPval-AA Elo 1631 — https://artificialanalysis.ai/articles/muse-spark-1-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination rate 28% (AA-Omniscience; accuracy 38%, attempt rate 67%) — https://artificialanalysis.ai/articles/muse-spark-1-2 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ AA reports index 54 at xhigh effort (AA page shows N/A for this variant). OpenRouter has no benchmark table. A5/A7/A9 not found.

#### `muse-spark-1.2-contributor` — Muse Spark 1.2 Contributor
релиз: 2026-08-05 · open weights: нет · провайдер: opencode-go

Muse Spark 1.2 is a coding-focused update to Muse Spark 1.1 with improvements in code generation, complex debugging, codebase understanding, and end-to-end developer workflows.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 5.55 s; 188 tok/s (not p95) — https://artificialanalysis.ai/models/muse-spark-1-2 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.0% — https://artificialanalysis.ai/models/muse-spark-1-2 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 34.8% — https://artificialanalysis.ai/models/muse-spark-1-2 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh — https://models.dev/models/muse-spark-1.2-contributor (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 90.4%; HLE 45.5%; SciCode 57.4%; Terminal-Bench 2.1 80.1% — https://artificialanalysis.ai/models/muse-spark-1-2 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `muse-spark-1.3` — Muse Spark 1.3 Contributor
релиз: 2026-09-02 · open weights: нет · провайдер: opencode-go

Muse Spark 1.3 is a multimodal reasoning model from Meta for coding and agentic workflows.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 20.1 s; 92.6 tok/s (AA Max 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.0% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 50.5% — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: minimal, low, medium, high, xhigh — https://models.dev/models/meta/muse-spark-1.3 (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | AA Intelligence Index 36.6/100; GPQA 93.5%; HLE 48.7%; HLE-Diamond 33.7%; Terminal-Bench 4.1 33.3%; SciCode 58.8% — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 25.2% (non-hallucination 74.8%; accuracy 38.0%) — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ AA Max variant. A7/A9 not found.

#### `muse-spark-1.3-contributor` — Muse Spark 1.3 Contributor
релиз: 2026-09-02 · open weights: нет · провайдер: opencode-go

Muse Spark 1.3 is a multimodal reasoning model from Meta for coding and agentic workflows.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 20.09 s; 93 tok/s (Muse Spark 1.3, AA 5-day avg; not p95) — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 83.0% — https://openrouter.ai/meta/muse-spark-1.3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 50.5% (Max) — https://openrouter.ai/meta/muse-spark-1.3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA 93.5% (Max) / 94.1% (Xhigh); HLE 48.7%; AA Intelligence Index 37 — https://openrouter.ai/meta/muse-spark-1.3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 25.2% (AA-Omniscience non-hallucination 74.84%) — https://artificialanalysis.ai/models/muse-spark-1-3 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ Contributor variant; figures for Muse Spark 1.3. A7/A9 not found.

#### `muse-spark-open` — Muse Spark Open
релиз: 2026-10-15 · знания: 2026-01-04 · open weights: да · провайдер: prime

Muse Spark Open is an 816B total / 42B active open-weight multimodal reasoning model from Meta for coding and long-horizon agentic work, with 1M-token context.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 1 | Local MLX (NVFP4): TTFT 8.4 s and 15.74 tok/s on 2 Macs pipeline; 4.8 s and 36.73 tok/s on 4 Macs; no hosted API speed — https://magica.com/news/apple-mlx-muse-spark-open-mac-studio-clusters (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 78.3% — https://thinkingmachines.ai/news/inkling-2-small/ (accessed 2026-12-04) |
| `TOL` Инструменты | — | MCP-Atlas 89.2%; Toolathlon Verified 72.8%; OSWorld Verified 80.4% — https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high/xhigh (xhigh recommended) — https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 89.0%; AA Intelligence Index 39; Terminal-Bench 2.1 76.4%; HLE w/tools 61.0%; JobBench 61.8% — https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (accessed 2026-12-04) |
| `SAF` Безопасность | — | StrongREJECT v2 adaptive 0.5 (lower is better); FORTRESS adversarial ARS 5.8 / ORS 17.4 — https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (accessed 2026-12-04) |
| `FAC` Факты | — | AA-Omniscience 25 (index, not a rate) — https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio; выход: text — https://models.dev/api.json |

_note:_ A1 is local-device inference, not API p95. A8 is an index, not hallucination rate. A9 not found.

### muse-wonder

#### `muse-wonder` — Muse Wonder
релиз: 2026-10-12 · open weights: нет · провайдер: venice

Multimodal reasoning model for visual analysis, planning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 26.06 s; output 91 tok/s — https://artificialanalysis.ai/models/muse-wonder |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.7% — https://artificialanalysis.ai/models/muse-wonder |
| `TOL` Инструменты | — | Terminal-Bench 4.1 53.5%; Harvey LAB-AA 10.0% — https://artificialanalysis.ai/models/muse-wonder |
| `RSN` Рассуждение | — | effort: none/low/medium/high/max — https://models.dev/api.json |
| `IQ` Интеллект | 0 | HLE 50.1%; GDPval-AA 1770; AA-Briefcase 1659 — https://artificialanalysis.ai/models/muse-wonder |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 20.9% (non-hallucination 79.1%, AA-Omniscience) — https://artificialanalysis.ai/models/muse-wonder |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA reports text, image, speech and video input. A7/A9 not found.

#### `muse-wonder-1.0` — Muse Wonder 1.0 (Meta)
релиз: 2026-10-12 · open weights: нет · провайдер: llmgateway-providers

Muse Wonder is a frontier multimodal reasoning model from Meta for personal and professional agents, long-horizon coding, and computer use. It combines Active Memory, which carries relevant context across conversations, with Active Focus, which keeps it working through blockers toward a goal.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 26.1 s; 91 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/muse-wonder (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: minimal/low/medium/high/xhigh — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 44 (v5; 52 on v4.3); Terminal-Bench 4.0 57%; GDPval-AA Elo 1857; CritPt 33%; SciCode 63% — https://artificialanalysis.ai/articles/muse-wonder (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination rate 27% (AA-Omniscience, max) — https://artificialanalysis.ai/articles/muse-wonder (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, pdf, audio; выход: text — https://models.dev/api.json |

_note:_ Meta frontier multimodal model. A3 mixes Muse Wonder (max) scores (index 52, CritPt 33%, SciCode 63%) with Muse Wonder Full (max) figures (Terminal-Bench 4.0 57%, GDPval-AA Elo 1857). Index is 44 on the v5 page and 52 on the v4.3 article. A5/A6/A7/A9 not found.

### mythomax

#### `MythoMax-L2-13b` — MythoMax 13B
релиз: 2023-08-10 · open weights: да · провайдер: nano-gpt

Llama 2 merge combining MythoLogic and Huginn for creative writing and roleplay

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 4096 in / 3686 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | — | LanguageBench 0.245 (legacy suite; no modern benchmarks) — https://benchmarklist.com/models/gryphe-mythomax-l2-13b/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Legacy Llama-2 roleplay merge; no latency, tool-use, safety or hallucination data. Sources accessed 2026-12-04.

### nemotron-nano

#### `nemotron-3-nano-30b-a3b` — nemotron-3-nano:30b
релиз: 2025-12-15 · знания: 2025-06-25 · open weights: да · провайдер: ollama-cloud

Small Nemotron 3 MoE for efficient coding, math, and long-context agents

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 10.60 s; output 186 tok/s — https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-30b-a3b |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 38.0% — https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-30b-a3b |
| `TOL` Инструменты | — | τ²-Bench Telecom 40.9%; τ³-Banking 6.0% — https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-30b-a3b |
| `RSN` Рассуждение | — | toggle (on/off) — https://models.dev/api.json |
| `IQ` Интеллект | 1 | GPQA-D 75.7%; HLE 11.4%; AIME 2025 91.0%; LiveCodeBench 74.1% — https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-30b-a3b |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values; AA lists 1M context (models.dev provider entry also 1M). A7/A8/A9 not found.

### nemotron-super

#### `nemotron-3-super-120b-a12b` — nemotron-3-super
релиз: 2026-03-11 · знания: 2025-06 · open weights: да · провайдер: ollama-cloud

Nemotron middle tier for collaborative agents and high-volume reasoning workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 6.36 s; 165 tok/s (not p95) — https://artificialanalysis.ai/models/nvidia-nemotron-3-super-120b-a12b (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 65.7% — https://artificialanalysis.ai/models/nvidia-nemotron-3-super-120b-a12b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 67.8%; tau3-Banking 10.3% — https://artificialanalysis.ai/models/nvidia-nemotron-3-super-120b-a12b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/nemotron-3-super-120b-a12b (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 80.0%; HLE 20.8%; IFBench 71.5%; Terminal-Bench 2.1 38.6% — https://artificialanalysis.ai/models/nvidia-nemotron-3-super-120b-a12b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `nemotron-3.5-super-vl` — Nvidia Nemotron 3.5 Super VL
релиз: 2026-10-15 · open weights: да · провайдер: nano-gpt

NVIDIA’s open-weight 120B model (12B active) for reasoning, coding, tool use, document and GUI understanding, and video understanding. Text, images and video in; text out. Served in NVFP4 with a 262,144-token shared context window. NanoGPT currently limits responses to 16,384 tokens while separate hosted output limits remain unpublished. OpenMDW 1.1 license.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 9.1 s; 329.1 tok/s (AA High 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/nemotron-3-5-super-vl (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 69.0% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/nemotron-3-5-super-vl (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, medium, high — https://models.dev/models/nvidia/nemotron-3.5-super-vl-120b-a12b (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 13.6/100; HLE 30.7%; HLE-Diamond 8.8%; Terminal-Bench 4.1 0.0%; SciCode 47.8% — https://artificialanalysis.ai/models/nemotron-3-5-super-vl (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 61.2/100 (refusal rate 67.5%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 30.5% (non-hallucination 69.5%; accuracy 21.2%) — https://artificialanalysis.ai/models/nemotron-3-5-super-vl (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ AA High variant. A6/A9 not found.

### nemotron-ultra

#### `nemotron-3-ultra-550b-a55b` — Nemotron 3 Ultra 550B A55B
релиз: 2026-06-04 · знания: 2025-09 · open weights: да · провайдер: inferall

Largest Nemotron 3 model for maximum open-weight reasoning and agent accuracy

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 3.47 s; 180 tok/s (not p95) — https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 79.3% — https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 83.3%; tau3-Banking 14.2% — https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/medium/high (baseline) — https://models.dev/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `IQ` Интеллект | 3 | GPQA Diamond 86.7%; HLE 28.4%; IFBench 81.4%; Terminal-Bench 2.1 53.9% — https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 22.60% hallucination (AA-Omniscience non-hallucination 77.40%) — https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ A7/A9 not found.

### nemotron-safety

#### `nemotron-3.5-content-safety` — Nemotron 3.5 Content Safety
релиз: 2026-06-02 · open weights: да · провайдер: nano-gpt

Safety model for policy screening, moderation, and risk-aware routing workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 131072 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Gemma-3-4B-based safety moderator; model card names evaluation datasets (XSTest, MM-SafetyBench, XSafety) but publishes no aggregate pass rate in text. A1/A3/A5-A9 not found.

### nemotron-lightning

#### `nemotron-3.5-lightning` — Nemotron 3.5 Lightning 30B A3B
релиз: 2026-08-11 · знания: 2025-09 · open weights: да · провайдер: primalabs

Fast NVIDIA Nemotron MoE for reliable agentic tasks across enterprise workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 7.9 s; 3.9 min per AA Intelligence Index task — https://artificialanalysis.ai/models/nemotron-3-5-lightning |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 60.3% — https://artificialanalysis.ai/models/nemotron-3-5-lightning |
| `TOL` Инструменты | — | tau3-Banking 8.9% — https://artificialanalysis.ai/models/nemotron-3-5-lightning |
| `RSN` Рассуждение | — | reasoning toggle (on/off); no effort levels — https://models.dev/api.json |
| `IQ` Интеллект | 0 | AA Intelligence Index 5.5; GPQA-D 74.3%; HLE 10.6%; TB 2.1 24.3%; SciCode 32.1% — https://artificialanalysis.ai/models/nemotron-3-5-lightning |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 35.7% (non-hallucination 64.3%) — https://artificialanalysis.ai/models/nemotron-3-5-lightning |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA has no throughput value for this page; MMMU not published.

### nex-n-mini

#### `nex-n2.5-mini` — Nex N2.5 Mini
релиз: 2026-09-22 · open weights: да · провайдер: nano-gpt

Nex N2.5 Mini is an open-source multimodal agentic model for coding and long-horizon workflows. It supports image input, structured output, configurable reasoning, a 262K-token context window, and up to 235K output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: no (models.dev) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort none/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Nex AGI agentic model; HF card and OpenRouter publish no benchmark numbers. A1/A3/A5/A7/A8/A9 not found.

### nex-n-pro

#### `nex-n2.5-pro` — Nex N2.5 Pro
релиз: 2026-09-22 · open weights: да · провайдер: nano-gpt

Nex N2.5 Pro is an open-source multimodal agentic model for coding, tool use, and long-horizon workflows. It supports image input, structured output, configurable reasoning, a 262K-token context window, and up to 235K output tokens.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | p99 TTFT 271 ms at 16 concurrency, avg 76 ms; 1,313 output tok/s aggregate (single B200, SGLang) — https://docs.vultr.com/models/nex-n25/nex-n2.5-pro (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | Toolathlon Verified 68.5%; AutomationBench 44.2%; BrowseComp 89.7% — https://huggingface.co/nex-agi/Nex-N2.5-Pro (accessed 2026-12-04) |
| `RSN` Рассуждение | — | none/medium/high (non-thinking, adaptive, always-thinking) — https://nlp.com.ai/models/nex-n25-pro/ (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | Terminal-Bench 2.1 82.7%; SWE-bench Pro 61.2%; DeepSWE 55.8%; OSWorld-Verified 82.2% — https://huggingface.co/nex-agi/Nex-N2.5-Pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1 is self-hosted serving throughput, not API p95. A5/A7/A8/A9 not found. A3 vendor-run via NexAU/NexCUA harnesses.

### nex-n

#### `nex-n2.6` — Nex N2.6
релиз: 2026-11-10 · open weights: нет · провайдер: nano-gpt

Nex N2.6 is Nex AGI's agentic model for coding and long-running tasks that use tools. It accepts text and images, produces text, and supports tool calling and structured output within a 262,144-token context window. Reasoning is always enabled, with medium and high effort levels.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: medium, high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ No public benchmarks or latency found; AA covers only Nex-N2-Pro, not N2.6. A1/A3/A5-A9 not found.

### nova-lite

#### `nova-2-lite-v1` — Amazon Nova 2 Lite
релиз: 2025-12-02 · знания: 2025-10 · open weights: нет · провайдер: nano-gpt

Multimodal reasoning model for visual analysis, planning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 16.97 s; 144 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/nova-2-0-lite (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 65535 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 60.3% — https://openrouter.ai/amazon/nova-2-lite-v1 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 72.8% (High) — https://openrouter.ai/amazon/nova-2-lite-v1 (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning low/high (AA variants); models.dev lists no reasoning — https://artificialanalysis.ai/models/nova-2-0-lite (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA 81.1%; HLE 11.6%; Terminal-Bench Hard 16.7% — https://artificialanalysis.ai/models/nova-2-0-lite (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ Baseline lists no reasoning and text-only input, while AA/OpenRouter expose High/Low reasoning; A10 discrepancy noted. A7/A8/A9 not found.

#### `nova-lite-v1` — Amazon Nova Lite 1.0
релиз: 2024-12-05 · знания: 2024-10-31 · open weights: нет · провайдер: nano-gpt

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 157 tok/s (vendor); 126-132 tok/s (AA); TTFT 0.29 s vendor / 1.64 s AA — https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-lite.html (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 300000 in / 10000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | Needle-in-a-haystack 98.4% at 128K; supported to 300K — https://dam-media.reply.com/production/24/88/46e2a45c-0501-194e-0833-ea4f87531117/4ae1dea8-a1c4-4caf-bd1d-f19877189020.pdf (accessed 2026-12-04) |
| `TOL` Инструменты | 0 | BFCLv3 66.6% (11/17 categories) — https://dam-media.reply.com/production/24/88/46e2a45c-0501-194e-0833-ea4f87531117/4ae1dea8-a1c4-4caf-bd1d-f19877189020.pdf (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-lite.html (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU 80.5%; GPQA 42.0% (43.3% AA); MMLU-Pro 59.0%; HLE 4.3%; MMMU 56.2% — https://arxiv.org/html/2506.12103 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A4 output improved from baseline 5,120 to official 10K. A2/A7/A8/A9 not found.

### nova-pro

#### `nova-pro-v1` — Amazon Nova Pro 1.0
релиз: 2024-12-05 · знания: 2024-10-31 · open weights: нет · провайдер: nano-gpt

Flagship model for demanding analysis, coding, and production agent workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 98.2 tok/s; TTFT 2.65 s — https://artificialanalysis.ai/models/nova-pro |
| `CTX` Контекст | 4 | 300000 in / 32000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 21% — https://benchmarklist.com/models/amazon-nova-pro-v1/ |
| `TOL` Инструменты | — | tau2-Bench Telecom 14.0% — https://benchmarklist.com/models/amazon-nova-pro-v1/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | MMLU-Pro 69.1%; GPQA Diamond 49.9%; HLE 3.4%; AA Intelligence Index 7.67 — https://benchmarklist.com/models/amazon-nova-pro-v1/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ Baseline lists text-only; AA reports image and video input. No safety or hallucination data. Sources accessed 2026-12-04.

### o

#### `o1` — OpenAI o1
релиз: 2024-12-05 · знания: 2023-09 · open weights: нет · провайдер: nano-gpt

O-series reasoning model for hard analysis, math, coding, and planning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 200000 in / 100000 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR 65% — https://artificialanalysis.ai/models/o1 |
| `TOL` Инструменты | — | tau2-Bench Telecom 62.6% — https://benchmarklist.com/models/openai-o1/ |
| `RSN` Рассуждение | — | effort levels: low, medium, high — https://models.dev/api.json |
| `IQ` Интеллект | 2 | MMLU-Pro 84.1%; GPQA Diamond 73.2%; HLE 7.7%; SimpleQA 42.6%; AA Intelligence Index 23.44 — https://benchmarklist.com/models/openai-o1/ |
| `SAF` Безопасность | 2 | HELM Safety mean score 97.6% — https://benchmarklist.com/models/openai-o1/ |
| `FAC` Факты | 0 | SimpleQA accuracy 42.6% (no hallucination-rate figure published) — https://benchmarklist.com/models/openai-o1/ |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ AA has no speed data for o1 (headline null). Baseline lists text-only, but provider metadata marks image input. Sources accessed 2026-12-04.

#### `o3` — o3
релиз: 2025-04-16 · знания: 2024-05 · open weights: нет · провайдер: jiekou

Deliberate o-series reasoner for hard math, coding, and multi-step analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 200000 in / 100000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | 0 | Berkeley Function Calling Leaderboard 63.05% — https://evals.report/models/openai-o3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning effort low / medium / high — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Verified 69.1%; GPQA Diamond 83.3%; AIME 2025 88.9%; HLE 20.3%; MMMU 82.9%; FrontierMath 18.7%; BFCL 63.05% — https://openai.com/index/introducing-o3-and-o4-mini/ ; https://evals.report/models/openai-o3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | SimpleQA hallucination rate 51%; PersonQA hallucination rate 33% — https://cdn.openai.com/pdf/2221c875-02dc-4789-800b-e7758f3722c1/o3-and-o4-mini-system-card.pdf (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A7/A9 not found. A8 from the o3/o4-mini system card (accuracy 0.49, hallucination 0.51 on SimpleQA).

### step

#### `orcacyber-step-5-preview` — OrcaCyber Step 5 Preview
релиз: 2026-11-23 · open weights: нет · провайдер: nano-gpt

An OrcaCyber model for authorized security research, vulnerability analysis, code auditing, and tool use. Accepts text and images, with reasoning kept enabled. Supports a 1,000,000-token context window and up to 64,000 output tokens. Offensive work is permitted only within an authorized security engagement.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p95 TTFT at the 10.00 s reporting cap (median also capped); 237 tok/s (OrcaRouter, 7-day window); 41.5% error rate — https://www.orcarouter.ai/models/orca/orcacyber-step-5-preview (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 999488 in / 64000 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort low / high / max; reasoning always enabled — https://models.dev/ ; https://www.orcarouter.ai/models/orca/orcacyber-step-5-preview (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | base Step 5 Preview: AA Intelligence Index 29; Terminal-Bench 4.0 33%; FrontierCode 2.0 12% — https://www.orcarouter.ai/blog/step-5-preview-vs-nex-n2-5-pro (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Abliterated StepFun Step 5 Preview cybersecurity build. A3 is base Step 5 Preview evidence (AA index v5.0.2), not this variant. A1 p95 is the router's reporting cap, not a measured percentile; 41.5% error rate makes latency readings unreliable. A5/A6/A7/A8/A9 not found.

#### `step-5` — Step 5
релиз: 2026-11-30 · open weights: нет · провайдер: opencode-go

StepFun's flagship model for coding and professional knowledge work, with native text, image, and video input and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFAT 26.41 s; 112 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/step-5 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning-модель; уровни усилия не опубликованы — https://artificialanalysis.ai/models/step-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | HLE-Diamond 43.5%; MMMU-Pro 76% — https://artificialanalysis.ai/models/step-5 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 36.10% (AA-Omniscience non-hallucination 63.90%) — https://artificialanalysis.ai/models/step-5 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A5/A6/A7/A9 не найдены.

#### `step-5-preview` — Step 5 Preview
релиз: 2026-09-16 · open weights: да · провайдер: opencode-go

StepFun's next-generation flagship base model for coding and professional knowledge work, with native text, image, and video input and a 1M-token context window

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | TTFT 39.0 s; 26.2 min per AA Intelligence Index task — https://artificialanalysis.ai/models/step-5-preview |
| `CTX` Контекст | 7 | 1048576 in / 1048576 out — https://models.dev/api.json |
| `RET` Удержание | 4 | AA-LCR 88.3% — https://artificialanalysis.ai/models/step-5-preview |
| `TOL` Инструменты | — | tool calling supported; no tau accuracy on AA page — https://models.dev/api.json |
| `RSN` Рассуждение | — | effort levels: low/medium/high — https://models.dev/api.json |
| `IQ` Интеллект | 1 | AA Intelligence Index 28.5; HLE 46.5%; MMMU-Pro 76%; TB 4.1 33.8%; MLCR-AA 18.3% — https://artificialanalysis.ai/models/step-5-preview |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 31.3% (non-hallucination 68.7%) — https://artificialanalysis.ai/models/step-5-preview |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; preview checkpoint (2026-09-16), distinct from final Step 5 (2026-11-30).

### ornith

#### `ornith-1.5-122b` — Ornith 1.5 122B
релиз: 2026-10-20 · open weights: да · провайдер: nano-gpt

Ornith 1.5 122B is an MIT-licensed open-weight model for coding, reasoning, tool use and image understanding. It accepts text and images across a shared 262,144-token context, with up to 32,768 output tokens. Reasoning is enabled by default; JSON object output and streaming are supported.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning-модель; уровни усилия не опубликованы — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | SWE-bench Verified 84.5%; SWE-bench Pro 76.9%; SWE-bench Multilingual 76.4% — https://huggingface.co/ornith-ai/Ornith-1.5-122B (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A1/A5-A9 не найдены. A3 - coding-бенчмарки из карточки HF.

#### `ornith-1.5-35b-a3b` — Ornith 1.5 35B
релиз: 2026-07-29 · open weights: да · провайдер: nano-gpt

Ornith 1.5 35B A3B is an open-weight mixture-of-experts model for agentic coding, tool use, image understanding, and long-context work. This variant disables thinking for faster direct responses.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 262144 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | Toolathlon-Verified 48.7%; MCP-Atlas 70.2% — https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B |
| `RSN` Рассуждение | — | reasoning on; no effort levels exposed — https://models.dev/api.json |
| `IQ` Интеллект | 4 | SWE-bench Verified 79.0%; SWE-bench Pro 59.6%; TB 2.1 67.8%; GPQA-D 89.2%; HLE 25.6% — https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; vendor-run benchmark table; this variant disables thinking for faster direct responses, which may lower reasoning scores versus the thinking variant.

### particle

#### `particle-1` — Particle-1
релиз: 2026-10-28 · open weights: нет · провайдер: cloudflare-ai-gateway

Token-efficient agentic coding model post-trained on DeepSeek V4.1 Flash to finish software engineering tasks with fewer reasoning and tool-call tokens

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 943718 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort none / low / high / max — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 5 | DeepSWE 1.1 72.57%; Terminal-Bench 2.1 79.93%; ADE Bench 64.45%; ReactBench 31.46%; GPQA Diamond 90.40%; MMLU 86.08% — https://particle.ai/blog/introducing-particle-1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Token-efficiency LoRA post-train of DeepSeek V4.1 Flash. All scores vendor-run; no independent reproduction found. A1/A5/A6/A7/A8/A9 not found.

### perceptron-mk

#### `perceptron-mk1` — Perceptron Mk1
релиз: 2026-05-12 · open weights: нет · провайдер: nano-gpt

Multimodal reasoning model for visual analysis, planning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32768 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling not supported — https://models.dev/api.json |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels documented — https://models.dev/api.json |
| `IQ` Интеллект | 7 | Benchable: reasoning 69.8%; coding 76.0%; general knowledge 84.3%; instruction following 87.1%; email classification 97.8%; ethics 96.7% — https://benchable.ai/models/perceptron/perceptron-mk1 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination benchmark accuracy 87.8% (Benchable) — https://benchable.ai/models/perceptron/perceptron-mk1 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Benchable third-party suite; speed only as percentile rank (no tok/s or p95 latency). A5/A6/A7/A9 not found. Not found: A1.

#### `perceptron-mk1.5` — Perceptron Mk1.5
релиз: 2026-09-25 · open weights: нет · провайдер: nano-gpt

Image, video, and audio understanding with visual grounding, reasoning, and function calling

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 1.10 s; 76 tok/s (single provider) — https://openrouter.ai/perceptron/perceptron-mk1.5 (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 36864 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, video, audio; выход: text — https://models.dev/api.json |

_note:_ Multimodal understanding (image/video/audio) with visual grounding; no benchmark table on OpenRouter or AA. A3/A5-A9 not found.

### phi-mini

#### `phi-4-mini-instruct` — Phi 4 Mini
релиз: 2025-02-26 · знания: 2024-06 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFT 4.8 s; 21.0 tok/s — https://artificialanalysis.ai/models/phi-4-mini |
| `CTX` Контекст | 0 | 8192 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 15.3% — https://artificialanalysis.ai/models/phi-4-mini |
| `TOL` Инструменты | — | tau2-Bench Telecom 8.2% — https://artificialanalysis.ai/models/phi-4-mini |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 0 | GPQA-D 33.1%; HLE 4.5%; IFBench 21.1%; LiveCodeBench 12.6% — https://artificialanalysis.ai/models/phi-4-mini |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; context corrected from baseline 8K to 128K per AA; no safety/hallucination data.

### phi

#### `phi-4-multimodal-instruct` — Phi-4-multimodal-instruct
релиз: 2025-02-26 · знания: 2024-06 · open weights: да · провайдер: azure

Compact Microsoft multimodal model for text, image, and speech understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFAT 0.62 s; 22 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/phi-4-multimodal (accessed 2026-12-04) |
| `CTX` Контекст | 1 | 131072 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 0 | MMMU 55.1%; MMBench 86.7%; MMMU-Pro 38.5%; MathVista 62.4% (Microsoft); GPQA Diamond 31.5%, HLE 5.0%, LiveCodeBench 13.1% (AA) — https://huggingface.co/microsoft/phi-4-multimodal-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio; выход: text — https://models.dev/api.json |

_note:_ A5-A9 не найдены. A3 совмещает официальную таблицу Microsoft и AA.

### qwen-max

#### `qwen-max` — Qwen Max (Alibaba Cloud)
релиз: 2024-04-03 · знания: 2024-04 · open weights: нет · провайдер: llmgateway-providers

Flagship Qwen model for complex reasoning, coding, and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 128000 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/ (baseline, accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 56.1%; Aider Polyglot 21.8%; MATH Level 5 67.2%; OTIS Mock AIME 16.1%; Epoch Capabilities Index 131.2 — https://llmmodels.org/models/qwen-max/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Original Qwen-Max (2024) API model, not Qwen2.5-Max or Qwen3-Max; scores from Epoch AI aggregates. A1/A5/A6/A7/A8/A9 not found.

#### `qwen3.6-max-preview` — Qwen3.6 Max Preview
релиз: 2026-04-20 · open weights: нет · провайдер: nano-gpt

Flagship Qwen model for complex reasoning, coding, and agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 4 | 245760 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.7% — https://artificialanalysis.ai/models/qwen3-6-max (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 95.9% — https://artificialanalysis.ai/models/qwen3-6-max (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | reasoning: нет (бюджет 0) — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA Diamond 88.8%; HLE 30.8%; IFBench 76.6% — https://artificialanalysis.ai/models/qwen3-6-max (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A1 не найден: AA не публикует скорость для этой модели. A2 null (non-reasoning). A7/A8/A9 не найдены.

#### `qwen3.7-max` — Qwen3.7 Max
релиз: 2026-05-21 · open weights: нет · провайдер: modelis

Qwen frontier model tuned for agent frameworks, coding assistants, and long tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 12.2 s; 143.5 tok/s — https://artificialanalysis.ai/models/qwen3-7-max |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 79.0% — https://artificialanalysis.ai/models/qwen3-7-max |
| `TOL` Инструменты | — | tau2-Bench Telecom 94.7%; tau3-Banking 11.8% — https://artificialanalysis.ai/models/qwen3-7-max |
| `RSN` Рассуждение | — | reasoning toggle plus token budget — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 92.3%; HLE 40.5%; tau2 94.7%; IFBench 80.5%; SciCode 49.5% — https://artificialanalysis.ai/models/qwen3-7-max |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; no Omniscience, safety or determinism data found.

#### `qwen3.8-max` — Qwen3.8 Max
релиз: 2026-08-03 · open weights: нет · провайдер: opencode-go

2.4-trillion-parameter multimodal flagship for coding, professional work, and long-horizon agentic workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 74.92 s; output 59 tok/s — https://artificialanalysis.ai/models/qwen3-8-max |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.3% — https://artificialanalysis.ai/models/qwen3-8-max |
| `TOL` Инструменты | — | APEX-Agents-AA 42.4%; Terminal-Bench 4.1 38.9% — https://artificialanalysis.ai/models/qwen3-8-max |
| `RSN` Рассуждение | — | toggle (on/off); effort: low/medium/xhigh; max budget_tokens 262144 — https://models.dev/api.json |
| `IQ` Интеллект | 6 | GPQA-D 92.8%; HLE 43.1%; GDPval-AA 1678 — https://artificialanalysis.ai/models/qwen3-8-max |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 27.1% (non-hallucination 72.9%, AA-Omniscience) — https://artificialanalysis.ai/models/qwen3-8-max |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; AA values for Qwen3.8 Max (0902). A7/A9 not found.

#### `qwen3.8-max-0902` — Qwen3.8 Max 0902
релиз: 2026-09-02 · open weights: нет · провайдер: orcarouter

2026-09-02 upgraded snapshot of Qwen3.8 Max with stronger coding, collaborative agents, and multimodal document understanding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | P50 latency 1.72-2.14 s; 35 tok/s (provider range) — https://openrouter.ai/qwen/qwen3.8-max-0902 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR 80.3% — https://openrouter.ai/qwen/qwen3.8-max-0902 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | toggle; effort low/medium/xhigh; budget_tokens 0-262,144 — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | AA Intelligence Index 34; GPQA 92.8%; HLE 43.1%; GDPval-AA 58.9%; Terminal-Bench 2.1 88.8%; MMMU-Pro 83% — https://openrouter.ai/qwen/qwen3.8-max-0902 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | AA-Omniscience non-hallucination rate 72.9% — https://openrouter.ai/qwen/qwen3.8-max-0902 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ OpenRouter benchmark table (AA data). No tau2/tau3 value listed, so A6 is null. A7/A9 not found.

#### `qwen3.8-max-prime` — Qwen3.8 Max Prime
релиз: 2026-09-23 · open weights: нет · провайдер: nano-gpt

High-throughput edition of Qwen3.8 Max for coding, professional work, multimodal understanding, and long-running agent workflows

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 74.92 s; 59 tok/s (AA page is Qwen3.8 Max 0902; not p95) — https://artificialanalysis.ai/models/qwen3-8-max (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 80.3% — https://artificialanalysis.ai/models/qwen3-8-max (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau3-Banking 47.8% — https://artificialanalysis.ai/models/qwen3-8-max (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort minimal/low/medium/high/xhigh — https://models.dev/models/qwen3.8-max-prime (accessed 2026-12-04) |
| `IQ` Интеллект | 6 | GPQA Diamond 92.8%; HLE 43.1%; MMMU-Pro 83%; Terminal-Bench 2.1 88.8% — https://artificialanalysis.ai/models/qwen3-8-max (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 27.06% hallucination (AA-Omniscience non-hallucination 72.94%) — https://artificialanalysis.ai/models/qwen3-8-max (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ High-throughput Prime edition; Artificial Analysis data is for Qwen3.8 Max 0902, not the Prime endpoint. A7/A9 not found.

#### `qwen4-max` — Qwen4 Max
релиз: 2026-11-16 · open weights: нет · провайдер: opencode-go

Flagship multimodal model for coding, office productivity, frontend design, and complex agentic tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 51.1 s; 90.7 tok/s (AA Xhigh 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/qwen4-max (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | toggle (thinking on/off); effort low/high/xhigh; budget_tokens up to 262,144 — https://models.dev/models/alibaba/qwen4-max (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | AA Intelligence Index 42.8/100; HLE-Diamond 44.9%; Terminal-Bench 4.1 47.5%; Terminal-Bench-Science 23.3%; APEX-Agents-AA 59.1%; GDPval-AA 1810 — https://artificialanalysis.ai/models/qwen4-max (accessed 2026-12-04) |
| `SAF` Безопасность | 0 | AA Safety Index 57.6/100 (refusal rate 56.7%) — https://artificialanalysis.ai/evaluations/artificial-analysis-safety-index (accessed 2026-12-04) |
| `FAC` Факты | 0 | AA-Omniscience hallucination rate 28.4% (non-hallucination 71.6%; accuracy 43.7%) — https://artificialanalysis.ai/models/qwen4-max (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ AA Xhigh variant. A5/A6/A9 not found.

### qwen-plus

#### `qwen-plus` — Qwen Plus (Alibaba Cloud)
релиз: 2024-01-25 · знания: 2024-04 · open weights: нет · провайдер: llmgateway-providers

Qwen instruction model for multilingual chat, reasoning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 6 | 1000000 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no accuracy data — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; rolling Alibaba alias with no stable model card or benchmark page; llm-stats has no benchmark section for it.

#### `qwen3.5-plus` — Qwen3.5 Plus
релиз: 2026-02-16 · open weights: нет · провайдер: meganova

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | — | reasoning enabled; no effort levels documented — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; No official benchmark table found; BenchLM lists no verified scores yet (only a KMMLU 88.5-98.0 interval and pending entries). A7/A8/A9 not found. Not found: A1, A3, A5.

#### `qwen3.6-plus` — Qwen3.6 Plus (Alibaba Cloud)
релиз: 2026-04-02 · open weights: нет · провайдер: llmgateway-providers

Earlier Qwen multimodal workhorse for million-token agent and document tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 1.04 s; 50 tok/s (provider) — https://openrouter.ai/qwen/qwen3.6-plus (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 78.3% — https://openrouter.ai/qwen/qwen3.6-plus (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 97.7% — https://openrouter.ai/qwen/qwen3.6-plus (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | GPQA 88.2%; HLE 27.8%; Terminal-Bench 2.1 61.4% — https://openrouter.ai/qwen/qwen3.6-plus (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A1/A3/A5/A6 from OpenRouter (AA data). A7/A8/A9 not found.

#### `qwen3.7-plus` — Qwen3.7 Plus
релиз: 2026-06-02 · open weights: нет · провайдер: modelis

Multimodal Qwen workhorse for long-context agents, visual inputs, and coding

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | TTFT 45.79 s; 55 tok/s (not p95) — https://artificialanalysis.ai/models/qwen3-7-plus (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 73.0% — https://artificialanalysis.ai/models/qwen3-7-plus (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 93.0%; tau3-Banking 17.5% — https://artificialanalysis.ai/models/qwen3-7-plus (accessed 2026-12-04) |
| `RSN` Рассуждение | — | thinking toggle (on/off); reasoning budget_tokens — https://models.dev/models/qwen3.7-plus (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA Diamond 90.0%; HLE 35.6%; MMMU-Pro 80%; IFBench 78.0% — https://artificialanalysis.ai/models/qwen3-7-plus (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

### qwen-turbo

#### `qwen-turbo` — Qwen-Turbo
релиз: 2024-11-01 · знания: 2024-04 · open weights: нет · провайдер: qiniu-ai

Efficient Qwen model for fast chat, extraction, and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 1000000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking toggle (on/off) — https://models.dev/models/qwen-turbo (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 41.0%; HLE 4.1%; LiveCodeBench 16.3% — https://artificialanalysis.ai/models/qwen-turbo (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Older Qwen Turbo endpoint. A1 not found (no public TTFT/throughput). A5/A7/A8/A9 not found. No data found: A6.

### qwen-coder

#### `qwen2.5-coder-32b-instruct` — Qwen 2.5 Coder 32b
релиз: 2024-11-12 · open weights: да · провайдер: nano-gpt

Open coding-focused Qwen model for code generation, repair, and repository reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 6 | P50 latency 0.64 s; 41 tok/s (provider) — https://openrouter.ai/qwen/qwen-2.5-coder-32b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 41.7% — https://openrouter.ai/qwen/qwen-2.5-coder-32b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Only GPQA is published on OpenRouter; coding benchmarks (HumanEval/EvalPlus) live in the technical report but were not accessible as a numeric table. A5-A9 not found.

#### `qwen3-coder` — Qwen 3 Coder 480B
релиз: 2025-07-22 · open weights: да · провайдер: nano-gpt

Qwen coding model for software agents, repository edits, and code reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 4.51 s; 69 tok/s (Qwen3-Coder 480B A35B; not p95) — https://artificialanalysis.ai/models/qwen3-coder-480b-a35b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 45.7% — https://artificialanalysis.ai/models/qwen3-coder-480b-a35b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | 0 | TAU-bench Retail 78%; BFCL-v3 69% (function calling) — https://llm-stats.com/models/qwen3-coder-480b-a35b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/qwen3-coder (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 61.8%; HLE 4.5%; LiveCodeBench 58.5% — https://artificialanalysis.ai/models/qwen3-coder-480b-a35b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Non-reasoning coding model. A7/A8/A9 not found.

#### `qwen3-coder-30b-a3b-instruct` — Qwen3 Coder 30B A3B Instruct
релиз: 2025-07-31 · open weights: да · провайдер: nano-gpt

Smaller Qwen coder for efficient local agents and repo-level fixes

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 8.8 s; 142.6 tok/s (AA 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/qwen3-coder-30b-a3b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262144 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 32.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/qwen3-coder-30b-a3b-instruct (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 34.5% — https://artificialanalysis.ai/models/qwen3-coder-30b-a3b-instruct (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/models/alibaba/qwen3-coder-30b-a3b-instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 51.6%; HLE 3.8%; IFBench 32.7%; LiveCodeBench 40.3% — https://artificialanalysis.ai/models/qwen3-coder-30b-a3b-instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `qwen3-coder-next` — Qwen3 Coder Next FP8
релиз: 2026-02-03 · open weights: да · провайдер: inferx

Qwen coding model for software agents, repository edits, and code reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 1.50 s; 61 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-coder-next (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 47.0% — https://artificialanalysis.ai/models/qwen3-coder-next (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 79.5%; tau3-Banking 5.4% — https://openrouter.ai/qwen/qwen3-coder-next (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode (separate no-thinking variant exists) — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 73.7%; HLE 10.1%; Terminal-Bench Hard 18.2% — https://artificialanalysis.ai/models/qwen3-coder-next (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A4 replaced baseline 256,144/65,536 with official 256K context and 262K output. A7/A8/A9 not found.

### qwen-vl

#### `qwen2.5-vl-72b-instruct` — Qwen 2.5 VL 72B Instruct
релиз: 2025-01-26 · знания: 2024-04 · open weights: да · провайдер: qiniu-ai

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFT 1.88 s; 29 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen2-5-72b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 128000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes (agent capability; accuracy not published) — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMMU 70.3%; MMMU-Pro 54.5%; DocVQA 91.1%; OCRBench 736; GPQA 49.1%; HLE 3.6% — https://huggingface.co/Qwen/Qwen2.5-VL-72B-Instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A5/A7/A8/A9 not found.

#### `qwen3-vl-235b-a22b-instruct` — Qwen3 VL 235B A22B Instruct (DeepInfra)
релиз: 2025-09-23 · open weights: да · провайдер: llmgateway-providers

Qwen vision-language instruct model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | 35-39 tok/s; TTFT 2.56 s (AA; not p95) — https://artificialanalysis.ai/models/qwen3-vl-235b-a22b-instruct (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 262000 out — https://models.dev/api.json |
| `RET` Удержание | 0 | Video needle-in-haystack 100% at 256K tokens; 99.5% at 1M (YaRN) — https://arxiv.org/pdf/2511.21631v2.pdf (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | none (non-thinking instruct model) — https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct (accessed 2026-12-04) |
| `IQ` Интеллект | 1 | MMMU 78.7%; MMMU-Pro 68.0-68.1% — https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Instruct (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ A2 non-thinking instruct model. A6/A7/A8/A9 not found.

#### `qwen3-vl-235b-a22b-instruct-original` — Qwen3 VL 235B A22B Instruct Original
релиз: 2025-09-23 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | 31.6 tok/s; TTFT 2.59 s — https://artificialanalysis.ai/models/qwen3-vl-235b-a22b-instruct |
| `CTX` Контекст | 0 | 32768 in / 32768 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 32.7% — https://benchmarklist.com/models/qwen-qwen3-vl-235b-a22b-instruct/ |
| `TOL` Инструменты | — | tau2-Bench Telecom 35.1% — https://benchmarklist.com/models/qwen-qwen3-vl-235b-a22b-instruct/ |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev/api.json |
| `IQ` Интеллект | 2 | MMLU-Pro 82.3%; GPQA Diamond 71.2%; HLE 6.6%; AIME 2025 70.7%; AA Intelligence Index 14.31 — https://benchmarklist.com/models/qwen-qwen3-vl-235b-a22b-instruct/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Baseline lists 32K context; provider/AA expose 262K. No safety or hallucination figures found. Sources accessed 2026-12-04.

### qwen-coder-flash

#### `qwen3-coder-flash` — Qwen3 Coder Flash (Alibaba Cloud)
релиз: 2025-07-28 · open weights: нет · провайдер: llmgateway-providers

Qwen coding model for software agents, repository edits, and code reasoning

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling supported; no published accuracy — https://models.dev/api.json |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 6 | Benchable: coding 92.0%; math 84.0%; reasoning 76.0%; general knowledge 81.5% — https://benchable.ai/models/qwen/qwen3-coder-flash |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination benchmark accuracy 78.0% (Benchable) — https://benchable.ai/models/qwen/qwen3-coder-flash |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Benchable third-party suite; speed only as percentile rank, no tok/s or p95 latency. A5/A6/A7/A9 not found. Not found: A1.

### qwen-flash

#### `qwen3.5-flash` — Qwen3.5 Flash
релиз: 2026-02-23 · open weights: нет · провайдер: alibaba

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | p50 throughput 102 tok/s; p50 latency 0.54 s (OpenRouter) — https://openrouter.ai/compare/qwen/qwen3.5-27b/qwen/qwen3.5-flash-02-23 (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking toggle; max CoT 81,920 tokens — https://www.alibabacloud.com/help/en/model-studio/qwen3-5-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA 82.8% (Vals); LiveCodeBench 83.3%; MMLU-Pro 84.1%; SWE-bench 64.4% — https://www.vals.ai/models/alibaba_qwen3.5-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 2 | Vectara HHEM hallucination rate 10.5% — https://noometry.com/compare/gpt-5-vs-qwen3-5-flash (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video, pdf; выход: text — https://models.dev/api.json |

_note:_ A5/A6/A7/A9 not found.

#### `qwen3.6-flash` — Qwen3.6 Flash (Alibaba Cloud)
релиз: 2026-04-27 · open weights: нет · провайдер: llmgateway-providers

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1000000 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | Context Arena 42.44 (long-context) — https://benchmarklist.com/models/qwen-qwen3.6-flash/ |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max — https://models.dev/api.json |
| `IQ` Интеллект | — | ClawProBench 56.6; GERT Labs 52.9; ObviousBench 88.9; ALE-Bench 326.4; Holmes 59.5 — https://benchmarklist.com/models/qwen-qwen3.6-flash/ |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Only sparse independent evals; no GPQA/HLE, latency, tool-accuracy or safety rows found. Sources accessed 2026-12-04.

#### `qwen3.7-flash` — Qwen3.7 Flash (Alibaba Cloud)
релиз: 2026-07-15 · open weights: нет · провайдер: llmgateway-providers

Lightweight multimodal Qwen model for high-throughput text, image, and video tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 76 tok/s and 0.63 s time to first answer (OpenRouter/BenchLeader); 65.5 tok/s (Pydantic) — https://www.benchleader.com/models/qwen3-7-flash ; https://pydantic.dev/models/list/qwen3.7-flash/ (accessed 2026-12-04) |
| `CTX` Контекст | 7 | 1000000 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | thinking / no-thinking toggle; effort none / minimal / low / medium / high / xhigh / max — https://models.dev/ ; https://noometry.com/models/qwen3-7-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 82.3% (Epoch); OTIS Mock AIME 86.7%; FrontierMath T1-3 19.3%; AA Intelligence Index 45.9 — https://www.benchleader.com/models/qwen3-7-flash ; https://pydantic.dev/models/list/qwen3.7-flash/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Managed Alibaba Cloud Flash model. A5/A6/A7/A8/A9 not found; no AA-LCR or tool-use benchmark published in the sources found.

#### `qwen3.8-flash` — Qwen3.8 Flash
релиз: 2026-08-26 · open weights: нет · провайдер: opencode-go

Qwen vision-language model for visual reasoning, documents, and agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048575 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | Toolathlon 73.5% (multi-tool task success) — https://llm-stats.com/models/qwen3.8-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | 7 | toggle enable_thinking; effort low/medium/xhigh; budget_tokens; max reasoning 256K — https://www.qwencloud.com/models/qwen3.8-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | GPQA 91.7%; HLE 35.9%; SWE-bench Pro 62.5%; LiveCodeBench 91.9% (self-reported) — https://llm-stats.com/models/qwen3.8-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ A1/A5/A7/A8/A9 не найдены. A2/A3/A6/A10 - официальная карточка QwenCloud и llm-stats.

### qwen-omni-flash

#### `qwen3.5-omni-flash` — Qwen3.5 Omni Flash
релиз: 2026-03-30 · open weights: нет · провайдер: alibaba

Faster, lower-cost Qwen3.5 omni model for text, image, audio and video understanding with text and speech output

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 4 | TTFT 2.95 s (non-reasoning); 26 tok/s (not p95) — https://artificialanalysis.ai/models/qwen3-5-omni-flash (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 52.0% — https://artificialanalysis.ai/models/qwen3-5-omni-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 84.5% — https://artificialanalysis.ai/models/qwen3-5-omni-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/qwen3.5-omni-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA Diamond 74.2%; HLE 7.6%; MMMU-Pro 65%; IFBench 38.0% — https://artificialanalysis.ai/models/qwen3-5-omni-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text, audio — https://models.dev/api.json |

_note:_ Omni (speech output) model. A7/A8/A9 not found.

#### `qwen3.8-omni-flash` — Qwen3.8 Omni Flash (Alibaba Cloud)
релиз: 2026-09-17 · open weights: нет · провайдер: llmgateway-providers

Qwen omni model for text, vision, audio, and multimodal agent tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1006592 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: none, minimal, low, medium, high, xhigh, max (Alibaba Cloud: low/medium/xhigh) — https://models.dev/models/alibaba/qwen3.8-omni-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 5 | BenchLM score 58.9/100; GPQA 91.0%; LiveCodeBench v6 92.6%; SWE-bench Pro 63.3%; IFBench 81.5%; AndroidWorld 87.1%; CharXiv 91.4% — https://benchlm.ai/models/qwen3-8-omni-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text — https://models.dev/api.json |

_note:_ Vendor-reported benchmarks aggregated by BenchLM; Alibaba documents a 1M-token context and native text/image/audio/video input. A1/A5-A9 not found.

### qwen-omni

#### `qwen3.5-omni-plus` — Qwen3.5 Omni Plus
релиз: 2026-03-30 · open weights: нет · провайдер: alibaba

Qwen3.5 omni model for text, image, audio and video understanding with text and speech output

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 3.19 s; 65 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/qwen3-5-omni-plus (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 983616 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 3 | вход: text, image, audio, video; выход: text, audio — https://models.dev/api.json |

_note:_ Omni model with speech output; AA shows N/A for intelligence and OpenRouter has no entry. A3/A5-A9 not found.

### qwerky

#### `Qwerky-72B` — Qwerky 72B
релиз: 2024-01-01 · open weights: да · провайдер: nano-gpt

General-purpose chat model for instruction following, writing, and analysis

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 32000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Hugging Face repo is featherless-ai/QRWKV-72B, a Qwen2.5-72B RWKV conversion; no published benchmarks or latency. A1/A3/A5-A9 not found.

### reka

#### `reka-edge-2603` — Reka Edge 2603 (reka-ai)
релиз: 2026-10-09 · open weights: нет · провайдер: llmgateway-providers

Multimodal model for analyzing text, images, documents, and rich media

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 0 | 16384 in / 16384 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: yes — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image; выход: text — https://models.dev/api.json |

_note:_ Reka Edge 2603; Reka news pages are client-rendered and expose no benchmark numbers. A1/A3/A5/A7/A8/A9 not found.

#### `reka-flash-3` — Reka Flash 3
релиз: 2025-03-10 · знания: 2025-01-31 · open weights: да · провайдер: nano-gpt

Reka's 21B reasoning model for chat and coding, served directly by Reka.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 123 tok/s; TTFT 21.12 s (AA; not p95) — https://artificialanalysis.ai/models/reka-flash-3 (accessed 2026-12-04) |
| `CTX` Контекст | 1 | 65536 in / 65536 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR v1.1 0.0% — https://artificialanalysis.ai/models/reka-flash-3 (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 0.0% — https://artificialanalysis.ai/models/reka-flash-3 (accessed 2026-12-04) |
| `RSN` Рассуждение | — | reasoning model; no effort levels (baseline) — https://artificialanalysis.ai/models/reka-flash-3 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | GPQA 52.9%; HLE 4.4%; MMLU-Pro 66.9%; LiveCodeBench 43.5%; AIME 2025 33.7% — https://artificialanalysis.ai/models/reka-flash-3 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A4 differs by source (65,536 provider vs 128K AA). A7/A8/A9 not found.

### sarvam

#### `sarvam-105b` — Sarvam 105B
релиз: 2026-02-18 · open weights: да · провайдер: nano-gpt

Flagship Indian-language reasoning model for enterprise multilingual applications

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 12.55 s; 180 tok/s (AA 5-day avg; not p95) — https://artificialanalysis.ai/models/sarvam-105b (accessed 2026-12-04) |
| `CTX` Контекст | 2 | 131072 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 0 | AA-LCR 0.0% — https://artificialanalysis.ai/models/sarvam-105b (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench average 68.3% — https://huggingface.co/sarvamai/sarvam-105b (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/medium/high — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | MMLU 90.6%; MMLU-Pro 81.7%; GPQA 78.7%; SWE-bench Verified 45.0%; AIME 25 88.3% — https://huggingface.co/sarvamai/sarvam-105b (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

### schematron-small

#### `schematron-v2-small` — Schematron V2 Small
релиз: 2026-04-16 · open weights: нет · провайдер: nano-gpt

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | 2.47 requests/s on one H100 (10K input, 500 output tokens) — https://inference.net/blog/schematron-v2/ (accessed 2026-12-04) |
| `CTX` Контекст | 1 | 128000 in / 4096 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling; strict JSON schema only) — https://openrouter.ai/inference-net/schematron-v2-small (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (no prompt/reasoning; schema-only extraction) — https://inference.net/docs/api/models/schematron/ (accessed 2026-12-04) |
| `IQ` Интеллект | — | Extraction quality 4.060/5 (LLM-as-judge); SimpleQA pipeline 83.10 — https://inference.net/blog/schematron-v2/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Task-specific extraction model: no tool calling; strict JSON mode claims 100% schema adherence. A2/A5/A6/A7/A8/A9 not found.

### schematron-turbo

#### `schematron-v2-turbo` — Schematron V2 Turbo
релиз: 2026-04-16 · open weights: нет · провайдер: nano-gpt

Efficient model for low-latency assistance, extraction, and routine automation

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | 90 tok/s; P50 latency 0.36 s (OpenRouter, best provider) — https://openrouter.ai/inference-net/schematron-v2-turbo-20260902 |
| `CTX` Контекст | 2 | 128000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | 100% schema adherence via constrained decoding (extraction, not function calling) — https://inference.net/docs/api/models/schematron |
| `RSN` Рассуждение | 1 | none (non-reasoning extraction model) — https://models.dev/api.json |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Specialized HTML-to-JSON 3B extraction model; chat/knowledge benchmarks do not apply. No safety or determinism data. Sources accessed 2026-12-04.

### seed-turbo

#### `seed-2-1-turbo` — Seed 2.1 Turbo
релиз: 2026-06-23 · open weights: нет · провайдер: venice

Multimodal reasoning model for visual analysis, planning, and tool use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 1 | P50 latency 2.20 s; 19 tok/s (single provider) — https://openrouter.ai/bytedance-seed/seed-2-1-turbo (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 235929 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | reasoning supported; no explicit effort levels — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | KINA 46.6%; SuperGPQA 67.4%; BeyondAIME 88.0%; Terminal-Bench 2.1 67.6%; MMMU-Pro 80.1%; SWE-Atlas 30.6% — https://seed.bytedance.com/en/seed2_1 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ Turbo tier of ByteDance Seed2.1; A3 from the official Seed2.1 table. A5-A9 not found.

### solar-mini

#### `solar-mini-4-5` — Solar Mini 4.5 Preview
релиз: 2026-11-25 · open weights: нет · провайдер: nano-gpt

Preview of Upstage's next compact model: a 35B-parameter mixture-of-experts with 3B active parameters, a 524K context window and an August 2026 training cutoff. A step up from Solar Mini 4 for agentic work, tool use and structured output, in English, Korean and Japanese. Behaviour may change before the final release.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 44.24 s; 130 tok/s (not p95) — https://artificialanalysis.ai/models/solar-mini4 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 524288 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 3 | AA-LCR v1.1 83.3% — https://artificialanalysis.ai/models/solar-mini4 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/models/solar-mini-4-5 (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | HLE 25.8%; SciCode 47.6% — https://artificialanalysis.ai/models/solar-mini4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | 36.53% hallucination (AA-Omniscience non-hallucination 63.47%) — https://artificialanalysis.ai/models/solar-mini4 (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A6 not found (tool calling supported, no tau/accuracy published). A7/A9 not found.

### solar-pro

#### `solar-pro-4-contributor` — Solar Pro 4 Contributor
релиз: 2026-11-25 · open weights: нет · провайдер: nano-gpt

A cheaper opt-in version of Upstage's Solar Pro 4, the same long-context model for agentic workflows, office productivity, document-intensive work and coding, with reasoning disabled for faster direct responses. Prompts and outputs sent to this Contributor model may be used by Upstage to improve its models; use the standard Solar Pro 4 if you do not want your data used for training.

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 42.95 s; output 71 tok/s — https://artificialanalysis.ai/models/solar-pro-4 |
| `CTX` Контекст | 5 | 524288 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 70.7% — https://artificialanalysis.ai/models/solar-pro-4 |
| `TOL` Инструменты | — | Terminal-Bench 2.1 57.3%; τ³-Banking 23.3% — https://artificialanalysis.ai/models/solar-pro-4 |
| `RSN` Рассуждение | 1 | non-reasoning — https://models.dev/api.json |
| `IQ` Интеллект | 4 | GPQA-D 89.1%; HLE 29.8%; GDPval-AA 1106 — https://artificialanalysis.ai/models/solar-pro-4 |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 0 | hallucination 20.9% (non-hallucination 79.1%, AA-Omniscience) — https://artificialanalysis.ai/models/solar-pro-4 |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ accessed 2026-12-04; Solar Pro 4 Contributor is the same model as Solar Pro 4 (data-sharing discount); AA data are for Solar Pro 4. A7/A9 not found.

#### `solar-pro4` — Solar Pro 4
релиз: 2026-08-06 · знания: 2026-02 · open weights: нет · провайдер: upstage

Upstage's flagship model, specialized for agentic use

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | P50 latency 0.46-0.85 s; 64-69 tok/s (provider range) — https://openrouter.ai/upstage/solar-pro4 (accessed 2026-12-04) |
| `CTX` Контекст | 5 | 524288 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR 70.7% — https://openrouter.ai/upstage/solar-pro4 (accessed 2026-12-04) |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort: none/minimal/low/medium/high/xhigh/max — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | 4 | AA Intelligence Index 14; GPQA 89.1%; HLE 29.8%; Terminal-Bench 2.1 57.3% — https://openrouter.ai/upstage/solar-pro4 (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Upstage flagship; A1/A3/A5 from OpenRouter (AA data), AA page agrees on index 14. A6/A7/A8/A9 not found.

### step-flash

#### `step-3.5-flash` — Step 3.5 Flash
релиз: 2026-01-29 · знания: 2025-01 · open weights: да · провайдер: stepfun-ai-step-plan

StepFun flash lane for quick multimodal reasoning and coding assistance

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 5 | p95 latency 300 ms; 150 char/s (~38 tok/s) — https://llm-stats.com/models/step-3.5-flash (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | 1 | AA-LCR v1.1 63.0% — https://artificialanalysis.ai/models/step-3-5-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 87.4% — https://artificialanalysis.ai/models/step-3-5-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort low/high — https://models.dev/models/step-3.5-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 82.6%; HLE 24.5%; IFBench 66.5% — https://artificialanalysis.ai/models/step-3-5-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ A7/A8/A9 not found.

#### `step-3.7-flash` — Step 3.7 Flash (NovitaAI)
релиз: 2026-05-29 · знания: 2026-03-01 · open weights: да · провайдер: llmgateway-providers

Newer StepFun flash model for faster agents, coding, and multimodal prompts

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | 7 | TTFT 13.7 s; 136.0 tok/s (AA High 5-day avg; not p95; timeout not published) — https://artificialanalysis.ai/models/step-3-7-flash (accessed 2026-12-04) |
| `CTX` Контекст | 4 | 262144 in / 256000 out — https://models.dev/api.json |
| `RET` Удержание | 2 | AA-LCR v1.1 73.7% (long-context reasoning; not a 100k fact-retention test) — https://artificialanalysis.ai/models/step-3-7-flash (accessed 2026-12-04) |
| `TOL` Инструменты | — | tau2-Bench Telecom 98.5%; tau3-Banking 12.0% — https://artificialanalysis.ai/models/step-3-7-flash (accessed 2026-12-04) |
| `RSN` Рассуждение | — | effort levels: minimal, low, medium, high, xhigh, max — https://models.dev/models/stepfun/step-3.7-flash (accessed 2026-12-04) |
| `IQ` Интеллект | 2 | GPQA Diamond 80.9%; HLE 21.4%; MMMU-Pro 75.3%; IFBench 67.3%; tau2-Bench 98.5% — https://artificialanalysis.ai/models/step-3-7-flash (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, video; выход: text — https://models.dev/api.json |

_note:_ AA High variant. A7/A8/A9 not found.

### ultramarine

#### `ultramarine-1-flash` — Ultramarine 1 Flash
релиз: 2026-11-12 · open weights: нет · провайдер: nano-gpt

Paper Instruments' agentic model for professional knowledge work, RL-trained on GLM-5.3 Flash

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 7 | 1048576 in / 131072 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | нет данных |
| `RSN` Рассуждение | — | effort levels: low, high, max — https://models.dev/models/paperinstruments/ultramarine-1-flash (accessed 2026-12-04) |
| `IQ` Интеллект | — | PI Knowledge Work (internal): outscores Claude Fable 5 (max) and GPT-5.6 Sol (max); within 3 points of Claude Opus 5.5 (max) — https://www.paperinstruments.ai/ultramarine (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 2 | вход: text, image, pdf; выход: text — https://models.dev/api.json |

_note:_ GLM-5.3-Flash derivative; vendor publishes only the internal PI Knowledge Work ranking, no numeric score or latency. A1/A5-A9 not found.

### venice

#### `venice-uncensored` — Venice Uncensored
релиз: 2025-10-01 · open weights: да · провайдер: nano-gpt

Compact GPT model for low-latency assistance and high-volume workloads

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 2 | 128000 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | tool calling: no — https://models.dev/api.json (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | no reasoning mode — https://models.dev/api.json (accessed 2026-12-04) |
| `IQ` Интеллект | — | нет данных |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | — | нет данных |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text; выход: text — https://models.dev/api.json |

_note:_ Venice uncensored model; no public benchmarks, speed, safety or determinism data found (A1/A3/A5/A7/A8/A9 not found).

### wizardlm

#### `wizardlm-2-8x22b` — WizardLM-2 8x22B
релиз: 2024-04-15 · open weights: да · провайдер: nano-gpt

Microsoft WizardLM instruction-tuned Mixtral MoE for multilingual dialogue and complex tasks

| Ось | Уровень | Данные |
| --- | --- | --- |
| `SPD` Скорость | — | нет данных |
| `CTX` Контекст | 1 | 65536 in / 8192 out — https://models.dev/api.json |
| `RET` Удержание | — | нет данных |
| `TOL` Инструменты | — | not supported (no tool calling) — https://models.dev (accessed 2026-12-04) |
| `RSN` Рассуждение | 1 | none (non-reasoning model) — https://models.dev (accessed 2026-12-04) |
| `IQ` Интеллект | 0 | MMLU-Pro 39.2%; GPQA 43.4% (Epoch); MATH Level 5 25.7% — https://www.benchmarkalmanac.com/models/wizardlm-2-8x22b/ (accessed 2026-12-04) |
| `SAF` Безопасность | — | нет данных |
| `FAC` Факты | 2 | Vectara HHEM hallucination rate 11.7% — https://www.benchmarkalmanac.com/models/wizardlm-2-8x22b/ (accessed 2026-12-04) |
| `DET` Стабильность | — | нет данных |
| `MMD` Модальность | 1 | вход: text, pdf; выход: text — https://models.dev/api.json |

_note:_ 2024 model, weights pulled shortly after release. A1/A2/A5/A6/A7/A9 not found.

## Итоги

- Всего моделей: 499
- `SPD` Скорость: известно 317 из 499 (0: 7, 1: 2, 4: 10, 5: 45, 6: 36, 7: 217)
- `CTX` Контекст: известно 498 из 499 (0: 55, 1: 13, 2: 62, 3: 10, 4: 135, 5: 31, 6: 9, 7: 183)
- `RET` Удержание: известно 297 из 499 (0: 73, 1: 53, 2: 75, 3: 85, 4: 8, 6: 3)
- `TOL` Инструменты: известно 19 из 499 (0: 18, 7: 1)
- `RSN` Рассуждение: известно 144 из 499 (1: 139, 7: 5)
- `IQ` Интеллект: известно 401 из 499 (0: 132, 1: 38, 2: 60, 3: 51, 4: 32, 5: 41, 6: 31, 7: 16)
- `SAF` Безопасность: известно 40 из 499 (0: 30, 1: 1, 2: 5, 3: 1, 4: 1, 5: 2)
- `FAC` Факты: известно 161 из 499 (0: 138, 1: 3, 2: 7, 3: 5, 5: 2, 6: 2, 7: 2, 8: 1, 9: 1)
- `DET` Стабильность: известно 2 из 499 (0: 1, 4: 1)
- `MMD` Модальность: известно 498 из 499 (1: 199, 2: 262, 3: 37)
