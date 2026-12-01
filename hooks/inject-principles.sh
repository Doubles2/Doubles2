#!/bin/sh
# SessionStart 훅: doubles2 원칙 목차를 세션 맥락에 넣는다(로렌 탄 brainmaxxing의 inject-brain.sh와 같은 역할).
# 스킬이 불리지 않는 작은 일에서도 판단 기준이 남게 하려는 것이다. 원칙 파일이 없으면 아무것도 하지 않는다.
ROOT="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
INDEX="$ROOT/principles/principles.md"
[ -f "$INDEX" ] || exit 0
echo "doubles2 원칙(판단 기준). 자세한 내용은 $ROOT/principles/<이름>.md 에 있고, doubles2 스킬은 Step 1에서 새로 읽는다:"
grep '^- \[\[' "$INDEX"
exit 0
