# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AgentScope Admin — 智能體、工作流與知識庫管理控制臺

[English](README.md) | **簡體中文**

**AgentScope Admin** 是一個面向 B 端的智能體（Agent）全生命周期管理後臺，基於 [AgentScope](https://github.com/agentscope-ai/agentscope) 構建。核心特色是內建一套 **Palantir 風格的本體 / 語義層（Ontology）**：智能體綁定本體後，即可進行精確的語義查詢與動作執行（含連接器寫回外部系統）。

- **前端**：基於 [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5（Element Plus 版，`apps/web-ele`），Vue 3 + TypeScript + Vite，pnpm / Turborepo monorepo。
- **後端**：真實的 FastAPI 服務（`server/`），直接構建在 AgentScope 應用層（`agentscope.create_app()`）之上，擴展了本體、知識庫、工作流、發布、看板、智能體模型配置以及相容 vben 的登入接口。

項目 Wiki 是一套靜態站點，位於 [`wiki/`](wiki/README.md)，用瀏覽器打開 `wiki/index.html` 即可離線閱讀。

## 介面截圖

![概覽儀錶盤](docs/screenshots/dashboard.png)

*概覽儀錶盤*

![本體管理](docs/screenshots/ontology.png)

*本體管理*

![風控問答工作流編排](docs/screenshots/workflow-editor.png)

*風控問答工作流編排*

## 功能特色

- | 模塊 | 說明 |
| --- | --- |
| 智能體生命周期 | 基於後端 JSON Schema 動態渲染表單，創建 / 編輯 / 刪除智能體 |
| 本體 / 語義層 | 對象類型、屬性、連接類型、動作類型、實例，以及資料源與連接器映射 |
| 模型配置 | 每個智能體的預設憑證 / 模型、生成參數、兜底模型、權限模式 |
| 憑證與模型 | LLM 廠商憑證（OpenAI、DashScope、DeepSeek、Anthropic……） |
| 偵錯臺 Playground | SSE 流式對話 + 工具調用 / 思考鏈 + 人在環工具確認 |
| 多智能體編排 | 順序、並行、聚合、路由、主管-工人、交接 6 種模式 |
| 工作流編排 | Dify 風格 DAG 畫布（含本體操作節點）+ 拓撲 SSE 執行 |
| 知識庫 | 分塊策略 × 索引方式、可視化入庫流水線、召回測試（TF-IDF） |
| 發布 | 把智能體凍結爲公開應用（Web App / REST / 嵌入）+ API Key；Dify 風格 `POST /v1/apps/{token}/chat-messages` |
| MCP 伺服器 | stdio / http MCP 註冊表、工具開關、連通測試 |
| 可觀測性 | Token 用量 / 成本，按智能體 → 會話 → 執行鏈路下鑽 trace |
| 多租戶 / RBAC | 使用者 + admin / editor / viewer 角色，按 owner 隔離 |
| 定時任務 | cron 調度（基於 AgentScope `/schedule`） |
| 看板 | 跨智能體、憑證、會話、本體的聚合統計 |
| 命令行 | `agentscope-admin`：智能體、知識庫、工作流、發布、密鑰 |
- `docs/CONFIG-ALIGNMENT.md` 逐項對照了 Claude Agent SDK、AgentScope 2.0 與本平臺 UI 的智能體配置項。

## 執行環境

- **前端**：Vue 3、TypeScript、Element Plus、Vue Flow（畫布）、CodeMirror、Vite、pnpm workspace + Turborepo（Vben Admin 5）
- **後端**：Python 3.12、FastAPI、SQLModel（SQLite）、AgentScope 2.x 應用層、Redis、APScheduler、sse-starlette、httpx
- **LLM**：預設 DeepSeek（相容 OpenAI 接口），也可通過 AgentScope 憑證接入 DashScope / OpenAI / Anthropic 等

## 安裝

前置依賴：Node.js `^22.18.0 || ^24`（`.node-version` 爲 22.22.0）、pnpm ≥ 11（`packageManager: pnpm@11.2.2`）、Python 3.12、本地 Redis（`localhost:6379`）。

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # 後端 :8000 + 前端 :5777，Ctrl-C 同時停止
./start-dev.sh --seed    # 先灌入演示資料（本體 + 知識庫 + RAG 工作流）再啓動
```

手動啓動：

```bash

## 設定

後端（環境變量前綴 `AGENTSCOPE_ADMIN_`，見 `server/app/settings.py`）：

| 變量 | 預設值 | 用途 |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | AgentScope 存儲使用的 Redis |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | 會話工作區目錄 |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | `start.sh` 使用的 uvicorn 參數 |

資料：AgentScope 自身狀態存 Redis；本體、智能體配置、知識庫、工作流、發布應用、偏好設置存 SQLite（`server/data/`）。

前端：`apps/web-ele/.env.development`（`VITE_PORT=5777`、`VITE_GLOB_API_URL=/api`、`VITE_NITRO_MOCK=false`）。

## 技術棧

- Front end: Vue 3, TypeScript, Element Plus, Vue Flow (canvas), CodeMirror, Vite, pnpm workspaces + Turborepo (Vben Admin 5)
- Back end: Python 3.12, FastAPI, SQLModel (SQLite), AgentScope 2.x app layer, Redis, APScheduler, sse-starlette, httpx
- LLM: DeepSeek by default (OpenAI-compatible), also DashScope / OpenAI / Anthropic via AgentScope credentials

## 相關文件

- [許可證文件](LICENSE)

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/agentscope-admin/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。
