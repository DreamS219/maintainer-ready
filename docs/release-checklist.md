# Release Checklist

Use this checklist before publishing a new Maintainer Ready release.

1. Run `python -m unittest discover -s tests`.
2. Run `maintainer-ready . --min-score 80`.
3. Update `CHANGELOG.md`.
4. Confirm `pyproject.toml` version matches the changelog.
5. Create a GitHub release with concise notes and examples.
6. Publish the package to PyPI.
7. Announce the release with one concrete user benefit.
