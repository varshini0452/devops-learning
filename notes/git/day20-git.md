# Day 20 – GitHub Workflow, Pull Requests and README

**Date:** November 21, 2026

**Goal:** Understand the GitHub collaboration workflow, create and review Pull Requests, maintain a README, resolve PR conflicts, and complete the merge workflow.

## 1. Git and GitHub Workflow

Git is a version control system used to track changes in files. GitHub hosts Git repositories and provides collaboration features.

Typical workflow:

1. Clone the repository.
2. Create a feature branch.
3. Make changes.
4. Stage and commit changes.
5. Push the branch to GitHub.
6. Create a Pull Request (PR).
7. Review changes.
8. Merge the PR.

## 2. Pull Request (PR)

A Pull Request is a request to integrate changes from one branch into another branch on GitHub.

PRs are used for:

- Reviewing code before merging.
- Discussing proposed changes.
- Identifying bugs and improvements.
- Running CI checks.
- Maintaining a record of changes.

Important: Pull Requests are a GitHub collaboration feature, not a Git command.

## 3. Base Branch and Compare Branch

When creating a PR:

- **Base branch:** The destination branch where changes should be merged.
- **Compare branch:** The source branch containing the proposed changes.

Example:

- Base: `main`
- Compare: `docs/add-learning-resources`

This PR proposes merging changes from `docs/add-learning-resources` into `main`.

## 4. Creating a Pull Request

Typical workflow:

```bash
git switch -c feature-branch
```

Make changes, then:

```bash
git add filename
git commit -m "Add feature"
git push -u origin feature-branch
```

On GitHub:

1. Open the repository.
2. Click **Pull requests** → **New pull request**.
3. Select the base and compare branches.
4. Enter a PR title and description.
5. Review the changes.
6. Create the PR.

## 5. Pull Request Review

Important PR sections:

- **Conversation:** Discussion, description, and review activity.
- **Commits:** Commits included in the PR.
- **Files changed:** Shows the proposed file changes.

Reviewing changes before merging helps identify mistakes, unnecessary changes, and issues.

## 6. README and Markdown

A README file explains the purpose, structure, setup, usage, and progress of a repository.

Common Markdown syntax:

| Syntax | Purpose |
|---|---|
| `# Heading` | Main heading |
| `## Heading` | Section heading |
| `- Item` | Bullet list |
| `**text**` | Bold text |
| `` `code` `` | Inline code |
| `[text](URL)` | Link |
| ` ``` ` | Code block |

A learning repository README can include:

- Learning roadmap
- Repository structure
- Current progress
- Upcoming topics
- Projects
- Learning goals

## 7. Merge Conflicts in Pull Requests

A PR can have merge conflicts when the source branch and base branch contain changes Git cannot automatically combine.

GitHub may display:

**This branch has conflicts that must be resolved.**

Conflicts can be resolved locally by merging the latest base branch into the feature branch.

## 8. Resolving a PR Conflict Locally

Switch to the feature branch:

```bash
git switch feature-branch
```

Fetch the latest remote changes:

```bash
git fetch origin
```

Merge the latest main into the feature branch:

```bash
git merge origin/main
```

If a conflict occurs:

1. Identify the conflicted files using `git status`.
2. Open the files.
3. Review both versions.
4. Combine or select the correct content.
5. Remove all conflict markers.
6. Save the file.

Then stage, commit, and push:

```bash
git add filename
git commit -m "Resolve merge conflict"
git push
```

The PR updates automatically after pushing.

**Important:** Merging `main` into the feature branch resolves conflicts in the PR branch. It does not merge the feature branch into `main`.

## 9. Merging a Pull Request

After reviewing the PR and confirming it is ready:

1. Check the PR for conflicts and review changes.
2. Click **Merge pull request**.
3. Confirm the merge on GitHub.

Common merge methods:

- **Merge commit:** Combines changes and creates a merge commit.
- **Squash merge:** Combines PR commits into one commit.
- **Rebase merge:** Replays commits onto the base branch.

## 10. Syncing Local Main After a PR

After the PR is merged on GitHub:

```bash
git switch main
git pull origin main
git status
```

This updates the local `main` branch with the merged changes.

Expected clean state:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## 11. Branch Cleanup

After a PR is merged, the feature branch can be deleted.

Delete a local branch:

```bash
git branch -d branchname
```

Delete a remote branch:

```bash
git push origin --delete branchname
```

Keep `main` as the main working branch after completing the PR.

## 12. Key Learnings

- Git tracks changes; GitHub provides hosting and collaboration features.
- A Pull Request proposes changes from a compare branch into a base branch.
- PRs enable reviews, discussions, checks, and controlled integration.
- README files document repositories using Markdown.
- PR conflicts can be resolved locally by merging the latest base branch into the feature branch.
- After resolving conflicts, changes must be committed and pushed.
- Merging a PR on GitHub integrates the feature branch into the base branch.
- Local `main` must be updated after the PR merge using `git pull`.
- Merged feature branches can be deleted.
- A clean working tree confirms there are no pending local changes.

