#!/usr/bin/env python3
"""Tistory RSS에서 최근 글을 읽어 README의 블로그 목록을 갱신한다.

사용:
  python3 -I scripts/update_blog_index.py                 # RSS를 받아 README.md·README.en.md 갱신
  python3 -I scripts/update_blog_index.py --rss rss.xml   # 받아 둔 파일로 (테스트용)
  python3 -I scripts/update_blog_index.py --check         # 고치지 않고, 갱신이 필요하면 종료 코드 1

README 안의 <!-- BLOG:START --> 와 <!-- BLOG:END --> 사이만 바꾼다. 표시가 없으면 실패한다.
RSS 주소는 brand.md의 Tistory 링크에서 만든다. GitHub Actions(.github/workflows/blog.yml)가 매일 돌린다.
Python 3.8 이상, 표준 라이브러리만 쓴다.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import List, NamedTuple

ROOT = Path(__file__).resolve().parents[1]
READMES = ("README.md", "README.en.md")
START, END = "<!-- BLOG:START -->", "<!-- BLOG:END -->"
LIMIT = 5
FETCH_TIMEOUT = 15


class Post(NamedTuple):
    title: str
    link: str
    date: str  # YYYY-MM-DD


def rss_url() -> str:
    text = (ROOT / "brand.md").read_text(encoding="utf-8")
    m = re.search(r"^\|\s*Tistory\s*\|\s*(https?://\S+?)/?\s*\|", text, re.M)
    if not m:
        raise ValueError("brand.md 링크 표에서 Tistory 주소를 찾지 못함")
    return f"{m.group(1)}/rss"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "doubles2-blog-index/1.0"})
    with urllib.request.urlopen(req, timeout=FETCH_TIMEOUT) as resp:
        return resp.read()


def parse_posts(xml_bytes: bytes, *, limit: int = LIMIT) -> List[Post]:
    """RSS item을 최신순으로 limit개. 제목의 이중 이스케이프(&amp;mdash;)도 푼다."""
    items = ET.fromstring(xml_bytes).iter("item")
    posts = [
        Post(
            title=html.unescape(item.findtext("title", "")).strip(),
            link=item.findtext("link", "").strip(),
            date=parsedate_to_datetime(item.findtext("pubDate", "")).strftime("%Y-%m-%d"),
        )
        for item in items
    ]
    posts.sort(key=lambda p: p.date, reverse=True)
    return posts[:limit]


def render(posts: List[Post]) -> str:
    def text(title: str) -> str:  # 제목 속 [시리즈 #N]이 링크 문법과 섞이지 않게
        return title.replace("[", "\\[").replace("]", "\\]")

    lines = [f"- [{text(p.title)}]({p.link}) · {p.date}" for p in posts]
    return "\n".join([START, *lines, END])


def replace_block(text: str, block: str, filename: str) -> str:
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise ValueError(f"{filename}에 {START} … {END} 표시가 없음")
    return pattern.sub(lambda _: block, text, count=1)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rss", type=Path, help="RSS를 받지 않고 이 파일을 읽는다")
    ap.add_argument("--check", action="store_true", help="고치지 않고 갱신 필요 여부만 본다")
    args = ap.parse_args()

    try:
        xml_bytes = args.rss.read_bytes() if args.rss else fetch(rss_url())
        block = render(parse_posts(xml_bytes))
        stale = []
        for name in READMES:
            path = ROOT / name
            old = path.read_text(encoding="utf-8")
            new = replace_block(old, block, name)
            if new != old:
                stale.append(name)
                if not args.check:
                    path.write_text(new, encoding="utf-8")
    except (OSError, ValueError, ET.ParseError) as e:
        print(f"ERROR {e}", file=sys.stderr)
        return 2

    verb = "갱신 필요" if args.check else "갱신함"
    print(f"{verb}: {', '.join(stale)}" if stale else "변경 없음")
    return 1 if (args.check and stale) else 0


if __name__ == "__main__":
    sys.exit(main())
