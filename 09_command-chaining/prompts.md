# 09강 프롬프트 모음 — 명령어 체이닝과 유지보수

## 1. 데이터 저장 및 순위 시스템 (3단계)
07강 [prompts.md](../07_hallucination-free-content/prompts.md)의 **3단계 프롬프트**를 입력

## 2. 명령어 3개 한 번에 만들기
```
다음 커스텀 명령어 세 개를 .claude/commands에 각각 md 파일로 만들어 줘.
1) /quiz-check: 모든 퀴즈를 대상으로 정답이 올바른지 자동으로 검증
2) /quiz-stats: 퀴즈 전체 데이터를 분석해 진행 현황과 난이도 분포를 수치화
3) /quiz-leaderboard: 플레이어 점수를 집계하고 리더보드를 자동으로 갱신
```
→ `/exit` → `claude` → `/help`로 등록 확인 (빠져나올 때는 Esc)

## 3. 명령어 체이닝
```
/quiz-add 한국사 상급 && /quiz-check && /quiz-stats
```
> `&&`는 앞 명령이 성공했을 때만 다음 명령을 실행합니다.

## 4. 통합 커스텀 명령어
```
.claude/commands/quiz-daily.md를 만들어 줘. 매일 실행하는 통합 명령어로
① 퀴즈 데이터 구조 파악 ② 문항 수·분포 확인 ③ 카테고리 결손 파악 ④ 추가 전 중복 체크
⑤ 새 문제 생성 후 형식·규칙 검증 ⑥ 전체 데이터 백업 ⑦ 결과 리포트 출력
순서로 진행하고, 각 단계에서 실패하면 즉시 중단하고 오류를 보고해.
파일 구조를 먼저 확인하고, 작은 단위로 테스트하고, 복잡한 작업은 단계별로 나눠 검증해.
```

## 5. 선생님 모드 (명령어 설계를 클로드 코드에 위임)
```
여러 플레이어의 퀴즈 결과를 자동으로 수집, 분석, 비교하고 보고서로 시각화하는 선생님 모드를 만들고 싶어.
필요한 커스텀 명령어를 스스로 판단해서 .claude/commands에 각각 md 파일로 만들고,
이 명령어들을 묶어 실행하는 통합 명령어 /teacher-dashboard도 만들어 줘.
최종 결과는 teacher_report.html로 저장해.
```
```
/teacher-dashboard
```

## 6. 기존 명령어만 수정하기
```
.claude/commands/create-report.md를 수정해 줘. 지금은 평균 점수 절대평가라 모든 학생이 C 등급이 나와.
정답률 순위에 따라 상위 20% A, 다음 30% B, 다음 30% C, 나머지 D로 상대평가하게 바꿔 줘.
```

## 7. 새 명령어로 기능 확장
```
.claude/commands/export-report.md 파일을 새로 만들어 줘. teacher_report.html을 읽어서 CSV 또는 PDF로 저장하고, teacher-dashboard.md에 이 명령어를 추가해.
```
→ `/teacher-dashboard` 실행 시 `report_detailed.csv` 생성
