# Roadmap

Maintainer Ready is intentionally small, but it should become useful enough that
open-source maintainers can run it before releases, community outreach, or grant
applications.

## Near Term

### GitHub API Metrics

Add an optional GitHub API mode that reports public repository signals such as
stars, forks, open issues, merged pull requests, releases, and recent activity.

Acceptance criteria:

- accepts a repository URL or `owner/name`
- handles unauthenticated rate limits gracefully
- documents optional token-based use
- includes tests for response normalization

### PyPI Download Metrics

Add package download checks using public PyPI statistics where available.

Acceptance criteria:

- accepts a package name
- reports recent download counts when available
- explains when package statistics are unavailable
- keeps the core CLI dependency-light

### Markdown Report Output

Add `--format markdown` so maintainers can paste readiness reports into issues,
pull requests, discussions, or release checklists.

Acceptance criteria:

- preserves the same checks as the text and JSON output
- includes a compact score summary
- includes actionable next steps for warnings

### GitHub Action Integration

Provide an example GitHub Action that runs Maintainer Ready on pull requests and
release branches.

Acceptance criteria:

- documents a copy-paste workflow
- supports a configurable minimum score
- fails clearly when required repository signals are missing

### Repository Badge Generation

Generate a badge-style readiness summary that projects can add to their README.

Acceptance criteria:

- documents static and generated badge options
- avoids implying the score is a complete measure of project quality
- includes tests for badge output

## Longer Term

- support npm and Docker Hub metadata
- add ecosystem-specific checks for Python, Node.js, Rust, and Go projects
- produce a GitHub issue template from failed checks
- collect public examples of repositories using Maintainer Ready
