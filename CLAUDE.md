# doubles2 — 홈 레포 (GitHub 프로필)

이 저장소는 GitHub 프로필(Doubles2/Doubles2)이다. 두 가지를 담는다.

1. **프로필**: 첫 화면 README(한·영)와, 모든 채널이 같이 쓰는 소개 원본 `brand.md`.
2. **포트폴리오**: 코드·모델 작업은 별도 repo를 만들지 않고 `projects/` 아래 폴더로 쌓는다.

로컬 위치는 어느 컴퓨터에서든 `~/code/doubles2`로 고정한다. 스킬(retro·handoff·productive-day·resume·tstory)이 이 경로의 `brand.md`·`projects/`·`private/`를 읽는다.

스킬·원칙·훅·노하우 위키는 **스킬 저장소**(Doubles2/doubles2-skills, `~/code/doubles2-skills`)에 있다. 2026-12-19에 이 저장소에서 분리했다.
질문을 받거나 작업을 시작하면 `~/code/doubles2/private/wiki/index.md`를 먼저 본다.

## 폴더 지도

| 경로 | 내용 |
|---|---|
| `README.md` · `README.en.md` | 프로필 첫 화면. 한 줄 소개·소개 문단은 `brand.md`와 같아야 한다 |
| `brand.md` | 모든 채널(GitHub·Tistory·Notion·LinkedIn)이 공유하는 한 줄 소개·관점·대표 프로젝트·링크의 단일 원본 |
| `scripts/` | `check_brand.py`(채널별 소개·링크가 `brand.md`와 같은지), `update_blog_index.py`(블로그 RSS → README 최근 글) |
| `.github/workflows/blog.yml` | 매일 `update_blog_index.py`를 돌려 README 블로그 목록을 갱신하고 커밋한다. **2026-12-19부터 꺼 둠**(아래 「블로그 섹션 되살리기」) |
| `projects/<YYYY-MM>-<이름>/` | 코드·모델 작업 하나. 규칙은 `projects/README.md` |
| `repos.md` | 이 repo 밖에 있는 공개 repo 포인터 |
| `private/` | 개인 자료(이력서 자료, 인계 노트, 비공개 repo 포인터, 실제 수치). 이 컴퓨터에만 있고 GitHub에 올리지 않는다 |

## 규칙

- **이 repo는 공개다.** 이력서·연봉·연락처, 회사 내부 코드·데이터·주소, 실제 수치는 `private/`에만 둔다.
  커밋 전에 `.env`, 키, 데이터 파일이 섞이지 않았는지 확인한다.
- **소개·링크를 고치면 `brand.md`부터 고치고** `python3 -I scripts/check_brand.py`로 README와 어긋나지 않는지 본다.
- **블로그 봇이 README를 커밋한다**(워크플로를 켜 둔 동안). push하기 전에 `git pull --rebase`가 필요할 수 있다.
- **커밋과 push는 따로 하고, 각각 실행 전에 사용자에게 다시 확인한다**(git-confirm 스킬). repo 생성·삭제·이름 변경도 먼저 확인한다.

## 블로그 섹션 되살리기

2026-12-19에 블로그 글을 모두 숨기고 다시 쓰기로 해서, README 「최근 블로그 글」 섹션을 지우고 워크플로를 껐다. 스크립트와 워크플로 파일은 남아 있다.
다시 쓴 글이 2~3개 쌓이면 아래 블록을 README 한·영의 「⚡ 경력·학력」 바로 위에 넣고, `gh workflow enable blog-index` → `gh workflow run blog-index`로 켠다.

```markdown
## ✍️ 최근 블로그 글

[블로그](https://doubles-won.tistory.com/)에 글을 올리면 이 목록이 매일 자동으로 갱신됩니다 (`scripts/update_blog_index.py`).

<!-- BLOG:START -->
<!-- BLOG:END -->
```

영문판 제목은 `## ✍️ Latest Blog Posts`, 안내 문장은 ``Updated daily from my [blog](https://doubles-won.tistory.com/) (Korean) by `scripts/update_blog_index.py`.``

## 다른 repo

- 공개 repo: `repos.md`
- 비공개 repo: `private/repos.md` (없으면 개인 자료가 없는 컴퓨터다)

포인터에 적힌 경로에 repo가 없으면 그 경로로 clone한 뒤 작업한다.
그 repo를 고치기 전에는 그 repo의 `CLAUDE.md`나 `README.md`를 먼저 읽는다.
