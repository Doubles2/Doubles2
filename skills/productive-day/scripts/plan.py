#!/usr/bin/env python3
"""목표·할 일 관리에서 매번 손으로 하던 계산을 맡는다. 노션은 건드리지 않는다.

사용:
  plan.py split --template "머니 트렌드 p.{a}–{b} 읽기" --range 136 432 \
                --start 2026-12-16 --end 2026-12-31 --project <프로젝트 URL> [--priority 보통] [--skip sat,sun]
      → 분량을 날짜에 고르게 나눠 notion-create-pages의 pages 배열(JSON)을 낸다.
        단위 수 = 날짜 수면 하루 하나({n}/{a}). 템플릿에 {a}·{b}·{n}을 쓸 수 있다.
  plan.py day  --date 2026-12-16 [--habit-goal 영어·중국어 ...] < rows.json
      → 그날 할 일과 밀린 일(날짜 < D, 완료 아님)을 목표 → 프로젝트로 묶은 Markdown과 오늘 쉬는 목표.
        대상 날짜 이후 행이 입력에 있으면 쉬는 목표의 다음 날짜도 붙인다.
        --habit-goal(이름의 일부)에 걸리는 목표는 할 일 카드가 없어도 쉬지 않는다: 「매일 습관」으로 따로 낸다.
  plan.py pace --today 2026-12-20 < rows.json
      → 프로젝트마다 완료 수 / 오늘까지 했어야 할 수 / 전체 수, 뒤처진 순서로 Markdown 표.

rows.json: {"tasks": [...], "projects": [...], "goals": [...]} — 각 값은 notion-query-data-sources
view 모드 결과의 results 배열(또는 {"results": [...]} 그대로). projects·goals는 이름을 붙이는 데만 쓴다.
Python 3.8 이상, 표준 라이브러리만 쓴다.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict

WEEKDAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
KO_DAY = "월화수목금토일"


def page_id(url: str) -> str:
    """노션 URL·UUID에서 32자리 id만 뽑는다(대시 유무와 ?pvs= 차이를 없앤다)."""
    m = re.findall(r"[0-9a-f]{32}", url.replace("-", ""))
    return m[-1] if m else url


def rows(data, key):
    v = data.get(key, [])
    return v.get("results", []) if isinstance(v, dict) else v


def relation(value) -> list[str]:
    if not value:
        return []
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            value = [value]
    return [page_id(u) for u in value]


def task_date(row) -> str:
    return row.get("date:날짜:start") or ""


def names(data) -> dict[str, str]:
    out = {}
    for key in ("projects", "goals"):
        for r in rows(data, key):
            out[page_id(r.get("url", ""))] = r.get("이름", "")
    return out


def cmd_split(a) -> int:
    start = dt.date.fromisoformat(a.start)
    end = dt.date.fromisoformat(a.end)
    skip = {WEEKDAYS.index(s.strip()) for s in a.skip.split(",") if s.strip()} if a.skip else set()
    days = [start + dt.timedelta(i) for i in range((end - start).days + 1)]
    days = [d for d in days if d.weekday() not in skip]
    lo, hi = a.range
    total = hi - lo + 1
    if not days or total < len(days):
        print(f"날짜 {len(days)}일 > 분량 {total}: 날짜를 줄이거나 하루 하나씩 넣는다", file=sys.stderr)
        return 1
    pages, cur = [], lo
    for i, d in enumerate(days):
        b = lo - 1 + round(total * (i + 1) / len(days))
        title = a.template.format(a=cur, b=b, n=cur)
        props = {"이름": title, "상태": "시작 전", "date:날짜:start": d.isoformat(),
                 "date:날짜:is_datetime": 0, "우선순위": a.priority}
        if a.project:
            props["프로젝트"] = [a.project]
        pages.append({"properties": props})
        cur = b + 1
    print(json.dumps(pages, ensure_ascii=False))
    print(f"# {len(days)}일 · 하루 평균 {total / len(days):.1f}", file=sys.stderr)
    return 0


def goal_map(data) -> dict[str, str]:
    """프로젝트 id → 목표 id."""
    return {page_id(r.get("url", "")): (relation(r.get("목표")) or [""])[0] for r in rows(data, "projects")}


def cmd_day(a, data) -> int:
    """목표 → 프로젝트 순으로 묶는다. 밀린 일은 날짜를 옮기지 않고 그대로 보여 준다."""
    day = a.date
    label = dt.date.fromisoformat(day)
    nm, goal_of = names(data), goal_map(data)
    grouped = defaultdict(lambda: defaultdict(list))  # 목표 → 프로젝트 → 항목
    later = {}  # 목표 → 다음 할 일 날짜 (대상 날짜 이후 행이 입력에 있을 때만)
    slots = defaultdict(list)  # 때(오전·오후·밤) → 할 일 이름. 하루 6칸 = 때마다 2개
    for r in rows(data, "tasks"):
        d = task_date(r)
        if not d or r.get("상태") == "완료":
            continue
        proj = (relation(r.get("프로젝트")) or ["(프로젝트 없음)"])[0]
        goal = goal_of.get(proj, "")
        if d > day:
            later.setdefault(goal, d)
            continue
        item = f"{r.get('이름', '')} · {r.get('우선순위') or '-'}" + ("" if d == day else f" · 밀림({d[5:]})")
        grouped[goal][proj].append((d != day, item))
        slots[r.get("때") or "때 없음"].append(r.get("이름", ""))
    print(f"## {day[5:]} ({KO_DAY[label.weekday()]}) 할 일")
    for goal, projs in grouped.items():
        print(f"\n### {nm.get(goal) or '(목표 없음)'}")
        for proj, items in projs.items():
            print(f"- **{nm.get(proj, proj)}**")
            for _, it in sorted(items, key=lambda t: not t[0]):  # 밀린 일 먼저
                print(f"  - {it}")
    if slots:
        print("\n### 하루 6칸 (때마다 2개까지)")
        for slot in ("오전", "오후", "밤", "때 없음"):
            if slots[slot]:
                over = f" · {len(slots[slot]) - 2}개 넘침" if slot != "때 없음" and len(slots[slot]) > 2 else ""
                print(f"- {slot} {len(slots[slot])}{over}: {', '.join(slots[slot])}")
    idle = [g for g in rows(data, "goals") if page_id(g.get("url", "")) not in grouped]
    habit = [g for g in idle if any(k in g.get("이름", "") for k in a.habit_goal)]
    rest = [g for g in idle if g not in habit]
    if habit:
        print("\n### 매일 습관 (할 일 카드 없음)")
        for g in habit:
            print(f"- {g.get('이름', '')}")
    if rest:
        print("\n### 오늘 쉬는 목표")
        for g in rest:
            nxt = later.get(page_id(g.get("url", "")))
            print(f"- {g.get('이름', '')}" + (f" · 다음 {nxt[5:]}" if nxt else ""))
    if not grouped:
        print("\n할 일 없음")
    return 0


def cmd_pace(a, data) -> int:
    nm, goal_of = names(data), goal_map(data)
    stat = defaultdict(lambda: [0, 0, 0])  # 완료, 오늘까지 예정, 전체
    for r in rows(data, "tasks"):
        for proj in relation(r.get("프로젝트")) or ["(프로젝트 없음)"]:
            s = stat[proj]
            s[2] += 1
            s[0] += r.get("상태") == "완료"
            s[1] += bool(task_date(r)) and task_date(r) <= a.today
    table = []
    for proj, (done, due, total) in stat.items():
        gap = due - done
        table.append((gap, nm.get(goal_of.get(proj, ""), ""), nm.get(proj, proj), done, due, total))
    table.sort(key=lambda t: -t[0])
    print(f"## 진척 점검 · {a.today}\n")
    print("| 목표 | 프로젝트 | 완료 | 오늘까지 예정 | 전체 | 완료율 | 밀린 수 |")
    print("|---|---|---|---|---|---|---|")
    for gap, goal, proj, done, due, total in table:
        print(f"| {goal} | {proj} | {done} | {due} | {total} | {round(done / total * 100)}% | {max(gap, 0)} |")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("split")
    s.add_argument("--template", required=True)
    s.add_argument("--range", nargs=2, type=int, required=True, metavar=("FROM", "TO"))
    s.add_argument("--start", required=True)
    s.add_argument("--end", required=True)
    s.add_argument("--project", default="")
    s.add_argument("--priority", default="보통")
    s.add_argument("--skip", default="", help="건너뛸 요일, 예: sat,sun")
    d = sub.add_parser("day")
    d.add_argument("--date", required=True)
    d.add_argument("--habit-goal", action="append", default=[], help="매일 습관으로 하는 목표 이름의 일부(여러 번)")
    c = sub.add_parser("pace")
    c.add_argument("--today", default=dt.date.today().isoformat())
    a = p.parse_args()
    if a.cmd == "split":
        return cmd_split(a)
    data = json.load(sys.stdin)
    return cmd_day(a, data) if a.cmd == "day" else cmd_pace(a, data)


if __name__ == "__main__":
    sys.exit(main())
