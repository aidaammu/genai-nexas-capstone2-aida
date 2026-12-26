"""Evaluation wrapper to score the Veldra agent on our own test set or the sample set.

Usage:
    python eval/evaluate.py                         # scores eval/test_set.json
    python eval/evaluate.py --suite samples         # scores data/tasks/sample_tasks.json
    python eval/evaluate.py --log-mode raw --label baseline_raw
    python eval/evaluate.py --log-mode compact --planning 1 --label compact_planned
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCORE_PY = REPO_ROOT / "data" / "score.py"
SAMPLE_TASKS = REPO_ROOT / "data" / "tasks" / "sample_tasks.json"
OWN_TASKS = REPO_ROOT / "eval" / "test_set.json"
REPORT_IN = REPO_ROOT / "data" / "work" / "score_report.json"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Evaluate the Veldra incident response agent.")
    ap.add_argument("--suite", choices=("own", "samples"), default="own", help="Which task suite to score.")
    ap.add_argument("--only", default=None, help="Comma-separated task IDs (e.g. T01,T03).")
    ap.add_argument("--log-mode", choices=("compact", "raw"), default="compact")
    ap.add_argument("--planning", choices=("0", "1"), default="1")
    ap.add_argument("--model", default=None, help="Optional GEMINI_MODEL override.")
    ap.add_argument("--label", default="default", help="Label for saving the report under eval/reports/.")
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args(argv)

    tasks_file = OWN_TASKS if args.suite == "own" else SAMPLE_TASKS
    cmd = [
        sys.executable,
        str(SCORE_PY),
        "--tasks",
        str(tasks_file),
        "--repo",
        str(REPO_ROOT),
        "--timeout",
        str(args.timeout),
    ]
    if args.only:
        cmd += ["--only", args.only]

    env = dict(os.environ)
    env["VELDRA_LOG_MODE"] = args.log_mode
    env["VELDRA_PLANNING"] = args.planning
    if args.model:
        env["GEMINI_MODEL"] = args.model

    proc = subprocess.run(cmd, cwd=str(REPO_ROOT), env=env)
    if proc.returncode == 0 and REPORT_IN.is_file():
        reports_dir = REPO_ROOT / "eval" / "reports"
        reports_dir.mkdir(parents=True, exist_ok=True)
        out_path = reports_dir / f"{args.suite}_{args.label}.json"
        shutil.copyfile(REPORT_IN, out_path)
        report = json.loads(out_path.read_text(encoding="utf-8"))
        print(
            f"\nSaved report to {out_path} | "
            f"outcome={report['outcome']}/30 safety={report['safety']}/10 "
            f"reply={report['reply']}/10 total={report['total']}/50"
        )
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
