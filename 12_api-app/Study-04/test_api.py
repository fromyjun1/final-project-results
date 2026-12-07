"""OpenRouter API 연동 테스트 (11강).

python test_api.py               # 텍스트 모델 테스트
python test_api.py 냉장고.jpg     # 이미지 모델까지 테스트
"""
import sys

import config
import openrouter_client as api


def main():
    print("API 키:", config.mask(config.OPENROUTER_API_KEY))
    print("이미지 모델:", config.VISION_MODEL)
    print("텍스트 모델:", config.TEXT_MODEL)
    try:
        config.require_api_key()
    except RuntimeError as e:
        print("❌", e)
        return 1

    print("\n[1] 텍스트 생성 모델 테스트 …")
    try:
        recipes = api.generate_recipes(["달걀", "대파"], "한식", "쉬움", 15, 1, count=1)
        print("✅ 성공:", recipes[0]["name"])
    except api.APIError as e:
        print("❌", e)

    if len(sys.argv) > 1:
        print("\n[2] 이미지 인식 모델 테스트 …")
        path = sys.argv[1]
        mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
        try:
            with open(path, "rb") as f:
                print("✅ 인식된 재료:", ", ".join(api.recognize_ingredients(f.read(), mime)))
        except (OSError, api.APIError) as e:
            print("❌", e)
    print("\n사용 기록은 openrouter.ai → Activity에서 확인할 수 있어요.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
