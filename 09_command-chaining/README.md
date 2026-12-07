# 09. 명령어 체이닝을 통한 유지보수 전략 — 상식 퀴즈 3단계 + 선생님 모드

- `Study-03/`: 퀴즈 게임 3단계
  - 플레이 기록 저장, 🏆 모드별 리더보드 TOP 10, 📊 개인 통계 대시보드, 👤 프로필(닉네임·아바타)
  - [통계] → [기록 내보내기]로 `quiz_records.json` 저장
- `Study-03/.claude/commands/`: 커스텀 명령어 12개 (08강 명령어 포함)
- `Study-03/tools/teacher_report.py`: 선생님 모드 보고서 생성기
- `Study-03/teacher_report.html`, `report_detailed.csv`: **가상 학생 8명의 예시 기록**(`sample_records.json`)으로 만든 결과물

## 명령어 구성
| 구분 | 명령어 |
|---|---|
| 퀴즈 관리 | `/quiz-check`, `/quiz-stats`, `/quiz-leaderboard`, `/quiz-validate`, `/quiz-range`, `/quiz-add` |
| 통합 명령어 | `/quiz-daily`: 구조 파악 → 분포 확인 → 결손 파악 → 백업 → 생성 → 검증 → 리포트 |
| 선생님 모드 | `/teacher-dashboard` = `/collect-results` → `/analyze-performance` → `/create-report` → `/export-report` |

## 보고서 직접 만들기
```bash
cd Study-03
python tools/teacher_report.py                      # 예시 기록으로 생성
python tools/teacher_report.py quiz_records.json    # 실제 게임에서 내보낸 기록으로 생성
```
등급은 정답률 순위에 따른 **상대평가**(A 20% / B 30% / C 30% / D 20%)입니다.

- [prompts.md](prompts.md)
