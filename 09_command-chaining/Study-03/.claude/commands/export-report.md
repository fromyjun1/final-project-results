---
description: teacher_report.html의 내용을 CSV(엑셀 호환) 파일로 저장합니다.
---
# 보고서 내보내기

1. `teacher_report.html`이 없으면 먼저 `/create-report`를 실행한다.
2. `python tools/teacher_report.py $ARGUMENTS`가 함께 생성하는 `report_detailed.csv`를 확인한다.
   - 인코딩: UTF-8 with BOM(엑셀에서 한글이 깨지지 않음)
   - 열: 순위, 학생, 등급, 플레이 횟수, 평균·최고 점수, 정답률, 힌트 사용, 카테고리별 정답률, 보완 필요 분야, 최근 플레이
3. PDF가 필요하면 브라우저에서 `teacher_report.html`을 열고 인쇄 → 'PDF로 저장'을 안내한다.
