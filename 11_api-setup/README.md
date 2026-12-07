# 11. API 설정 — OpenRouter 키 발급과 모델 연동

'냉장고를 부탁해' 앱에 필요한 두 AI 모델을 **OpenRouter** API로 연결하고, 키를 안전하게 관리하는 실습입니다.

| 용도 | 모델 (무료) |
|---|---|
| 냉장고 사진 속 재료 인식 | `google/gemma-3-27b-it:free` |
| 레시피 생성 | `deepseek/deepseek-chat-v3.1:free` |

> **2026-12-08 업데이트**: 강의에서 쓴 두 무료 모델이 OpenRouter에서 내려가 "모델을 찾을 수 없음(404)" 오류가 나서, 코드 기본값을 무료 모델 자동 선택 라우터인 `openrouter/free`로 바꿨습니다.
>
> 무료 모델은 분당·일일 호출 횟수 제한이 있고, 무료로 제공되는 모델 목록은 수시로 바뀝니다. 모델이 사라졌다면 openrouter.ai의 Models에서 `FREE` 필터로 다른 모델을 골라 `.env`의 `VISION_MODEL`, `TEXT_MODEL`만 바꾸면 됩니다.

## 사용 방법
```bash
cd Study-04
copy .env.example .env          # macOS/Linux: cp .env.example .env
# .env를 열어 OPENROUTER_API_KEY=발급받은_키 입력
pip install -r requirements.txt
python test_api.py              # 텍스트 모델 테스트
python test_api.py 냉장고.jpg    # 이미지 모델까지 테스트
```

## .env와 .gitignore
- `.env`: API 키 같은 민감 정보를 코드와 분리해 저장하는 파일
- `.gitignore`: `.env`가 깃허브에 올라가지 않도록 제외하는 설정. 이 저장소에도 `.env`는 없고 `.env.example`만 있습니다.

- [prompts.md](prompts.md)
