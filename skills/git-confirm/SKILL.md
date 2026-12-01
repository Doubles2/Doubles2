---
name: git-confirm
description: >-
  git 커밋과 푸시를 각각 따로, 실행 직전마다 사용자에게 다시 확인받고 진행한다. 코딩·글쓰기 흐름의 마지막 관문이다.
  Use when 스킬·코드·문서를 고친 뒤 commit/push가 필요한 모든 순간, 다른 스킬이나 CLAUDE.md가 커밋·푸시를 지시할 때,
  force push·reset --hard·rebase·브랜치 삭제처럼 되돌리기 어려운 git 작업을 할 때.
  addy agent-skills의 git-workflow-and-versioning 같은 범용 git 스킬보다 이 스킬이 먼저다(커밋·푸시 확인은 사용자 규칙).
  Triggers: "커밋해줘", "푸시해줘", "깃허브에 올려줘", "반영해줘", "저장소에 올려".
  Not for: 커밋 없이 diff·로그만 보는 질문, 코드 작성 자체 → effective-python·pragmatic-programmer.
---

# git 커밋·푸시는 따로, 매번 확인받고

**산출물: 확인받은 커밋(무엇·왜가 적힌 메시지)과, 따로 확인받은 푸시, 그리고 끝맺음 보고. Do NOT 커밋과 푸시를 묶거나, 확인 없이 실행하거나, 사용자가 보류한 변경을 섞지 않는다.**

사용자 규칙: **커밋과 푸시는 각각 별도 작업이다. 둘 다 실행 전에 반드시 다시 확인받는다.**
공용 원칙 never-block-on-the-human은 "되돌릴 수 있으면 하고 나서 보여 준다"지만, git은 사용자가 정한 예외라 이 규칙이 우선한다.

## Step 0 — 규모 판정
- **논리적 변경 하나**: 커밋 하나.
- **독립된 변경 여럿**(예: Topic 20 반영과 BW26 반영): 커밋을 나눈다. 확인 질문은 한 번에 묶어서(질문마다 커밋 하나) 묻는다.
- **되돌리기 어려운 작업**: 아래 해당 절만 따른다.

## 핵심 규칙
1. **커밋과 푸시를 한 번에 하지 않는다.** `git commit ... && git push` 금지. 커밋 보고 뒤 푸시는 새로 확인받는다.
2. **실행 직전에 확인받는다.** "고쳐줘"는 커밋 허락이 아니다. "커밋해줘"를 들었어도 무엇이 들어가는지 보여 주고 한 번 더 묻는다.
3. **허락은 한 번만 쓴다.** 커밋 허락 ≠ 푸시 허락, 이번 커밋 허락 ≠ 다음 커밋 허락. 내용이 바뀌면 다시 묻는다.
4. **애매한 대답은 허락이 아니다.** 무엇에 대한 답인지 불분명하면 다시 묻는다.
5. **거절·무응답이면 멈춘다.** 변경은 작업 트리에 두고 지금 상태(커밋 안 됨/푸시 안 됨)를 알린다.

## 커밋 절차
1. 상태 확인: `git status -sb`, `git diff --stat`, 현재 브랜치.
2. 점검:
   - 공개 repo면 비밀·개인 정보(`.env`, 키, 토큰, 연봉·연락처, 회사 내부 코드·데이터)가 없는지 본다.
   - 의도하지 않은 파일(빌드 산출물, 대용량 데이터, `.DS_Store`)이 없는지 본다.
   - **내가 이번에 바꾼 파일만** 경로를 지정해 `git add`한다. 다른 세션이 남긴 변경은 끌어오지 않고 따로 알린다.
   - doubles2 repo면 `python3 -I scripts/lint_skills.py`를 돌려 통과를 확인한다.
3. **메시지**: 제목 한 줄(repo 스타일) + 본문에 **무엇을 고쳤나 / 왜 고쳤나**. 버그 수정은 증상이 아니라 원인을 쓴다(`fix(queue): stale lock blocked dequeue after crash` ○, `fix: tasks not running` ×). 시스템이 지정한 Co-Authored-By 줄을 붙인다. 긴 메시지는 파일로 써서 `git commit -F`.
4. **확인 요청**(AskUserQuestion): repo 경로·브랜치, 파일 목록과 줄 수, 메시지 전문, 선택지 "커밋하기 / 메시지 고치기 / 파일 빼기 / 보류".
5. "커밋하기"일 때만 `git commit`. 실행 뒤 `git log --oneline -1`과 `git status -sb`로 실제 결과를 확인한다.

## 푸시 절차
1. `git fetch` 후 `git status -sb`, 올라갈 커밋 `git log --oneline @{u}..HEAD`, `git remote -v`.
   원격이 앞서 있으면(behind) 푸시하지 말고 알린 뒤 묻는다(pull/rebase도 확인 대상).
2. **확인 요청**: 원격·브랜치, 올라갈 커밋(해시 + 첫 줄), 공개 여부와 푸시 후 생기는 일. 선택지 "푸시하기 / 보류".
3. "푸시하기"일 때만 `git push`. 결과 범위(`old..new`)를 확인한다.
4. doubles2 repo면 플러그인 갱신을 알린다: `claude plugin marketplace update doubles2` → `claude plugin update doubles2-skills@doubles2` (실행 전에 알린다).

## 되돌리기 어려운 git 작업
`push --force`/`--force-with-lease`, `reset --hard`, `rebase`, 푸시된 커밋 `commit --amend`, `branch -D`, `clean -fd`, `checkout -- <파일>`/`restore`, 태그 삭제:
- 기본으로 하지 않는다. 꼭 필요하면 무엇이 사라지는지 구체적으로 보여 주고 따로 확인받는다.
- force push 대신 `git revert` 같은 대안을 먼저 제안한다.

## Principles
- [[never-block-on-the-human]] — git은 사용자가 정한 예외. 대신 질문은 한 번에 묶어, 추천 선택지를 맨 앞에 둔다.
- [[prove-it-works]] — "커밋했어요"가 아니라 `git log`·`git status`·push 범위로 확인한 결과를 보고한다.
- [[encode-lessons-in-structure]] — 스킬 틀은 지시가 아니라 `scripts/lint_skills.py`가 커밋 전에 확인한다.

## 반패턴 (하지 말 것)
- 커밋하고 바로 푸시하기. 확인 질문 없이 "커밋했어요"라고 사후 보고하기.
- 제목만 있는 커밋, 증상만 적은 메시지.
- 다른 세션·서브에이전트에게 커밋·푸시를 대신 시키기(확인 절차 우회).
- 사용자가 보류한 변경을 다음 작업에 슬쩍 섞어 커밋하기.

## 끝맺음 템플릿
```
커밋: <해시> <제목> (파일 N개, +A/-D) · 아직 푸시 안 함 / 푸시: <old..new> → <원격/브랜치>
- 남은 변경: <작업 트리에 남은 것 / 없음>
- 후속: <플러그인 갱신 명령 / 없음>
```
