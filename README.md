# AgentScope Admin

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Admin console for AgentScope agents, workflows, and knowledge

**English** | [简体中文](README.zh-CN.md)

A B2B admin console for managing the full lifecycle of AI agents, built on [AgentScope](https://github.com/agentscope-ai/agentscope). Its core idea is a built-in **Palantir-style ontology / semantic layer**: once an agent is bound to the ontology, it can run precise semantic queries and actions, including connectors that write back to external systems.

- **Front end**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (Element Plus edition, `apps/web-ele`), Vue 3 + TypeScript + Vite, pnpm / Turborepo monorepo.
- **Back end**: a real FastAPI service (`server/`) built directly on AgentScope's app layer (`agentscope.create_app()`), extended with an ontology, knowledge bases, workflows, publishing, dashboard, per-agent model profiles and vben-compatible auth.

The UI is in Chinese. A static project wiki (Chinese) lives in [`wiki/`](wiki/README.md); open `wiki/index.html` in a browser.

## Screenshots

![Overview dashboard](docs/screenshots/dashboard.png)

*Overview dashboard*

![Ontology management](docs/screenshots/ontology.png)

*Ontology management*

![Workflow editor for a risk-control flow](docs/screenshots/workflow-editor.png)

*Workflow editor for a risk-control flow*

## Features

- | Area | What it does |
| --- | --- |
| Agent lifecycle | Create / edit / delete agents with forms rendered from the backend JSON Schema |
| Ontology / semantic layer | Object types, properties, link types, action types, instances, data sources and connector mappings |
| Model profiles | Per-agent default credential / model, generation parameters, fallback model, permission mode |
| Credentials & models | LLM provider credentials (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Playground | SSE streaming chat with tool calls, reasoning and human-in-the-loop tool confirmation |
| Multi-agent orchestration | Sequential, parallel, aggregate, router, supervisor–worker and handoff patterns |
| Workflow | Dify-style DAG canvas (including ontology nodes) with topological SSE execution |
| Knowledge base | Chunking strategies × index types, visual ingestion pipeline, retrieval test (TF-IDF) |
| Publish | Freeze an agent as a public app (Web App / REST / embed) with API keys; Dify-style `POST /v1/apps/{token}/chat-messages` |
| MCP servers | stdio / http MCP registry, per-tool toggles, connectivity test |
| Observability | Token usage / cost and trace drill-down by agent → session → run |
| Multi-tenant / RBAC | Users with admin / editor / viewer roles and owner-based isolation |
| Schedules | Cron schedules (AgentScope `/schedule`) |
| Dashboard | Aggregate stats across agents, credentials, sessions and the ontology |
| CLI | `agentscope-admin` for agents, knowledge, workflows, publishing and keys |
- `docs/CONFIG-ALIGNMENT.md` maps every agent setting between the Claude Agent SDK, AgentScope 2.0 and this UI.

## Requirements

- **Front end**: Vue 3, TypeScript, Element Plus, Vue Flow (canvas), CodeMirror, Vite, pnpm workspaces + Turborepo (Vben Admin 5)
- **Back end**: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope 2.x app layer, Redis, APScheduler, sse-starlette, httpx
- **LLM**: DeepSeek by default (OpenAI-compatible), also DashScope / OpenAI / Anthropic via AgentScope credentials

## Installation

Prerequisites: Node.js `^22.18.0 || ^24` (`.node-version` is 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis on `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # backend :8000 + frontend :5777, Ctrl-C stops both
./start-dev.sh --seed    # seed demo data first (ontology + knowledge base + RAG workflow)
```

Manual:

```bash

## Configuration

Back end (env prefix `AGENTSCOPE_ADMIN_`, see `server/app/settings.py`):

| Variable | Default | Purpose |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis used by AgentScope storage |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | per-session workspaces |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | uvicorn options used by `start.sh` |

Data: AgentScope state in Redis; ontology, agent profiles, knowledge, workflows, published apps and preferences in SQLite (`server/data/`).

Front end: `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Tech stack

- Front end: Vue 3, TypeScript, Element Plus, Vue Flow (canvas), CodeMirror, Vite, pnpm workspaces + Turborepo (Vben Admin 5)
- Back end: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope 2.x app layer, Redis, APScheduler, sse-starlette, httpx
- LLM: DeepSeek by default (OpenAI-compatible), also DashScope / OpenAI / Anthropic via AgentScope credentials

## Documentation

- [License file](LICENSE)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/agentscope-admin/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.
