# 14강 프롬프트 모음 — AI 개발팀

## 1. 서브에이전트 5개 만들기 (Study-05)
```
claude
/init
/agents
```
Create new agent → 1. Project → 1. Generate with Claude → 아래 설명 입력 → All tools → **1. Sonnet** → 색 지정

| 에이전트 | 설명 프롬프트 |
|---|---|
| 제품 기획 관리자 (Red) | 제품 기획 관리자: 전체 개발 일정을 관리하는 프로덕트 매니저로서 PRD를 작성하여 제품의 목표, 기능, 사용자 요구사항을 정의한다. |
| 백엔드 개발자 | 백엔드 개발자: 서버를 구축하고 데이터베이스를 설계하는 등 API 연동과 애플리케이션의 핵심 로직을 구현한다. |
| 프런트엔드 개발자 | 프런트엔드 개발자: 사용자가 보는 화면과 인터페이스를 설계하고 제작한다. |
| 품질 보증 엔지니어 | 품질 보증 엔지니어: 버그를 찾아내고 성능을 테스트해 제품이 안정적으로 동작하는지 확인한다. |
| AI 통합 전문가 | AI 통합 전문가: 인공지능 모델을 개발하거나 기존 모델을 최적화해 프로젝트에 맞는 AI 솔루션을 구현한다. |

## 2. AI 공감 다이어리
`Study-04`의 `.env`를 `Study-05`로 복사한 뒤 입력:
```
'AI 공감 다이어리'를 만들어 줘.
- What: 사용자가 오늘 있었던 일을 한 줄로 쓰면 AI가 감정을 분석하고 공감과 위로를 해주는 일기 앱
- Why: 사용자의 하루를 기록하고 정서적 지원을 제공하여 마음의 안정을 돕기 위함
- When: 지금 바로 개발 시작하여 즉시 사용 가능한 완성품 제작
- Where: 웹 브라우저에서 실행, 사용자의 로컬 환경에서 작동
- How: OpenRouter API와 DeepSeek V3.1 무료 모델로 감정 분석 및 공감 메시지 생성,
  따뜻하고 편안한 느낌의 UI, API 키는 현재 폴더의 .env에서 읽기, 최종 결과물은 index.html 단일 파일,
  철저한 테스트로 안정적인 버전 완성
- Who:
  - backend-developer: API 연동, 감정 분석과 공감 메시지 생성 기능 구현
  - frontend-developer: 따뜻하고 편안한 느낌의 일기장 UI 제작
  - qa-engineer: 여러 상황을 테스트하고 문제 발견 시 완전히 해결될 때까지 수정
```
테스트 입력 예: `오늘 팀 프로젝트 발표를 무사히 마쳐서 정말 뿌듯했다.`

## 3. PDF 요약 AI (에이전트 5개 총동원)
```
PDF 파일을 입력받아 텍스트를 추출하고 요약·정리·분석하는 'PDF 요약 AI' 웹 애플리케이션을 만들어 줘.
- product-manager-prd: 요구사항을 정리해 PRD_PDF_Summary_App.md 작성
- ai-integration-specialist: DeepSeek V3.1 무료 모델로 요약 모드(일반 요약, 간단 요약 등)별 프롬프트 설계, 긴 문서 분할 전략
- backend-developer: PDF 텍스트 추출과 OpenRouter API 연동, .env에서 API 키 읽기
- frontend-developer: 업로드, 요약 모드 선택, 결과 화면 UI
- qa-engineer: 여러 PDF로 테스트하고 문제를 완전히 해결될 때까지 수정
최종 실행 파일 이름은 index_pdf.html로 해 줘.
```
→ PRD 확인 후 `2. Yes, allow all edits during this session`
→ 테스트: `한글맞춤법.pdf`로 [일반 요약], [간단 요약] 비교
