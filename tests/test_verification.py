import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Verification(unittest.TestCase):
    def test_incomplete_selection(self):
        for name, verdict in [
            ("rust-systems-track", "UNCONFIGURED"),
            ("cuda-gemm-optimization", "SKIPPED"),
        ]:
            with tempfile.TemporaryDirectory() as d:
                report = Path(d) / "result.json"
                p = subprocess.run(
                    [
                        sys.executable,
                        "-B",
                        "scripts/verify_portfolio.py",
                        "--project",
                        name,
                        "--report",
                        str(report),
                    ],
                    cwd=ROOT,
                    capture_output=True,
                )
                self.assertEqual(p.returncode, 1)
                data = json.loads(report.read_text())
                self.assertFalse(data["success"])
                self.assertEqual(data["projects"][name], verdict)
                Path(data["logs"]).rmdir()

    def test_empty_selection(self):
        for extra in (
            ["--project", "unknown"],
            ["--family", "silicon", "--project", "agentic-asic"],
            ["--project", "agentic-asic", "--require", "mcp-yosys"],
        ):
            p = subprocess.run(
                [sys.executable, "-B", "scripts/verify_portfolio.py", *extra],
                cwd=ROOT,
                capture_output=True,
            )
            self.assertEqual(p.returncode, 2)
