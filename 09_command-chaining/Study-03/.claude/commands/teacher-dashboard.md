---
description: 선생님 모드. 학생들의 퀴즈 기록을 수집·분석해 성적 종합 보고서(teacher_report.html)를 만들고 파일로 내보냅니다.
argument-hint: [기록파일.json (선택)]
---
# 선생님 모드 대시보드

아래 명령을 순서대로 실행한다. 앞 단계가 실패하면 다음 단계로 넘어가지 않는다.

1. `/collect-results $ARGUMENTS`: 학생 기록 수집·검증
2. `/analyze-performance`: 학생별·카테고리별 성취도 분석
3. `/create-report`: 상대평가 등급을 매겨 `teacher_report.html` 생성
4. `/export-report`: `report_detailed.csv`로 내보내기

마지막에 생성된 파일 목록과 핵심 지표(참여 학생 수, 평균 정답률, 등급 분포, 가장 취약한 분야)를 요약한다.
