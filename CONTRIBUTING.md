# Contributing

Thanks for helping improve Maintainer Ready.

## Good First Contributions

- improve a check description
- add a fixture for another repository type
- improve README examples
- add a new ecosystem signal, such as npm or PyPI metadata

## Development

```bash
python -m pip install -e .
python -m unittest discover -s tests
```

## Pull Request Checklist

- The change is focused and easy to review.
- Tests pass locally with `python -m unittest discover -s tests`.
- User-facing behavior is documented in the README or changelog when needed.
- New checks include at least one test.

## Maintainer Values

This project favors small, understandable checks over broad heuristics. A report
should help maintainers decide what to improve next without pretending to be a
complete measure of project quality.
