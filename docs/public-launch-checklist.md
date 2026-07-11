# Public Launch Checklist

Use this checklist to turn the local project into a public open-source project.

## GitHub Repository

Create a new public GitHub repository:

- Owner: `DreamS219`
- Repository name: `maintainer-ready`
- Visibility: Public
- Do not add a README
- Do not add a license
- Do not add a `.gitignore`

Then push the local repository:

```bash
git remote add origin https://github.com/DreamS219/maintainer-ready.git
git push -u origin main
git push origin v0.1.0
```

Create the first GitHub release from tag `v0.1.0` with this summary:

```text
Maintainer Ready 0.1.0

Initial release of the CLI for auditing open-source maintainer readiness signals:
README, license, contribution guide, security policy, issue templates, pull
request template, tests, CI, changelog, and release evidence.
```

## Repository Settings

Add these topics:

- `open-source`
- `maintainers`
- `cli`
- `python`
- `repository-health`
- `github`

Enable:

- Issues
- Discussions
- Security advisories
- Dependabot alerts

## First Public Issues

Open these roadmap issues:

1. Add GitHub API metrics for stars, forks, issues, pull requests, and releases.
2. Add PyPI download metrics.
3. Add Markdown report output.
4. Add GitHub Action integration.
5. Add repository badge generation.

## PyPI

Publish the package after the GitHub repository is live:

```bash
python -m pip install build twine
python -m build
python -m twine upload dist/*
```

After publishing, add the PyPI URL to the GitHub repository description and
README.

## Launch Message

Use this short announcement:

```text
I released Maintainer Ready, a small Python CLI that audits whether an
open-source repository has the basics maintainers need: README, license,
contributing guide, security policy, issue templates, PR template, tests, CI,
changelog, and release evidence.

Try it:
python -m pip install maintainer-ready
maintainer-ready .
```
