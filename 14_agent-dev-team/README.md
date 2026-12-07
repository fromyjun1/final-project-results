# 14. AI 에이전트로 소프트웨어 개발 자동화하기

PM, 백엔드, 프런트엔드, QA, AI 통합 전문가 **서브에이전트 5개**로 나만의 AI 개발팀을 만들고, 두 앱을 협업해 완성하는 실습입니다.

## 에이전트 팀 (`Study-05/.claude/agents/`)
| 에이전트 | 역할 | 색 |
|---|---|---|
| `product-manager-prd` | PRD 작성, 목표·기능·요구사항 정의, 일정 관리 | Red |
| `backend-developer` | API 연동, 핵심 로직 | Blue |
| `frontend-developer` | 화면·인터페이스 | Green |
| `qa-engineer` | 테스트, 문제가 완전히 해결될 때까지 수정 | Yellow |
| `ai-integration-specialist` | 모델 선택, 프롬프트·응답 형식 설계 | Purple |

공통 설정: Project 범위, Generate with Claude, 모델 Sonnet, 도구 All tools

## 결과물
| 파일 | 앱 | 설명 |
|---|---|---|
| `Study-05/index.html` | 🌙 AI 공감 다이어리 | 한 줄 일기 → 감정·강도·키워드 분석과 공감 메시지, 시간순 기록과 감정 통계 |
| `Study-05/index_pdf.html` | 📄 PDF 요약 AI | PDF 업로드 → 일반/간단/핵심 키워드/학습 노트 4가지 모드 요약, 긴 문서 분할 요약 |
| `Study-05/PRD_PDF_Summary_App.md` | | PM 에이전트가 작성한 PDF 요약 앱 기획서 |

## 실행 (API 키 설정)
두 앱 모두 OpenRouter `openrouter/free`(무료 모델 자동 선택)를 사용합니다. 강의에서 쓴 `deepseek/deepseek-chat-v3.1:free`는 무료 제공이 끝나 바꿨습니다.
- **방법 1 (간단)**: HTML 파일을 더블 클릭 → 화면의 [🔑 API 키 설정]에 키 입력(이 브라우저에만 저장)
- **방법 2 (.env 사용)**: `Study-05`에 `.env`를 만들고 `python -m http.server 8000` 실행 → http://localhost:8000 접속
  - 이 방법은 같은 폴더의 `.env`를 읽으므로 **내 컴퓨터(localhost)에서만** 사용하세요.

- [prompts.md](prompts.md)
