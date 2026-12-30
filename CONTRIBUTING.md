# Contributing

We'd love to have you contribute to the development of this project!

## Setup Workflow

Use Python 3.12 or newer.

| Command | Description |
| --- | --- |
| `python3 -m venv .venv` | Create a virtual environment |
| `source .venv/bin/activate` | Activate on macOS/Linux |
| `python -m pip install -r requirements.txt` | Install runtime dependencies |
| `python -m pip install --group dev` | Install the development tools (pip 25.1+) |

On Windows, activate using `.venv\\Scripts\\activate`.

## Quality Checks

Run from the repository root:

```sh
python -m compileall -q main.py spammer tests
python -m unittest discover -s tests -v
ruff check .
ruff format --check .
```

The tests cover the console interface and prompts without contacting any external
services. Ruff checks the entire Python codebase. Review lint findings before
applying fixes; the commands above do not modify source files.

## Continuous Integration

GitHub Actions runs the quality checks on Python 3.12, 3.13, and 3.14 for
pushes and pull requests targeting `main`. CI runs only the offline test suite,
not the application.

Dependabot checks Python dependencies and GitHub Actions versions weekly.
It opens pull requests for review rather than merging updates automatically.

## Project Structure

- `main.py`: entry point.
- `spammer/`: console styling, user prompts and application logic.
- `spammer/data/`: existing JSON configuration files.
- `tests/`: offline UI and prompt tests.

## Contribution Workflow

Contributions go through pull requests opened against `main`. Commit messages
follow Conventional Commits.
