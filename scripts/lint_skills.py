#!/usr/bin/env python3
"""doubles2 스킬이 공통 틀을 지키는지 검사한다. 고치지는 않는다.

사용:
  python3 -I scripts/lint_skills.py            # 저장소 전체 검사
  python3 -I scripts/lint_skills.py --hook     # PostToolUse 훅: stdin JSON의 파일이 skills/ 아래일 때만 검사

틀(로렌 탄 방식):
  description에 Use when · Triggers · Not for / 첫머리 **산출물:** 줄 / Step 0 규모 판정 /
  Step 1 원칙 새로 읽기 / ## Principles 의 [[링크]]가 principles/ 에 실제로 있음 /
  ## 반패턴 / ## 끝맺음 / 본문이 가리키는 references/·scripts/ 경로가 실제로 있음 / 길이 상한 /
  description 1024자 이하 / 본문에 ~/code/doubles2/ 같은 개인 clone 경로가 없음(원칙·스크립트는 플러그인 안의 것을 쓴다)
실패하면 종료 코드 2(훅에서는 Claude에게 결과가 전달된다). Python 3.8 이상에서 돈다.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MAX_LINES = 180
MAX_DESC = 1024  # Agent Skills 규격의 description 상한
# 틀을 아직 적용하지 않기로 한 스킬(다른 곳에서 쓰이지 않음).
SKIP = {"tstory", "resume"}
# 스킬마다 면제하는 검사.
EXEMPT = {"git-confirm": {"step1"}}


def find_root(start: Path) -> Path | None:
    for p in [start, *start.parents]:
        if (p / "skills").is_dir() and (p / "principles" / "principles.md").is_file():
            return p
    return None


def check_skill(skill_dir: Path, root: Path) -> list[str]:
    name = skill_dir.name
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return [f"{name}: SKILL.md 없음"]
    text = md.read_text(encoding="utf-8")
    errs: list[str] = []
    skip = EXEMPT.get(name, set())

    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return [f"{name}: frontmatter 없음"]
    front, body = m.group(1), text[m.end():]
    if not re.search(rf"^name:\s*{re.escape(name)}\s*$", front, re.M):
        errs.append(f"{name}: frontmatter name이 폴더 이름과 다름")
    for key in ("Use when", "Triggers", "Not for"):
        if key not in front:
            errs.append(f"{name}: description에 '{key}' 없음")
    desc = re.search(r"^description:\s*>?-?\s*\n?(.*)", front, re.M | re.S)
    if desc:
        desc_text = " ".join(line.strip() for line in desc.group(1).splitlines())
        if len(desc_text) > MAX_DESC:
            errs.append(f"{name}: description {len(desc_text)}자 > {MAX_DESC}자")
    if "~/code/doubles2/" in body:
        errs.append(f"{name}: 본문에 ~/code/doubles2/ 경로. 원칙·스크립트는 스킬 폴더 기준 경로(../../principles/, scripts/)로")

    if "**산출물:" not in body:
        errs.append(f"{name}: 첫머리 '**산출물:**' 줄 없음")
    if not re.search(r"^## Step 0", body, re.M):
        errs.append(f"{name}: '## Step 0' (규모 판정) 없음")
    if "step1" not in skip and not re.search(r"^## Step 1 — 원칙 새로 읽기", body, re.M):
        errs.append(f"{name}: '## Step 1 — 원칙 새로 읽기' 없음")
    for head in ("## Principles", "## 반패턴", "## 끝맺음"):
        if not re.search(rf"^{re.escape(head)}", body, re.M):
            errs.append(f"{name}: '{head}' 섹션 없음")

    sec = re.search(r"^## Principles\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if sec:
        links = re.findall(r"\[\[([\w-]+)\]\]", sec.group(1))
        if not links:
            errs.append(f"{name}: Principles에 [[원칙]] 링크 없음")
        for link in links:
            if not (root / "principles" / f"{link}.md").is_file():
                errs.append(f"{name}: 원칙 [[{link}]] 파일 없음 (principles/{link}.md)")

    for ref in sorted(set(re.findall(r"`((?:references|scripts)/[^`\s<>]+)`", body))):
        if "<" in ref or "*" in ref:
            continue
        # 스킬 폴더 기준, 없으면 저장소 루트 기준(공용 scripts/)
        if not (skill_dir / ref).exists() and not (root / ref).exists():
            errs.append(f"{name}: 본문이 가리키는 {ref} 없음")

    n = text.count("\n") + 1
    if n > MAX_LINES:
        errs.append(f"{name}: SKILL.md {n}줄 > {MAX_LINES}줄. 세부는 references/로")
    return errs


def lint(root: Path) -> list[str]:
    errs: list[str] = []
    for d in sorted((root / "skills").iterdir()):
        if d.is_dir() and d.name not in SKIP:
            errs += check_skill(d, root)
    return errs


def main() -> int:
    if "--hook" in sys.argv:
        try:
            data = json.load(sys.stdin)
        except ValueError:
            return 0
        path = (data.get("tool_input") or {}).get("file_path") or ""
        if "/skills/" not in path and "/principles/" not in path:
            return 0
        root = find_root(Path(path).resolve().parent)
        if root is None:
            return 0
    else:
        root = find_root(Path.cwd()) or find_root(Path(__file__).resolve().parent)
        if root is None:
            print("doubles2 저장소를 찾지 못함", file=sys.stderr)
            return 1

    errs = lint(root)
    if errs:
        print("스킬 틀 검사 실패 (scripts/lint_skills.py):", file=sys.stderr)
        for e in errs:
            print(f"- {e}", file=sys.stderr)
        return 2
    if "--hook" not in sys.argv:
        print(f"스킬 틀 검사 통과 ({root})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
