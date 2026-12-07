---
description: 학생들의 퀴즈 기록(JSON)을 수집하고 형식을 검증합니다.
argument-hint: [기록파일.json (선택, 기본값 sample_records.json)]
---
# 기록 수집

1. 기록 파일 `$ARGUMENTS`(비어 있으면 `sample_records.json`)를 읽는다. 여러 학생의 `quiz_records.json`이 있으면 하나의 배열로 합친다.
2. 각 기록에 player, score, answers[] 필드가 있는지 확인하고, 형식이 잘못된 기록은 제외 목록으로 보고한다.
3. 학생 수, 기록 수, 기간(가장 이른 날짜 ~ 늦은 날짜)을 요약한다.
