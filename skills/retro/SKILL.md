---
name: retro
description: >-
  프로젝트나 큰 작업을 끝낸 뒤 그 결과를 채널마다 정해진 순서로 남긴다. GitHub(projects/ 카드·루트 README 표·wiki) →
  Tistory 회고 원고(tstory로 넘김) → LinkedIn 게시글 초안 순서이고, 대표 프로젝트가 바뀌면 brand.md와 Notion 카드 갱신안도 낸다.
  모든 공개 산출물은 brand.md의 공개 기준(회사명·시스템명·절대 수치 제외, 현 회사는 수치 없이)을 지킨다.
  Use when 프로젝트·PoC·개인 작업을 마쳤을 때, 오래 걸린 문제를 해결해서 남길 때, 포트폴리오나 README 프로젝트 표를 갱신할 때.
  Triggers: "회고 정리해줘", "retro", "/retro", "이 프로젝트 끝났어", "포트폴리오에 올려줘", "README 프로젝트 표 갱신".
  Not for: 세션 중간 인계 → handoff, 책·강의에서 배운 것 라우팅 → book-study(reflect), 강의 자료로 블로그 글 쓰기 → tstory,
  커밋·푸시 → git-confirm.
---

# 끝낸 일을 채널 순서대로 남기기

**산출물: 갱신된 GitHub 파일(카드·README 표·wiki)과 Tistory 회고 원고·LinkedIn 초안, 그리고 끝맺음 보고. Do NOT Tistory·LinkedIn에 직접 발행하거나, 공개 산출물에 회사명·시스템명·절대 수치를 넣거나, 확인 없이 Notion 공개 페이지를 고치지 않는다.**

작업 대상은 홈 레포 clone이다(기본 위치 `~/code/doubles2`, 홈 레포 `CLAUDE.md`가 정한 고정 위치).
채널마다 같은 일을 다른 초점으로 쓴다. GitHub는 구현(What & How to run), Tistory는 의사결정(Why & How), LinkedIn은 핵심 한 가지와 링크다.

## Step 0 — 규모 판정
- **작은 해결**(오류 하나, 노하우 하나): Step 3의 wiki 한 건만. 끝.
- **프로젝트 하나 끝**: Step 2~6 전체.
- **대표 프로젝트가 바뀜**(brand.md 4번의 카드가 늘거나 바뀜): 전체 + Step 7.

## Step 1 — 원칙 새로 읽기
이 스킬 폴더(스킬을 불러올 때 주어지는 Base directory) 기준 `../../principles/principles.md`를 읽고, 아래 Principles에 링크된 원칙 파일을 같은 폴더에서 읽는다.
**외워 둔 내용을 쓰지 말고 매번 새로 읽는다.** 그리고 홈 레포의 `brand.md`(공개 기준·링크·대표 프로젝트)를 읽는다.

## Step 2 — 재료 모으기
1. 무엇을 했는지 확인한다: 해당 `projects/<폴더>`의 `git log`·README, 이 세션에서 한 일, 사용자가 준 자료.
2. 4줄을 뽑는다: **문제 · 접근 · 결과 · 배운 점**. 결과의 숫자는 실제 출력·문서에서만 가져온다. 모르면 묻는다(한 번에 묶어서).
3. 공개 등급을 정한다: 개인(코드 공개) / 이전 회사(일반화, 개선률 가능) / 현 회사(일반화, 수치 없이). 원래 수치는 `private/brand-metrics.md`에만 적는다.

## Step 3 — GitHub
1. **카드**: `projects/<YYYY-MM>-<이름>/README.md`를 `projects/README.md`의 카드 형식으로 쓴다. 회사 프로젝트는 코드 없이 카드만, 폴더 대신 루트 README 표의 Case Study 행으로 둔다.
2. **루트 README 표**: `README.md`와 `README.en.md`의 프로젝트 표에 같은 행을 넣는다(한글·영어 둘 다). 상세 칸에 Notion·Tistory 링크 자리를 둔다.
3. **wiki**: 해결한 문제·배운 것을 `wiki/CLAUDE.md` 규칙대로 남긴다(비슷한 페이지가 있으면 그걸 고친다). `wiki/index.md` 갱신, `wiki/log.md`에 한 줄.

## Step 4 — Tistory 회고 원고
tstory 스킬로 넘긴다. 출처 유형은 **프로젝트 회고**(`skills/tstory/references/attribution.md` 유형 E), 구성은 `skills/tstory/references/structure.md`의 '프로젝트 회고 글'.
산출물은 원고 세트(`post.md` 등)까지다. 발행은 사용자가 한다. 발행 URL을 받으면 Step 3의 표·카드 링크 자리를 채운다.

## Step 5 — LinkedIn 초안
같은 글 폴더에 `linkedin.md`를 쓴다. 형식은 `references/linkedin-post.md`.
게시는 사용자가 한다(Claude in Chrome으로 대신 붙여 넣을 때도 게시 버튼 직전에 확인받는다).

## Step 6 — 점검
1. **공개 점검**: 이번에 만든 공개 파일(카드·README·wiki·post.md·linkedin.md)에 `private/brand-metrics.md` '원래 이름' 열의 회사·브랜드·시스템 이름이 없는지 grep한다. 현 회사 프로젝트면 %·금액·개수 숫자도 없는지 본다.
2. `skills/tstory/scripts/check_md.py`로 원고를 검사한다(🔗 브릿지 포함).
3. 홈 레포 루트에서 `python3 -I scripts/check_brand.py`를 돌려 채널 간 어긋남을 본다.
4. 커밋이 필요하면 git-confirm으로 넘긴다.

## Step 7 — 대표 프로젝트가 바뀔 때
1. `brand.md` 4번 카드의 변경안(diff)을 보여 주고 확인받은 뒤 고친다.
2. Notion 공개 포트폴리오의 카드 갱신안을 내고, 확인받은 뒤 Notion 커넥터로 고친다(공개 페이지는 즉시 반영된다).
3. LinkedIn Featured 교체가 필요하면 할 일로 알린다.

## Principles
- [[encode-lessons-in-structure]] — 매번 같은 순서로 채널을 돌므로 이 스킬로 고정했다. 공개 점검은 grep으로 한다.
- [[prove-it-works]] — 결과 수치는 실제 출력·문서에서만. 지어낸 숫자로 카드를 채우지 않는다.
- [[never-block-on-the-human]] — 로컬 파일은 쓰고 나서 보여 준다. 발행·게시·Notion 공개 페이지·git만 먼저 묻는다.
- [[subtract-before-you-add]] — wiki·표에 비슷한 항목이 있으면 새로 만들지 말고 고친다.

## 반패턴 (하지 말 것)
- 세 채널에 같은 문단을 복사하기. 채널마다 초점이 다르다.
- 회사 프로젝트 글에 회사명·시스템명·점포 수·금액, 현 회사의 개선률을 넣기.
- "자세한 건 링크에서"로 본문을 비우기. 각 산출물은 혼자 읽혀도 완결돼야 한다.
- 사용자 확인 없이 발행·게시하거나 Notion 공개 페이지를 고치기.

## 끝맺음 템플릿
```
retro: <프로젝트> (<규모>, 공개 등급: 개인/이전 회사/현 회사)
- GitHub: <카드 경로> · README 표 KO/EN · wiki <페이지>
- Tistory: <post.md 경로> (check_md OK/ERROR) · 발행 대기
- LinkedIn: <linkedin.md 경로> · 게시 대기
- 공개 점검: 원래 이름 0건 / <발견한 것>
- 남은 일: <발행 URL 채우기 / brand.md·Notion 갱신 / 커밋>
```
