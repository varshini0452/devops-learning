# Day 19 – Git Branching, Merging, Merge Conflicts and Git Ignore

**Date:** November 20, 2026

**Goal:** Understand Git branches, work on independent changes, merge branches, resolve merge conflicts, and ignore unnecessary files using `.gitignore`.

## 1. Introduction to Git Branches

A branch is an independent line of development in a Git repository.

Branches allow us to work on new features, fixes, or changes without directly modifying the main branch.

Branches are useful for:

- Developing new features independently.
- Fixing bugs without disturbing existing code.
- Testing changes before merging.
- Working on multiple tasks within the same repository.
- Collaborating with other developers.

The `main` branch is commonly used as the primary branch of a repository.

## 2. Creating and Switching Branches

Create a new branch:

```bash
git branch branchname
```

Switch to an existing branch:

```bash
git switch branchname
```

Create and switch to a new branch in one command:

```bash
git switch -c branchname
```

Example:

```bash
git switch -c feature-backup
```

This creates the `feature-backup` branch and switches to it.

Check the current branch:

```bash
git branch
```

The asterisk (`*`) indicates the currently active branch.

## 3. Working on Branches

Changes and commits made on a branch are recorded in that branch's history.

Example workflow:

```bash
git switch -c feature-backup
```

Make changes to files, then stage and commit:

```bash
git add backup.sh
git commit -m "Add backup feature"
```

Switch back to the main branch:

```bash
git switch main
```

The changes committed on `feature-backup` remain available on that branch.

Branches help isolate development work until it is ready to be integrated.

## 4. Git Merge – Integrating Branches

The `git merge` command integrates changes from another branch into the current branch.

Syntax:

```bash
git merge branchname
```

Example:

```bash
git switch main
git merge feature-backup
```

Here, the `feature-backup` branch is merged into `main`.

**Important:** The branch you are currently on receives the merged changes.

Check the current branch before merging:

```bash
git branch
```

## 5. Fast-Forward Merge

A fast-forward merge occurs when the current branch has not diverged from the branch being merged.

Git simply moves the current branch pointer forward to include the new commits.

Example:

```bash
git switch main
git merge deployment-feature
```

If `main` has no new commits since the feature branch was created, Git may perform a fast-forward merge.

Characteristics:

- No merge conflict is required.
- No separate merge commit is created in a typical fast-forward merge.
- The branch pointer advances to the latest commit of the merged branch.
- History remains linear.

## 6. Merge Conflicts

A merge conflict occurs when Git cannot automatically combine changes from different branches.

A common example is when two branches modify the same line of a file differently.

Git requires the developer to manually decide which content should remain.

Merge conflicts can occur when:

- Different branches modify the same line.
- Changes overlap in the same section of a file.
- Git cannot determine how to combine changes automatically.

## 7. Understanding Merge Conflict Markers

During a merge conflict, Git may insert conflict markers into the file.

Example:

```text
<<<<<<< HEAD
Environment: production
=======
Environment: staging
>>>>>>> conflict-retry
```

Meaning:

| Marker | Meaning |
|---|---|
| `<<<<<<< HEAD` | Beginning of the current branch's conflicting content |
| `=======` | Separates the two conflicting versions |
| `>>>>>>> branchname` | Ending of the incoming branch's conflicting content |

The developer must manually edit the file, choose the correct content, and remove all conflict markers.

Example resolved file:

```text
Environment: production
```

The resolved file must then be staged and committed.

```bash
git add filename
git commit -m "Resolve merge conflict"
```

**Important:** Git does not automatically decide which conflicting version is correct. The developer is responsible for resolving the conflict.

## 8. Merge Conflict Resolution Workflow

Typical workflow:

1. Switch to the branch that should receive the changes.
2. Merge the other branch.
3. Identify the conflicted files.
4. Open the conflicted files.
5. Review both versions.
6. Manually resolve the conflict.
7. Remove all conflict markers.
8. Stage the resolved files.
9. Commit the resolution.

Useful commands:

```bash
git status
```

Check which files have conflicts.

```bash
git diff
```

Review changes.

```bash
git add filename
```

Stage the resolved file.

```bash
git commit -m "Resolve merge conflict"
```

Complete the merge by committing the resolution.

## 9. Git Ignore – Ignoring Unnecessary Files

The `.gitignore` file tells Git which files or directories to ignore when they are untracked.

It is useful for ignoring:

- Log files.
- Temporary files.
- Build outputs.
- Cache directories.
- Local configuration files that should not be tracked.

Example `.gitignore`:

```gitignore
*.log
*.tmp
__pycache__/
.env
```

| Pattern | Purpose |
|---|---|
| `*.log` | Ignore files ending in `.log` |
| `*.tmp` | Ignore temporary files ending in `.tmp` |
| `__pycache__/` | Ignore Python cache directories |
| `.env` | Ignore environment configuration file |

## 10. Important `.gitignore` Rules

Git ignore rules apply to untracked files that match the specified patterns.

Example:

```gitignore
*.log
*.tmp
```

Files such as `debug.log` and `temporary.tmp` will be ignored if they are not already tracked.

**Important:** `.gitignore` does not automatically stop tracking files that have already been committed.

If a file is already tracked, adding it to `.gitignore` will not remove it from Git tracking.

Also, `.gitignore` is not a security mechanism. Sensitive information should never be committed to Git.

## 11. Useful Git Commands

| Command | Purpose |
|---|---|
| `git branch` | List local branches |
| `git branch branchname` | Create a branch |
| `git switch branchname` | Switch branches |
| `git switch -c branchname` | Create and switch to a branch |
| `git merge branchname` | Merge another branch into the current branch |
| `git status` | Check repository status |
| `git diff` | Review unstaged changes |
| `git add filename` | Stage a file |
| `git commit -m "message"` | Save staged changes |
| `git log --oneline --graph --all` | View commit history and branch structure |
| `git check-ignore -v filename` | Check which ignore rule matches a file |
| `git status --short --ignored` | View short status including ignored files |

## 12. Key Learnings

- Branches allow independent development.
- `git switch -c` creates and switches to a new branch.
- `git switch` changes the active branch.
- `git merge` integrates another branch into the current branch.
- Fast-forward merges move the branch pointer forward when histories allow it.
- Merge conflicts occur when Git cannot automatically combine changes.
- Conflicts must be manually resolved before completing the merge.
- `.gitignore` prevents matching untracked files from being added unintentionally.
- `.gitignore` does not remove already-tracked files from Git.
- Commit messages should clearly describe the changes made.
- Branching and merging are essential for collaborative development and feature management.

