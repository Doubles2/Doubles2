#!/usr/bin/env bash
# 중국어 문장을 macOS 음성(Tingting, 중국 본토)으로 읽어 m4a 파일로 만든다.
# 사용: zh_audio.sh "<중국어 문장>" <출력.m4a> [속도]
#   속도: 1분에 읽는 단어 수. 기본 150(천천히). 보통 빠르기는 200.
# macOS 전용(say, afconvert). 다른 운영체제에서는 만들지 않고 종료 코드 1.
set -euo pipefail

text="${1:?중국어 문장}"
out="${2:?출력 파일(.m4a)}"
rate="${3:-150}"
voice="Tingting"

command -v say >/dev/null 2>&1 || { echo "say 없음(macOS 전용)" >&2; exit 1; }
say -v '?' | grep -q "^$voice " || { echo "음성 $voice 없음: 시스템 설정 > 손쉬운 사용 > 읽기 및 말하기에서 추가" >&2; exit 1; }

tmp="$(mktemp -t zh_audio).aiff"
trap 'rm -f "$tmp"' EXIT
say -v "$voice" -r "$rate" -o "$tmp" -- "$text"
afconvert -f m4af -d aac "$tmp" "$out"
echo "$out"
