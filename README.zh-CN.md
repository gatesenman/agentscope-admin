# AgentScope Admin

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AgentScope Admin — 智能体、工作流与知识库管理控制台

[English](README.md) | **简体中文**

**AgentScope Admin** 是一个面向 B 端的智能体（Agent）全生命周期管理后台，基于 [AgentScope](https://github.com/agentscope-ai/agentscope) 构建。核心特色是内置一套 **Palantir 风格的本体 / 语义层（Ontology）**：智能体绑定本体后，即可进行精确的语义查询与动作执行（含连接器写回外部系统）。

- **前端**：基于 [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5（Element Plus 版，`apps/web-ele`），Vue 3 + TypeScript + Vite，pnpm / Turborepo monorepo。
- **后端**：真实的 FastAPI 服务（`server/`），直接构建在 AgentScope 应用层（`agentscope.create_app()`）之上，扩展了本体、知识库、工作流、发布、看板、智能体模型配置以及兼容 vben 的登录接口。

项目 Wiki 是一套静态站点，位于 [`wiki/`](wiki/README.md)，用浏览器打开 `wiki/index.html` 即可离线阅读。

## 界面截图

![概览仪表盘](docs/screenshots/dashboard.png)

*概览仪表盘*

![本体管理](docs/screenshots/ontology.png)

*本体管理*

![风控问答工作流编排](docs/screenshots/workflow-editor.png)

*风控问答工作流编排*

## 功能特性

- | 模块 | 说明 |
| --- | --- |
| 智能体生命周期 | 基于后端 JSON Schema 动态渲染表单，创建 / 编辑 / 删除智能体 |
| 本体 / 语义层 | 对象类型、属性、连接类型、动作类型、实例，以及数据源与连接器映射 |
| 模型配置 | 每个智能体的默认凭证 / 模型、生成参数、兜底模型、权限模式 |
| 凭证与模型 | LLM 厂商凭证（OpenAI、DashScope、DeepSeek、Anthropic……） |
| 调试台 Playground | SSE 流式对话 + 工具调用 / 思考链 + 人在环工具确认 |
| 多智能体编排 | 顺序、并行、聚合、路由、主管-工人、交接 6 种模式 |
| 工作流编排 | Dify 风格 DAG 画布（含本体操作节点）+ 拓扑 SSE 执行 |
| 知识库 | 分块策略 × 索引方式、可视化入库流水线、召回测试（TF-IDF） |
| 发布 | 把智能体冻结为公开应用（Web App / REST / 嵌入）+ API Key；Dify 风格 `POST /v1/apps/{token}/chat-messages` |
| MCP 服务器 | stdio / http MCP 注册表、工具开关、连通测试 |
| 可观测性 | Token 用量 / 成本，按智能体 → 会话 → 执行链路下钻 trace |
| 多租户 / RBAC | 用户 + admin / editor / viewer 角色，按 owner 隔离 |
| 定时任务 | cron 调度（基于 AgentScope `/schedule`） |
| 看板 | 跨智能体、凭证、会话、本体的聚合统计 |
| 命令行 | `agentscope-admin`：智能体、知识库、工作流、发布、密钥 |
- `docs/CONFIG-ALIGNMENT.md` 逐项对照了 Claude Agent SDK、AgentScope 2.0 与本平台 UI 的智能体配置项。

## 运行环境

- **前端**：Vue 3、TypeScript、Element Plus、Vue Flow（画布）、CodeMirror、Vite、pnpm workspace + Turborepo（Vben Admin 5）
- **后端**：Python 3.12、FastAPI、SQLModel（SQLite）、AgentScope 2.x 应用层、Redis、APScheduler、sse-starlette、httpx
- **LLM**：默认 DeepSeek（兼容 OpenAI 接口），也可通过 AgentScope 凭证接入 DashScope / OpenAI / Anthropic 等

## 安装

前置依赖：Node.js `^22.18.0 || ^24`（`.node-version` 为 22.22.0）、pnpm ≥ 11（`packageManager: pnpm@11.2.2`）、Python 3.12、本地 Redis（`localhost:6379`）。

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # 后端 :8000 + 前端 :5777，Ctrl-C 同时停止
./start-dev.sh --seed    # 先灌入演示数据（本体 + 知识库 + RAG 工作流）再启动
```

手动启动：

```bash

## 配置

后端（环境变量前缀 `AGENTSCOPE_ADMIN_`，见 `server/app/settings.py`）：

| 变量 | 默认值 | 用途 |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | AgentScope 存储使用的 Redis |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | 会话工作区目录 |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | `start.sh` 使用的 uvicorn 参数 |

数据：AgentScope 自身状态存 Redis；本体、智能体配置、知识库、工作流、发布应用、偏好设置存 SQLite（`server/data/`）。

前端：`apps/web-ele/.env.development`（`VITE_PORT=5777`、`VITE_GLOB_API_URL=/api`、`VITE_NITRO_MOCK=false`）。

## 技术栈

- Front end: Vue 3, TypeScript, Element Plus, Vue Flow (canvas), CodeMirror, Vite, pnpm workspaces + Turborepo (Vben Admin 5)
- Back end: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope 2.x app layer, Redis, APScheduler, sse-starlette, httpx
- LLM: DeepSeek by default (OpenAI-compatible), also DashScope / OpenAI / Anthropic via AgentScope credentials

## 相关文档

- [许可证文件](LICENSE)

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/agentscope-admin/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。
