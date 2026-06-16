---
name: parallel-cpu-fanout
description: Use when a task is CPU-bound and embarrassingly parallel — batch processing, image/media encoding, simulations, parameter sweeps, large aggregations, ETL — and you want to use many cores without freezing the machine, or work runs slow because it is single-threaded.
---

# Parallel CPU Fan-out

## Overview
Saturate many CPU cores by fanning work out to **separate processes** (not threads), while always leaving some cores for the user. One independent unit of work per process; each writes its result to disk and exits; merge at the end.

Core insight: CPU-bound parallelism is the only kind that uses cores. Thread pools don't help in GIL languages (Python). Agent/API parallelism waits on I/O — a different resource (see parallel-subagent-dispatch).

## When to Use
- A loop over independent items (files, parameter combos, data ranges, simulations) dominates runtime.
- CPU sits near 100% on one core while the others idle.
- NOT for I/O-bound fan-out (network/disk waits) — cap workers much lower.

## The Pattern
1. **Worker budget — never a fixed default, never all cores.** Before launching, detect this machine's cores and **ask the user** how many to reserve (or how many workers to use). Run `cpu_budget.py --detect`, present total/free/recommend, then pass the user's choice as `--reserve N` or `--workers N`. The recommended value is only a hint; the user decides.
2. **Fan out at the process level.** One independent unit per process (subprocess / ProcessPoolExecutor). In-process threads do not speed up CPU work in GIL languages. Each process writes its result to a file and exits — no memory pile-up.
3. **Cap concurrency = budget; split count = worker count.** Match the chunk count to the worker count so no single chunk runs alone in a serial tail.
4. **Resume.** Completed chunks stay on disk; re-running the same command skips them.
5. **Heartbeat.** A long background job must print a line every ~30s, or the runner may idle-kill it (orphaning its children).
6. **I/O-bound work → fewer workers** (e.g. 8–10), not the full CPU budget.

## Worker budget helper
`cpu_budget.py` (bundled, zero deps):
```
python cpu_budget.py --detect        # → JSON {total,load_pct,free,recommend}
python cpu_budget.py --reserve 8     # → budget reserving 8 cores
python cpu_budget.py --workers 4     # → budget capped at 4
python cpu_budget.py                 # interactive: asks how many to reserve
CPU_RESERVE=8 python cpu_budget.py   # non-interactive via env
```
Load detection falls back: psutil → Unix loadavg → Windows Get-Counter → idle.

## Common Mistakes
- `n_jobs=-1` / `Pool(cpu_count())` — uses every core, freezes the machine. Always reserve.
- Hardcoding the reserve (e.g. 8) — core counts differ per machine. Detect, then ask.
- Threads for CPU work — no speedup under the GIL. Use processes.
- All inputs/results in parent memory — write per-process to disk, merge after.
- Silent long background jobs — add a heartbeat line.

## Install on another machine
Copy this whole folder into that machine's `~/.claude/skills/`. No fixed core count travels with it — the helper re-detects and re-asks on each machine.
