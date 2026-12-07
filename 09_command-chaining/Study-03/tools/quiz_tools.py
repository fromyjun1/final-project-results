"""퀴즈 데이터 점검 도구 (08~09강 커스텀 명령어에서 호출).

python tools/quiz_tools.py check              # 형식·정답 인덱스·중복 검사 (/quiz-check)
python tools/quiz_tools.py stats [시작 끝]     # 문항 수·난이도·정답 위치 분포 (/quiz-stats, /quiz-range)
python tools/quiz_tools.py superlatives [카테고리]   # 최상급 표현 목록 (/quiz-validate)
python tools/quiz_tools.py backup             # quiz-data.js 백업 (/quiz-daily)
"""
import json, os, re, shutil, sys
from collections import Counter
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "quiz-data.js")
CATEGORIES = ["한국사", "과학", "지리", "예술과 문화"]
LEVELS = ["초급", "중급", "상급"]
SUPERLATIVES = ["가장", "최초", "최대", "최고", "최장", "최소", "제일", "유일"]
CRITERIA = ["기준", "제외", "인정", "공인", "측정", "평균", "부피", "면적", "해발"]


def load():
    text = open(DATA, encoding="utf-8").read()
    m = re.search(r"window\.QUIZ_DATA\s*=\s*(\[.*\])\s*;", text, re.S)
    if not m:
        sys.exit("quiz-data.js에서 QUIZ_DATA 배열을 찾지 못했습니다.")
    return json.loads(m.group(1))


def check(qs):
    errors = []
    ids = Counter(q.get("id") for q in qs)
    texts = Counter(q.get("question") for q in qs)
    for q in qs:
        tag = f"#{q.get('id')}"
        for k in ["id", "category", "difficulty", "question", "options", "answer", "hint", "explanation"]:
            if k not in q:
                errors.append(f"{tag}: '{k}' 필드 없음")
        if q.get("category") not in CATEGORIES:
            errors.append(f"{tag}: 알 수 없는 카테고리 {q.get('category')}")
        if q.get("difficulty") not in LEVELS:
            errors.append(f"{tag}: 알 수 없는 난이도 {q.get('difficulty')}")
        opts = q.get("options", [])
        if len(opts) != 4 or len(set(opts)) != 4:
            errors.append(f"{tag}: 보기는 서로 다른 4개여야 함")
        if not isinstance(q.get("answer"), int) or not 0 <= q["answer"] < len(opts):
            errors.append(f"{tag}: 정답 인덱스 오류")
        if ids[q.get("id")] > 1:
            errors.append(f"{tag}: id 중복")
        if texts[q.get("question")] > 1:
            errors.append(f"{tag}: 문제 중복")
    print(f"총 {len(qs)}문항 검사 → 오류 {len(errors)}건")
    for e in errors:
        print(" -", e)
    return not errors


def stats(qs, start=None, end=None):
    if start:
        qs = [q for q in qs if int(start) <= q["id"] <= int(end)]
    print(f"대상 {len(qs)}문항")
    print("카테고리:", dict(Counter(q["category"] for q in qs)))
    lv = Counter(q["difficulty"] for q in qs)
    print("난이도:", dict(lv))
    score = {"초급": 1, "중급": 2, "상급": 3}
    vals = [score[q["difficulty"]] for q in qs]
    if vals:
        mean = sum(vals) / len(vals)
        sd = (sum((v - mean) ** 2 for v in vals) / len(vals)) ** 0.5
        print(f"난이도 평균 {mean:.2f} (1=초급, 3=상급), 표준편차 {sd:.2f}")
    pos = Counter("ABCD"[q["answer"]] for q in qs)
    print("정답 위치:", {k: pos.get(k, 0) for k in "ABCD"})
    if qs and max(pos.values()) - min(pos.get(k, 0) for k in "ABCD") > max(2, len(qs) // 8):
        print("⚠️ 정답 위치가 한쪽으로 치우쳐 있습니다. 보기 순서를 재배치하세요.")


def superlatives(qs, category=None):
    hits = [q for q in qs if (not category or q["category"] == category)
            and any(s in q["question"] for s in SUPERLATIVES)]
    print(f"최상급 표현 포함 문항 {len(hits)}개")
    for q in hits:
        ok = any(c in q["question"] for c in CRITERIA)
        print(f" - #{q['id']} [{q['category']}] {q['question']}  →  {'기준 명시 ✅' if ok else '기준 없음 ⚠️'}")


def backup():
    os.makedirs(os.path.join(ROOT, "backup"), exist_ok=True)
    dst = os.path.join(ROOT, "backup", f"quiz-data_{datetime.now():%Y%m%d_%H%M%S}.js")
    shutil.copy2(DATA, dst)
    print("백업 완료:", os.path.relpath(dst, ROOT))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    qs = load()
    if cmd == "check":
        sys.exit(0 if check(qs) else 1)
    elif cmd == "stats":
        stats(qs, *sys.argv[2:4])
    elif cmd == "superlatives":
        superlatives(qs, sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "backup":
        backup()
    else:
        sys.exit(__doc__)
