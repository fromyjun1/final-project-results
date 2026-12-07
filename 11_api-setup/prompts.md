# 11강 프롬프트 · 절차 모음 — API 설정

## 1. API 키 발급
1. openrouter.ai → Sign in(구글 계정) → 프로필 → **Keys** → **Create API Key** (이름: `HonGong-Vibe`)
2. 키는 한 번만 표시되므로 바로 복사해 둔다.
3. 메모장에 `OPENROUTER_API_KEY=발급받은키` 입력 → `Study-04` 폴더에 파일 이름 `.env`, 파일 형식 **모든 파일**, 인코딩 **UTF-8**로 저장

## 2. 모델 고르기
- Models → Prompt pricing 슬라이더를 **FREE**로 맞춤
- Input Modalities **Image** → Google: Gemma 3 27B (free) → 모델명 복사
- Input Modalities **Text** → DeepSeek: DeepSeek V3.1 (free) → 모델명 복사

## 3. 클로드 코드
```
claude
/init
```
```
OpenRouter에서 받은 API 키를 .env 파일로 저장했어. 이 키를 안전하게 사용할 수 있도록 준비해 줘.
```
→ `.gitignore`, `config.py` 생성
```
이미지 인식은 google/gemma-3-27b-it:free 모델을, 텍스트 생성은 deepseek/deepseek-chat-v3.1:free 모델을 사용할 거야. 두 모델이 OpenRouter API로 잘 연결되는지 테스트하는 코드를 만들고 실행해 줘.
```
→ `openrouter_client.py`, `test_api.py` 생성

## 4. 사용 기록 확인
openrouter.ai → 프로필 → **Activity**에서 Gemma, DeepSeek 호출 기록(Timestamp) 확인
