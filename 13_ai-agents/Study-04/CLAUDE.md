# CLAUDE.md — Study-04 (냉장고를 부탁해)

## 프로젝트 개요
냉장고 사진을 올리면 식재료를 인식하고(이미지 모델), 그 재료로 만들 수 있는 레시피를 추천하는(텍스트 모델) Streamlit 웹앱.

## 기술 스택
- Python 3.10+, Streamlit, requests, python-dotenv, Pillow
- OpenRouter API: 이미지 인식 `google/gemma-3-27b-it:free`, 레시피 생성 `deepseek/deepseek-chat-v3.1:free`

## 파일
- `app.py` — 화면(로그인, 대시보드, 재료 인식, 레시피 생성, 나의 레시피)
- `openrouter_client.py` — API 호출과 JSON 응답 해석
- `storage.py` — 사용자·레시피 로컬 JSON 저장 (`data/` 폴더, 프로토타입용)
- `config.py` — `.env`에서 키와 모델 이름 읽기
- `PRD_step1.md` ~ `PRD_step3.md` — 단계별 구현 문서

## 명령
- 설치: `pip install -r requirements.txt`
- 실행: `streamlit run app.py` → http://localhost:8501
- API 테스트: `python test_api.py [냉장고.jpg]`

## 주의사항 (중요)
- API 키는 **반드시 `.env` 파일**에만 저장한다. 코드·CLAUDE.md·settings.json에 키를 직접 쓰지 않는다.
- `.env`, `data/`, `backup/`은 `.gitignore`에 포함되어 깃허브에 올라가지 않는다.
- 무료 모델은 분당·일일 호출 수 제한이 있으므로 같은 요청을 반복 호출하지 않는다.

## 서브에이전트 (.claude/agents/)
- `code-bug-analyzer` — 읽기 전용 코드 리뷰어 (Opus)
- `performance-optimizer` — 성능 최적화, 모든 도구 (부모 모델 상속)
- `ux-design-advisor` — UX 개선, 모든 도구 (부모 모델 상속)
