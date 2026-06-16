# claude-parallel-skills

Two general-purpose [Claude Code](https://claude.com/claude-code) skills for parallelism — one for saturating CPU cores, one for dispatching subagents — plus the key insight that the two are **different resources**.

## Skills

### `parallel-cpu-fanout`
Run CPU-bound, embarrassingly parallel work (batch processing, simulations, parameter sweeps, backtests, ETL) across many cores **without freezing the machine**. Fans work out to separate processes (threads don't help under the GIL), reserves cores for the user, and supports resume + heartbeat. Ships a zero-dependency, cross-platform helper `cpu_budget.py` that detects the machine's cores and asks how many to reserve — no hardcoded core count.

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
