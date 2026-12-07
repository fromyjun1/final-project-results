"""선생님 모드 보고서 생성기 (09강 /teacher-dashboard, /create-report, /export-report).

게임의 [통계] → [기록 내보내기]로 받은 quiz_records.json(또는 여러 학생의 기록을 합친 파일)을 읽어서
- teacher_report.html : 학생별 성적 종합 대시보드
- report_detailed.csv : 엑셀에서 열 수 있는 상세 보고서
를 만든다.

사용법:  python tools/teacher_report.py [기록파일.json]
         (생략하면 sample_records.json 사용)
등급은 평균 정답률 순위에 따른 상대평가: 상위 20% A, 다음 30% B, 다음 30% C, 나머지 D.
"""

import csv
import html
import json
import os
import sys
from collections import defaultdict
from datetime import datetime

CATEGORIES = ["한국사", "과학", "지리", "예술과 문화"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_records(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("기록 파일은 JSON 배열이어야 합니다.")
    return data


def summarize(records):
    by_player = defaultdict(list)
    for r in records:
        by_player[r.get("player", "익명")].append(r)

    rows = []
    for player, recs in by_player.items():
        answers = [a for r in recs for a in r.get("answers", [])]
        correct = sum(1 for a in answers if a.get("correct"))
        cat = {}
        for c in CATEGORIES:
            lst = [a for a in answers if a.get("category") == c]
            cat[c] = round(100 * sum(1 for a in lst if a.get("correct")) / len(lst)) if lst else None
        rows.append({
            "player": player,
            "games": len(recs),
            "avg_score": round(sum(r.get("score", 0) for r in recs) / len(recs), 1),
            "best_score": max(r.get("score", 0) for r in recs),
            "accuracy": round(100 * correct / len(answers), 1) if answers else 0.0,
            "hints": sum(r.get("hints", 0) for r in recs),
            "last_played": max(r.get("date", "") for r in recs)[:10],
            **{f"cat_{c}": cat[c] for c in CATEGORIES},
        })
    return rows


def assign_relative_grades(rows):
    """정답률 순위 기반 상대평가. 동점자는 같은 등급을 받는다."""
    ranked = sorted(rows, key=lambda r: (-r["accuracy"], -r["avg_score"]))
    n = len(ranked)
    cutoffs = [("A", 0.2), ("B", 0.5), ("C", 0.8), ("D", 1.0)]
    prev = None
    for i, r in enumerate(ranked):
        if prev and (r["accuracy"], r["avg_score"]) == (prev["accuracy"], prev["avg_score"]):
            r["grade"], r["rank"] = prev["grade"], prev["rank"]
        else:
            pct = (i + 1) / n
            r["grade"] = next(g for g, cut in cutoffs if pct <= cut + 1e-9)
            r["rank"] = i + 1
        prev = r
    return ranked


def weakest_category(row):
    scored = [(row[f"cat_{c}"], c) for c in CATEGORIES if row[f"cat_{c}"] is not None]
    return min(scored)[1] if scored else "-"


def write_csv(rows, path):
    fields = ["rank", "player", "grade", "games", "avg_score", "best_score", "accuracy", "hints"] + [f"cat_{c}" for c in CATEGORIES] + ["weakest", "last_played"]
    header = ["순위", "학생", "등급", "플레이 횟수", "평균 점수", "최고 점수", "정답률(%)", "힌트 사용"] + [f"{c}(%)" for c in CATEGORIES] + ["보완 필요 분야", "최근 플레이"]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig: 엑셀에서 한글이 깨지지 않게
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(k, "") if k != "weakest" else weakest_category(r) for k in fields])


def write_html(rows, records, path):
    n_players = len(rows)
    avg_acc = round(sum(r["accuracy"] for r in rows) / n_players, 1) if rows else 0
    grade_count = {g: sum(1 for r in rows if r["grade"] == g) for g in "ABCD"}
    cat_avg = {}
    for c in CATEGORIES:
        vals = [r[f"cat_{c}"] for r in rows if r[f"cat_{c}"] is not None]
        cat_avg[c] = round(sum(vals) / len(vals)) if vals else 0

    def cell(v):
        return "-" if v is None else f"{v}%"

    body = "\n".join(
        f"<tr><td>{r['rank']}</td><td>{html.escape(r['player'])}</td><td><span class='g g{r['grade']}'>{r['grade']}</span></td>"
        f"<td>{r['games']}</td><td>{r['avg_score']}</td><td>{r['best_score']}</td><td>{r['accuracy']}%</td>"
        + "".join(f"<td>{cell(r[f'cat_{c}'])}</td>" for c in CATEGORIES)
        + f"<td>{html.escape(weakest_category(r))}</td></tr>"
        for r in rows)
    bars = "".join(f"<div class='bar'><span>{c}</span><div class='track'><div class='fill' style='width:{cat_avg[c]}%'></div></div><b>{cat_avg[c]}%</b></div>" for c in CATEGORIES)

    doc = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>선생님 모드 - 퀴즈 성적 종합 보고서</title>
<style>
body{{font-family:"Pretendard","Malgun Gothic",sans-serif;background:#f5f3ff;color:#1e1b4b;margin:0;padding:32px 16px}}
.wrap{{max-width:1100px;margin:0 auto}} h1{{margin:0 0 4px}} .sub{{color:#6b7280;margin-bottom:24px}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:22px}}
.card{{background:#fff;border-radius:16px;padding:18px;box-shadow:0 8px 24px rgba(76,29,149,.07)}}
.card b{{font-size:28px;color:#7c3aed;display:block}} .card span{{color:#6b7280;font-size:13px}}
.grid{{display:grid;grid-template-columns:1fr 2fr;gap:14px;margin-bottom:22px}}
.bar{{display:grid;grid-template-columns:90px 1fr 48px;align-items:center;gap:8px;margin:10px 0;font-size:14px}}
.track{{height:12px;background:#ede9fe;border-radius:99px;overflow:hidden}} .fill{{height:100%;background:#7c3aed}}
table{{width:100%;border-collapse:collapse;font-size:14px;background:#fff}} th,td{{padding:10px 8px;border-bottom:1px solid #eee;text-align:center}}
th{{background:#f5f3ff}} .g{{display:inline-block;width:26px;height:26px;line-height:26px;border-radius:8px;color:#fff;font-weight:700}}
.gA{{background:#16a34a}} .gB{{background:#2563eb}} .gC{{background:#f59e0b}} .gD{{background:#dc2626}}
.dist span{{display:inline-block;margin-right:14px}} footer{{color:#6b7280;font-size:12px;margin-top:16px}}
@media(max-width:760px){{.cards,.grid{{grid-template-columns:1fr 1fr}}}}
</style></head><body><div class="wrap">
<h1>👩‍🏫 퀴즈 성적 종합 보고서</h1>
<p class="sub">생성 시각 {datetime.now().strftime('%Y-%m-%d %H:%M')} · 등급은 정답률 순위에 따른 상대평가(A 상위 20% / B 30% / C 30% / D 20%)</p>
<div class="cards">
<div class="card"><b>{n_players}명</b><span>참여 학생</span></div>
<div class="card"><b>{len(records)}회</b><span>총 플레이</span></div>
<div class="card"><b>{avg_acc}%</b><span>평균 정답률</span></div>
<div class="card dist"><span>A {grade_count['A']}</span><span>B {grade_count['B']}</span><span>C {grade_count['C']}</span><span>D {grade_count['D']}</span><br><span>등급 분포</span></div>
</div>
<div class="grid"><div class="card"><h3>카테고리별 평균 정답률</h3>{bars}</div>
<div class="card"><h3>지도 포인트</h3><ul>
<li>가장 취약한 분야: <b>{min(cat_avg, key=cat_avg.get) if rows else '-'}</b>. 해당 분야 복습 퀴즈를 추가로 배정하세요.</li>
<li>D 등급 학생은 힌트 사용 기록과 오답 분야를 함께 확인해 맞춤 지도를 권장합니다.</li>
<li>상세 수치는 report_detailed.csv에서 정렬·필터해 볼 수 있습니다.</li></ul></div></div>
<table><thead><tr><th>순위</th><th>학생</th><th>등급</th><th>플레이</th><th>평균 점수</th><th>최고 점수</th><th>정답률</th>{''.join(f'<th>{c}</th>' for c in CATEGORIES)}<th>보완 필요</th></tr></thead>
<tbody>{body}</tbody></table>
<footer>quiz-game · /teacher-dashboard 로 생성</footer></div></body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "sample_records.json")
    records = load_records(src)
    if not records:
        print("기록이 없습니다.")
        return
    rows = assign_relative_grades(summarize(records))
    write_html(rows, records, os.path.join(ROOT, "teacher_report.html"))
    write_csv(rows, os.path.join(ROOT, "report_detailed.csv"))
    print(f"학생 {len(rows)}명, 기록 {len(records)}건 → teacher_report.html, report_detailed.csv 생성 완료")


if __name__ == "__main__":
    main()
