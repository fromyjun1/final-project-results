# CLAUDE.md — Study-04 (API 설정)

## 개요
OpenRouter API 키를 안전하게 설정하고 이미지 인식 모델과 텍스트 생성 모델 연동을 테스트한다.

## 파일
- `.env` — 실제 API 키 (깃허브 업로드 금지, `.gitignore`로 제외)
- `.env.example` — 키 형식 안내용 템플릿
- `config.py` — `.env`에서 키·모델 이름을 읽고, 로그에는 가려서 출력
- `openrouter_client.py` — API 호출 함수
- `test_api.py` — 연동 테스트

## 모델
- 이미지 인식: `google/gemma-3-27b-it:free`
- 텍스트 생성: `deepseek/deepseek-chat-v3.1:free`

## 주의사항 (중요)
- 반드시 `.env` 파일만 사용하고, 코드·settings.json·CLAUDE.md에 실제 키를 입력하지 않는다.
- 무료 모델은 분당·일일 호출 수 제한이 있다.
