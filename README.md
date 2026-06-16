# claude-parallel-skills

**English** | [한국어](#한국어)

Two general-purpose [Claude Code](https://claude.com/claude-code) skills for parallelism — one for saturating CPU cores, one for dispatching subagents — plus the key insight that the two are **different resources**.

## Skills

### `parallel-cpu-fanout`
Run CPU-bound, embarrassingly parallel work (batch processing, image/media encoding, simulations, data transforms / ETL, parameter sweeps) across many cores **without freezing the machine**. Fans work out to separate processes (threads don't help under the GIL), reserves cores for the user, and supports resume + heartbeat. Ships a zero-dependency, cross-platform helper `cpu_budget.py` that detects the machine's cores and asks how many to reserve — no hardcoded core count.

### `parallel-subagent-dispatch`
Run independent subagent tasks **concurrently and visibly** instead of one at a time. Covers parallel-by-default dispatch, background execution for live progress, and when to parallelize across CPU cores vs across agents.

> Note: `parallel-subagent-dispatch` is **Claude Code-specific** (it assumes `run_in_background`, the statusline, and the Agent tool). Its rules are behavioral defaults, so for "apply every time" also mirror them in your `~/.claude/CLAUDE.md`.

## Install

Copy a skill folder into your personal skills directory:

```bash
# macOS / Linux
cp -r skills/parallel-cpu-fanout ~/.claude/skills/
cp -r skills/parallel-subagent-dispatch ~/.claude/skills/
```

On Windows, copy the folders into `%USERPROFILE%\.claude\skills\`. Claude Code discovers them on the next session.

## `cpu_budget.py` usage

```bash
python cpu_budget.py --detect        # → JSON {total, load_pct, free, recommend}
python cpu_budget.py --reserve 8     # → worker budget reserving 8 cores
python cpu_budget.py --workers 4     # → budget capped at 4
python cpu_budget.py                 # interactive: asks how many cores to reserve
CPU_RESERVE=8 python cpu_budget.py   # non-interactive via env var
```

Load detection falls back automatically: `psutil` → Unix load average → Windows `Get-Counter` → assume idle. No third-party packages required.

## License

MIT — see [LICENSE](LICENSE).

---

## 한국어

[English](#claude-parallel-skills) | **한국어**

병렬화를 위한 범용 [Claude Code](https://claude.com/claude-code) 스킬 두 개입니다. 하나는 CPU 코어를 가득 쓰기 위한 것, 하나는 서브에이전트(subagent)를 동시에 돌리기 위한 것이며, **이 둘이 서로 다른 자원**이라는 핵심 구분을 함께 담았습니다.

### 스킬

#### `parallel-cpu-fanout`
CPU 집약적이고 서로 독립적인 작업(배치 처리, 이미지·미디어 인코딩, 시뮬레이션, 데이터 변환(ETL), 파라미터 sweep(범위 탐색))을 **머신을 얼리지 않으면서** 여러 코어에 분배합니다. 작업을 프로세스 단위로 팬아웃(fan-out, 부채살 분산)하고(파이썬 등 GIL(전역 인터프리터 락) 언어에선 스레드가 CPU 연산을 가속하지 못함), 일정 코어를 사용자 몫으로 남기며, 재개(resume)와 heartbeat(생존 신호)를 지원합니다. 의존성 없는 크로스플랫폼 헬퍼 `cpu_budget.py`가 그 PC의 코어 수를 감지하고 몇 개를 남길지 물어봅니다 — 하드코딩된 코어 수 없음.

#### `parallel-subagent-dispatch`
서로 독립적인 서브에이전트 작업을 하나씩 순차로가 아니라 **동시에, 진행이 보이게** 실행합니다. 기본 병렬 디스패치, 진행 가시화를 위한 백그라운드 실행, 그리고 CPU 코어 병렬과 에이전트 병렬 중 무엇을 쓸지 판단하는 법을 다룹니다.

> 참고: `parallel-subagent-dispatch`는 **Claude Code 전용**입니다(`run_in_background`, statusline(상태줄), Agent 도구 전제). 규칙들이 "항상 적용" 성격이라, 매번 적용하려면 `~/.claude/CLAUDE.md`에도 함께 적어두는 것을 권장합니다.

### 설치

스킬 폴더를 개인 스킬 디렉토리에 복사합니다:

```bash
# macOS / Linux
cp -r skills/parallel-cpu-fanout ~/.claude/skills/
cp -r skills/parallel-subagent-dispatch ~/.claude/skills/
```

Windows에서는 폴더를 `%USERPROFILE%\.claude\skills\`로 복사하세요. 다음 세션에서 Claude Code가 인식합니다.

### `cpu_budget.py` 사용법

```bash
python cpu_budget.py --detect        # → JSON {total, load_pct, free, recommend}
python cpu_budget.py --reserve 8     # → 8코어를 사용자 몫으로 남긴 워커 예산
python cpu_budget.py --workers 4     # → 워커 수를 4로 상한
python cpu_budget.py                 # 대화형: 몇 개를 남길지 질문
CPU_RESERVE=8 python cpu_budget.py   # 환경변수로 비대화형
```

부하 측정은 자동으로 폴백합니다: `psutil` → Unix load average(부하 평균) → Windows `Get-Counter` → idle(유휴) 가정. 외부 패키지 불필요.

### 라이선스

MIT — [LICENSE](LICENSE) 참조.
