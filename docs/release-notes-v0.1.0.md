# Maintainer Ready 0.1.0

Initial release of the Maintainer Ready CLI.

## Highlights

- Audits README quality, license, contribution guide, security policy, issue
  templates, pull request template, tests, CI, changelog, and release evidence.
- Prints human-readable reports for maintainers.
- Supports JSON output for automation.
- Supports `--min-score` for CI and release gates.

## Example

```bash
maintainer-ready . --min-score 80
```

## Notes

This is an early release focused on simple, transparent checks. The goal is to
help maintainers improve repository trust signals without introducing a heavy
governance process.
