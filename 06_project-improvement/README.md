# 06. 프로젝트 개선과 작업 관리

화면 캡처 이미지를 클로드 코드에 전달해 모바일 중심 UI를 **데스크톱 전체 화면용**으로 개선하고, `@` 참조로 코드를 분석하는 실습입니다.

## 폴더 구조
```
Study-02/
├─ index.html · style.css · script.js   # 기존 모바일 중심 버전 (보존)
├─ CLAUDE.md
└─ web_version/                         # 데스크톱 최적화 버전
   ├─ index.html · script.js
   └─ style.css                         # 2단 그리드(사이드바 + 메인), 최대 폭 1400px
```

## 결과 문서
- [analysis.md](analysis.md): `@script.js` 다크 모드 함수 설명과 `@web_version` 데스크톱 최적화 점검 결과
- [prompts.md](prompts.md): 사용한 프롬프트와 `/config`, `/doctor`, `/export` 명령어
