# TaskFirst · BML 기반 Lean PRD 과제

TaskFirst는 마감이 겹치는 대학생에게 **지금 시작할 과제 1개와 추천 이유 한 줄**을 제공하는 서비스다. MVP는 1인·0원·2주 이내의 Wizard of Oz 방식이다. 운영자가 과제명·마감일·예상 소요 시간을 보고 직접 추천한다.

## lean-prd Skill 사용

프로젝트 로컬 [SKILL.md](.claude/skills/lean-prd/SKILL.md)와 같은 폴더의 참조 문서·템플릿·검증기를 사용한다.

1. **Generate** — 아이디어 한 줄과 확인된 제약을 입력한다. Claude Code에서 사용할 때는 저장소 루트에서 `/lean-prd` 또는 자연어 제품 기획 요청으로 시작한다. Codex에서 사용할 때는 `SKILL.md`를 읽고 generate 절차를 적용하라고 요청한다. 기존 PRD를 재생성할 때는 갱신 범위를 지정한다.
2. **Cycle** — 실험 ID, 표본, 정량·정성 결과, 출처와 실제/가상 여부를 제공한다. Claude Code에서는 `/lean-prd cycle`을 사용한다. Codex에서는 같은 Skill의 cycle 지침을 적용하라고 요청한다. 사전 기준과 비교한 결정 및 변경 내용을 로그에 기록한다.
3. 생성 또는 갱신 후 검증을 실행하고 공식 출처와 파일 간 기준을 확인한다. 이번 과제의 실제 실행 환경은 **Codex**다. Claude Code 무료 플랜 사용 제한으로 대체했으며 호출 과정은 [실행 기록](docs/skill-session.md)에 남겼다.

## PRD v0.3

| 파일 | 내용 |
|---|---|
| [00 overview](docs/prd/00-overview.md) | 제품 개요와 Lean Canvas |
| [01 problem and hypotheses](docs/prd/01-problem-and-hypotheses.md) | 문제·가치/성장 가설·위험 순위 |
| [02 target customer](docs/prd/02-target-customer.md) | 고객과 모집 경로 |
| [03 solution and MVP](docs/prd/03-solution-and-mvp.md) | 수동 MVP 범위와 성공 기준 |
| [04 requirements](docs/prd/04-requirements.md) | 기능·비기능 요구사항 |
| [05 metrics](docs/prd/05-metrics.md) | M1 등 지표와 수집 정의 |
| [06 experiment plan](docs/prd/06-experiment-plan.md) | E1 결과와 E2~E4 실험 계획 |
| [07 team](docs/prd/07-team.md) | 역할·시간·의사결정 |
| [08 tech stack](docs/prd/08-tech-stack.md) | 선택·대안·비용·전환 조건 |
| [09 milestones](docs/prd/09-milestones.md) | MS0~MS3 종료 조건과 Go/No-Go |
| [10 risks and pivot](docs/prd/10-risks-and-pivot.md) | 리스크·Pivot·Kill 조건 |
| [11 BML log](docs/prd/11-bml-log.md) | Cycle 0·1 및 학생 검토 기록 |

## 로컬 검증

저장소 루트에서 Python 3.12로 실행한다. Windows 환경에서는 `python3` 대신 설치된 Python의 실행 명령을 사용할 수 있다.

```sh
python3 .claude/skills/lean-prd/scripts/validate_prd.py docs/prd --strict
```

[최종 검증 출력](docs/prd/VALIDATION.txt) · [자체 규칙 테스트 출력](docs/validator-test-results.txt) · [GitHub Actions 설정](.github/workflows/validate-prd.yml)

## MVP와 Cycle 1

[로컬 HTML 프로토타입](experiments/cycle-1/prototype.html)을 브라우저에서 파일로 연다. 과제명, 마감일, 예상 소요 시간을 2건 이상 입력하고 운영자에게 전달한다. 운영자는 마감까지 남은 시간에서 예상 작업 시간을 뺀 여유가 가장 작은 과제 1개를 고르고, 추천 이유를 한 줄로 적어 표시한다. 페이지는 로컬에서 동작하며 별도 서버, 계정, API, 데이터베이스가 필요 없다.

H1 / E1의 **가상 M1은 3/5(60%)**로 사전 통과선인 3/5 이상에 도달했다. 양식 로직과 집계 절차의 재현 완료와 가상 시나리오 통과를 구분했다. 결정은 **Persevere**, 범위는 **수동 MVP 유지와 실제 사용자 E2 준비**다. 사례 5건은 합성 데이터이며 실제 H1 검증은 미완료다. Node.js 모의 DOM 양식 테스트와 Python 집계를 수행했다. 실제 브라우저 렌더링 및 기본 폼 동작은 미확인이다.

- [실험 결과와 재현 방법](experiments/cycle-1/README.md) · [가상 CSV](experiments/cycle-1/simulated-participants.csv)
- [Python 집계 출력](experiments/cycle-1/measure-output.txt) · [양식 로직 테스트 출력](experiments/cycle-1/prototype-test-output.txt)
- [회고 초안](RETROSPECTIVE.md)
