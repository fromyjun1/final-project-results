# PRD Step 1 — 냉장고 사진에서 재료 인식하기

## 목표
사용자가 냉장고 사진을 업로드하면 이미지 인식 모델이 사진 속 식재료 목록을 보여 준다.

## 요구사항
1. Streamlit으로 웹 인터페이스 구성 (`app.py`)
2. `st.file_uploader`로 JPG/PNG 업로드, 업로드한 사진 미리보기
3. [재료 인식 시작] 버튼 → OpenRouter API로 `VISION_MODEL`(google/gemma-3-27b-it:free) 호출
   - 이미지는 base64 data URL로 전송
   - "확실히 보이는 재료만, JSON 배열로만" 답하도록 프롬프트 작성
4. 응답에서 JSON을 추출해 재료 목록 표시, JSON이 아니면 쉼표·줄바꿈으로 분리해 처리
5. API 키 없음(401), 호출 한도 초과(429), 네트워크 오류를 사용자 친화적 메시지로 표시
6. API 키는 `.env`에서 읽는다 (`config.py`)

## 완료 기준
- `streamlit run app.py` 실행 후 `냉장고.jpg`를 올려 재료 목록이 표시된다.
