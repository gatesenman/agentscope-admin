# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Consola de administração para agentes, fluxos de trabalho e conhecimento do AgentScope

**English** | [简体中文](README.zh-CN.md)

Uma consola de administração B2B para gerir o ciclo de vida completo dos agentes de IA, construída sobre o [AgentScope](https://github.com/agentscope-ai/agentscope). A ideia central é uma **ontologia / camada semântica ao estilo Palantir** integrada: quando um agente está ligado à ontologia, pode executar consultas e ações semânticas precisas, incluindo conectores que escrevem de volta para sistemas externos.

- **Front-end**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (edição Element Plus, `apps/web-ele`), Vue 3 + TypeScript + Vite, monorepositório pnpm / Turborepo.
- **Servidor**: um serviço FastAPI real (`server/`) construído diretamente sobre a camada de aplicação do AgentScope (`agentscope.create_app()`), alargado com uma ontologia, bases de conhecimento, fluxos de trabalho, publicação, painel, perfis de modelo por agente e autenticação compatível com vben.

A IU está em chinês. Uma wiki estática do projeto (em chinês) vive em [`wiki/`](wiki/README.md); abra `wiki/index.html` num navegador.

## Capturas de ecrã

![Painel de visão geral](docs/screenshots/dashboard.png)

*Painel de visão geral*

![Gestão da ontologia](docs/screenshots/ontology.png)

*Gestão da ontologia*

![Editor de fluxo de trabalho de controlo de risco](docs/screenshots/workflow-editor.png)

*Editor de fluxo de trabalho de controlo de risco*

## Funcionalidades

- | Área | O que faz |
| --- | --- |
| Ciclo de vida do agente | Criar / editar / eliminar agentes com formulários renderizados a partir do JSON Schema do servidor |
| Ontologia / camada semântica | Tipos de objeto, propriedades, tipos de ligação, tipos de ação, instâncias, fontes de dados e mapeamentos de conectores |
| Perfis de modelo | Credencial / modelo predefinido por agente, parâmetros de geração, modelo de recurso, modo de permissão |
| Credenciais e modelos | Credenciais de fornecedores LLM (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Parque de testes | Conversa em fluxo SSE com chamadas de ferramentas, raciocínio e confirmação humana de ferramentas |
| Orquestração multiagente | Padrões sequencial, paralelo, agregado, encaminhador, supervisor–trabalhador e de entrega |
| Fluxo de trabalho | Tela DAG ao estilo Dify (incluindo nós de ontologia) com execução SSE topológica |
| Base de conhecimento | Estratégias de fragmentação × tipos de índice, canal de ingestão visual, teste de recuperação (TF-IDF) |
| Publicar | Congelar um agente como aplicação pública (aplicação web / REST / incorporação) com chaves de API; `POST /v1/apps/{token}/chat-messages` ao estilo Dify |
| Servidores MCP | Registo MCP stdio / http, comutadores por ferramenta, teste de conectividade |
| Observabilidade | Uso de tokens / custo e aprofundamento de rasto por agente → sessão → execução |
| Multilocatário / RBAC | Utilizadores com papéis de administrador / editor / visualizador e isolamento baseado no proprietário |
| Calendários | Calendários cron (AgentScope `/schedule`) |
| Painel | Estatísticas agregadas de agentes, credenciais, sessões e a ontologia |
| CLI | `agentscope-admin` para agentes, conhecimento, fluxos, publicação e chaves |
- `docs/CONFIG-ALIGNMENT.md` mapeia cada definição de agente entre o Claude Agent SDK, o AgentScope 2.0 e esta IU.

## Requisitos

- **Front-end**: Vue 3, TypeScript, Element Plus, Vue Flow (tela), CodeMirror, Vite, espaços de trabalho pnpm + Turborepo (Vben Admin 5)
- **Servidor**: Python 3.12, FastAPI, SQLModel (SQLite), camada de aplicação AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- **LLM**: DeepSeek por predefinição (compatível com OpenAI), também DashScope / OpenAI / Anthropic através de credenciais AgentScope

## Instalação

Pré-requisitos: Node.js `^22.18.0 || ^24` (`.node-version` é 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis em `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # servidor :8000 + front-end :5777, Ctrl-C interrompe ambos
./start-dev.sh --seed    # primeiro semear dados de demonstração (ontologia + base de conhecimento + fluxo RAG)
```

Manual:

```bash

## Configuração

Servidor (prefixo de ambiente `AGENTSCOPE_ADMIN_`, ver `server/app/settings.py`):

| Variável | Predefinição | Objetivo |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis usado pelo armazenamento AgentScope |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | espaços de trabalho por sessão |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | opções uvicorn usadas por `start.sh` |

Dados: o estado do AgentScope está no Redis; ontologia, perfis de agentes, conhecimento, fluxos de trabalho, aplicações publicadas e preferências estão no SQLite (`server/data/`).

Front-end: `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Stack tecnológica

- Front-end: Vue 3, TypeScript, Element Plus, Vue Flow (tela), CodeMirror, Vite, espaços de trabalho pnpm + Turborepo (Vben Admin 5)
- Servidor: Python 3.12, FastAPI, SQLModel (SQLite), camada de aplicação AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- LLM: DeepSeek por predefinição (compatível com OpenAI); também DashScope / OpenAI / Anthropic através das credenciais AgentScope

## Documentação

- [Ficheiro de licença](LICENSE)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este projeto é licenciado sob a licença MIT. Consulte o ficheiro [LICENSE](LICENSE) para mais pormenores.
