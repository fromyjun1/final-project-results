# 15. MCP 연동하기

**MCP(Model Context Protocol)**로 클로드 코드에 노션(원격 MCP)과 순차적 추론(로컬 MCP) 서버를 연결하고, 리서치 노트 작성을 자동화하는 실습입니다.

## 파일
| 파일 | 설명 |
|---|---|
| `Study-06/setup_mcp.bat` / `setup_mcp.sh` | MCP 서버 설치 명령 모음 (Windows / macOS·Linux) |
| `Study-06/.mcp.json` | 팀과 공유하는 project 범위 MCP 설정 예시 |
| `Study-06/notion-pages/` | 노션에 저장한 문서의 마크다운 버전 (노션에서 **가져오기 → Markdown**으로 바로 올릴 수 있음) |

## notion-pages
- `클로드 코드 최신 업데이트 요약.md`: 공식 What's new·Changelog를 검색해 요약 (2026-12-08 작성)
- `체류 시간 늘리기.md`: 일반 추론으로 작성한 전략
- `체류 시간 늘리기-체계적인 구상.md`: Sequential Thinking MCP로 작성한 전략

두 체류 시간 문서를 비교하면, 순차적 추론 쪽이 문제 정의 → 현황 측정 → 실행 방법 → 로드맵 → 지표 → 리스크 순서로 훨씬 구조적입니다.

| | 일반 추론 | 순차적 추론 |
|---|---|---|
| 구성 | 방법 6개 + 측정 | 7단계(목표·가설·측정·실행·로드맵·지표·리스크) |
| 실행 가능성 | 아이디어 나열 | 주차별 일정과 산출물 |
| 검증 | 지표 2개 | 목표치가 있는 지표 4개 + 리스크 대응 |

- [prompts.md](prompts.md)
