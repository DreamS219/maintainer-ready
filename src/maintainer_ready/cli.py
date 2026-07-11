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
    parser.add_argument("--json", action="store_true", help="Print JSON output")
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

    if args.json:
        print(json.dumps(result.to_dict(), indent=2, sort_keys=True))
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


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
