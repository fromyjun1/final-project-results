# 08강 프롬프트 모음 — 커스텀 명령어로 반복 작업 자동화

## 1. 게임 확장 (2단계)
07강 [prompts.md](../07_hallucination-free-content/prompts.md)의 **2단계 프롬프트**를 클로드 코드에 입력

## 2. 커스텀 명령어 폴더 만들기
```
현재 프로젝트에 커스텀 명령어 폴더를 만들어 줘. .claude/commands 디렉터리를 생성하고 구조를 보여줘.
```
| 종류 | 위치 | 범위 |
|---|---|---|
| 전역 명령어 | `~/.claude/commands/` | 모든 프로젝트 |
| 프로젝트 명령어 | `.claude/commands/` | 현재 프로젝트만 |

## 3. 첫 번째 커스텀 명령어
```
.claude/commands/quiz-validate.md 파일을 만들어 줘. 퀴즈 문제 중에서 '가장', '최초', '최대' 같은 최상급 표현이 있는지 찾아서 목록으로 보여줘.
```
→ `/exit` 후 `claude`로 재시작하면 `/quiz-validate`가 목록에 나타남

## 4. 인수로 확장하기
```
.claude/commands/quiz-validate.md를 수정해서 $ARGUMENTS로 카테고리를 받을 수 있게 해 줘. 인수가 없으면 전체 퀴즈를 검증해.
```
```
/quiz-validate 한국사
```
```
.claude/commands/quiz-range.md를 만들어 줘. $1과 $2로 시작 번호와 끝 번호를 받아서 그 구간 퀴즈의 난이도 평균과 편차, 정답이 특정 보기에 치우쳐 있는지 분석해 줘.
```
```
/quiz-range 1 20
```
```
.claude/commands/quiz-add.md를 만들어 줘. $1에 카테고리, $2에 난이도를 받아서 CLAUDE.md 검증 가이드라인을 지킨 새 퀴즈 템플릿을 만들고 quiz-data.js에 추가해.
```
```
/quiz-add 한국사 중급
```

## 플레이스홀더
| 기호 | 의미 |
|---|---|
| `$ARGUMENTS` | 명령어 뒤에 입력한 인수 전체 |
| `$1`, `$2` | 첫 번째, 두 번째 인수 |
