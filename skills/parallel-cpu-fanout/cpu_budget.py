#!/usr/bin/env python3
"""Cross-platform CPU worker budget — detect this machine's cores and let the
user decide how many to reserve. No fixed default, no third-party deps required.

Usage:
  python cpu_budget.py                 # interactive: show cores, ask reserve, print budget
  python cpu_budget.py --detect        # print machine info as JSON (human line on stderr)
  python cpu_budget.py --reserve N     # budget = max(1, free - N)            (non-interactive)
  python cpu_budget.py --workers N     # budget = min(N, free)                (non-interactive)
Env:
  CPU_RESERVE=N                        # skip the prompt and reserve N cores   (automation)
"""
import json
import os
import subprocess
import sys


def load_fraction(total):
    """Current CPU load as a 0..1 fraction. Best-effort, dependency-free."""
    # 1) psutil if installed (most accurate, cross-platform)
    try:
        import psutil
        return min(1.0, max(0.0, psutil.cpu_percent(interval=1.0) / 100.0))
    except Exception:
        pass
    # 2) Unix 1-minute load average (Linux / macOS)
    try:
        return min(1.0, os.getloadavg()[0] / total)
    except (OSError, AttributeError):
        pass
    # 3) Windows PowerShell performance counter
    if sys.platform == "win32":
        try:
            out = subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 "(Get-Counter '\\Processor(_Total)\\% Processor Time' "
                 "-SampleInterval 1 -MaxSamples 2).CounterSamples.CookedValue | "
                 "Measure-Object -Average | Select-Object -ExpandProperty Average"],
                capture_output=True, text=True, timeout=15,
            )
            return min(1.0, max(0.0, float(out.stdout.strip()) / 100.0))
        except Exception:
            pass
    # 4) cannot measure → assume idle
    return 0.0


def detect():
    total = os.cpu_count() or 1
    load = load_fraction(total)
    free = max(1, total - round(total * load))
    recommend = max(1, round(total * 0.25))   # hint only — the user decides
    return {"total": total, "load_pct": round(load * 100), "free": free, "recommend": recommend}


def _arg_int(argv, flag):
    i = argv.index(flag)
    if i + 1 >= len(argv):
        sys.exit(f"{flag} needs a number, e.g. {flag} 8")
    try:
        return int(argv[i + 1])
    except ValueError:
        sys.exit(f"{flag} needs an integer, got {argv[i + 1]!r}")


def main(argv):
    for _stream in (sys.stdout, sys.stderr):   # force UTF-8 so output never hits an encoding error
        try:
            _stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    info = detect()
    human = (f"This machine: {info['total']} logical cores, {info['load_pct']}% load, "
             f"~{info['free']} free (suggested reserve {info['recommend']}).")

    if "--detect" in argv:
        print(human, file=sys.stderr)
        print(json.dumps(info))
        return 0
    if "--reserve" in argv:
        print(max(1, info["free"] - _arg_int(argv, "--reserve")))
        return 0
    if "--workers" in argv:
        print(max(1, min(_arg_int(argv, "--workers"), info["free"])))
        return 0

    env_reserve = os.environ.get("CPU_RESERVE")
    if env_reserve is not None:
        print(max(1, info["free"] - int(env_reserve)))
        return 0

    # interactive — human prompt on stderr, final budget on stdout (so $(...) stays clean)
    print(human, file=sys.stderr)
    try:
        raw = input(f"Cores to reserve for yourself [Enter = suggested {info['recommend']}]: ").strip()
    except EOFError:
        raw = ""
    reserve = int(raw) if raw.isdigit() else info["recommend"]
    print(max(1, info["free"] - reserve))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
