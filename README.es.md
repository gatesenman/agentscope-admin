# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Consola de administración para agentes, flujos de trabajo y conocimiento de AgentScope

**English** | [简体中文](README.zh-CN.md)

Una consola de administración B2B para gestionar el ciclo de vida completo de los agentes de IA, construida sobre [AgentScope](https://github.com/agentscope-ai/agentscope). Su idea central es una **ontología / capa semántica al estilo Palantir** integrada: una vez que un agente está vinculado a la ontología, puede ejecutar consultas y acciones semánticas precisas, incluidos conectores que escriben de vuelta en sistemas externos.

- **Front-end**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (edición Element Plus, `apps/web-ele`), Vue 3 + TypeScript + Vite, monorepositorio pnpm / Turborepo.
- **Servidor**: un servicio FastAPI real (`server/`) construido directamente sobre la capa de aplicación de AgentScope (`agentscope.create_app()`), ampliado con una ontología, bases de conocimiento, flujos de trabajo, publicación, tablero, perfiles de modelo por agente y autenticación compatible con vben.

La IU está en chino. Una wiki estática del proyecto (en chino) vive en [`wiki/`](wiki/README.md); abra `wiki/index.html` en un navegador.

## Capturas de pantalla

![Panel de resumen](docs/screenshots/dashboard.png)

*Panel de resumen*

![Gestión de la ontología](docs/screenshots/ontology.png)

*Gestión de la ontología*

![Editor de flujo de trabajo de control de riesgos](docs/screenshots/workflow-editor.png)

*Editor de flujo de trabajo de control de riesgos*

## Funciones

- | Área | Qué hace |
| --- | --- |
| Ciclo de vida del agente | Crear / editar / eliminar agentes con formularios renderizados desde el JSON Schema del servidor |
| Ontología / capa semántica | Tipos de objeto, propiedades, tipos de enlace, tipos de acción, instancias, fuentes de datos y asignaciones de conectores |
| Perfiles de modelo | Credencial / modelo por defecto por agente, parámetros de generación, modelo de respaldo, modo de permiso |
| Credenciales y modelos | Credenciales de proveedores LLM (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Patio de pruebas | Chat en flujo SSE con llamadas a herramientas, razonamiento y confirmación humana de herramientas |
| Orquestación multiagente | Patrones secuencial, paralelo, agregado, enrutador, supervisor–trabajador y de entrega |
| Flujo de trabajo | Lienzo DAG al estilo Dify (incluidos nodos de ontología) con ejecución SSE topológica |
| Base de conocimiento | Estrategias de troceo × tipos de índice, canal de ingestión visual, prueba de recuperación (TF-IDF) |
| Publicar | Congelar un agente como aplicación pública (aplicación web / REST / incrustación) con claves de API; `POST /v1/apps/{token}/chat-messages` al estilo Dify |
| Servidores MCP | Registro MCP stdio / http, conmutadores por herramienta, prueba de conectividad |
| Observabilidad | Uso de tokens / coste y desglose de trazas por agente → sesión → ejecución |
| Multitenencia / RBAC | Usuarios con roles de administrador / editor / visor y aislamiento basado en el propietario |
| Programaciones | Programaciones cron (AgentScope `/schedule`) |
| Tablero | Estadísticas agregadas de agentes, credenciales, sesiones y la ontología |
| CLI | `agentscope-admin` para agentes, conocimiento, flujos, publicación y claves |
- `docs/CONFIG-ALIGNMENT.md` asigna cada ajuste de agente entre el Claude Agent SDK, AgentScope 2.0 y esta IU.

## Requisitos

- **Front-end**: Vue 3, TypeScript, Element Plus, Vue Flow (lienzo), CodeMirror, Vite, espacios de trabajo pnpm + Turborepo (Vben Admin 5)
- **Servidor**: Python 3.12, FastAPI, SQLModel (SQLite), capa de aplicación AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- **LLM**: DeepSeek por defecto (compatible con OpenAI), también DashScope / OpenAI / Anthropic a través de credenciales AgentScope

## Instalación

Requisitos previos: Node.js `^22.18.0 || ^24` (`.node-version` es 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis en `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # servidor :8000 + front-end :5777, Ctrl-C detiene ambos
./start-dev.sh --seed    # sembrar primero datos de demostración (ontología + base de conocimiento + flujo RAG)
```

Manual:

```bash

## Configuración

Servidor (prefijo de entorno `AGENTSCOPE_ADMIN_`, véase `server/app/settings.py`):

| Variable | Predeterminado | Propósito |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis usado por el almacenamiento de AgentScope |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | espacios de trabajo por sesión |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | opciones de uvicorn usadas por `start.sh` |

Datos: el estado de AgentScope está en Redis; ontología, perfiles de agentes, conocimiento, flujos de trabajo, aplicaciones publicadas y preferencias están en SQLite (`server/data/`).

Front-end: `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Stack tecnológico

- Front-end: Vue 3, TypeScript, Element Plus, Vue Flow (lienzo), CodeMirror, Vite, espacios de trabajo pnpm + Turborepo (Vben Admin 5)
- Servidor: Python 3.12, FastAPI, SQLModel (SQLite), capa de aplicación AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- LLM: DeepSeek por defecto (compatible con OpenAI); también DashScope / OpenAI / Anthropic a través de las credenciales de AgentScope

## Documentación

- [Archivo de licencia](LICENSE)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este proyecto se publica bajo la licencia MIT. Consulte el archivo [LICENSE](LICENSE) para más detalles.
