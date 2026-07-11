# Codex for Open Source Application Plan

This document keeps the project honest. The goal is not to rush an application,
but to build enough public evidence that a future application is accurate,
verifiable, and worth reviewing.

## Official Signals To Satisfy

OpenAI's public materials do not publish a numeric minimum for stars, downloads,
or age. They describe review factors instead:

- a valid ChatGPT account
- accurate and complete applicant, repository, and maintainer-role information
- a public open-source repository
- a core or primary maintainer role, preferably with write access
- repository usage, ecosystem importance, active maintenance, and program capacity
- possible verification of identity, repository affiliation, maintainer status, or
  repository control

For Codex Security and API credits, the applicant should be authorized to
administer or review the repository and should describe concrete maintainer
workflows such as pull request review, issue triage, release automation, and
security work.

## Conservative Submit Threshold

Submit only when most of these are true:

- The repository is public at `https://github.com/DreamS219/maintainer-ready`.
- Tianlun Shen is visibly the owner or primary maintainer.
- The repository has at least 3 months of public maintenance history.
- There are at least 3 tagged releases with useful release notes.
- The package is published to PyPI and has measurable monthly downloads.
- The project has either 50+ GitHub stars, 500+ monthly package downloads, or 10+
  independent users who can be linked or quoted publicly.
- There are public issues or pull requests showing real maintenance work.
- At least one feature came from user feedback.
- The README clearly explains the problem, install path, examples, and roadmap.
- The repository has license, contributing guide, security policy, issue
  templates, pull request template, CI, tests, and changelog.

For higher confidence, aim for 100+ stars or 1,000+ monthly downloads before
submitting.

## First 30 Days

1. Publish the repository publicly on GitHub.
2. Create the `v0.1.0` GitHub release.
3. Publish the first PyPI package.
4. Add GitHub topics: `open-source`, `maintainers`, `cli`, `python`,
   `repository-health`, `github`.
5. Open 5 public roadmap issues:
   - GitHub API metrics
   - PyPI download metrics
   - Markdown report output
   - GitHub Action integration
   - repository badge generation
6. Share the project in small, relevant channels where maintainers actually read:
   GitHub discussions, Python communities, indie maintainer groups, and developer
   forums.
7. Ask 5 maintainers to run the tool on one repository and file feedback issues.

## 30-90 Days

- Ship a release every 2-3 weeks.
- Close public issues with clear changelog notes.
- Add at least one integration that makes the project easier to adopt, such as a
  GitHub Action.
- Track downloads and stars weekly.
- Collect public examples of repositories using the tool.
- Keep all maintainer work in public issues and pull requests when possible.

## Future Application Draft

Repository qualification:

Maintainer Ready is a public CLI that helps open-source maintainers audit
repository readiness signals such as README quality, license, contribution guide,
security policy, issue templates, pull request template, CI, tests, changelog, and
release evidence. It is published on GitHub and PyPI, actively maintained by
Tianlun Shen, and used by maintainers to improve project health before release or
community outreach.

API credit use:

We would use API credits for core maintainer workflows: summarizing issue
backlogs, generating release notes from merged pull requests, reviewing pull
requests for missing maintainer-readiness signals, and producing actionable
repository health reports for maintainers.
