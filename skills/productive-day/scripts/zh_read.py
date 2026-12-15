#!/usr/bin/env python3
"""병음을 한글 발음 + 성조 화살표로 바꾼다. 성조 변화(3성·不)를 반영한다.

사용:
  zh_read.py "wǒ jīntiān yǒu yuē"        → 워↓ 진→티엔→ 요우↓ 위에→
  zh_read.py "wo3 you3 hua4"               (숫자 성조도 된다)
  zh_read.py --legend                      화살표 뜻

한글은 '이렇게 읽으면 가깝다'는 길잡이다. z/zh, c/ch, s/sh, j/zh는 한글로 구별되지 않으니 소리 파일로 확인한다.
성조 변화: 3성 뒤에 1·2·4성·경성 → 반3성(↓), 3성+3성 → 2성+3성(연속이면 마지막만 3성), 不(bù)+4성 → bú.
一(yī)의 변화는 한자를 봐야 해서 하지 않는다. Python 3.8 이상, 표준 라이브러리만 쓴다.
"""
from __future__ import annotations

import re
import sys
import unicodedata

ARROW = {1: "→", 2: "↗", 3: "↘↗", 4: "↘", 5: "·", 33: "↓"}  # 33 = 반3성
LEGEND = "→ 1성(높고 평평) · ↗ 2성(올림) · ↘↗ 3성(내렸다 올림) · ↓ 반3성(낮게 끝) · ↘ 4성(뚝 떨어짐) · · 경성(가볍게)"

TONE_MARKS = {"ā": ("a", 1), "á": ("a", 2), "ǎ": ("a", 3), "à": ("a", 4),
              "ē": ("e", 1), "é": ("e", 2), "ě": ("e", 3), "è": ("e", 4),
              "ī": ("i", 1), "í": ("i", 2), "ǐ": ("i", 3), "ì": ("i", 4),
              "ō": ("o", 1), "ó": ("o", 2), "ǒ": ("o", 3), "ò": ("o", 4),
              "ū": ("u", 1), "ú": ("u", 2), "ǔ": ("u", 3), "ù": ("u", 4),
              "ǖ": ("v", 1), "ǘ": ("v", 2), "ǚ": ("v", 3), "ǜ": ("v", 4), "ü": ("v", 0)}

# 초성 → 한글 자음(초성 번호). 한글 초성 순서: ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
INITIAL = {"b": "ㅂ", "p": "ㅍ", "m": "ㅁ", "f": "ㅍ", "d": "ㄷ", "t": "ㅌ", "n": "ㄴ", "l": "ㄹ",
           "g": "ㄱ", "k": "ㅋ", "h": "ㅎ", "j": "ㅈ", "q": "ㅊ", "x": "ㅅ",
           "zh": "ㅈ", "ch": "ㅊ", "sh": "ㅅ", "r": "ㄹ", "z": "ㅉ", "c": "ㅊ", "s": "ㅆ", "": "ㅇ"}

# 운모 → 자음이 앞에 올 때의 한글(첫 글자는 ㅇ으로 시작, 초성을 바꿔 끼운다)
FINAL = {"a": "아", "o": "오", "e": "어", "i": "이", "u": "우", "v": "위", "er": "얼",
         "ai": "아이", "ei": "에이", "ao": "아오", "ou": "오우",
         "an": "안", "en": "언", "ang": "앙", "eng": "엉", "ong": "옹",
         "ia": "이아", "ie": "이에", "iao": "이아오", "iu": "이우", "ian": "이엔", "in": "인",
         "iang": "이앙", "ing": "잉", "iong": "이옹",
         "ua": "와", "uo": "워", "uai": "와이", "ui": "우이", "uan": "완", "un": "운", "uang": "왕", "ueng": "웡",
         "ve": "위에", "van": "위엔", "vn": "윈"}

# 자음 없이 쓰는 철자(y·w)
ZERO = {"a": "아", "o": "오", "e": "어", "er": "얼", "ai": "아이", "ei": "에이", "ao": "아오", "ou": "오우",
        "an": "안", "en": "언", "ang": "앙", "eng": "엉",
        "yi": "이", "ya": "야", "ye": "예", "yao": "야오", "you": "요우", "yan": "옌", "yin": "인",
        "yang": "양", "ying": "잉", "yong": "용", "yu": "위", "yue": "위에", "yuan": "위엔", "yun": "윈",
        "wu": "우", "wa": "와", "wo": "워", "wai": "와이", "wei": "웨이", "wan": "완", "wen": "원",
        "wang": "왕", "weng": "웡"}

INITIALS = sorted((k for k in INITIAL if k), key=len, reverse=True)
J_GROUP = {"j", "q", "x"}           # u는 ü로 읽는다
FLAT_I = {"z", "c", "s", "zh", "ch", "sh", "r"}  # i는 '으'


def swap_initial(hangul: str, jamo: str) -> str:
    """첫 글자의 초성(ㅇ)을 jamo로 바꾼다."""
    first = ord(hangul[0]) - 0xAC00
    cho, rest = divmod(first, 588)
    return chr(0xAC00 + CHO.index(jamo) * 588 + rest) + hangul[1:]


def syllable_ko(base: str) -> str | None:
    if base in ZERO:
        return ZERO[base]
    for ini in INITIALS:
        if base.startswith(ini):
            fin = base[len(ini):]
            if ini in J_GROUP and fin.startswith("u"):
                fin = "v" + fin[1:]
            if fin == "i" and ini in FLAT_I:
                return swap_initial("으", INITIAL[ini])
            if fin in FINAL:
                return swap_initial(FINAL[fin], INITIAL[ini])
            return None
    return None


VALID = {}  # 한글로 바뀌는 모든 병음 음절
for _b in list(ZERO) + [i + f for i in INITIALS for f in list(FINAL) + ["u", "ue", "uan", "un"]]:
    _k = syllable_ko(_b)
    if _k:
        VALID[_b] = _k


def strip_tones(word: str) -> tuple[str, list[int]]:
    """성조 부호를 떼고, 글자 위치별 성조(0 = 없음)를 돌려준다."""
    word = unicodedata.normalize("NFC", word.lower())
    base, tones = [], []
    for ch in word:
        if ch in TONE_MARKS:
            b, t = TONE_MARKS[ch]
            base.append(b)
            tones.append(t)
        elif ch.isalpha():
            base.append(ch)
            tones.append(0)
    return "".join(base), tones


def segment(base: str) -> list[tuple[int, int]] | None:
    """가장 적은 음절 수로 나눈다(동적 계획법)."""
    n = len(base)
    best: list[list[tuple[int, int]] | None] = [None] * (n + 1)
    best[0] = []
    for i in range(n):
        if best[i] is None:
            continue
        for j in range(min(n, i + 6), i, -1):
            if base[i:j] in VALID and (best[j] is None or len(best[j]) > len(best[i]) + 1):
                best[j] = best[i] + [(i, j)]
    return best[n]


def parse(text: str) -> list[list[tuple[str, int]]]:
    """단어마다 (음절, 성조) 목록. 숫자 성조(wo3)도 받는다."""
    words = []
    for raw in re.split(r"[\s,.!?;:，。！？、]+", text.strip()):
        if not raw:
            continue
        raw = raw.replace("'", "").replace("’", "")
        if re.search(r"\d", raw):  # wo3 you3
            sylls = [(s.replace("ü", "v"), int(t) if t else 5)
                     for s, t in re.findall(r"([a-zü]+)([1-5]?)", raw.lower())]
            words.append([(s, 5 if t == 5 else t) for s, t in sylls])
            continue
        base, tones = strip_tones(raw)
        spans = segment(base)
        if spans is None:
            words.append([(raw, 0)])
            continue
        words.append([(base[i:j], max(tones[i:j]) or 5) for i, j in spans])
    return words


def sandhi(flat: list[tuple[str, int]]) -> list[int]:
    tones = [t for _, t in flat]
    out = tones[:]
    for k, (s, t) in enumerate(flat):
        nxt = tones[k + 1] if k + 1 < len(tones) else None
        if s == "bu" and t == 4 and nxt == 4:
            out[k] = 2
        elif t == 3 and nxt == 3:
            out[k] = 2
        elif t == 3 and nxt in (1, 2, 4, 5):
            out[k] = 33
    return out


def read(text: str) -> str:
    words = parse(text)
    flat = [s for w in words for s in w]
    tones = sandhi(flat)
    out, k = [], 0
    for w in words:
        part = ""
        for s, _ in w:
            ko = VALID.get(s, s)
            part += ko + ARROW.get(tones[k], "")
            k += 1
        out.append(part)
    return " ".join(out)


def main() -> int:
    if "--legend" in sys.argv:
        print(LEGEND)
        return 0
    text = " ".join(a for a in sys.argv[1:]) or sys.stdin.read()
    for line in text.splitlines() or [text]:
        print(read(line) if line.strip() else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
