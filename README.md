한국어 | [English](./README.en.md)

<a href="https://doubles-won.tistory.com/" target="_blank"><img src="https://img.shields.io/badge/T-Blog-orange?style=for-the-badge"/></a>
<a href="https://www.linkedin.com/in/%EC%88%9C%EC%9B%90-%EC%86%8C-bbb51b10a/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="https://www.instagram.com/doubles.w/" target="_blank"><img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white"/></a>
<a href="https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28" target="_blank"><img src="https://img.shields.io/badge/Notion-000000?style=for-the-badge&logo=notion&logoColor=white"/></a>

# 안녕하세요 👋 소순원입니다 :)

**GS리테일**에서 일하는 **데이터 사이언티스트**입니다 🔭  
AI를 활용한 생체공학을 공부했고, 지금은 리테일 **수요 예측** 솔루션을 만들고 있습니다 📈  
**실무형 머신러닝**과 **시계열 예측**에 집중하며 ⏳🤖, **추천 시스템**으로 영역을 넓히고 있습니다 🎯  
AI의 새로운 아이디어를 꾸준히 배우고 탐구합니다 🌱

## ⚡ 경력

| 구분 | 기간 | 내용 | 기관 |
|---|---|---|---|
| 🏢 경력 | 2022.08 ~ 현재 | 데이터 사이언티스트 | **GS리테일** |
| 🏢 경력 | 2019.07 ~ 2022.08 | 데이터 사이언티스트 | **롯데정보통신** (현 롯데이노베이트) |
| 🎓 학력 | 2017.03 ~ 2019.02 | 생체공학과 석사 | **한양대학교** |
| 🏢 경력 | 2015.07 ~ 2015.12 | 안드로이드 개발자 | **닷 (Dot Inc.)** |
| 🌐 대외활동 | 2014.08 ~ 2015.07 | Microsoft Student Partners | **Microsoft** |
| 🌐 대외활동 | 2012.03 ~ 2017.02 | E.o.N | **경기대학교** |
| 🎓 학력 | 2009.03 ~ 2017.02 | 전자공학과 학사 | **경기대학교** |

---

## 🗂 프로젝트

코드·모델 작업은 이 저장소의 [`projects/`](./projects)에 쌓습니다.

| 프로젝트 | 기간 | 분야 | 스택 | 한 줄 요약 |
|---|---|---|---|---|
| (준비 중) | | | | |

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

## 📁 구조

```
skills/     직접 만든 스킬 (플러그인)
projects/   코드·모델 작업 (포트폴리오)
wiki/       해결 기록·개념·도구 노하우
repos.md    다른 공부 저장소 링크
```

[MIT](./LICENSE)
