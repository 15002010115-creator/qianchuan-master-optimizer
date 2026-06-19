#!/usr/bin/env python3
"""Build a deterministic technical and sampling manifest for a video."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def run_json(command: list[str]) -> dict:
    completed = subprocess.run(
        command, check=True, capture_output=True, text=True, encoding="utf-8"
    )
    return json.loads(completed.stdout)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("--interval", type=float, default=1.0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.video.is_file():
        parser.error(f"video not found: {args.video}")
    if args.interval <= 0:
        parser.error("--interval must be positive")
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        parser.error("ffprobe is required")

    data = run_json(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate",
            "-of",
            "json",
            str(args.video),
        ]
    )
    duration = float(data.get("format", {}).get("duration") or 0)
    sample_times = []
    current = 0.0
    while current < duration:
        sample_times.append(round(current, 3))
        current += args.interval
    if duration and (not sample_times or sample_times[-1] != round(duration, 3)):
        sample_times.append(round(duration, 3))

    manifest = {
        "source": str(args.video.resolve()),
        "duration_seconds": duration,
        "streams": data.get("streams", []),
        "format": data.get("format", {}),
        "sample_interval_seconds": args.interval,
        "sample_times_seconds": sample_times,
        "analysis_requirements": [
            "transcript_or_captions",
            "opening_0_1s",
            "hook_1_3s",
            "proof_3_15s",
            "offer_and_cta",
            "product_truth",
            "expectation_and_refund_risk",
        ],
    }
    text = json.dumps(manifest, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

