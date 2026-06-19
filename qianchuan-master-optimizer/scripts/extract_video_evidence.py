#!/usr/bin/env python3
"""Extract strategic frames, audio, contact sheet, and a manifest from a video."""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
from pathlib import Path


def run(command: list[str]) -> None:
    completed = subprocess.run(command, capture_output=True)
    if completed.returncode:
        stderr = completed.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(f"command failed ({completed.returncode}): {stderr[-2000:]}")


def probe(ffprobe: str, video: Path) -> float:
    completed = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(video),
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return float(completed.stdout.strip())


def strategic_times(duration: float, interval: float) -> list[float]:
    safe_end = max(0, duration - 0.05)
    anchors = [0, 0.5, 1, 2, 3, 5, 8, 12, 15]
    times = {round(t, 3) for t in anchors if t <= safe_end}
    current = interval
    while current < safe_end:
        times.add(round(current, 3))
        current += interval
    if duration:
        times.add(round(max(0, safe_end - 1), 3))
        times.add(round(safe_end, 3))
    return sorted(times)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("video", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--interval", type=float, default=3.0)
    parser.add_argument("--max-frames", type=int, default=80)
    args = parser.parse_args()

    if not args.video.is_file():
        parser.error(f"video not found: {args.video}")
    if args.interval <= 0 or args.max_frames <= 0:
        parser.error("interval and max-frames must be positive")
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        parser.error("ffmpeg and ffprobe are required")

    output = args.output_dir
    frames_dir = output / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    duration = probe(ffprobe, args.video)
    times = strategic_times(duration, args.interval)[: args.max_frames]
    frame_files: list[str] = []

    for index, seconds in enumerate(times, 1):
        target = frames_dir / f"frame_{index:03d}_{seconds:08.3f}s.jpg"
        run(
            [
                ffmpeg,
                "-y",
                "-ss",
                str(seconds),
                "-i",
                str(args.video),
                "-frames:v",
                "1",
                "-q:v",
                "3",
                str(target),
            ]
        )
        frame_files.append(str(target.resolve()))

    audio = output / "audio_16k_mono.wav"
    run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(args.video),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            str(audio),
        ]
    )

    columns = 4
    rows = max(1, math.ceil(len(frame_files) / columns))
    contact_sheet = output / "contact_sheet.jpg"
    concat_file = output / "frames.concat.txt"
    concat_file.write_text(
        "".join(
            f"file '{Path(frame).as_posix()}'\nduration 1\n" for frame in frame_files
        )
        + f"file '{Path(frame_files[-1]).as_posix()}'\n",
        encoding="utf-8",
    )
    run(
        [
            ffmpeg,
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_file),
            "-vf",
            f"scale=320:-1,tile={columns}x{rows}",
            "-frames:v",
            "1",
            str(contact_sheet),
        ]
    )

    manifest = {
        "source": str(args.video.resolve()),
        "duration_seconds": duration,
        "strategic_times_seconds": times,
        "frames": frame_files,
        "contact_sheet": str(contact_sheet.resolve()),
        "audio": str(audio.resolve()),
        "next_steps": [
            "transcribe audio",
            "OCR captions and offer text",
            "inspect contact sheet and opening frames",
            "build second-by-second evidence table",
            "score before joining delivery outcomes",
        ],
    }
    (output / "evidence_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
