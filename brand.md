# brand — 모든 채널이 공유하는 단일 원본

> 2026-12-09 작성. 문구를 바꾸고 싶으면 이 파일만 고친다.
> 이 파일이 원본이다. GitHub bio·README, Tistory 소개·글 하단 브릿지, Notion 헤더·카드, LinkedIn 헤드라인·About은 여기서 복사한다.
> 바꿀 때는 여기를 먼저 고치고 `python3 -I scripts/check_brand.py`로 어긋난 채널을 찾는다.
> 이 repo는 공개다. 회사명·시스템명·절대 수치는 넣지 않는다(원래 이름 매핑은 `private/`).

## 1. 이름·링크

| 항목 | 값 |
|---|---|
| 이름 | 소순원 |
| 영문 표기 | Doubles2 (모든 채널 공통 영문 이름·핸들) |
| GitHub | https://github.com/Doubles2 |
| Tistory | https://doubles-won.tistory.com |
| Notion | https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28 |
| LinkedIn | https://www.linkedin.com/in/doubles2 (⚠️ LinkedIn 프로필의 공개 URL을 아직 doubles2로 바꾸지 않았다. 바꾸기 전에는 이 링크가 열리지 않는다) |
| 이메일 | Notion 헤더에만 적는다 (공개 repo에는 적지 않는다) |

Instagram은 개인 계정이라 어느 전문 채널에도 넣지 않는다.

## 2. 한 줄 소개

| | 문구 |
|---|---|
| 한국어 | 퇴근하면 웹툰 배우는 데이터사이언티스트 |
| English | A data scientist learning to make webtoons after work. |
| GitHub bio | Data scientist in retail. After work, I'm learning to turn my everyday life into webtoons. |

GitHub bio(160자)에는 「GitHub bio」 줄을 쓴다. 한국어·English 줄은 README 제목 아래와 다른 채널에 쓴다.

## 3. 소개 문단 (회사의 나 / 퇴근한 나)

README 한 줄 소개 바로 아래, Notion 포트폴리오 헤더 아래, LinkedIn About에 쓴다. 빈 줄과 줄바꿈은 아래 모양 그대로 옮긴다(README는 줄 끝 `\`). 기준은 Tistory 「소개」 페이지다(2026-12-27 확정).

안녕하세요, 유통 도메인에서 일하는 데이터사이언티스트 소순원입니다.

저는 비즈니스 문제를 풀기 전에 해당 비즈니스가 어떤 구조로 KPI를 만들어내는지 먼저 이해하려 합니다.
현업이 일하는 방식을 직접 쉐도잉하며 현장의 문제를 데이터로 정의하고
이를 바탕으로 실질적인 문제 해결과 KPI 달성을 돕고 있습니다.

요즘은 일상을 기록하고 싶어 퇴근 후 웹툰을 배우고 있습니다.
웃겼던 순간, 아쉬웠던 기억, 마음이 몽글해지는 일까지,
나의 소소한 하루를 오래 남기고 싶거든요.

낮에는 키보드를 두드리고 밤에는 펜을 잡으며
언젠가는 '웹툰 그리는 데이터사이언티스트'가 되는 날을 꿈 꿉니다.

English

Hi, I'm a data scientist working in the retail and distribution domain.

Before solving a business problem, I first try to understand how the business is structured to produce its KPIs.
I shadow the people doing the work, define the problems on the ground as data problems,
and from there help solve them and reach those KPIs in practice.

These days I'm learning to make webtoons after work, because I want to keep a record of my everyday life.
The funny moments, the regrets, the little things that make my heart go soft and warm —
I want to keep my small days for a long time.

By day I tap away at the keyboard, by night I pick up a pen,
dreaming of the day I become 'a data scientist who draws webtoons.'

## 4. 대표 프로젝트 (4줄 카드)

공개 기준: 회사명·브랜드·시스템명·점포 수·금액은 쓰지 않는다. 업태(수퍼·편의점·대형마트)는 쓴다. **현 회사(P0·P1)는 수치 없이 정성적으로**, 이전 회사(P2)는 개선률·지표까지 쓴다.
현 회사 프로젝트의 실제 수치는 `private/brand-metrics.md`에만 둔다(면접·이력서용).
순서는 최신순. 2026-12-18에 라인업을 P0~P3으로 다시 정했다(옛 P1·P2를 P1 하나로 합침).

### P0. 수퍼 상품구성 In / Out 의사결정 분석 (회사 · 2026.09~2026.12)
- **문제**: MD 지원팀과 MD가 상품을 들이고 뺄 때 보는 지표와 비교 기준이 사람마다 달라, 같은 상품을 두고도 근거가 엇갈렸다.
- **접근**: 모두가 함께 볼 공통 지표(판매 규모·소진 수준 등)와 비교 기준을 정의하고, 화면 예시를 먼저 만들어 현업과 맞춘 뒤 현황 → 후보 비교 → 상세 근거 순서의 대시보드를 만들었다(Python·FastAPI, JavaScript).
- **결과**: 사내에 게시했다. 현업 테스트와 효과 검증은 아직이다.
- **배운 점**: 숫자를 한 화면에 모으는 것보다, 그 숫자를 모두가 같은 뜻으로 읽게 만드는 게 먼저였다.
- 링크: 원본 회고는 노션 개인 페이지 「(과제) 수퍼 POG를 완료하며」(비공개). 공개 링크 `[작성 예정]`
- ⚠️ 초안. 문구는 다음 세션에서 다듬는다. MD 인원수(4명·40명)를 넣을지 미정.

### P1. 편의점 Fresh Food 카테고리 자동 발주 모델 최적화 (회사 · 2023.02~2026.08)
- **문제**: 요일·계절만 보는 기존 자동 발주가 날씨·학사일정·명절에 무감각해 폐기와 결품이 함께 반복됐다.
- **접근**: ML 예측 + 통계 보정 2단계 모델(LightGBM·iTransformer)과 AWS 일배치 파이프라인을 만들고, 3차례 PoC로 개선안을 하나씩 떼어 기여도를 검증했다. 전 점포 배포 뒤에는 MAE·MAPE·PSI 드리프트 모니터링과 Crossover A/B, 2×2 다요인 파일럿으로 운영과 확산을 검증했다.
- **결과**: 결품은 줄고 매출은 늘어 부딪히던 두 지표를 함께 개선했다. 직영 → 가맹 → 전 점포 순으로 확산해, 자동 발주를 쓰는 점포가 소수에서 대다수로 바뀌었다.
- **배운 점**: 개선안을 많이 넣는다고 좋아지지 않는다. 분리 적용으로 기여도를 나눠 봐야 무엇을 확산할지 정할 수 있다.
- 링크: Tistory 회고 `[작성 예정]`

### P2. 대형마트 고객분석 및 개인화 마케팅 시스템 구축 (회사 · 2021.10~2022.07)
- **문제**: 타깃 마케팅을 하려 해도 "누가 이탈하는가"를 정의할 기준과 분석 환경이 모두 없었다.
- **접근**: AWS(EC2·S3·Redshift) 분석 환경을 새로 설계하고, 현업이 감으로 보던 이탈 징후(구매 주기 증가 등)를 도메인 지식과 데이터 패턴으로 선행 지표로 정의해 LightGBM 이탈 예측 모델 후보군을 만들었다.
- **결과**: 이탈 고객 누락을 줄이는 것이 목표라 Recall 중심으로 평가해 재현율 0.68의 후보 모델을 제안하고, 개인화 마케팅 서비스를 지원했다. 운영 반영까지는 가지 않았다.
- **배운 점**: 지표 선택(Recall)은 모델이 아니라 마케팅 목적에서 나온다.
- 링크: Tistory 회고 `[작성 예정]`

### P3. doubles2-skills — Claude Code 워크플로 자동화 플러그인 (개인 · 2026.11~)
- **문제**: 블로그 원고, 책 복습, 이력서, 코드 리뷰 기준을 매번 처음부터 설명하고 있었다.
- **접근**: 반복 절차를 Agent Skills로 만들고 원칙(`principles/`)·검사 스크립트·훅을 묶어 Claude Code 플러그인으로 배포했다.
- **결과**: 스킬 10종 공개, `/plugin install doubles2-skills@doubles2` 한 줄로 설치된다.
- **배운 점**: 같은 지시를 두 번 하게 되면 문장이 아니라 구조(스크립트·템플릿·검사)로 바꿔야 한다.
- 링크: https://github.com/Doubles2/doubles2-skills · Tistory `Agent Skills 완전정복`


## 5. 회사 프로젝트 공개 표기

| 공개 표기 | 쓰는 곳 |
|---|---|
| 수퍼 상품구성 In / Out 의사결정 분석 | P0 |
| 편의점 Fresh Food 카테고리 자동 발주 모델 최적화 | P1 |
| 이커머스 상품 할인율 민감도 분석 | 경력 요약 |
| 대형마트 고객분석 및 개인화 마케팅 시스템 구축 | P2 |
| 유통 자동 발주 / 엔터테인먼트 관객 수요 예측 / 제조 설비 데이터 분석 PoC | 경력 요약 |
| 수중 영상 기반 안전관리 객체 탐지 PoC, 문서 파싱 업무 자동화 | 경력 요약 |

경력 표의 회사명(GS리테일, 롯데정보통신(현 롯데이노베이트))은 그대로 쓴다. 숨기는 것은 프로젝트 안의 브랜드·시스템·공장 이름이다.

## 6. Tistory 글 하단 브릿지

`tstory` 스킬이 하단 출처 문구 다음, 해시태그 위에 넣는다.

```
(본문2 · 회색)
🔗 이 글에서 다룬 코드와 자동화 스킬은 [GitHub(Doubles2)](https://github.com/Doubles2)에 있습니다. 전체 프로젝트와 경력은 [Notion 포트폴리오](https://fascinated-lancer-c80.notion.site/ce8b308a2b554bfcac9227cadef81d28)에, 새 글 소식과 커리어 이야기는 [LinkedIn](https://www.linkedin.com/in/doubles2)에 올립니다.
```
