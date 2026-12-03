# AgentScope Admin

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

AgentScope 에이전트, 워크플로, 지식을 위한 관리 콘솔

**English** | [简体中文](README.zh-CN.md)

[AgentScope](https://github.com/agentscope-ai/agentscope) 위에 만든, AI 에이전트 수명 주기 전체를 관리하는 B2B 관리 콘솔입니다. 핵심 생각은 내장 **Palantir 스타일 온톨로지 / 의미 계층**입니다. 에이전트가 온톨로지에 묶이면, 외부 시스템에 다시 쓰는 커넥터를 포함하여 정밀한 의미 질의와 동작을 실행할 수 있습니다.

- **프론트엔드**: [Vue Vben Admin](https://github.com/vbenjs/vue-vben-admin) 5(Element Plus 판, `apps/web-ele`), Vue 3 + TypeScript + Vite, pnpm / Turborepo 모노레포.
- **백엔드**: AgentScope 앱 계층(`agentscope.create_app()`) 위에 직접 만든 실제 FastAPI 서비스(`server/`). 온톨로지, 지식 베이스, 워크플로, 게시, 대시보드, 에이전트별 모델 프로필, vben 호환 인증으로 확장되어 있습니다.

UI는 중국어입니다. 정적 프로젝트 위키(중국어)는 [`wiki/`](wiki/README.md)에 있습니다. 브라우저에서 `wiki/index.html`을 여세요.

## 스크린샷

![개요 대시보드](docs/screenshots/dashboard.png)

*개요 대시보드*

![온톨로지 관리](docs/screenshots/ontology.png)

*온톨로지 관리*

![리스크 관리 워크플로 편집기](docs/screenshots/workflow-editor.png)

*리스크 관리 워크플로 편집기*

## 기능

- | 영역 | 하는 일 |
| --- | --- |
| 에이전트 수명 주기 | 백엔드 JSON Schema에서 렌더링된 양식으로 에이전트 만들기 / 편집 / 삭제 |
| 온톨로지 / 의미 계층 | 객체 유형, 속성, 링크 유형, 동작 유형, 인스턴스, 데이터 소스, 커넥터 매핑 |
| 모델 프로필 | 에이전트별 기본 자격 증명 / 모델, 생성 매개변수, 대체 모델, 권한 모드 |
| 자격 증명과 모델 | LLM 제공자 자격 증명(OpenAI, DashScope, DeepSeek, Anthropic …) |
| 플레이그라운드 | 도구 호출, 추론, 사람 확인이 있는 도구 승인이 있는 SSE 스트리밍 채팅 |
| 다중 에이전트 조율 | 순차, 병렬, 집계, 라우터, 감독자–작업자, 인계 패턴 |
| 워크플로 | 온톨로지 노드를 포함하는 Dify 스타일 DAG 캔버스. 위상적 SSE 실행 |
| 지식 베이스 | 청크 전략 × 색인 유형, 시각적 수집 파이프라인, 검색 테스트(TF-IDF) |
| 게시 | 에이전트를 공개 앱(Web App / REST / 삽입)으로 고정하고 API 키 포함. Dify 스타일 `POST /v1/apps/{token}/chat-messages` |
| MCP 서버 | stdio / http MCP 레지스트리, 도구별 전환, 연결 테스트 |
| 관찰 가능성 | 토큰 사용량 / 비용과 에이전트 → 세션 → 실행의 추적 드릴다운 |
| 다중 테넌트 / RBAC | 관리자 / 편집자 / 열람자 역할과 소유자 기반 격리 |
| 일정 | Cron 일정(AgentScope `/schedule`) |
| 대시보드 | 에이전트, 자격 증명, 세션, 온톨로지의 집계 통계 |
| CLI | 에이전트, 지식, 워크플로, 게시, 키를 위한 `agentscope-admin` |
- `docs/CONFIG-ALIGNMENT.md`는 Claude Agent SDK, AgentScope 2.0, 이 UI 사이에서 모든 에이전트 설정을 대응시킵니다.

## 요구 사항

- **프론트엔드**: Vue 3, TypeScript, Element Plus, Vue Flow(캔버스), CodeMirror, Vite, pnpm 작업 공간 + Turborepo(Vben Admin 5)
- **백엔드**: Python 3.12, FastAPI, SQLModel(SQLite), AgentScope 2.x 앱 계층, Redis, APScheduler, sse-starlette, httpx
- **LLM**: 기본은 DeepSeek(OpenAI 호환). AgentScope 자격 증명을 통해 DashScope / OpenAI / Anthropic도

## 설치

전제: Node.js `^22.18.0 || ^24` (`.node-version`은 22.22.0), pnpm ≥ 11(`packageManager: pnpm@11.2.2`), Python 3.12, `localhost:6379`의 Redis.

```bash
git clone https://github.com/gatesenman/agentscope-admin.git
cd agentscope-admin

./start-dev.sh           # 백엔드 :8000 + 프론트엔드 :5777, Ctrl-C로 둘 다 중지
./start-dev.sh --seed    # 먼저 데모 데이터를 넣음(온톨로지 + 지식 베이스 + RAG 워크플로)
```

수동:

```bash

## 구성

백엔드(환경 변수 접두사는 `AGENTSCOPE_ADMIN_`. `server/app/settings.py`를 보세요):

| 변수 | 기본값 | 용도 |
| --- | --- | --- |
| `AGENTSCOPE_ADMIN_REDIS_HOST` / `_REDIS_PORT` / `_REDIS_PASSWORD` | `localhost` / `6379` / — | AgentScope 저장소가 쓰는 Redis |
| `AGENTSCOPE_ADMIN_WORKSPACE_DIR` | `server/data/workspaces` | 세션별 작업 공간 |
| `HOST` / `PORT` / `RELOAD` | `0.0.0.0` / `8000` / `1` | `start.sh`가 쓰는 uvicorn 옵션 |

데이터: AgentScope 상태는 Redis에 있습니다. 온톨로지, 에이전트 프로필, 지식, 워크플로, 게시된 앱, 기본 설정은 SQLite(`server/data/`)에 있습니다.

프론트엔드: `apps/web-ele/.env.development`(`VITE_PORT=5777`, `VITE_GLOB_API_URL=/api`, `VITE_NITRO_MOCK=false`).

## 기술 스택

- 프론트엔드: Vue 3, TypeScript, Element Plus, Vue Flow(캔버스), CodeMirror, Vite, pnpm workspaces + Turborepo(Vben Admin 5)
- 백엔드: Python 3.12, FastAPI, SQLModel(SQLite), AgentScope 2.x 앱 계층, Redis, APScheduler, sse-starlette, httpx
- LLM: 기본은 DeepSeek(OpenAI 호환). AgentScope 자격 증명을 통해 DashScope / OpenAI / Anthropic도 지원

## 관련 문서

- [라이선스 파일](LICENSE)

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 프로젝트는 MIT 라이선스입니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참고하세요.
