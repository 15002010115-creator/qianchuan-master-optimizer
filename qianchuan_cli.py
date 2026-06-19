#!/usr/bin/env python3
"""Zero-dependency command line entry point for Qianchuan Master Optimizer."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SKILL_DIR = ROOT / "qianchuan-master-optimizer"
ASSETS_DIR = SKILL_DIR / "assets"


def print_json(data: object) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def configure_output() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")


def copy_tree(source: Path, target: Path, overwrite: bool = False) -> None:
    if target.exists():
        if not overwrite:
            raise FileExistsError(f"目标已存在: {target}")
        backup = target.with_name(
            f"{target.name}.backup-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        )
        shutil.move(str(target), str(backup))
        print(f"已备份旧版本: {backup}")
    shutil.copytree(source, target)


def codex_home() -> Path:
    configured = os.environ.get("CODEX_HOME")
    return Path(configured).expanduser() if configured else Path.home() / ".codex"


def command_install(args: argparse.Namespace) -> int:
    target = Path(args.target).expanduser() if args.target else codex_home() / "skills" / SKILL_DIR.name
    target.parent.mkdir(parents=True, exist_ok=True)
    copy_tree(SKILL_DIR, target, overwrite=args.force)
    print(f"安装完成: {target}")
    print("请重启 Codex 以加载 Skill。")
    return 0


def command_doctor(_: argparse.Namespace) -> int:
    skill_md = SKILL_DIR / "SKILL.md"
    checks = {
        "python": {
            "ok": sys.version_info >= (3, 10),
            "version": sys.version.split()[0],
            "required": ">=3.10",
        },
        "skill": {
            "ok": skill_md.is_file(),
            "path": str(skill_md),
        },
        "utf8": {"ok": False},
        "ffmpeg": {
            "ok": shutil.which("ffmpeg") is not None,
            "path": shutil.which("ffmpeg"),
            "optional": True,
        },
        "ffprobe": {
            "ok": shutil.which("ffprobe") is not None,
            "path": shutil.which("ffprobe"),
            "optional": True,
        },
        "installed": {
            "ok": (codex_home() / "skills" / SKILL_DIR.name / "SKILL.md").is_file(),
            "path": str(codex_home() / "skills" / SKILL_DIR.name),
            "optional": True,
        },
    }
    try:
        skill_md.read_text(encoding="utf-8")
        checks["utf8"] = {"ok": True}
    except UnicodeError as error:
        checks["utf8"] = {"ok": False, "error": str(error)}
    required_ok = all(
        value["ok"] for value in checks.values() if not value.get("optional")
    )
    print_json({"ready": required_ok, "checks": checks})
    return 0 if required_ok else 1


def command_init(args: argparse.Namespace) -> int:
    project = Path(args.directory).resolve()
    project.mkdir(parents=True, exist_ok=True)
    for folder in ("inputs", "materials", "reports", "memory", "evidence"):
        (project / folder).mkdir(exist_ok=True)
    templates = {
        "account_metrics.example.json": project / "inputs" / "account_metrics.json",
        "material_metrics.example.csv": project / "inputs" / "material_metrics.csv",
        "live_session.example.csv": project / "inputs" / "live_session.csv",
        "product_economics.example.json": project / "inputs" / "product_economics.json",
    }
    for source_name, target in templates.items():
        if not target.exists():
            shutil.copy2(ASSETS_DIR / source_name, target)
    print(f"项目已创建: {project}")
    print("下一步: 填写 inputs/，将视频放入 materials/，然后让 Codex 使用本 Skill 分析。")
    return 0


def run_script(script_name: str, arguments: list[str]) -> int:
    command = [sys.executable, str(SKILL_DIR / "scripts" / script_name), *arguments]
    environment = os.environ.copy()
    environment["PYTHONIOENCODING"] = "utf-8"
    environment["PYTHONUTF8"] = "1"
    return subprocess.run(command, env=environment).returncode


def command_diagnose(args: argparse.Namespace) -> int:
    return run_script("diagnose_metrics.py", [str(Path(args.metrics))])


def command_analyze_video(args: argparse.Namespace) -> int:
    arguments = [
        str(Path(args.video)),
        "--output-dir",
        str(Path(args.output)),
        "--interval",
        str(args.interval),
        "--max-frames",
        str(args.max_frames),
    ]
    return run_script("extract_video_evidence.py", arguments)


def command_demo(_: argparse.Namespace) -> int:
    print("运行案例: 支付 ROI 尚可，但素材注意力和净成交质量存在风险")
    return run_script(
        "diagnose_metrics.py", [str(ROOT / "examples" / "sample_account_metrics.json")]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="qianchuan",
        description="巨量千川素材、直播间和投放诊断工具",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    install = sub.add_parser("install", help="安装 Skill 到 Codex")
    install.add_argument("--target", help="自定义安装目录")
    install.add_argument("--force", action="store_true", help="备份并覆盖旧版本")
    install.set_defaults(func=command_install)

    doctor = sub.add_parser("doctor", help="检查 Python、编码、FFmpeg 和安装状态")
    doctor.set_defaults(func=command_doctor)

    init = sub.add_parser("init", help="创建标准投放分析项目")
    init.add_argument("directory")
    init.set_defaults(func=command_init)

    diagnose = sub.add_parser("diagnose", help="诊断标准指标 JSON")
    diagnose.add_argument("metrics")
    diagnose.set_defaults(func=command_diagnose)

    video = sub.add_parser("analyze-video", help="提取视频关键帧、联系表和音轨")
    video.add_argument("video")
    video.add_argument("--output", default="evidence")
    video.add_argument("--interval", type=float, default=3.0)
    video.add_argument("--max-frames", type=int, default=80)
    video.set_defaults(func=command_analyze_video)

    demo = sub.add_parser("demo", help="运行内置脱敏诊断案例")
    demo.set_defaults(func=command_demo)
    return parser


def main() -> int:
    configure_output()
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
