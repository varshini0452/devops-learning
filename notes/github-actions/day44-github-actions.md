# Day 44 – GitHub Actions: Jobs, Steps, Runners & CI Pipeline

**Date:** 15 December 2026

**GitHub Upload Date:** 28 December 2026

## 1. GitHub Actions Triggers

A trigger is an event that starts a GitHub Actions workflow.

Common triggers:

| Trigger | Purpose |
|---|---|
| `push` | Runs when code is pushed |
| `pull_request` | Runs on pull request events |
| `workflow_dispatch` | Allows manual execution |
| `schedule` | Runs at scheduled times |

Example:

```yaml
on:
  push:
  pull_request:
  workflow_dispatch:
```

**Remember:** Trigger = When the workflow starts.

## 2. Jobs

A job is a group of steps executed by a runner.

Example:

```yaml
jobs:
  quality-checks:
    runs-on: ubuntu-latest
```

Important points:

- A workflow can contain multiple jobs.
- Each job runs on a runner.
- Independent jobs can run in parallel by default.
- Job dependencies can be controlled using `needs`.

**Remember:** Job = A group of tasks.

## 3. Steps

Steps are individual tasks inside a job.

Example:

```yaml
steps:
  - name: Print message
    run: echo "Running CI pipeline"

  - name: Show Python version
    run: python --version
```

Important points:

- Steps execute sequentially within a job.
- `run` executes shell commands.
- `uses` executes an existing GitHub Action.
- If a step fails, subsequent steps are normally skipped.

**Remember:** Step = An individual task.

## 4. Runners

A runner is the machine that executes a workflow job.

Example:

```yaml
runs-on: ubuntu-latest
```

This uses a GitHub-hosted Ubuntu runner.

Runners execute commands, install dependencies, run tests and produce workflow logs.

**Remember:** Runner = The machine that executes jobs.

## 5. Linting and Testing

### Linting

Linting checks source code for style problems and common coding mistakes.

Tool used: Ruff

```bash
ruff check app.py tests
```

Expected output:

```text
All checks passed!
```

Automatically fix supported issues:

```bash
ruff check app.py --fix
```

### Testing

Testing verifies whether application functionality works correctly.

Tool used: pytest

```bash
pytest -v
```

Expected result:

```text
3 passed
```

**Remember:**

- Ruff = Checks code quality.
- Pytest = Checks application behaviour.

## 6. Development Dependencies

Development dependencies are tools required during development and testing.

Created file:

```text
requirements-dev.txt
```

Contents:

```text
pytest
ruff
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Separating development dependencies from application dependencies avoids installing unnecessary testing tools in the production application.

## 7. Pytest Configuration

Created file:

```text
pytest.ini
```

Contents:

```ini
[pytest]
pythonpath = .
testpaths = tests
```

Purpose:

- `pythonpath = .` adds the project root to Python's import path.
- `testpaths = tests` tells pytest where to find test files.

Run tests:

```bash
pytest -v
```

## 8. Flask CI Pipeline – Practical

Created workflow:

```text
.github/workflows/flask-ci.yml
```

Workflow:

```yaml
name: Flask CI Pipeline

on:
  push:
  pull_request:

jobs:
  quality-checks:
    runs-on: ubuntu-latest

    defaults:
      run:
        working-directory: practice/docker-practice/flask-app

    steps:
      - name: Checkout repository
        uses: actions/checkout@v7

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.12"

      - name: Install application dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirement.txt

      - name: Install development dependencies
        run: pip install -r requirements-dev.txt

      - name: Run lint checks
        run: ruff check app.py tests

      - name: Run automated tests
        run: pytest -v
```

### Workflow execution

1. Code is pushed to GitHub.
2. GitHub detects the push event.
3. GitHub starts the workflow.
4. An Ubuntu runner is provided.
5. Repository code is checked out.
6. Python and dependencies are installed.
7. Ruff performs lint checks.
8. Pytest executes automated tests.
9. GitHub reports success or failure.

### Workflow steps

| Step | Purpose |
|---|---|
| Checkout repository | Downloads repository code to runner |
| Set up Python | Configures Python 3.12 |
| Install application dependencies | Installs Flask and Redis |
| Install development dependencies | Installs Ruff and pytest |
| Run lint checks | Checks code quality |
| Run automated tests | Executes test cases |

## 9. Automated Flask Tests

Created file:

```text
tests/test_app.py
```

Three endpoints were tested:

| Endpoint | Test purpose |
|---|---|
| `/` | Checks home page response |
| `/about` | Checks about page response |
| `/health` | Checks health status JSON |

Run tests:

```bash
pytest -v
```

Expected result:

```text
3 passed
```

## 10. Troubleshooting and Fixes

### Python ModuleNotFoundError

Error:

```text
ModuleNotFoundError: No module named 'app'
```

Temporary fix:

```bash
PYTHONPATH=. pytest -v
```

Permanent fix: Configure `pytest.ini` with:

```ini
[pytest]
pythonpath = .
testpaths = tests
```

### Ruff Import Formatting Error

Error:

```text
I001 Import block is un-sorted or un-formatted
```

Fix:

```bash
ruff check app.py --fix
```

Verify:

```bash
ruff check app.py tests
```

### GitHub Actions Node.js Deprecation Warning

Older action versions produced a Node.js 20 deprecation warning.

Updated action versions:

```yaml
uses: actions/checkout@v7
uses: actions/setup-python@v7
```

**Important:** Keep GitHub Actions dependencies updated to avoid deprecated runtimes.

## 11. Important Commands

| Command | Purpose |
|---|---|
| `python -m venv .venv` | Create virtual environment |
| `source .venv/bin/activate` | Activate virtual environment |
| `pip install -r requirement.txt` | Install application dependencies |
| `pip install -r requirements-dev.txt` | Install development dependencies |
| `ruff check app.py tests` | Run lint checks |
| `ruff check app.py --fix` | Automatically fix supported lint issues |
| `pytest -v` | Run automated tests |
| `git status` | Check repository changes |
| `git diff --cached` | Review staged changes |
| `git push origin main` | Push changes to GitHub |

## 12. Key Learnings

- Triggers decide when workflows start.
- Runners execute workflow jobs.
- Jobs contain individual steps.
- Steps execute sequentially within a job.
- Independent jobs can run in parallel.
- `needs` controls job dependencies.
- Ruff checks Python code quality.
- Pytest verifies application behaviour.
- `pytest.ini` configures pytest.
- GitHub Actions automates linting and testing.
- CI detects problems before deployment.

**Remember:**

Trigger → Runner → Job → Steps → Dependencies → Lint → Tests → Result.
