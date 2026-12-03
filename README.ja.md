# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AgentScope エージェント、ワークフロー、知識向けの管理コンソール

**English** | [简体中文](README.zh-CN.md)

[AgentScope](https://github.com/agentscope-ai/agentscope) 上に構築された、AI エージェントのライフサイクル全体を管理する B2B 管理コンソールです。中核の考え方は、組み込みの **Palantir 風オントロジー / 意味層**です。エージェントがオントロジーに結ばれると、外部システムへ書き戻すコネクタを含め、精密な意味照会と操作を実行できます。

- **フロントエンド**：[Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5（Element Plus 版、`apps/web-ele`）、Vue 3 + TypeScript + Vite、pnpm / Turborepo モノレポ。
- **バックエンド**：AgentScope のアプリ層（`agentscope.create_app()`）の上に直接構築した、実際の FastAPI サービス（`server/`）。オントロジー、知識ベース、ワークフロー、公開、ダッシュボード、エージェントごとのモデルプロファイル、vben 互換の認証で拡張されています。

UI は中国語です。静的なプロジェクト wiki（中国語）は [`wiki/`](wiki/README.md) にあります。ブラウザで `wiki/index.html` を開いてください。

## スクリーンショット

![概要ダッシュボード](docs/screenshots/dashboard.png)

*概要ダッシュボード*

![オントロジー管理](docs/screenshots/ontology.png)

*オントロジー管理*

![リスク管理フローのワークフローエディター](docs/screenshots/workflow-editor.png)

*リスク管理フローのワークフローエディター*

## 機能

- | 領域 | 内容 |
| --- | --- |
| エージェントのライフサイクル | バックエンドの JSON Schema から描画されるフォームでエージェントを作成 / 編集 / 削除 |
| オントロジー / 意味層 | オブジェクト型、プロパティ、リンク型、アクション型、インスタンス、データソース、コネクタ対応 |
| モデルプロファイル | エージェントごとの既定の資格情報 / モデル、生成パラメータ、フォールバックモデル、権限モード |
| 資格情報とモデル | LLM プロバイダの資格情報（OpenAI、DashScope、DeepSeek、Anthropic …） |
| プレイグラウンド | ツール呼び出し、推論、人の確認付きツール承認のある SSE ストリーミングチャット |
| マルチエージェント編成 | 逐次、並列、集約、ルータ、監督者–作業者、引き渡しのパターン |
| ワークフロー | オントロジーノードを含む Dify 風 DAG キャンバス。トポロジカルな SSE 実行 |
| 知識ベース | 分割戦略 × 索引種別、視覚的な取り込みパイプライン、検索試験（TF-IDF） |
| 公開 | エージェントを公開アプリ（Web App / REST / 埋め込み）として固定し、API キー付き。Dify 風の `POST /v1/apps/{token}/chat-messages` |
| MCP サーバ | stdio / http の MCP 登録、ツールごとの切り替え、接続試験 |
| 可観測性 | トークン使用量 / コストと、エージェント → セッション → 実行のトレース掘り下げ |
| マルチテナント / RBAC | 管理者 / 編集者 / 閲覧者の役割と、所有者ベースの分離 |
| スケジュール | Cron スケジュール（AgentScope `/schedule`） |
| ダッシュボード | エージェント、資格情報、セッション、オントロジーの集計統計 |
| CLI | エージェント、知識、ワークフロー、公開、キー向けの `agentscope-admin` |
- `docs/CONFIG-ALIGNMENT.md` は、Claude Agent SDK、AgentScope 2.0、本 UI のあいだでエージェント設定をすべて対応付けます。

## 動作環境

- **フロントエンド**：Vue 3、TypeScript、Element Plus、Vue Flow（キャンバス）、CodeMirror、Vite、pnpm ワークスペース + Turborepo（Vben Admin 5）
- **バックエンド**：Python 3.12、FastAPI、SQLModel（SQLite）、AgentScope 2.x アプリ層、Redis、APScheduler、sse-starlette、httpx
- **LLM**：既定は DeepSeek（OpenAI 互換）。AgentScope の資格情報経由で DashScope / OpenAI / Anthropic も

## インストール

前提：Node.js `^22.18.0 || ^24`（`.node-version` は 22.22.0）、pnpm ≥ 11（`packageManager: pnpm@11.2.2`）、Python 3.12、`localhost:6379` の Redis。

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # バックエンド :8000 + フロントエンド :5777、Ctrl-C で両方停止
./start-dev.sh --seed    # 先にデモデータを投入（オントロジー + 知識ベース + RAG ワークフロー）
```

手動：

```bash

## 設定

バックエンド（環境変数の接頭辞は `AGENTSCOPE_ADMIN_`。`server/app/settings.py` を参照）：

| 変数 | 既定 | 用途 |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | AgentScope の保存に使う Redis |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | セッションごとの作業領域 |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | `start.sh` が使う uvicorn のオプション |

データ：AgentScope の状態は Redis に。オントロジー、エージェントプロファイル、知識、ワークフロー、公開アプリ、好みは SQLite（`server/data/`）にあります。

フロントエンド：`apps/web-ele/.env.development`（`VITE_PORT=5777`、`VITE_GLOB_API_URL=/api`、`VITE_NITRO_MOCK=false`）。

## 技術スタック

- フロントエンド：Vue 3、TypeScript、Element Plus、Vue Flow（キャンバス）、CodeMirror、Vite、pnpm workspaces + Turborepo（Vben Admin 5）
- バックエンド：Python 3.12、FastAPI、SQLModel（SQLite）、AgentScope 2.x アプリ層、Redis、APScheduler、sse-starlette、httpx
- LLM：既定は DeepSeek（OpenAI 互換）。AgentScope の認証情報経由で DashScope / OpenAI / Anthropic にも対応

## 関連ドキュメント

- [ライセンスファイル](LICENSE)

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このプロジェクトは MIT ライセンスです。詳細は [LICENSE](LICENSE) を参照してください。
