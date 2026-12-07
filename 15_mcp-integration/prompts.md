# 15강 프롬프트 · 명령어 모음 — MCP 연동

## 1. 노션 MCP 설치 (클로드 코드 실행 전, 터미널에서)
```
claude mcp add --transport http notion https://mcp.notion.com/mcp
```
```
claude
/mcp
```
→ notion 선택 → `1. Authenticate` → 브라우저에서 '이 URL을 알고 신뢰합니다' 체크 → 계속하기 → Authentication Successful
→ 다시 `/mcp` → notion → `1. View tools`로 도구 목록 확인

## 2. 노션 MCP로 리서치 노트 자동화
```
클로드 코드의 업데이트, 변경 사항을 검색하고 요약해 줘. 그 결과를 노션 MCP를 이용해 노션에 저장해 줘.
```
→ 결과: [클로드 코드 최신 업데이트 요약.md](Study-06/notion-pages/클로드%20코드%20최신%20업데이트%20요약.md)

## 3. Sequential Thinking MCP (로컬)
```
claude mcp add sequential-thinking -s local -- cmd /c npx -y @modelcontextprotocol/server-sequential-thinking@latest
claude mcp list
```
| 부분 | 의미 |
|---|---|
| `sequential-thinking` | MCP 이름 |
| `-s local` | 적용 범위: local(현재 프로젝트, 기본값) / project(팀 공유) / user(내 모든 프로젝트) |
| `--` | 클로드 코드 옵션과 MCP 실행 명령을 나누는 구분자 |
| `cmd /c` | Windows에서 명령 실행 (macOS·Linux는 생략) |
| `npx -y` | Node.js 패키지 실행, 설치 확인 자동 승인 |
| `@modelcontextprotocol/server-sequential-thinking@latest` | `@조직명/패키지명@버전` |

## 4. 일반 추론 vs 순차적 추론 비교
```
웹 포트폴리오의 방문자가 사이트에 머무는 시간을 두 배로 늘리는 전략을 두 가지 방식으로 만들어 줘.
먼저 일반적인 방식으로 방문자 체류 시간을 늘리는 방법을 정리해서 '체류 시간 늘리기'라는 제목으로 노션에 저장하고,
그다음 Sequential Thinking MCP를 사용해 같은 주제를 더 체계적이고 단계적으로 구상해서 '체류 시간 늘리기-체계적인 구상'이라는 제목으로 노션에 저장해 줘.
```
