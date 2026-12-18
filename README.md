한국어 | [English](./README.en.md)

<a href="https://doubles-won.tistory.com/" target="_blank"><img src="https://img.shields.io/badge/T-Blog-orange?style=for-the-badge"/></a>
<a href="https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28" target="_blank"><img src="https://img.shields.io/badge/Notion-000000?style=for-the-badge&logo=notion&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/doubles2" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/></a>

# 소순원 (Doubles2)

**퇴근하면 웹툰 배우는 데이터사이언티스트**

안녕하세요, 유통 도메인에서 일하는 데이터사이언티스트 소순원입니다.\
저는 비즈니스 문제를 풀기 전에 해당 비즈니스가 어떤 구조로 KPI를 만들어내는지 먼저 이해하려 합니다.\
현업이 일하는 방식을 직접 쉐도잉하며 현장의 문제를 데이터로 정의하고\
이를 바탕으로 실질적인 문제 해결과 KPI 달성을 돕고 있습니다.

요즘은 일상을 기록하고 싶어 퇴근 후 웹툰을 배우고 있습니다.\
웃겼던 순간, 아쉬웠던 기억, 마음이 몽글해지는 일까지—나의 소소한 하루를 오래 남기고 싶거든요.\
낮에는 키보드를 두드리고 밤에는 펜을 잡으며, 언젠가는 '웹툰 그리는 데이터사이언티스트'가 되는 날을 꿈꿉니다.

전체 경력과 성과는 [Notion 포트폴리오](https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28), 문제를 풀어 간 과정은 [블로그](https://doubles-won.tistory.com/)에 있습니다.

## 🗂 대표 프로젝트

회사 프로젝트는 데이터와 코드를 공개할 수 없어 개요만 적었습니다. 자세한 과정은 [Notion 포트폴리오](https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28)에 있습니다.

| 프로젝트 | 기간 | 개요 |
|---|---|---|
| 수퍼 상품구성 In / Out 의사결정 분석 | 2026.09 ~ 2026.12 | MD마다 다르던 상품 In / Out 판단 기준을 공통 지표로 맞추고 후보와 근거를 비교하는 대시보드로 만들었습니다. |
| 편의점 Fresh Food 카테고리 자동 발주 모델 최적화 | 2023.02 ~ 2026.08 | 요일, 계절만 보던 자동 발주에 날씨, 학사일정, 명절을 반영한 예측 모델을 만들고 PoC와 A/B 테스트로 검증해 전 점포로 확산했습니다. |
| 대형마트 고객분석 및 개인화 마케팅 시스템 구축 | 2021.10 ~ 2022.07 | 현업이 감으로 보던 이탈 징후를 데이터 지표로 정의하고 이를 바탕으로 이탈 예측 모델 후보군을 구축해 개인화 마케팅을 지원했습니다. |

**공개 프로젝트**
- [doubles2-skills](#-claude-code-스킬): 반복되는 일을 Claude Code 스킬 10종으로 만든 플러그인입니다. 아래 스킬 표에 있습니다.

## 🧰 Claude Code 스킬

직접 만들어 쓰는 [Agent Skills](https://agentskills.io)입니다. 이 저장소 자체가 Claude Code 플러그인입니다.

| 스킬 | 하는 일 |
|---|---|
| [`tstory`](./skills/tstory) | 강의 자료(PDF·PPTX)를 티스토리 원고·썸네일·본문 도식 한 세트로 만듭니다 |
| [`book-study`](./skills/book-study) | 책에 밑줄 친 사진을 읽고 노션에 복습 페이지를 만듭니다 |
| [`resume`](./skills/resume) | 채용공고에 맞춰 이력서·지원서를 쓰고 워드 양식을 서식 그대로 채웁니다 |
| [`effective-python`](./skills/effective-python) | 파이썬 코드를 『파이썬 코딩의 기술』 90가지 Better Way대로 쓰고 검토합니다 |
| [`pragmatic-programmer`](./skills/pragmatic-programmer) | 코드를 설계·리뷰할 때 『실용주의 프로그래머』 원칙(ETC·DRY·직교성·가역성 등)을 기준으로 삼습니다 |
| [`book-voice`](./skills/book-voice) | 공부한 책(실용주의 프로그래머, 파이썬 코딩의 기술, 카네기 인간관계론, 결정적 순간의 대화)에서 모은 글쓰기 동작으로, 상황에 맞게 사람이 쓴 것 같은 글을 씁니다 |
| [`git-confirm`](./skills/git-confirm) | 커밋과 푸시를 따로, 실행 직전마다 확인받고 진행합니다 |
| [`retro`](./skills/retro) | 끝낸 프로젝트를 GitHub 카드·wiki → 블로그 회고 원고 → LinkedIn 초안 순서로 남깁니다 |
| [`handoff`](./skills/handoff) | 세션을 멈출 때 인계 노트를 남기고, 다음 세션이 그 노트로 바로 이어받습니다 |
| [`productive-day`](./skills/productive-day) | 노션 「생산적인하루」로 목표 → 프로젝트 → 할 일을 세우고 매일·매주·매달 점검합니다 |

### 📦 설치

Claude Code에서:

```
/plugin marketplace add Doubles2/Doubles2
/plugin install doubles2-skills@doubles2
```

설치하면 됩니다. 원칙(`principles/`)·검사 스크립트(`scripts/`)·훅(`hooks/`)이 플러그인에 함께 들어 있습니다.
push한 뒤 다른 컴퓨터에서 새 버전을 받으려면 `claude plugin marketplace update doubles2` → `claude plugin update doubles2-skills@doubles2`를 실행하고 Claude Code를 다시 켭니다.

저장소 clone은 스킬을 고칠 컴퓨터에서만 필요합니다(`tstory`·`resume`은 clone 경로를 씁니다).

```bash
git clone https://github.com/Doubles2/Doubles2.git ~/code/doubles2
```

## 📚 위키

작업하며 해결한 문제와 배운 것을 [`wiki/`](./wiki/index.md)에 쌓습니다.

## ✍️ 최근 블로그 글

[블로그](https://doubles-won.tistory.com/)에 글을 올리면 이 목록이 매일 자동으로 갱신됩니다 (`scripts/update_blog_index.py`).

<!-- BLOG:START -->
- [\[MLflow 완전정복 #5\] Tracking URI와 Experiment — 기록하기 전에 정해야 할 두 가지](https://doubles-won.tistory.com/148) · 2026-09-05
- [\[딥러닝 이론 + PyTorch 실무 완전 정복 #2\] 딥러닝이란 무엇인가? — 뉴런 하나부터 과적합까지](https://doubles-won.tistory.com/147) · 2026-08-11
- [\[딥러닝 이론 + PyTorch 실무 완전 정복 #1\] 맥에서 PyTorch 개발 환경 만들기 — venv · 미니콘다 · VSCode](https://doubles-won.tistory.com/146) · 2026-08-04
- [\[클로드 코드의 정석 #1\] 왜 Claude Code인가 — 에이전틱 루프 · 설치 · 요금까지](https://doubles-won.tistory.com/145) · 2026-08-01
- [\[Agent Skills 완전정복 #8\] 내 에이전트에 스킬 기능 붙이기 (클라이언트 구현)](https://doubles-won.tistory.com/140) · 2026-07-10
<!-- BLOG:END -->

## ⚡ 경력·학력

| 기간 | 내용 | 기관 |
|---|---|---|
| 2022.08 ~ 현재 | 데이터 사이언티스트 | **GS리테일** |
| 2019.07 ~ 2022.08 | 데이터 사이언티스트 | **롯데정보통신** (현 롯데이노베이트) |
| 2015.07 ~ 2015.12 | 안드로이드 개발자 | 닷 (Dot Inc.) |
| 2017.03 ~ 2019.02 | 생체공학 석사 | 한양대학교 |
| 2009.03 ~ 2017.02 | 전자공학 학사 | 경기대학교 |

## 📁 구조

```
skills/     직접 만든 스킬 (플러그인)
projects/   코드·모델 작업 (포트폴리오)
wiki/       해결 기록·개념·도구 노하우
repos.md    다른 공부 저장소 링크
```

[MIT](./LICENSE)
