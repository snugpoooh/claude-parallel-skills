---
name: parallel-subagent-dispatch
description: Use when you have multiple independent subagent tasks to run and want them executed concurrently with visible progress instead of one at a time; also when deciding whether to parallelize across CPU cores vs across agents.
---

# Parallel Subagent Dispatch

## Overview
Run independent subagent tasks **concurrently and visibly**, instead of serializing them. Subagent parallelism parallelizes your *wall-clock time* — it mostly waits on API responses (I/O), so it barely uses CPU cores. To saturate cores, use parallel-cpu-fanout instead.

**REQUIRED BACKGROUND:** parallel-cpu-fanout (the CPU-vs-agent resource distinction).

## When to Use
- Several independent pieces of work (research, edits, analyses) with no dependencies between them.
- You're about to dispatch agents one-by-one and wait — parallelize instead.
- Deciding where to parallelize: heavy computation → parallel-cpu-fanout; independent reasoning/coding tasks → here.

## Rules
1. **Parallel by default.** Dispatch independent tasks together (one message, multiple agent calls). Serialize only when the user explicitly asks. Do not self-throttle "to avoid overload" — independent agents are I/O-bound, not core-bound.
2. **Always run in the background** (`run_in_background=true`). This surfaces which agent is running in the statusline and notifies on completion, so the user sees live progress.
3. **Announce intent in one line** before dispatching: "Agent A: X / Agent B: Y", matching the statusline description.
4. **No emojis** in agent name, description, prompt, or outputs (log and font legibility).
5. **Know the resource split.** Agent parallelism = your time; CPU parallelism = the machine's cores. They are independent budgets — pick the right one for the job.

## Common Mistakes
- Running independent agents sequentially "to be safe" — wastes wall-clock; they wait on I/O anyway.
- Foreground agents — the user sees only the final result, not progress.
- Emojis in agent metadata — hurts statusline/log readability.
- Expecting more agents to use more CPU — they don't; that's parallel-cpu-fanout.

## Always-on behavior → also put in CLAUDE.md
These are behavioral defaults. A skill loads on-demand, so for "apply every time" mirror these in your `~/.claude/CLAUDE.md`. The skill documents the reasoning; CLAUDE.md guarantees the habit.

## Install on another machine
Copy this whole folder into that machine's `~/.claude/skills/`.
