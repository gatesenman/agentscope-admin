# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Console d'administration pour les agents, flux de travail et connaissances AgentScope

**English** | [简体中文](README.zh-CN.md)

Une console d'administration B2B pour gérer tout le cycle de vie des agents IA, construite sur [AgentScope](https://github.com/agentscope-ai/agentscope). Son idée centrale est une **ontologie / couche sémantique façon Palantir** intégrée : une fois qu'un agent est lié à l'ontologie, il peut exécuter des requêtes et des actions sémantiques précises, y compris des connecteurs qui écrivent en retour vers des systèmes externes.

- **Front-end** : [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5 (édition Element Plus, `apps/web-ele`), Vue 3 + TypeScript + Vite, monodépôt pnpm / Turborepo.
- **Serveur** : un vrai service FastAPI (`server/`) construit directement sur la couche d'application d'AgentScope (`agentscope.create_app()`), étendu avec une ontologie, des bases de connaissances, des flux de travail, la publication, un tableau de bord, des profils de modèle par agent et une authentification compatible vben.

L'IU est en chinois. Un wiki de projet statique (en chinois) vit dans [`wiki/`](wiki/README.md) ; ouvrez `wiki/index.html` dans un navigateur.

## Captures d'écran

![Tableau de bord d’aperçu](docs/screenshots/dashboard.png)

*Tableau de bord d’aperçu*

![Gestion de l’ontologie](docs/screenshots/ontology.png)

*Gestion de l’ontologie*

![Éditeur de workflow pour un flux de contrôle des risques](docs/screenshots/workflow-editor.png)

*Éditeur de workflow pour un flux de contrôle des risques*

## Fonctionnalités

- | Domaine | Ce qu'il fait |
| --- | --- |
| Cycle de vie de l'agent | Créer / éditer / supprimer des agents avec des formulaires rendus depuis le JSON Schema du serveur |
| Ontologie / couche sémantique | Types d'objet, propriétés, types de lien, types d'action, instances, sources de données et correspondances de connecteurs |
| Profils de modèle | Identifiant / modèle par défaut par agent, paramètres de génération, modèle de repli, mode d'autorisation |
| Identifiants et modèles | Identifiants de fournisseurs LLM (OpenAI, DashScope, DeepSeek, Anthropic …) |
| Aire de jeu | Discussion en flux SSE avec appels d'outils, raisonnement et confirmation humaine des outils |
| Orchestration multi-agents | Motifs séquentiel, parallèle, agrégé, routeur, superviseur–ouvrier et de passation |
| Flux de travail | Toile DAG façon Dify (y compris des nœuds d'ontologie) avec exécution SSE topologique |
| Base de connaissances | Stratégies de découpage × types d'index, pipeline d'ingestion visuelle, test de recherche (TF-IDF) |
| Publier | Figer un agent comme application publique (application web / REST / intégration) avec des clés d'API ; `POST /v1/apps/{token}/chat-messages` façon Dify |
| Serveurs MCP | Registre MCP stdio / http, bascules par outil, test de connectivité |
| Observabilité | Usage de jetons / coût et forage de traces par agent → session → exécution |
| Multilocataire / RBAC | Utilisateurs aux rôles administrateur / éditeur / lecteur et isolation basée sur le propriétaire |
| Planifications | Planifications cron (AgentScope `/schedule`) |
| Tableau de bord | Statistiques agrégées des agents, identifiants, sessions et de l'ontologie |
| CLI | `agentscope-admin` pour les agents, les connaissances, les flux, la publication et les clés |
- `docs/CONFIG-ALIGNMENT.md` fait correspondre chaque réglage d'agent entre le Claude Agent SDK, AgentScope 2.0 et cette IU.

## Prérequis

- **Front-end** : Vue 3, TypeScript, Element Plus, Vue Flow (toile), CodeMirror, Vite, espaces de travail pnpm + Turborepo (Vben Admin 5)
- **Serveur** : Python 3.12, FastAPI, SQLModel (SQLite), couche d'application AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- **LLM** : DeepSeek par défaut (compatible OpenAI), aussi DashScope / OpenAI / Anthropic via les identifiants AgentScope

## Installation

Prérequis : Node.js `^22.18.0 || ^24` (`.node-version` est 22.22.0), pnpm ≥ 11 (`packageManager: pnpm@11.2.2`), Python 3.12, Redis sur `localhost:6379`.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # serveur :8000 + front-end :5777, Ctrl-C arrête les deux
./start-dev.sh --seed    # d'abord ensemencer des données de démo (ontologie + base de connaissances + flux RAG)
```

Manuel :

```bash

## Configuration

Serveur (préfixe d'environnement `AGENTSCOPE_ADMIN_`, voir `server/app/settings.py`) :

| Variable | Par défaut | Objet |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | Redis utilisé par le stockage AgentScope |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | espaces de travail par session |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | options uvicorn utilisées par `start.sh` |

Données : l'état AgentScope est dans Redis ; l'ontologie, les profils d'agents, les connaissances, les flux de travail, les applications publiées et les préférences sont dans SQLite (`server/data/`).

Front-end : `apps/web-ele/.env.development` (`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## Pile technique

- Front-end : Vue 3, TypeScript, Element Plus, Vue Flow (toile), CodeMirror, Vite, espaces de travail pnpm + Turborepo (Vben Admin 5)
- Serveur : Python 3.12, FastAPI, SQLModel (SQLite), couche d'application AgentScope 2.x, Redis, APScheduler, sse-starlette, httpx
- LLM : DeepSeek par défaut (compatible OpenAI) ; aussi DashScope / OpenAI / Anthropic via les identifiants AgentScope

## Documentation

- [Fichier de licence](LICENSE)

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce projet est placé sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour les détails.
