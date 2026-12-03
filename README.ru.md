# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Консоль администрирования агентов, процессов и знаний AgentScope

**English** | [简体中文](README.zh-CN.md)

Консоль администрирования B2B для управления полным жизненным циклом ИИ-агентов, построенная на [AgentScope](https://github.com/agentscope-ai/agentscope). Её главная идея — встроенный **онтологический / семантический слой в духе Palantir**: когда агент привязан к онтологии, он может выполнять точные семантические запросы и действия, включая соединители, которые пишут обратно во внешние системы.

- **Интерфейс**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (издание Element Plus, `apps/web-ele`), Vue 3 + TypeScript + Vite, монорепозиторий pnpm / Turborepo.
- **Сервер**: настоящая служба FastAPI (`server/`), построенная напрямую на прикладном слое AgentScope (`agentscope.create_app()`), расширенная онтологией, базами знаний, рабочими процессами, публикацией, панелью, профилями моделей по агентам и совместимой с vben аутентификацией.

Интерфейс на китайском. Статическая вики проекта (на китайском) находится в [`wiki/`](wiki/README.md); откройте `wiki/index.html` в браузере.

## Снимки экрана

![Обзорная панель](docs/screenshots/dashboard.png)

*Обзорная панель*

![Управление онтологией](docs/screenshots/ontology.png)

*Управление онтологией*

![Редактор конвейера риск-контроля](docs/screenshots/workflow-editor.png)

*Редактор конвейера риск-контроля*

## Возможности

- | Область | Что делает |
| --- | --- |
| Жизненный цикл агента | Создание / правка / удаление агентов с формами, отрисованными из JSON Schema сервера |
| Онтология / семантический слой | Типы объектов, свойства, типы связей, типы действий, экземпляры, источники данных и сопоставления соединителей |
| Профили моделей | Учётные данные / модель по умолчанию для каждого агента, параметры генерации, запасная модель, режим прав |
| Учётные данные и модели | Учётные данные поставщиков LLM (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Песочница | Потоковый чат SSE с вызовами инструментов, рассуждением и человеческим подтверждением инструментов |
| Оркестрация нескольких агентов | Последовательные, параллельные, агрегирующие, маршрутизаторные, надсмотрщик–исполнитель и передающие схемы |
| Рабочий процесс | Холст DAG в стиле Dify (включая узлы онтологии) с топологическим выполнением SSE |
| База знаний | Стратегии нарезки × типы индексов, визуальный конвейер приёма, проверка поиска (TF-IDF) |
| Публикация | Зафиксировать агента как публичное приложение (веб-приложение / REST / встройка) с ключами API; `POST /v1/apps/{token}/chat-messages` в стиле Dify |
| Серверы MCP | Реестр MCP stdio / http, переключатели по инструментам, проверка связи |
| Наблюдаемость | Использование токенов / стоимость и углубление трассы по агенту → сессии → запуску |
| Мультитенантность / RBAC | Пользователи с ролями администратора / редактора / наблюдателя и изоляция по владельцу |
| Расписания | Расписания cron (AgentScope `/schedule`) |
| Панель | Сводная статистика по агентам, учётным данным, сессиям и онтологии |
| CLI | `agentscope-admin` для агентов, знаний, процессов, публикации и ключей |
- `docs/CONFIG-ALIGNMENT.md` сопоставляет каждую настройку агента между Claude Agent SDK, AgentScope 2.0 и этим интерфейсом.

## Требования

- **Интерфейс**: Vue 3, TypeScript, Element Plus, Vue Flow (холст), CodeMirror, Vite, рабочие пространства pnpm + Turborepo (Vben Admin 5)
- **Сервер**: Python 3.12, FastAPI, SQLModel (SQLite), прикладной слой AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- **LLM**: по умолчанию DeepSeek (совместим с OpenAI), также DashScope / OpenAI / Anthropic через учётные данные AgentScope

## Установка

Предпосылки: Node.js `^22.18.0 || ^24` (`.node-version` — 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis на `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # сервер :8000 + интерфейс :5777, Ctrl-C останавливает оба
./start-dev.sh --seed    # сначала засеять демонстрационные данные (онтология + база знаний + поток RAG)
```

Вручную:

```bash

## Конфигурация

Сервер (префикс окружения `AGENTSCOPE_ADMIN_`, см. `server/app/settings.py`):

| Переменная | По умолчанию | Назначение |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis, используемый хранилищем AgentScope |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | рабочие области на сеанс |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | параметры uvicorn, которые использует `start.sh` |

Данные: состояние AgentScope в Redis; онтология, профили агентов, знания, рабочие процессы, опубликованные приложения и предпочтения в SQLite (`server/data/`).

Интерфейс: `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Технологии

- Интерфейс: Vue 3, TypeScript, Element Plus, Vue Flow (холст), CodeMirror, Vite, рабочие пространства pnpm + Turborepo (Vben Admin 5)
- Сервер: Python 3.12, FastAPI, SQLModel (SQLite), прикладной слой AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- LLM: по умолчанию DeepSeek (совместим с OpenAI); также DashScope / OpenAI / Anthropic через учётные данные AgentScope

## Документация

- [Файл лицензии](LICENSE)

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

Этот проект распространяется по лицензии MIT. Подробности см. в файле [LICENSE](LICENSE).
