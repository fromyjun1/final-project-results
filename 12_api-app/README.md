# 12. API 활용 — '냉장고를 부탁해' 앱

냉장고 사진을 올리면 **재료를 인식**하고, 그 재료로 만들 수 있는 **레시피를 추천**하는 Streamlit 앱입니다. 클로드 코드에서 PRD를 3단계 md 파일로 나누어 차례로 실행했습니다.

| 단계 | 문서 | 기능 |
|---|---|---|
| 1 | [PRD_step1.md](Study-04/PRD_step1.md) | 이미지 인식 모델로 냉장고 사진 속 재료 찾기 |
| 2 | [PRD_step2.md](Study-04/PRD_step2.md) | 재료 편집 + 요리 종류·난이도 선택 → 레시피 3개 생성 |
| 3 | [PRD_step3.md](Study-04/PRD_step3.md) | 로그인·회원가입·데모 계정, 레시피 저장, 개인 대시보드 |

## 실행
```bash
cd Study-04
pip install -r requirements.txt
copy .env.example .env      # 키 입력 (11강 참고)
streamlit run app.py        # → http://localhost:8501
```
- 테스트 계정: `demo` / `demo1234` (로그인 화면의 [데모 계정으로 시작하기] 버튼)
- 데이터는 `data/` 폴더의 JSON에 저장되는 **로컬 프로토타입**입니다.

- [prompts.md](prompts.md)
