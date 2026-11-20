# Day 18 – Git Basics and Version Control

**Date:** November 19, 2026

**GitHub upload date:** November 20, 2026

**Goal:** Understand Git basics, track changes, stage and commit files, synchronize work with GitHub, and maintain DevOps scripts using meaningful commits.

## 1. Introduction to Git

Git is a distributed version control system (VCS) used to track changes in files over time.

It helps us:

- Track changes to scripts and files.
- Maintain project history.
- Restore previous versions.
- Share work through GitHub.
- Manage and maintain DevOps projects.

Git is used to version-control scripts, source code, configuration files, documentation, and infrastructure code.

## 2. Git vs GitHub

| Git | GitHub |
|---|---|
| Version control tool | Online Git hosting platform |
| Tracks changes locally | Stores remote repositories |
| Manages commits and history | Supports sharing and collaboration |
| Works locally | Accessible over the internet |

Git tracks changes. GitHub hosts and shares Git repositories.

## 3. Git Repository

A repository is a directory tracked by Git.

Initialize a repository:

```bash
git init
```

This creates a hidden `.git` directory containing Git repository data and history infrastructure.

Check repository status:

```bash
git status
```

Important: `git init` is generally used once when creating a new repository. Existing repositories do not need to be initialized again.

## 4. Understanding the Git Workflow

Git uses three main local areas:

| Area | Purpose |
|---|---|
| Working directory | Create and modify files |
| Staging area | Select changes to include in the next commit |
| Local repository | Store committed snapshots and history |

Basic workflow:

Working Directory → Staging Area → Local Repository → Remote Repository

## 5. Git Add – Stage Changes

The `git add` command stages changes for the next commit.

Stage a specific file:

```bash
git add filename
```

Example:

```bash
git add backup.sh
```

Stage a directory:

```bash
git add notes/
```

Stage changes in the current directory and its subdirectories:

```bash
git add .
```

Important: `git add` does not create a commit. It selects changes for the next commit.

## 6. Git Commit – Save Changes

The `git commit` command records staged changes in the local repository history.

Syntax:

```bash
git commit -m "Commit message"
```

Example:

```bash
git commit -m "Add backup script"
```

Important:

- Only staged changes are included.
- Commits are saved locally.
- Commits create checkpoints in project history.
- Committing does not automatically upload changes to GitHub.

## 7. Meaningful Commit Messages

Commit messages describe the changes included in a commit.

Good examples:

```text
Add backup script with validation
Add cron logging scripts
Document Bash exit codes and redirection
Fix backup destination validation
```

Avoid vague messages:

```text
Update
Changes
Done
Work
```

Best practices:

- Describe what changed.
- Use clear action verbs such as Add, Fix, Update, and Document.
- Keep commits focused on meaningful changes.
- Avoid unnecessary or vague commit messages.

## 8. Git Push – Upload to GitHub

The `git push` command uploads local commits to a remote repository.

```bash
git push origin main
```

| Component | Meaning |
|---|---|
| `git push` | Upload local commits |
| `origin` | Remote repository name |
| `main` | Branch being pushed |

Check configured remotes:

```bash
git remote -v
```

Important: A commit is saved locally. `git push` uploads those commits to GitHub.

## 9. Git Pull – Get Remote Updates

The `git pull` command retrieves remote changes and integrates them into the current local branch.

```bash
git pull origin main
```

| Component | Meaning |
|---|---|
| `git pull` | Fetch and integrate remote updates |
| `origin` | Remote repository |
| `main` | Remote branch |

`git pull` is useful when changes have been made on GitHub or another machine and need to be brought into our local repository.

## 10. Useful Git Commands

| Command | Purpose |
|---|---|
| `git status` | Check repository status |
| `git add filename` | Stage a specific file |
| `git add .` | Stage changes in current directory and subdirectories |
| `git diff` | Review unstaged changes |
| `git diff --staged` | Review staged changes |
| `git commit -m "message"` | Save a commit |
| `git push origin main` | Upload commits to GitHub |
| `git pull origin main` | Fetch and integrate remote changes |
| `git remote -v` | Check remote repository URLs |
| `git log --oneline` | View compact commit history |

## 11. Key Learnings

- Git is a version control system used to track changes.
- GitHub hosts remote Git repositories.
- `git init` initializes a repository.
- `git add` stages changes.
- `git commit` saves staged changes locally.
- `git push` uploads local commits to GitHub.
- `git pull` retrieves and integrates remote updates.
- `git status` checks the repository state.
- Meaningful commit messages help maintain readable project history.
- DevOps scripts and notes should be maintained in an organized Git repository.
- Git is an essential foundation for DevOps automation and CI/CD workflows.
