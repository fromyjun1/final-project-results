"""환경 변수(.env)에서 API 키와 모델 이름을 안전하게 읽어 오는 설정 모듈."""
import os

from dotenv import load_dotenv

load_dotenv()  # 같은 폴더의 .env 파일을 읽어 환경 변수로 등록

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
VISION_MODEL = os.getenv("VISION_MODEL", "google/gemma-3-27b-it:free")       # 이미지 인식
TEXT_MODEL = os.getenv("TEXT_MODEL", "deepseek/deepseek-chat-v3.1:free")    # 레시피 생성
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "90"))


def mask(key: str) -> str:
    """로그에 키 전체가 찍히지 않도록 앞뒤 4글자만 보여 준다."""
    return f"{key[:6]}…{key[-4:]}" if len(key) > 12 else "(설정되지 않음)"


def require_api_key() -> str:
    if not OPENROUTER_API_KEY or OPENROUTER_API_KEY.startswith("여기에"):
        raise RuntimeError(".env 파일에 OPENROUTER_API_KEY가 없습니다. .env.example을 복사해 .env를 만들고 키를 입력하세요.")
    return OPENROUTER_API_KEY
