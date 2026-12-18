[한국어](./README.md) | English

<a href="https://doubles-won.tistory.com/" target="_blank"><img src="https://img.shields.io/badge/T-Blog-orange?style=for-the-badge"/></a>
<a href="https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28" target="_blank"><img src="https://img.shields.io/badge/Notion-000000?style=for-the-badge&logo=notion&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/doubles2" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/></a>

# Doubles2

**A data scientist learning to make webtoons after work.**

Hi, I'm a data scientist working in the retail and distribution domain.\
Before solving a business problem, I first try to understand how the business is structured to produce its KPIs.\
I shadow the people doing the work, define the problems on the ground as data problems,\
and from there help solve them and reach those KPIs in practice.

These days I'm learning to make webtoons after work, because I want to keep a record of my everyday life.\
The funny moments, the regrets, the little things that make my heart go soft and warm — I want to keep my small days for a long time.\
By day I tap away at the keyboard, by night I pick up a pen, dreaming of the day I become 'a data scientist who draws webtoons.'

Full career and results are in my [Notion portfolio](https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28); how I worked through problems is on my [blog](https://doubles-won.tistory.com/).

## 🗂 Selected Projects

Company projects can't share data or code, so only an overview is given here. Details are in my [Notion portfolio](https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28).

| Project | Period | Overview |
|---|---|---|
| Supermarket assortment In / Out decision analysis | 2026.09 ~ 2026.12 | MDs judged which products to bring in or take out by different standards; I aligned them on shared metrics and built a dashboard to compare candidates and evidence. |
| Convenience-store fresh food auto-ordering model optimization | 2023.02 ~ 2026.08 | The auto-ordering system only looked at weekday and season; I built a forecasting model that adds weather, school calendars and holidays, validated it with PoCs and A/B tests, and rolled it out to all stores. |
| Hypermarket customer analytics and personalized marketing system | 2021.10 ~ 2022.07 | Turned the churn signals the business team read by gut feel into data metrics, and built a set of candidate churn-prediction models on top of them to support personalized marketing. |

**Public project**
- [doubles2-skills](#-claude-code-skills): A plugin that turns recurring work into 10 Claude Code skills. See the skills table below.

## 🧰 Claude Code Skills

[Agent Skills](https://agentskills.io) I build and use myself. This repository is itself a Claude Code plugin.
The skills are written in Korean.

| Skill | What it does |
|---|---|
| [`tstory`](./skills/tstory) | Turns lecture material (PDF, PPTX) into a Tistory blog manuscript, thumbnail, and figures |
| [`book-study`](./skills/book-study) | Reads photos of underlined book pages and builds review pages in Notion |
| [`resume`](./skills/resume) | Tailors a resume to a job posting and fills Word application forms without breaking their formatting |
| [`effective-python`](./skills/effective-python) | Writes and reviews Python code following the 90 rules of *Effective Python* (2nd ed.) |
| [`pragmatic-programmer`](./skills/pragmatic-programmer) | Uses *The Pragmatic Programmer* principles (ETC, DRY, orthogonality, reversibility) when designing and reviewing code |
| [`book-voice`](./skills/book-voice) | Writes human-sounding prose for any situation, using writing moves collected from books the author studied (*The Pragmatic Programmer*, *Effective Python*, *How to Win Friends and Influence People*, *Crucial Conversations*) |
| [`git-confirm`](./skills/git-confirm) | Commits and pushes as separate steps, each confirmed by the user right before running |
| [`retro`](./skills/retro) | Records a finished project in order: GitHub card and wiki → blog retrospective draft → LinkedIn post draft |
| [`handoff`](./skills/handoff) | Leaves a handoff note when a session stops, so the next session picks up from it directly |
| [`productive-day`](./skills/productive-day) | Plans goals → projects → daily tasks in a Notion workspace and runs daily, weekly and monthly check-ins |

### 📦 Install

In Claude Code:

```
/plugin marketplace add Doubles2/Doubles2
/plugin install doubles2-skills@doubles2
```

That is all you need: principles (`principles/`), check scripts (`scripts/`), and hooks (`hooks/`) ship inside the plugin.
After a push, run `claude plugin marketplace update doubles2` and `claude plugin update doubles2-skills@doubles2` on other machines, then restart Claude Code.

Clone the repository only on machines where you edit the skills (`tstory` and `resume` use the clone path).

```bash
git clone https://github.com/Doubles2/Doubles2.git ~/code/doubles2
```

## 📚 Wiki

Problems I've solved and things I've learned are collected in [`wiki/`](./wiki/index.md) (in Korean).

## ✍️ Latest Blog Posts

Updated daily from my [blog](https://doubles-won.tistory.com/) (Korean) by `scripts/update_blog_index.py`.

<!-- BLOG:START -->
- [\[MLflow 완전정복 #5\] Tracking URI와 Experiment — 기록하기 전에 정해야 할 두 가지](https://doubles-won.tistory.com/148) · 2026-09-05
- [\[딥러닝 이론 + PyTorch 실무 완전 정복 #2\] 딥러닝이란 무엇인가? — 뉴런 하나부터 과적합까지](https://doubles-won.tistory.com/147) · 2026-08-11
- [\[딥러닝 이론 + PyTorch 실무 완전 정복 #1\] 맥에서 PyTorch 개발 환경 만들기 — venv · 미니콘다 · VSCode](https://doubles-won.tistory.com/146) · 2026-08-04
- [\[클로드 코드의 정석 #1\] 왜 Claude Code인가 — 에이전틱 루프 · 설치 · 요금까지](https://doubles-won.tistory.com/145) · 2026-08-01
- [\[Agent Skills 완전정복 #8\] 내 에이전트에 스킬 기능 붙이기 (클라이언트 구현)](https://doubles-won.tistory.com/140) · 2026-07-10
<!-- BLOG:END -->

## ⚡ Career & Education

| Date | Role | Organization |
|---|---|---|
| 2022.08 ~ Present | Data Scientist | **GS Retail** |
| 2019.07 ~ 2022.08 | Data Scientist | **LOTTE Data Communication** (now LOTTE Innovate) |
| 2015.07 ~ 2015.12 | Android Developer | Dot Inc. |
| 2017.03 ~ 2019.02 | M.S. Biomedical Engineering | Hanyang University |
| 2009.03 ~ 2017.02 | B.S. Electronic Engineering | Kyonggi University |

## 📁 Structure

```
skills/     my skills (plugin)
projects/   code and modeling work (portfolio)
wiki/       solved problems, concepts, tool notes
repos.md    links to my other study repositories
```

[MIT](./LICENSE)
