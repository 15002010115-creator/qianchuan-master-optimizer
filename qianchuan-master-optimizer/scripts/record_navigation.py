#!/usr/bin/env python3
"""Append a verified Qianchuan UI route to JSONL memory."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


REQUIRED = {
    "task",
    "page",
    "entry_path",
    "identity_signal",
    "success_signal",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("route_json", type=Path)
    parser.add_argument("--memory-root", type=Path)
    args = parser.parse_args()

    record = json.loads(args.route_json.read_text(encoding="utf-8"))
    missing = sorted(REQUIRED - set(record))
    if missing:
        parser.error(f"missing required fields: {', '.join(missing)}")
    root = args.memory_root or Path(
        os.environ.get("QIANCHUAN_MEMORY_ROOT", Path.cwd() / "qianchuan_memory")
    )
    target = root / "navigation" / "routes.jsonl"
    target.parent.mkdir(parents=True, exist_ok=True)
    record.setdefault("verified_at", datetime.now(timezone.utc).isoformat())
    with target.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    print(target.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

