#!/usr/bin/env python3
"""Append a validated Qianchuan learning case to JSONL memory."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


REQUIRED = {"scope", "diagnosis", "predicted_outcome", "actual_outcome", "rule_decision"}
DECISIONS = {"keep", "narrow", "reject", "pending"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("case_json", type=Path)
    parser.add_argument("--memory-root", type=Path)
    args = parser.parse_args()

    record = json.loads(args.case_json.read_text(encoding="utf-8"))
    missing = sorted(REQUIRED - set(record))
    if missing:
        parser.error(f"missing required fields: {', '.join(missing)}")
    if record["rule_decision"] not in DECISIONS:
        parser.error(f"rule_decision must be one of: {', '.join(sorted(DECISIONS))}")

    root = args.memory_root or Path(
        os.environ.get("QIANCHUAN_MEMORY_ROOT", Path.cwd() / "qianchuan_memory")
    )
    target = root / "learning" / "cases.jsonl"
    target.parent.mkdir(parents=True, exist_ok=True)
    record.setdefault("recorded_at", datetime.now(timezone.utc).isoformat())
    with target.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    print(target.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

