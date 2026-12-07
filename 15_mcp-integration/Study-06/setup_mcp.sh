#!/usr/bin/env bash
# 15강 MCP 서버 설치 (macOS / Linux) — Windows의 'cmd /c'는 필요 없음
set -e
claude mcp add --transport http notion https://mcp.notion.com/mcp
claude mcp add sequential-thinking -s local -- npx -y @modelcontextprotocol/server-sequential-thinking@latest
claude mcp list
echo "이제 claude 를 실행하고 /mcp 에서 notion 을 선택해 Authenticate 하세요."
