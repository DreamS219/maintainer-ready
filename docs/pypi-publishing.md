# PyPI Publishing

Maintainer Ready uses PyPI Trusted Publishing so maintainers do not need to copy
long-lived API tokens into GitHub.

## One-Time PyPI Setup

1. Create or log in to a PyPI account at `https://pypi.org/`.
2. Verify the account email address.
3. Enable two-factor authentication and store recovery codes safely.
4. Open the account publishing settings.
5. Add a pending GitHub trusted publisher with these values:

```text
PyPI project name: maintainer-ready
Owner: DreamS219
Repository name: maintainer-ready
Workflow name: publish.yml
Environment name: pypi
```

The pending publisher does not reserve the package name. It creates the PyPI
project only when the GitHub workflow successfully publishes for the first time.

## First Publish

After the pending publisher is configured:

1. Open the GitHub Actions tab for this repository.
2. Select `Publish Python package`.
3. Run the workflow manually from `main`.
4. Confirm the package appears at `https://pypi.org/project/maintainer-ready/`.
5. Add the PyPI URL to the repository About website field.

## Future Releases

Future GitHub releases will trigger the same workflow automatically.
