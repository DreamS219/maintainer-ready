from __future__ import annotations

import argparse
import json
import sys

from .audit import audit_repository


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="maintainer-ready",
        description="Audit open-source maintainer readiness signals.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Repository path to audit")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--format", choices=("text", "json", "markdown"), default="text")
    output.add_argument(
        "--json", dest="format", action="store_const", const="json", help="Alias for --format json"
    )
    parser.add_argument(
        "--min-score",
        type=int,
        default=None,
        help="Exit with status 2 when the readiness percent is below this threshold",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = audit_repository(args.path)

    if args.format == "json":
        print(json.dumps(result.to_dict(), indent=2, sort_keys=True))
    elif args.format == "markdown":
        print(_format_markdown_report(result))
    else:
        print(_format_text_report(result))

    if args.min_score is not None and result.percent < args.min_score:
        return 2
    return 0


def _format_text_report(result) -> str:
    lines = [
        f"Maintainer Ready report for {result.path}",
        f"Score: {result.percent}/100 ({result.score}/{result.possible})",
        "",
    ]
    name_width = max(len(check.name) for check in result.checks)
    for check in result.checks:
        status = "PASS" if check.passed else "WARN"
        lines.append(f"{status:<5} {check.name:<{name_width}}  {check.message}")
    return "\n".join(lines)


def _format_markdown_report(result) -> str:
    next_steps = {
        "README": "Add a README or expand its installation, usage, contributing and license sections.",
        "License": "Add a license file.",
        "Contribution guide": "Add CONTRIBUTING.md with setup and test instructions.",
        "Security policy": "Document private reporting in SECURITY.md.",
        "Issue templates": "Add a Markdown issue template under .github.",
        "Pull request template": "Add a pull request template.",
        "Tests": "Add a test for a common use case.",
        "CI": "Run the tests in a GitHub Actions workflow.",
        "Changelog": "Add a changelog.",
        "Release evidence": "Tag a release or add a version heading to the changelog.",
    }
    lines = [
        "## Maintainer Ready",
        "",
        f"**Score: {result.percent}/100 ({result.score}/{result.possible})**",
        "",
        "| Status | Check | Detail | Next step |",
        "| --- | --- | --- | --- |",
    ]
    for check in result.checks:
        status = "PASS" if check.passed else "WARN"
        step = "" if check.passed else next_steps.get(check.name, "Review this warning.")
        lines.append(f"| {status} | {check.name} | {check.message} | {step} |")
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
