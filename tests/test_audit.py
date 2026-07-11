from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from maintainer_ready import audit_repository


class AuditRepositoryTests(unittest.TestCase):
    def test_minimal_repository_scores_low(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Tiny\n", encoding="utf-8")

            result = audit_repository(root)

            self.assertLess(result.percent, 50)
            self.assertFalse(any(check.name == "License" and check.passed for check in result.checks))

    def test_ready_repository_scores_high(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / "tests").mkdir()
            readme = "\n".join(
                [
                    "# Project",
                    "A useful project with enough context for maintainers.",
                    "## Install",
                    "Use pip.",
                    "## Usage",
                    "Run the tool.",
                    "## Contributing",
                    "Open issues and pull requests.",
                    "## License",
                    "MIT.",
                ]
            )
            (root / "README.md").write_text(readme + "\n" + ("Details. " * 90), encoding="utf-8")
            (root / "LICENSE").write_text("MIT", encoding="utf-8")
            (root / "CONTRIBUTING.md").write_text("Contribute here.", encoding="utf-8")
            (root / "SECURITY.md").write_text("Report privately.", encoding="utf-8")
            (root / ".github" / "ISSUE_TEMPLATE" / "bug_report.md").write_text("Bug", encoding="utf-8")
            (root / ".github" / "PULL_REQUEST_TEMPLATE.md").write_text("PR", encoding="utf-8")
            (root / ".github" / "workflows" / "ci.yml").write_text("name: CI", encoding="utf-8")
            (root / "tests" / "test_example.py").write_text("def test_ok(): pass", encoding="utf-8")
            (root / "CHANGELOG.md").write_text("# Changelog\n\n## 0.1.0 - 2026-07-11\n", encoding="utf-8")

            result = audit_repository(root)

            self.assertGreaterEqual(result.percent, 90)
            self.assertTrue(all(check.passed for check in result.checks))


if __name__ == "__main__":
    unittest.main()
