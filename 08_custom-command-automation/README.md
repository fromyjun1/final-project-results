# 08. 자동화로 개발 효율 높이기 — 상식 퀴즈 2단계 + 커스텀 명령어

- `Study-03/`: 퀴즈 게임 2단계
  - 난이도별 점수(초급 10 / 중급 15 / 상급 20)
  - 게임 모드 3종: 일반, ⚡ 스피드 퀴즈(15초 제한 + 남은 시간 보너스), ❤️ 서바이벌(목숨 3개)
  - 💡 힌트 사용 시 5점 차감
- `Study-03/.claude/commands/`: 프로젝트 커스텀 명령어

| 명령어 | 인수 | 기능 |
|---|---|---|
| `/quiz-validate` | `[카테고리]` (`$ARGUMENTS`) | 최상급 표현을 찾아 기준 명시 여부 검증 |
| `/quiz-range` | `<시작> <끝>` (`$1 $2`) | 구간별 난이도 평균·편차, 정답 위치 편향 분석 |
| `/quiz-add` | `<카테고리> <난이도>` (`$1 $2`) | 가이드라인을 지킨 새 문항 추가 |

명령어는 `tools/quiz_tools.py`를 호출해 실제 데이터를 검사합니다. 직접 실행해 볼 수도 있어요.
```bash
python tools/quiz_tools.py superlatives 한국사
python tools/quiz_tools.py stats 1 20
```
- [prompts.md](prompts.md)
