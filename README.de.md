# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Administrationskonsole für AgentScope-Agenten, Arbeitsabläufe und Wissen

**English** | [简体中文](README.zh-CN.md)

Eine B2B-Verwaltungskonsole zur Verwaltung des gesamten Lebenszyklus von KI-Agenten, gebaut auf [AgentScope](https://github.com/agentscope-ai/agentscope). Ihre Kernidee ist eine eingebaute **Ontologie / semantische Schicht im Palantir-Stil**: sobald ein Agent an die Ontologie gebunden ist, kann er präzise semantische Abfragen und Aktionen ausführen, einschließlich Verbindungen, die in externe Systeme zurückschreiben.

- **Front-End**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (Element-Plus-Ausgabe, `apps/web-ele`), Vue 3 + TypeScript + Vite, pnpm- / Turborepo-Monorepository.
- **Backend**: ein echter FastAPI-Dienst (`server/`), direkt auf der Anwendungsschicht von AgentScope (`agentscope.create_app()`) gebaut, erweitert um eine Ontologie, Wissensbasen, Arbeitsabläufe, Veröffentlichung, Übersicht, Modellprofile je Agent und vben-kompatible Authentifizierung.

Die Oberfläche ist auf Chinesisch. Ein statisches Projekt-Wiki (chinesisch) liegt in [`wiki/`](wiki/README.md); öffnen Sie `wiki/index.html` in einem Browser.

## Screenshots

![Übersichts-Dashboard](docs/screenshots/dashboard.png)

*Übersichts-Dashboard*

![Ontologie-Verwaltung](docs/screenshots/ontology.png)

*Ontologie-Verwaltung*

![Workflow-Editor für einen Risikokontrollfluss](docs/screenshots/workflow-editor.png)

*Workflow-Editor für einen Risikokontrollfluss*

## Funktionen

- | Bereich | Was es tut |
| --- | --- |
| Agentenlebenszyklus | Agenten mit Formularen aus dem JSON-Schema des Backends anlegen / bearbeiten / löschen |
| Ontologie / semantische Schicht | Objekttypen, Eigenschaften, Verknüpfungstypen, Aktionstypen, Instanzen, Datenquellen und Verbindungszuordnungen |
| Modellprofile | Standardanmeldedaten / -modell je Agent, Erzeugungsparameter, Rückfallmodell, Berechtigungsmodus |
| Anmeldedaten und Modelle | Anmeldedaten der LLM-Anbieter (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Spielwiese | SSE-Streaming-Chat mit Werkzeugaufrufen, Begründung und menschlicher Werkzeugbestätigung |
| Multi-Agenten-Orchestrierung | Sequentielle, parallele, aggregierende, Router-, Aufseher–Arbeiter- und Übergabemuster |
| Arbeitsablauf | DAG-Leinwand im Dify-Stil (einschließlich Ontologieknoten) mit topologischer SSE-Ausführung |
| Wissensbasis | Stückelungsstrategien × Indexarten, visuelle Aufnahmepipeline, Abrufprüfung (TF-IDF) |
| Veröffentlichen | Einen Agenten als öffentliche App einfrieren (Web-App / REST / Einbettung) mit API-Schlüsseln; `POST /v1/apps/{token}/chat-messages` im Dify-Stil |
| MCP-Server | stdio- / http-MCP-Register, Umschalter je Werkzeug, Verbindungstest |
| Beobachtbarkeit | Tokenverbrauch / Kosten und Spurvertiefung nach Agent → Sitzung → Lauf |
| Mandantenfähigkeit / RBAC | Benutzer mit Administrator- / Bearbeiter- / Betrachterrollen und eigentümerbasierter Isolation |
| Zeitpläne | Cron-Zeitpläne (AgentScope `/schedule`) |
| Übersicht | Aggregierte Statistiken zu Agenten, Anmeldedaten, Sitzungen und der Ontologie |
| CLI | `agentscope-admin` für Agenten, Wissen, Abläufe, Veröffentlichung und Schlüssel |
- `docs/CONFIG-ALIGNMENT.md` ordnet jede Agenteneinstellung zwischen dem Claude Agent SDK, AgentScope 2.0 und dieser Oberfläche zu.

## Voraussetzungen

- **Front-End**: Vue 3, TypeScript, Element Plus, Vue Flow (Leinwand), CodeMirror, Vite, pnpm-Arbeitsbereiche + Turborepo (Vben Admin 5)
- **Backend**: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope-2.x-Anwendungsschicht, Redis, APScheduler, sse-starlette, httpx
- **LLM**: Standardmäßig DeepSeek (OpenAI-kompatibel), auch DashScope / OpenAI / Anthropic über AgentScope-Anmeldedaten

## Installation

Voraussetzungen: Node.js `^22.18.0 || ^24` (`.node-version` ist 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis auf `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # Backend :8000 + Front-End :5777, Strg-C stoppt beide
./start-dev.sh --seed    # zuerst Demodaten einspielen (Ontologie + Wissensbasis + RAG-Ablauf)
```

Manuell:

```bash

## Konfiguration

Backend (Umgebungspräfix `AGENTSCOPE_ADMIN_`, siehe `server/app/settings.py`):

| Variable | Standard | Zweck |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis, das der AgentScope-Speicher verwendet |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | Arbeitsbereiche je Sitzung |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | uvicorn-Optionen, die `start.sh` verwendet |

Daten: AgentScope-Zustand in Redis; Ontologie, Agentenprofile, Wissen, Arbeitsabläufe, veröffentlichte Apps und Einstellungen in SQLite (`server/data/`).

Front-End: `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Technik

- Front-End: Vue 3, TypeScript, Element Plus, Vue Flow (Canvas), CodeMirror, Vite, pnpm-Workspaces + Turborepo (Vben Admin 5)
- Backend: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope-2.x-Anwendungsschicht, Redis, APScheduler, sse-starlette, httpx
- LLM: standardmäßig DeepSeek (OpenAI-kompatibel); außerdem DashScope / OpenAI / Anthropic über AgentScope-Anmeldedaten

## Dokumentation

- [Lizenzdatei](LICENSE)

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Projekt steht unter der MIT-Lizenz. Details stehen in der Datei [LICENSE](LICENSE).
