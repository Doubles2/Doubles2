#!/usr/bin/env bash
# 항목 폴더의 원본 사진을 읽기 좋은 크기로 줄여 복사한다. 원본은 건드리지 않는다.
# 사용: prep_photos.sh <항목 폴더> [출력 폴더]
#   출력 폴더 기본값: ${TMPDIR}/book-study/<항목 폴더 이름>  (세션 scratchpad를 주면 그곳에)
# 출력: 파일명 순서(= 읽은 순서)대로 01.jpg, 02.jpg ... 경로를 한 줄씩 출력.
set -euo pipefail
SIZE="${PHOTO_SIZE:-1600}"
[ $# -ge 1 ] || { echo "사용: $0 <항목 폴더> [출력 폴더]" >&2; exit 2; }
item="${1%/}"
[ -d "$item" ] || { echo "항목 폴더 없음: $item" >&2; exit 1; }
photos() { find "$1" -maxdepth 1 -type f \( -iname '*.jp*g' -o -iname '*.png' -o -iname '*.heic' \) | sort; }
src="$item/원본"
# 미리 만들어 둔 원본/이 비어 있고 사진은 항목 폴더에 바로 넣은 경우도 읽는다(원본은 옮기지 않는다).
if [ ! -d "$src" ] || [ -z "$(photos "$src")" ]; then
  if [ -n "$(photos "$item")" ]; then
    echo "참고: 원본/에 사진이 없어 항목 폴더의 사진을 읽음: $item" >&2
    src="$item"
  fi
fi
out="${2:-${TMPDIR:-/tmp}/book-study/$(basename "$item")}"
mkdir -p "$out"

# 사진의 회전 정보(EXIF orientation)를 반영해 줄인다. sips -Z는 이 정보를 무시해서
# 기기를 거꾸로 들고 찍은 사진이 뒤집힌 채 나온다(2026-12-02 결정적 순간의 대화 12~13장).
# Pillow가 없거나 HEIC면 sips로 줄이고, 회전을 반영하지 못했다고 알린다.
shrink() {
  local heic=0
  case "$1" in *.[hH][eE][iI][cC]) heic=1 ;; esac
  if [ "$heic" -eq 0 ] && python3 -I -c 'import PIL' 2>/dev/null; then
    python3 -I -c 'import sys
from PIL import Image, ImageOps
src, dst, size = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
im.thumbnail((size, size))
im.save(dst, "JPEG", quality=85)' "$1" "$2" "$SIZE"
  else
    sips -Z "$SIZE" -s format jpeg "$1" --out "$2" >/dev/null
    echo "참고: Pillow가 없거나 HEIC라 sips로 줄임(사진 회전 정보는 반영 안 됨): $1" >&2
  fi
}

i=0
while IFS= read -r f; do
  i=$((i+1))
  dst="$out/$(printf '%02d' "$i").jpg"
  shrink "$f" "$dst"
  echo "$dst"
done < <(photos "$src")
[ "$i" -gt 0 ] || { echo "사진 없음: $src" >&2; exit 1; }
