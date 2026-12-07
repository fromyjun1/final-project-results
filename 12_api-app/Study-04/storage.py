"""사용자 계정과 저장한 레시피를 로컬 JSON 파일로 관리하는 모듈 (프로토타입용)."""
import hashlib
import json
import os
import secrets
import threading
from collections import Counter
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
_lock = threading.Lock()

DEMO_USER = {"username": "demo", "password": "demo1234", "display_name": "데모 사용자"}


def _read(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _write(path, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)   # 쓰기 도중 오류가 나도 기존 파일이 깨지지 않게


def _hash(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 100_000).hex()


def ensure_demo_user():
    users = _read(USERS_FILE, {})
    if DEMO_USER["username"] not in users:
        create_user(DEMO_USER["username"], DEMO_USER["password"], DEMO_USER["display_name"])


def create_user(username: str, password: str, display_name: str) -> tuple[bool, str]:
    username = username.strip().lower()
    if not (3 <= len(username) <= 20 and username.isalnum()):
        return False, "아이디는 영문·숫자 3~20자로 입력해 주세요."
    if len(password) < 6:
        return False, "비밀번호는 6자 이상이어야 해요."
    with _lock:
        users = _read(USERS_FILE, {})
        if username in users:
            return False, "이미 사용 중인 아이디예요."
        salt = secrets.token_hex(8)
        users[username] = {"display_name": display_name.strip() or username, "salt": salt,
                           "password_hash": _hash(password, salt), "created_at": datetime.now().isoformat()}
        _write(USERS_FILE, users)
    return True, "가입이 완료됐어요. 로그인해 주세요."


def authenticate(username: str, password: str):
    user = _read(USERS_FILE, {}).get(username.strip().lower())
    if user and secrets.compare_digest(user["password_hash"], _hash(password, user["salt"])):
        return {"username": username.strip().lower(), "display_name": user["display_name"]}
    return None


def _user_file(username: str) -> str:
    return os.path.join(DATA_DIR, f"user_{username}.json")


def load_profile(username: str) -> dict:
    return _read(_user_file(username), {"recipes": [], "cook_count": 0, "recognitions": 0, "ingredient_history": []})


def save_profile(username: str, profile: dict):
    with _lock:
        _write(_user_file(username), profile)


def save_recipe(username: str, recipe: dict) -> bool:
    p = load_profile(username)
    if any(r["name"] == recipe["name"] for r in p["recipes"]):
        return False
    p["recipes"].append({**recipe, "saved_at": datetime.now().isoformat(timespec="minutes")})
    save_profile(username, p)
    return True


def delete_recipe(username: str, name: str):
    p = load_profile(username)
    p["recipes"] = [r for r in p["recipes"] if r["name"] != name]
    save_profile(username, p)


def record_recognition(username: str, ingredients: list[str]):
    p = load_profile(username)
    p["recognitions"] += 1
    p["ingredient_history"].extend(ingredients)
    p["ingredient_history"] = p["ingredient_history"][-500:]
    save_profile(username, p)


def add_cook(username: str):
    p = load_profile(username)
    p["cook_count"] += 1
    save_profile(username, p)


def top_ingredients(username: str, n: int = 8):
    return Counter(load_profile(username)["ingredient_history"]).most_common(n)
