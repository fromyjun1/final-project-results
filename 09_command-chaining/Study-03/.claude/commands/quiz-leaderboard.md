---
description: 플레이 기록 파일을 집계해 모드별 리더보드(TOP 10)를 갱신해 보여 줍니다.
argument-hint: [기록파일.json (선택, 기본값 sample_records.json)]
---
# 리더보드 갱신

기록 파일: $ARGUMENTS (비어 있으면 `sample_records.json`)

1. 기록 파일(JSON 배열)을 읽는다. 각 기록: player, mode, score, rate, durationSec, date
2. 모드(normal / speed / survival)별로 점수 내림차순, 동점이면 플레이 시간 오름차순으로 정렬해 TOP 10을 표로 보여 준다.
3. 플레이어별 최고 점수와 플레이 횟수도 함께 요약한다.
