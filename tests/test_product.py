from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ProductTests(unittest.TestCase):
    def run_cli(
        self, *args: str, env: dict[str, str] | None = None
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ROOT / "qianchuan_cli.py"), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
        )

    def test_doctor(self):
        result = self.run_cli("doctor")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["ready"])

    def test_demo(self):
        result = self.run_cli("demo")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("findings", result.stdout)

    def test_demo_survives_legacy_windows_encoding(self):
        import os

        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "cp1252"
        result = self.run_cli("demo", env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("findings", result.stdout)

    def test_doctor_allows_fresh_machine(self):
        with tempfile.TemporaryDirectory() as temp:
            import os

            env = os.environ.copy()
            env["CODEX_HOME"] = str(Path(temp) / "codex-home")
            result = self.run_cli("doctor", env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ready"])
            self.assertFalse(payload["checks"]["installed"]["ok"])

    def test_install_to_custom_target(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "skill"
            result = self.run_cli("install", "--target", str(target))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / "SKILL.md").is_file())

    def test_init_project(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "project"
            result = self.run_cli("init", str(target))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((target / "inputs" / "account_metrics.json").is_file())
            self.assertTrue((target / "materials").is_dir())
            self.assertTrue((target / "reports").is_dir())


if __name__ == "__main__":
    unittest.main()
