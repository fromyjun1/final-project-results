# 13강 프롬프트 모음 — AI 서브에이전트

## 1. 코드 리뷰어 에이전트 생성
```
/agents
```
→ Create new agent → **1. Project (.claude/agents/)** → **1. Generate with Claude**
```
코드 리뷰어: 코드를 읽고 버그는 없는지, 코딩 규칙에 따라 올바르게 작성되었는지를 점검하고 성능 최적화를 제안하는 전문 코드 품질 검토자
```
→ 도구: All tools 해제 후 **Read-only tools** → 모델: **Opus** → 색: **Blue** → `code-bug-analyzer` 생성
```
code-bug-analyzer에게 '냉장고를 부탁해' 애플리케이션 코드를 검토하게 해 줘.
```

## 2. 최적화 에이전트 생성
```
최적화 전문가: 애플리케이션의 작동을 원활하게 개선하고, 속도를 빠르게 만들며, 병목 지점을 찾아서 해결하는 시스템 성능 최적화 엔지니어
```
→ 도구: All tools → 모델: **Inherit from parent** → 색: **Green** → `performance-optimizer`

## 3. UX 디자인 에이전트 생성
```
UX 디자이너: 사용자가 쉽고 편하게 이용할 수 있도록 화면 디자인, 버튼 배치, 에러 메시지를 개선하는 사용자 경험 전문가
```
→ 도구: All tools → 모델: Inherit from parent → 색: **Orange** → `ux-design-advisor`

## 4. 서브에이전트 협업
```
현재 상태를 백업해 줘.
```
```
code-bug-analyzer로 '냉장고를 부탁해' 애플리케이션 코드 전체를 리뷰한 뒤, 발견한 문제를 performance-optimizer가 수정해서 성능 최적화한 다음, ux-design-advisor가 사용자 경험을 개선하게 해 줘.
```
```
개선된 앱을 실행해서 브라우저에서 확인할 수 있게 해 줘.
```
문제가 생기면:
```
백업으로 복원해 줘.
```

| 처리 방식 | 설명 |
|---|---|
| 직렬 처리 | 리뷰 → 수정 → UX처럼 앞 결과가 필요한 작업을 순서대로 실행 |
| 병렬 처리 | 서로 다른 파일을 다루는 독립 작업을 동시에 실행 |
