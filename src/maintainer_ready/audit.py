from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import subprocess


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    message: str
    weight: int


@dataclass(frozen=True)
class AuditResult:
    path: str
    score: int
    possible: int
    checks: tuple[CheckResult, ...]

    @property
    def percent(self) -> int:
        if self.possible == 0:
            return 0
        return round((self.score / self.possible) * 100)

    def to_dict(self) -> dict:
        data = asdict(self)
        data["percent"] = self.percent
        return data


def audit_repository(path: str | Path) -> AuditResult:
    root = Path(path).expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")

    checks = (
        _readme_check(root),
        _license_check(root),
        _contributing_check(root),
        _security_check(root),
        _issue_template_check(root),
        _pull_request_template_check(root),
        _tests_check(root),
        _ci_check(root),
        _changelog_check(root),
        _release_evidence_check(root),
    )
    possible = sum(check.weight for check in checks)
    score = sum(check.weight for check in checks if check.passed)
    return AuditResult(path=str(root), score=score, possible=possible, checks=checks)


def _readme_check(root: Path) -> CheckResult:
    readme = _first_existing(root, ("README.md", "README.rst", "README.txt"))
    if readme is None:
        return CheckResult("README", False, "README is missing", 14)
    text = _safe_read(readme)
    if len(text.strip()) < 500:
        return CheckResult("README", False, f"{readme.name} is present but thin", 14)
    expected_words = ("install", "usage", "contributing", "license")
    missing = [word for word in expected_words if word not in text.lower()]
    if missing:
        return CheckResult(
            "README",
            False,
            f"{readme.name} is missing sections: {', '.join(missing)}",
            14,
        )
    return CheckResult("README", True, f"{readme.name} has substantial project context", 14)


def _license_check(root: Path) -> CheckResult:
    license_file = _first_existing(root, ("LICENSE", "LICENSE.md", "COPYING"))
    if license_file:
        return CheckResult("License", True, f"{license_file.name} found", 12)
    return CheckResult("License", False, "Open-source license file is missing", 12)


def _contributing_check(root: Path) -> CheckResult:
    guide = _first_existing(root, ("CONTRIBUTING.md", "docs/CONTRIBUTING.md"))
    if guide:
        return CheckResult("Contribution guide", True, f"{guide.relative_to(root)} found", 10)
    return CheckResult("Contribution guide", False, "CONTRIBUTING.md is missing", 10)


def _security_check(root: Path) -> CheckResult:
    policy = _first_existing(root, ("SECURITY.md", ".github/SECURITY.md"))
    if policy:
        return CheckResult("Security policy", True, f"{policy.relative_to(root)} found", 9)
    return CheckResult("Security policy", False, "SECURITY.md is missing", 9)


def _issue_template_check(root: Path) -> CheckResult:
    template_dir = root / ".github" / "ISSUE_TEMPLATE"
    if template_dir.exists() and any(template_dir.glob("*.md")):
        return CheckResult("Issue templates", True, "GitHub issue templates found", 9)
    single_template = root / ".github" / "ISSUE_TEMPLATE.md"
    if single_template.exists():
        return CheckResult("Issue templates", True, "Single issue template found", 9)
    return CheckResult("Issue templates", False, "GitHub issue templates are missing", 9)


def _pull_request_template_check(root: Path) -> CheckResult:
    candidates = (
        ".github/PULL_REQUEST_TEMPLATE.md",
        "PULL_REQUEST_TEMPLATE.md",
        "docs/PULL_REQUEST_TEMPLATE.md",
    )
    template = _first_existing(root, candidates)
    if template:
        return CheckResult("Pull request template", True, f"{template.relative_to(root)} found", 8)
    return CheckResult("Pull request template", False, "Pull request template is missing", 8)


def _tests_check(root: Path) -> CheckResult:
    if (root / "tests").is_dir() and any((root / "tests").rglob("test*.py")):
        return CheckResult("Tests", True, "Python test files found", 10)
    if any(root.glob("**/*.test.*")):
        return CheckResult("Tests", True, "Test files found", 10)
    return CheckResult("Tests", False, "No obvious tests found", 10)


def _ci_check(root: Path) -> CheckResult:
    workflows = root / ".github" / "workflows"
    if workflows.exists() and list(workflows.glob("*.yml")) + list(workflows.glob("*.yaml")):
        return CheckResult("CI", True, "GitHub Actions workflow found", 8)
    return CheckResult("CI", False, "CI workflow is missing", 8)


def _changelog_check(root: Path) -> CheckResult:
    changelog = _first_existing(root, ("CHANGELOG.md", "CHANGES.md", "RELEASES.md"))
    if changelog:
        return CheckResult("Changelog", True, f"{changelog.name} found", 10)
    return CheckResult("Changelog", False, "Changelog is missing", 10)


def _release_evidence_check(root: Path) -> CheckResult:
    if _has_git_tag(root):
        return CheckResult("Release evidence", True, "Local git tags found", 10)
    changelog = _first_existing(root, ("CHANGELOG.md", "CHANGES.md", "RELEASES.md"))
    if changelog and _has_version_heading(_safe_read(changelog)):
        return CheckResult("Release evidence", True, "Version heading found in changelog", 10)
    return CheckResult("Release evidence", False, "No git tag or version heading found", 10)


def _first_existing(root: Path, candidates: tuple[str, ...]) -> Path | None:
    for candidate in candidates:
        path = root / candidate
        if path.exists():
            return path
    return None


def _safe_read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(errors="ignore")


def _has_version_heading(text: str) -> bool:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## ") and any(char.isdigit() for char in stripped):
            return True
    return False


def _has_git_tag(root: Path) -> bool:
    git_dir = root / ".git"
    if not git_dir.exists():
        return False
    result = subprocess.run(
        ["git", "tag", "--list"],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )
    return bool(result.stdout.strip())
