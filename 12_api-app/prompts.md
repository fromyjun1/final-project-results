# 12강 프롬프트 모음 — API 활용

## 1. 클로드 코드에서 PRD 생성
```
냉장고 사진을 업로드하면 식재료를 인식하고, 가지고 있는 재료로 레시피를 추천하는 '냉장고를 부탁해' 웹 애플리케이션을 만들 거야.
이미지 인식은 google/gemma-3-27b-it:free, 레시피 생성은 deepseek/deepseek-chat-v3.1:free 모델을 OpenRouter API로 사용해.
API 키는 .env 파일에 있어. 전체 작업을 3단계로 나누고 단계마다 PRD_step1.md, PRD_step2.md, PRD_step3.md 파일을 만들어 줘.
1단계: 냉장고 사진에서 재료 인식 / 2단계: 인식한 재료로 레시피 생성 / 3단계: 사용자 프로필에 레시피 저장
```

## 2. 단계별 실행
```
PRD_step1.md를 실행해.
```
```
메인 애플리케이션을 실행해서 1단계의 결과를 테스트해 줘.
```
```
이제 PRD_step2.md를 실행해 줘.
```
```
메인 애플리케이션을 실행해서 2단계 결과를 테스트하게 해 줘.
```
```
이제 PRD_step3.md를 실행해 줘.
```

## 3. 프레임워크별 실행 명령
| 프레임워크 | 명령 |
|---|---|
| Streamlit (이 프로젝트) | `streamlit run app.py` |
| Flask | `python app.py` |
| Gradio | `python gradio_app.py` |
