# Day 43 – CI/CD Concepts & GitHub Actions

**Date:** 14 December 2026

**GitHub Upload Date:** 23 December 2026

## 1. What is CI/CD?

CI/CD is a software development practice that automates code integration, testing and delivery.

### Continuous Integration (CI)

Developers frequently push code changes to a shared repository.

Automated workflows can:
- Build the application.
- Run tests.
- Identify errors early.

**Remember:** CI = Frequently integrate code and automatically validate it.

### Continuous Delivery (CD)

Code changes are automatically built and tested, making them ready for release.

Production deployment usually requires manual approval.

**Remember:** Continuous Delivery = Always ready to deploy.

### Continuous Deployment (CD)

Every change that passes the required checks is automatically deployed to production.

**Remember:** Continuous Deployment = Automatically deploy successful changes.

## 2. What is GitHub Actions?

GitHub Actions is a CI/CD automation platform integrated with GitHub.

It can automatically:
- Run workflows when code is pushed.
- Execute tests.
- Build applications.
- Deploy applications.

Workflow files are stored in:

```text
.github/workflows/
```

## 3. GitHub Actions Workflow Structure

Important YAML keywords:

| Keyword | Purpose |
|---|---|
| `name` | Workflow name |
| `on` | Event that triggers the workflow |
| `push` | Runs when code is pushed |
| `workflow_dispatch` | Allows manual execution |
| `jobs` | Defines jobs in a workflow |
| `runs-on` | Specifies the runner |
| `steps` | Defines individual tasks |
| `run` | Executes shell commands |
| `uses` | Uses an existing GitHub Action |

## 4. What is a Runner?

A runner is the machine that executes a GitHub Actions workflow.

Example:

```yaml
runs-on: ubuntu-latest
```

This tells GitHub Actions to run the job on a GitHub-hosted Ubuntu runner.

## 5. Hello World Workflow – Practical

File location:

```text
.github/workflows/hello-world.yml
```

Workflow:

```yaml
name: Hello World CI

on:
  push:
    branches:
      - main
  workflow_dispatch:

jobs:
  hello:
    runs-on: ubuntu-latest

    steps:
      - name: Print greeting
        run: echo "Hello, DevOps!"

      - name: Show current date
        run: date

      - name: Show runner information
        run: uname -a
```

### Workflow execution

1. Push changes to the `main` branch.
2. GitHub detects the push event.
3. GitHub starts the workflow.
4. An Ubuntu runner executes the job.
5. Each step runs in sequence.
6. Results appear under the GitHub Actions tab.

## 6. Important Commands

| Command | Purpose |
|---|---|
| `git status` | Check repository changes |
| `git add` | Stage files |
| `git commit` | Save changes locally |
| `git push origin main` | Push changes to GitHub |

## 7. Key Learnings

- CI automatically validates code changes.
- Continuous Delivery keeps code ready for deployment.
- Continuous Deployment automatically releases qualifying changes.
- GitHub Actions automates workflows.
- Workflow files use YAML.
- Workflows are stored in `.github/workflows/`.
- Runners execute workflow jobs.
- Jobs contain steps.
- `run` executes shell commands.
- `workflow_dispatch` enables manual workflow execution.

**Remember:** Git push → Workflow trigger → Runner → Job → Steps → Result.

