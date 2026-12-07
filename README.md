# 인공지능활용실습 — 강의별 실습 결과물

국립목포대학교 **인공지능활용실습**(2026학년도 2학기) 1~15강 PDF에 나온 프롬프트를 분석하고, 그 프롬프트대로 만든 **실습 결과물**과 **프롬프트 모음**을 강의별 폴더로 정리한 저장소입니다.

> 개인 텀프로젝트 관련 자료는 별도 저장소 👉 [ai-practice-project](https://github.com/fromyjun1/ai-practice-project)

## 폴더 구성
각 폴더에는 `README.md`(설명·실행 방법)와 `prompts.md`(강의에 나온 프롬프트와 명령어)가 있습니다.

| 강 | 폴더 | 주제 | 결과물 |
|---|---|---|---|
| 01 | [01_ai-assistant](01_ai-assistant) | AI 어시스턴트, 클로드 아티팩트 | 시계·검색·할 일·날씨·기술 뉴스 **시작 페이지** |
| 02 | [02_prompt-basics](02_prompt-basics) | 좋은 프롬프트, 5W1H, PRD | PRD + 4단계 전략으로 만든 **마케터 포트폴리오** |
| 03 | [03_handwriting-recognition](03_handwriting-recognition) | 클로드 코드 설치, CLAUDE.md | MNIST **손글씨 숫자 인식기** (데스크톱 + 웹) |
| 04 | [04_step-by-step-prompts](04_step-by-step-prompts) | 단계별 프롬프트, `/init` | **할 일 관리 앱** (5단계 완성) |
| 05 | [05_session-and-efficiency](05_session-and-efficiency) | `--resume`, 자동 승인, `/compact` | 할 일 앱 + **키워드 자동 분류** |
| 06 | [06_project-improvement](06_project-improvement) | 이미지 입력, `@` 참조, `/export` | 할 일 앱 **데스크톱 버전** + 코드 분석 |
| 07 | [07_hallucination-free-content](07_hallucination-free-content) | 할루시네이션, `/memory`, `/clear` | **상식 퀴즈** 1단계 + 교차 검증 가이드라인 |
| 08 | [08_custom-command-automation](08_custom-command-automation) | 커스텀 명령어, 인수 | 퀴즈 2단계 (모드·힌트) + `/quiz-validate` 등 |
| 09 | [09_command-chaining](09_command-chaining) | 명령어 체이닝, 통합 명령어 | 퀴즈 3단계 (리더보드·통계) + **선생님 모드 보고서** |
| 10 | [10_obsidian-claudian](10_obsidian-claudian) | 옵시디언, 클로디언 | 텀프로젝트 분석 **옵시디언 볼트** |
| 11 | [11_api-setup](11_api-setup) | API, OpenRouter, `.env` | API 키 설정 + **모델 연동 테스트** |
| 12 | [12_api-app](12_api-app) | 다중 AI 모델 앱 | **냉장고를 부탁해** (재료 인식 → 레시피 추천) |
| 13 | [13_ai-agents](13_ai-agents) | 서브에이전트 `/agents` | 리뷰·최적화·UX 에이전트로 **개선한 앱** |
| 14 | [14_agent-dev-team](14_agent-dev-team) | AI 개발팀 (에이전트 5개) | **AI 공감 다이어리**, **PDF 요약 AI** |
| 15 | [15_mcp-integration](15_mcp-integration) | MCP (노션, 순차적 추론) | MCP 설정 + **리서치 노트** |

## 실행 요약
- **HTML 결과물**(01, 02, 04~09, 14): `index.html`을 더블 클릭하면 바로 열립니다.
- **파이썬 결과물**(03, 11~13): 각 폴더에서 `pip install -r requirements.txt` 후 README의 실행 명령을 따르세요.
- **API가 필요한 결과물**(11~14): OpenRouter API 키가 필요합니다. `.env.example`을 `.env`로 복사해 키를 넣으세요. `.env`는 `.gitignore`로 제외되어 저장소에 올라가지 않습니다.

## 참고
- 포트폴리오 인물, 퀴즈 플레이 기록, 선생님 보고서의 학생 데이터는 **실습용 가상 예시**입니다.
- 강의 PDF 안에 이미지로만 실린 프롬프트는 강의 흐름에 맞춰 재구성했습니다.
