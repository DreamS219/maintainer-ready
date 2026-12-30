import io
import json
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from tempfile import TemporaryDirectory

from maintainer_ready.cli import main


class ReportTests(unittest.TestCase):
    def run_report(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            status = main(list(args))
        return status, output.getvalue()

    def test_markdown_preserves_checks_and_score_threshold(self):
        with TemporaryDirectory() as repo:
            (Path(repo) / "LICENSE").touch()
            _, raw = self.run_report(repo, "--json")
            status, report = self.run_report(repo, "--format", "markdown", "--min-score", "80")
            self.assertNotIn(repo, report)

        self.assertEqual(status, 2)
        data = json.loads(raw)
        self.assertIn(f"{data['percent']}/100 ({data['score']}/{data['possible']})", report)
        for check in data["checks"]:
            status = "PASS" if check["passed"] else "WARN"
            self.assertIn(f"| {status} | {check['name']} | {check['message']} |", report)
        self.assertIn("Add a README", report)
        self.assertNotIn("Add a license", report)

    def test_default_and_legacy_json_formats(self):
        with TemporaryDirectory() as repo:
            self.assertEqual(self.run_report(repo), self.run_report(repo, "--format", "text"))
            self.assertEqual(
                self.run_report(repo, "--json"), self.run_report(repo, "--format", "json")
            )
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
                main([repo, "--json", "--format", "markdown"])
            self.assertEqual(exc.exception.code, 2)
