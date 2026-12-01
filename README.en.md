[한국어](./README.md) | English

<a href="https://doubles-won.tistory.com/" target="_blank"><img src="https://img.shields.io/badge/T-Blog-orange?style=for-the-badge"/></a>
<a href="https://www.linkedin.com/in/%EC%88%9C%EC%9B%90-%EC%86%8C-bbb51b10a/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
<a href="https://www.instagram.com/doubles.w/" target="_blank"><img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white"/></a>
<a href="https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28" target="_blank"><img src="https://img.shields.io/badge/Notion-000000?style=for-the-badge&logo=notion&logoColor=white"/></a>

# Hi there 👋, I'm Soonwon :)

I'm a **Data Scientist** at **GS Retail** 🔭  
With a background in biomedical engineering with AI, I now build **demand forecasting** solutions in retail 📈  
My current focus is on **practical machine learning** and **time series forecasting** ⏳🤖,
and I'm expanding into **recommendation systems** 🎯  
Always learning and exploring new ideas in AI 🌱

## ⚡ Career

| Type | Date | Contents | Organization |
|---|---|---|---|
| 🏢 Employment | 2022.08 ~ Present | Data Scientist | **GS Retail** |
| 🏢 Employment | 2019.07 ~ 2022.08 | Data Scientist | **LOTTE Data Communication** (now LOTTE Innovate) |
| 🎓 Education | 2017.03 ~ 2019.02 | Biomedical Engineering (M.S.) | **Hanyang University** |
| 🏢 Employment | 2015.07 ~ 2015.12 | Android Developer | **Dot Inc.** |
| 🌐 Activities | 2014.08 ~ 2015.07 | Microsoft Student Partners | **Microsoft** |
| 🌐 Activities | 2012.03 ~ 2017.02 | E.o.N | **Kyonggi University** |
| 🎓 Education | 2009.03 ~ 2017.02 | Electronic Engineering (B.S.) | **Kyonggi University** |

---

## 🗂 Projects

Code and modeling work lives in [`projects/`](./projects) of this repository.

| Project | Period | Area | Stack | Summary |
|---|---|---|---|---|
| (coming soon) | | | | |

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

## 📁 Structure

```
skills/     my skills (plugin)
projects/   code and modeling work (portfolio)
wiki/       solved problems, concepts, tool notes
repos.md    links to my other study repositories
```

[MIT](./LICENSE)
