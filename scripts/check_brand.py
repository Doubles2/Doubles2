#!/usr/bin/env python3
"""채널마다 한 줄 소개와 링크가 brand.md와 같은지 검사한다. 고치지는 않는다.

사용:
  python3 -I scripts/check_brand.py             # README · GitHub 프로필 · Tistory 첫 화면
  python3 -I scripts/check_brand.py --offline   # README만 (네트워크·gh 없이)

기준은 저장소 루트 brand.md(1번 링크 표, 2번 한 줄 소개 표)다.
Notion·LinkedIn은 공개 API가 없어 여기서 보지 않는다. 끝에 수동 점검 목록을 출력한다.
어긋난 곳이 있으면 종료 코드 1. Python 3.8 이상, 표준 라이브러리만 쓴다.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List

ROOT = Path(__file__).resolve().parents[1]
BRAND_MD = ROOT / "brand.md"
LINK_NAMES = ("GitHub", "Tistory", "Notion", "LinkedIn")
BANNED = ("instagram.com",)  # 전문 채널에 넣지 않기로 한 링크
FETCH_TIMEOUT = 10
URL_RE = re.compile(r"https?://[^\s|)<>\"']+")


class BrandError(Exception):
    """brand.md에서 기준값을 읽지 못했다."""


class Skip(Exception):
    """이 검사를 돌릴 수 없다(도구·네트워크 없음). 실패와 구분한다."""


@dataclass(frozen=True)
class Brand:
    one_liner_ko: str
    one_liner_en: str
    github_bio: str
    links: Dict[str, str]


def normalize(text: str) -> str:
    """URL 비교용: 소문자, 스킴·www 제거, 끝 슬래시 제거."""
    text = re.sub(r"https?://", "", text.lower())
    return text.replace("www.", "").rstrip("/")


def table_value(text: str, key: str) -> str:
    m = re.search(rf"^\|\s*{re.escape(key)}\s*\|\s*(.+?)\s*\|\s*$", text, re.M)
    if not m:
        raise BrandError(f"brand.md 표에서 '{key}' 행을 찾지 못함")
    return m.group(1)


def load_brand(path: Path) -> Brand:
    text = path.read_text(encoding="utf-8")
    links = {}
    for name in LINK_NAMES:
        m = URL_RE.search(table_value(text, name))
        if not m:
            raise BrandError(f"brand.md '{name}' 행에 URL이 없음")
        links[name] = m.group(0)
    return Brand(
        one_liner_ko=table_value(text, "한국어"),
        one_liner_en=table_value(text, "English"),
        github_bio=table_value(text, "GitHub bio"),
        links=links,
    )


def missing_links(text: str, brand: Brand, names: tuple = LINK_NAMES) -> List[str]:
    body = normalize(text)
    problems = [f"{n} 링크 없음 ({brand.links[n]})" for n in names if normalize(brand.links[n]) not in body]
    problems += [f"빼기로 한 링크가 남아 있음: {b}" for b in BANNED if b in body]
    return problems


def check_readme(brand: Brand, filename: str, one_liner: str) -> List[str]:
    text = (ROOT / filename).read_text(encoding="utf-8")
    problems = [] if one_liner in text else [f"한 줄 소개가 brand.md와 다름 (기대: {one_liner})"]
    # README는 GitHub 안에 있으므로 GitHub 링크는 요구하지 않는다.
    return problems + missing_links(text, brand, ("Tistory", "Notion", "LinkedIn"))


def gh_json(endpoint: str):
    try:
        out = subprocess.run(
            ["gh", "api", endpoint], capture_output=True, text=True, check=True, timeout=FETCH_TIMEOUT
        )
    except FileNotFoundError:
        raise Skip("gh CLI 없음") from None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        raise Skip(f"gh api {endpoint} 실패: {getattr(e, 'stderr', '') or e}") from None
    return json.loads(out.stdout)


def check_github(brand: Brand) -> List[str]:
    login = brand.links["GitHub"].rstrip("/").rsplit("/", 1)[-1]
    user = gh_json(f"users/{login}")
    problems = []
    if (user.get("bio") or "").strip() != brand.github_bio:
        problems.append(f"bio가 brand.md의 GitHub bio 줄과 다름 (지금: {user.get('bio')!r})")
    socials = " ".join(a.get("url", "") for a in gh_json(f"users/{login}/social_accounts"))
    profile = f"{user.get('blog') or ''} {socials}"
    return problems + missing_links(profile, brand, ("Tistory", "LinkedIn"))


def check_tistory(brand: Brand) -> List[str]:
    req = urllib.request.Request(brand.links["Tistory"], headers={"User-Agent": "check_brand/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=FETCH_TIMEOUT) as resp:
            html = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, TimeoutError) as e:
        raise Skip(f"Tistory 첫 화면을 받지 못함: {e}") from None
    problems = [] if brand.one_liner_ko in html else ["블로그 소개에 한국어 한 줄 소개가 없음"]
    return problems + missing_links(html, brand, ("GitHub", "Notion", "LinkedIn"))


def run(checks: Dict[str, Callable[[], List[str]]]) -> int:
    failed = 0
    for name, check in checks.items():
        try:
            problems = check()
        except Skip as e:
            print(f"SKIP  {name}: {e}")
            continue
        if problems:
            failed += 1
            print(f"FAIL  {name}")
            for p in problems:
                print(f"        - {p}")
        else:
            print(f"OK    {name}")
    return failed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--offline", action="store_true", help="README만 검사 (gh·네트워크 없이)")
    args = ap.parse_args()

    try:
        brand = load_brand(BRAND_MD)
    except (OSError, BrandError) as e:
        print(f"ERROR brand.md를 읽지 못함: {e}", file=sys.stderr)
        return 2

    checks: Dict[str, Callable[[], List[str]]] = {
        "README.md": lambda: check_readme(brand, "README.md", brand.one_liner_ko),
        "README.en.md": lambda: check_readme(brand, "README.en.md", brand.one_liner_en),
    }
    if not args.offline:
        checks["GitHub 프로필"] = lambda: check_github(brand)
        checks["Tistory 첫 화면"] = lambda: check_tistory(brand)

    failed = run(checks)
    print("\n수동 점검 (API 없음): Notion 공개 페이지 헤더·카드, LinkedIn 헤드라인·About·Featured가 brand.md와 같은지")
    print(f"\n{'어긋남 ' + str(failed) + '곳' if failed else '모두 일치'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
