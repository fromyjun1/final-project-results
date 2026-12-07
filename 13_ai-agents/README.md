# 13. AI 에이전트 — 서브에이전트로 코드 리뷰 · 최적화 · UX 개선

클로드 코드의 `/agents`로 전문 서브에이전트 3개를 만들고, 12강의 '냉장고를 부탁해' 앱을 **리뷰 → 최적화 → UX 개선** 순서로 협업 개선하는 실습입니다.

## 서브에이전트 (`Study-04/.claude/agents/`)
| 에이전트 | 역할 | 도구 권한 | 모델 | 색 |
|---|---|---|---|---|
| `code-bug-analyzer` | 코드 리뷰어: 버그·규칙·성능 점검 | 읽기 전용 | Opus | Blue |
| `performance-optimizer` | 최적화 전문가: 병목 해결, 버그 수정 | 모든 도구 | Inherit from parent | Green |
| `ux-design-advisor` | UX 디자이너: 화면·버튼·에러 메시지 개선 | 모든 도구 | Inherit from parent | Orange |

## 개선 결과
[IMPROVEMENTS.md](IMPROVEMENTS.md)에 리뷰 결과와 수정 내역을 정리했습니다. 주요 변경은 다음과 같습니다.
- 🐞 조리 시간이 '20분', 20.0처럼 오면 0분으로 표시되던 버그 수정
- ⚡ 업로드 사진을 1024px로 줄여 전송, 같은 사진·조건은 캐시해서 API를 다시 호출하지 않음
- 🎨 따뜻한 색감, **[체험하기(로그인 없이)]**, 단계 안내, 조리 시간·인분 옵션, 칼로리 표시, 레시피 검색

## 실행
```bash
cd Study-04
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```

- [prompts.md](prompts.md)
