@echo off
REM 15강 MCP 서버 설치 (Windows) — Study-06 폴더에서 클로드 코드를 실행하기 전에 실행
REM 1) 노션 원격 MCP (HTTP)
claude mcp add --transport http notion https://mcp.notion.com/mcp
REM 2) 순차적 추론 로컬 MCP (현재 프로젝트 범위)
claude mcp add sequential-thinking -s local -- cmd /c npx -y @modelcontextprotocol/server-sequential-thinking@latest
REM 3) 설치 확인
claude mcp list
echo.
echo 이제 claude 를 실행하고 /mcp 에서 notion 을 선택해 Authenticate 하세요.
pause
