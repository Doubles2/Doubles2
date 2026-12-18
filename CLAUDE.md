# doubles2 — 홈 레포

이 저장소는 세 가지를 한곳에 담는다.

1. **스킬 모음**: 내가 만들어 쓰는 Claude Code 스킬. 이 repo 자체가 플러그인 마켓플레이스다.
2. **포트폴리오**: 코드·모델 작업은 별도 repo를 만들지 않고 `projects/` 아래 폴더로 쌓는다.
3. **노하우 위키**: 해결한 문제와 배운 것을 `wiki/`에 쌓아 같은 설명을 반복하지 않는다.

로컬 위치는 어느 컴퓨터에서든 `~/code/doubles2`로 고정한다(tstory·resume이 이 경로를 쓴다).
나머지 스킬은 플러그인 안의 원칙·스크립트를 스킬 폴더 기준 경로로 읽는다. 본문에 clone 경로를 쓰지 않는다(lint가 잡는다).
에이전트는 가능하면 이 폴더에서 실행한다.

## 폴더 지도

| 경로 | 내용 |
|---|---|
| `skills/<이름>/SKILL.md` | 내 스킬. 한 폴더에 스킬 하나. 하위 분류 폴더를 만들지 않는다 |
| `principles/` | 스킬이 공통으로 따르는 원칙. 목차는 `principles/principles.md` |
| `scripts/` | 저장소 공용 도구. `lint_skills.py`(스킬 틀 검사), `audit.py`(기억·스킬 가지치기 후보), `check_brand.py`(채널별 소개·링크가 `brand.md`와 같은지), `update_blog_index.py`(블로그 RSS → README 최근 글) |
| `.github/workflows/blog.yml` | 매일 `update_blog_index.py`를 돌려 README 블로그 목록을 갱신하고 커밋한다 |
| `hooks/` | 플러그인 훅. 세션 시작 때 원칙 목차를 넣고(`inject-principles.sh`), 스킬·원칙 파일을 고치면 `lint_skills.py`가 돈다 |
| `projects/<YYYY-MM>-<이름>/` | 코드·모델 작업 하나. 규칙은 `projects/README.md` |
| `wiki/` | 노하우 위키. 규칙은 `wiki/CLAUDE.md`, 목차는 `wiki/index.md` |
| `brand.md` | 모든 채널(GitHub·Tistory·Notion·LinkedIn)이 공유하는 한 줄 소개·관점·대표 프로젝트·링크의 단일 원본 |
| `repos.md` | 이 repo 밖에 있는 공개 repo 포인터 |
| `private/` | 개인 자료(이력서 자료, 비공개 repo 포인터). 이 컴퓨터에만 있고 GitHub에 올리지 않는다 |
| `.claude-plugin/` | 플러그인·마켓플레이스 매니페스트 |
| `.claude/settings.json` | 받아 쓰는 외부 스킬 마켓플레이스 목록 |

## 규칙

- **이 repo는 공개다.** 이력서·연봉·연락처, 회사 내부 코드·데이터·주소는 `private/`에만 둔다.
  커밋 전에 회사명이 들어간 파일, `.env`, 키, 데이터 파일이 섞이지 않았는지 확인한다.
- **질문을 받거나 작업을 시작하면 `wiki/index.md`를 먼저 본다.** 이미 해결한 문제를 다시 풀지 않는다.
- **스킬은 Step 1에서 `principles/principles.md`와 링크된 원칙을 새로 읽는다.** 스킬끼리 판단 기준을 여기 한 곳에서 맞춘다. 원칙 한 줄 목차는 SessionStart 훅이 모든 세션에 넣는다.
- **작업을 마치면 배운 것을 남긴다.** 해결한 문제는 wiki에, 반복되는 절차는 스킬로 만든다.
- **스킬을 고치면 커밋 후 push해야** 다른 컴퓨터의 플러그인에 반영된다.
- **커밋과 push는 따로 하고, 각각 실행 전에 사용자에게 다시 확인한다**(`skills/git-confirm`). repo 생성·삭제·이름 변경도 먼저 확인한다.
- 외부 스킬은 파일을 복사해 오지 않는다. `.claude/settings.json`에 마켓플레이스만 등록한다.

## 스킬 세 층 (로렌 탄 방식)

| 층 | 스킬 | 도는 방식 |
|---|---|---|
| 1층 기억·배움 | `book-study` + `principles/` | SessionStart 훅이 원칙 목차를 넣는다. 배운 것은 book-study Step 4 라우팅(reflect)으로, 가지치기는 `scripts/audit.py`(meditate)로. 훅이 틀을 검사한다 |
| 2층 작업 | `pragmatic-programmer` · `effective-python` · `book-voice` | description 트리거로 자동 호출. 파이썬이면 앞의 둘을 함께 쓴다. 버그는 pragmatic-programmer의 디버깅 순서 |
| 작업 마무리 | `retro` · `handoff` | 끝낸 일은 retro가 GitHub → Tistory 원고 → LinkedIn 초안 순서로 남기고, 멈춘 일은 handoff가 `private/handoffs/`에 넘긴다 |
| 3층 관문 | 각 스킬의 끝맺음 검사 → `git-confirm` | 작성 → 검사(check.sh·점검표) → 커밋이 필요하면 git-confirm에서 멈춘다 |

`tstory`·`resume`은 이 틀 밖이다(`scripts/lint_skills.py`의 SKIP). 한 달에 한 번쯤 `python3 -I scripts/audit.py`로 가지치기 후보를 본다.

## 다른 repo

- 공개 repo: `repos.md`
- 비공개 repo: `private/repos.md` (없으면 개인 자료가 없는 컴퓨터다)

포인터에 적힌 경로에 repo가 없으면 그 경로로 clone한 뒤 작업한다.
그 repo를 고치기 전에는 그 repo의 `CLAUDE.md`나 `README.md`를 먼저 읽는다.
