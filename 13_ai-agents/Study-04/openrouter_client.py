"""OpenRouter API 호출 모듈 (이미지 인식 · 레시피 생성)."""
import base64
import json
import re

import requests

import config


class APIError(RuntimeError):
    """사용자에게 그대로 보여 줘도 되는 API 오류."""


def _chat(model: str, messages: list, temperature: float = 0.4) -> str:
    headers = {
        "Authorization": f"Bearer {config.require_api_key()}",
        "Content-Type": "application/json",
        "X-Title": "Fridge Helper (vibe coding practice)",
    }
    try:
        res = requests.post(f"{config.OPENROUTER_BASE_URL}/chat/completions", headers=headers,
                            json={"model": model, "messages": messages, "temperature": temperature},
                            timeout=config.REQUEST_TIMEOUT)
    except requests.Timeout as e:
        raise APIError("AI 서버 응답이 너무 늦어요. 잠시 후 다시 시도해 주세요.") from e
    except requests.RequestException as e:
        raise APIError("AI 서버에 연결하지 못했어요. 인터넷 연결을 확인해 주세요.") from e

    if res.status_code == 401:
        raise APIError("API 키가 올바르지 않아요. .env의 OPENROUTER_API_KEY를 확인해 주세요.")
    if res.status_code == 429:
        raise APIError("무료 모델 사용 한도(분당·일일 요청 수)를 넘었어요. 잠시 후 다시 시도해 주세요.")
    if res.status_code >= 400:
        try:
            msg = res.json().get("error", {}).get("message", res.text[:200])
        except ValueError:
            msg = res.text[:200]
        raise APIError(f"AI 요청이 실패했어요 ({res.status_code}): {msg}")

    try:
        return res.json()["choices"][0]["message"]["content"] or ""
    except (ValueError, KeyError, IndexError) as e:
        raise APIError("AI 응답 형식을 해석하지 못했어요.") from e


def _to_int(value) -> int:
    """'20', 20.0, '약 20분' 같은 값을 모두 정수 20으로 바꾼다. (리뷰 지적 #1 수정)"""
    m = re.search(r"\d+", str(value or ""))
    return int(m.group()) if m else 0


def extract_json(text: str):
    """모델 응답에서 JSON 부분만 꺼낸다 (```json 코드 블록이나 앞뒤 설명이 섞여도 처리)."""
    fenced = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fenced:
        text = fenced.group(1)
    start = min([i for i in (text.find("["), text.find("{")) if i != -1], default=-1)
    if start == -1:
        raise ValueError("JSON을 찾을 수 없음")
    end = max(text.rfind("]"), text.rfind("}"))
    return json.loads(text[start:end + 1])


def recognize_ingredients(image_bytes: bytes, mime: str = "image/jpeg") -> list[str]:
    """냉장고 사진에서 식재료 이름 목록을 인식한다."""
    b64 = base64.b64encode(image_bytes).decode()
    prompt = ("이 냉장고 사진에 보이는 식재료를 모두 찾아 주세요. "
              "확실히 보이는 것만 포함하고 추측은 하지 마세요. "
              '반드시 JSON 배열 하나로만 답하세요. 예: ["달걀", "우유", "대파"]')
    content = _chat(config.VISION_MODEL, [{"role": "user", "content": [
        {"type": "text", "text": prompt},
        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
    ]}], temperature=0.1)
    try:
        items = extract_json(content)
        if isinstance(items, dict):
            items = items.get("ingredients", [])
        names = [str(x).strip() for x in items if str(x).strip()]
    except (ValueError, json.JSONDecodeError):
        # JSON이 아니면 쉼표·줄바꿈 기준으로 나눠서라도 결과를 돌려준다
        names = [s.strip(" -•*\"'") for s in re.split(r"[,\n]", content) if s.strip(" -•*\"'")]
    seen, result = set(), []
    for n in names:
        if n not in seen and len(n) <= 20:
            seen.add(n)
            result.append(n)
    if not result:
        raise APIError("사진에서 식재료를 찾지 못했어요. 냉장고 안이 잘 보이는 사진으로 다시 시도해 주세요.")
    return result


def generate_recipes(ingredients: list[str], cuisine: str, difficulty: str,
                     max_minutes: int, servings: int, count: int = 3) -> list[dict]:
    """식재료와 조건에 맞는 레시피를 생성한다."""
    prompt = f"""당신은 집밥 요리 전문가입니다. 아래 조건에 맞는 레시피 {count}개를 추천하세요.
- 보유 재료: {', '.join(ingredients)}
- 요리 종류: {cuisine}
- 난이도: {difficulty}
- 조리 시간: {max_minutes}분 이내
- 인분: {servings}인분
규칙: 보유 재료를 최대한 활용하고, 소금·간장·식용유 같은 기본 양념 외에 없는 재료는 missing에 적으세요.
반드시 아래 형식의 JSON 배열 하나로만 답하세요.
[{{"name": "요리명", "summary": "한 줄 소개", "time_minutes": 20, "difficulty": "쉬움",
   "calories_kcal": 450, "ingredients": ["달걀 2개", "대파 1/2대"], "missing": ["두부"],
   "steps": ["1단계 설명", "2단계 설명"]}}]"""
    content = _chat(config.TEXT_MODEL, [{"role": "user", "content": prompt}], temperature=0.7)
    try:
        recipes = extract_json(content)
    except (ValueError, json.JSONDecodeError) as e:
        raise APIError("레시피 응답을 해석하지 못했어요. 다시 생성해 주세요.") from e
    if isinstance(recipes, dict):
        recipes = recipes.get("recipes", [recipes])
    clean = []
    for r in recipes:
        if not isinstance(r, dict) or not r.get("name"):
            continue
        clean.append({
            "name": str(r.get("name")),
            "summary": str(r.get("summary", "")),
            "time_minutes": _to_int(r.get("time_minutes")),
            "difficulty": str(r.get("difficulty", difficulty)),
            "calories_kcal": _to_int(r.get("calories_kcal")) or None,
            "ingredients": [str(x) for x in r.get("ingredients", [])],
            "missing": [str(x) for x in r.get("missing", [])],
            "steps": [str(x) for x in r.get("steps", [])],
        })
    if not clean:
        raise APIError("추천할 레시피를 만들지 못했어요. 재료나 조건을 바꿔 보세요.")
    return clean
