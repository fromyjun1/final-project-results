# CLAUDE.md — Study-02 (할 일 관리 앱)

## 프로젝트 개요
매일 할 일을 기록하고 완료 여부를 체크하는 개인용 할 일 관리 웹앱.
업무 / 개인 / 공부 카테고리로 분류해 관리한다.

## 기술 스택
- 순수 HTML, CSS, JavaScript (프레임워크·빌드 도구 없음)
- 데이터 저장: 브라우저 localStorage (`todo-app.todos`, `todo-app.theme`)

## 파일 구조
- `index.html` — 화면 구조
- `style.css` — 스타일 (CSS 변수로 라이트/다크 테마)
- `script.js` — 상태 관리, 렌더링, 이벤트

## 실행
`index.html`을 더블 클릭해 브라우저에서 연다.

## 규칙
- 외부 라이브러리를 추가하지 않는다.
- 사용자 입력은 textContent로 출력해 XSS를 막는다.
- 새 기능은 기존 함수 구조(add/toggle/delete/update/render)를 유지하며 추가한다.
- 자동 카테고리 분류 설정은 `todo-app.auto` 키에 저장한다. 키워드 사전은 `DEFAULT_KEYWORDS`에서 관리한다.
- `web_version/`은 데스크톱 전체 화면용 레이아웃이다. 루트의 모바일 버전은 보존용으로 수정하지 않는다.
