# Git Practice Notes: Merge Conflicts, Pull Requests & Combined Workflow

## 1. Git Merge Conflict Simulation

### Objective
Understand how merge conflicts happen and how to resolve them manually.

### Step 1: Create a file on `main`

Make sure you are on the `main` branch.

```bash
git switch main
```

Create a file (example: `app.conf`) and add some content:

```text
APP_NAME=MonitoringTool
PORT=8080
ENV=development
```

Save the file, then stage and commit it:

```bash
git add app.conf
git commit -m "Add initial application configuration"
```

### Step 2: Create a new branch

Create and switch to a new branch:

```bash
git switch -c feature/change-port
```

### Step 3: Modify the same line on the feature branch

Open `app.conf` and change the `PORT` line:

```text
PORT=9090
```

Stage and commit the changes:

```bash
git add app.conf
git commit -m "Change port on feature branch"
```

### Step 4: Switch back to `main`

```bash
git switch main
```

Open the same file and change the same `PORT` line differently:

```text
PORT=5000
```

Stage and commit:

```bash
git add app.conf
git commit -m "Change port on main"
```

Now both branches have changed the same line in different ways.

### Step 5: Merge `main` into the feature branch

Switch back to the feature branch:

```bash
git switch feature/change-port
```

Merge `main` into the feature branch:

```bash
git merge main
```

Git should report a merge conflict because both branches changed the same line differently.

### Step 6: Inspect the conflict

Open the conflicted file:

```bash
cat app.conf
```

The conflict may look like this:

```text
<<<<<<< HEAD
PORT=9090
=======
PORT=5000
>>>>>>> main
```

- `<<<<<<< HEAD` — content from your current branch (feature branch)
- `=======` — separator between the two versions
- `>>>>>>> main` — content coming from the `main` branch

### Step 7: Resolve the conflict manually

Open the file in an editor and decide what the final content should be.

Example:

```text
APP_NAME=MonitoringTool
PORT=9090
ENV=development
```

Remove all conflict markers and ensure the file contains the correct final version.

### Step 8: Stage and commit the resolution

```bash
git diff
git add app.conf
git status
git commit -m "Resolve merge conflict in app.conf"
git status
```

### Step 9: Verify the merge

```bash
git status
git log --oneline --graph --decorate -5
git show --stat HEAD
```

The working tree should be clean, and the commit graph should show the merge.

---

## 2. Pull Request Simulation

### Objective
Practice creating a feature branch, pushing it to GitHub, creating a Pull Request, merging it, and syncing your local repository.

### Step 1: Sync `main`

```bash
git switch main
git pull origin main
git status
```

Make sure you are on `main` and your working tree is clean.

### Step 2: Create a feature branch

```bash
git switch -c feature/my-feature
```

Replace `my-feature` with your actual feature name.

### Step 3: Make changes

Open the required file and add your changes.

If it is a shell script, test it:

```bash
./filename.sh
```

### Step 4: Review, stage, and commit

Review your changes:

```bash
git diff
```

Stage the intended file:

```bash
git add filename.sh
```

Commit your changes:

```bash
git commit -m "Add new feature"
```

### Step 5: Push the feature branch to GitHub

```bash
git push -u origin feature/my-feature
```

- `git push` uploads your committed changes.
- `-u` sets the upstream branch so future pushes can use just `git push`.

### Step 6: Create a Pull Request on GitHub

1. Open your GitHub repository.
2. Go to the **Pull Requests** tab.
3. Click **New Pull Request**.
4. Select:
   - **Base:** `main`
   - **Compare:** `feature/my-feature`
5. Review the changes.
6. Add a title and description.
7. Click **Create Pull Request**.

A Pull Request (PR) asks to merge your feature branch into the target branch. It is a review process, not a Git command.

### Step 7: Handle review feedback (if requested)

If a reviewer requests changes:

1. Stay on your feature branch.
2. Modify the file based on the feedback.
3. Test the changes.
4. Review with `git diff`.
5. Stage and commit.

```bash
git add filename.sh
git commit -m "Address pull request review feedback"
git push
```

The existing PR updates automatically when you push additional commits to the same branch.

### Step 8: Merge the Pull Request

On GitHub:

1. Review the final changes.
2. Click **Merge Pull Request** (or the available merge option).
3. Confirm the merge.
4. Verify that the PR is marked as merged.

### Step 9: Sync local `main`

After the PR is merged on GitHub:

```bash
git switch main
git pull origin main
```

Test the merged version:

```bash
./filename.sh
```

Verify:

```bash
git status
git log --oneline --graph --decorate -5
```

### Step 10: Delete the completed feature branch

After confirming that the PR was merged and local `main` is up to date:

```bash
git branch -d feature/my-feature
```

If GitHub has not automatically deleted the remote feature branch, you can delete it:

```bash
git push origin --delete feature/my-feature
```

---

## 3. Combined Git Simulation

### Objective

Practice the complete real-world workflow:

- Branching
- Feature development
- Commits
- Pushing
- Simulating a teammate's change
- Merge conflict resolution
- Pull Request
- Review updates
- Merging
- Syncing `main`
- Branch cleanup

### Step 1: Make sure `main` is synced and clean

```bash
git switch main
git pull origin main
git status
```

Make sure there are no uncommitted changes.

### Step 2: Create and switch to a feature branch

```bash
git switch -c feature/system-health-check
```

### Step 3: Make your feature changes

Open your script (example: `systemreport.sh`).

Add a System Health Check section that displays:

- System uptime
- Memory usage

Also, modify an existing heading in the disk-usage section.

**Important:** Modify the same heading that we will later modify independently on `main`. This is necessary to create a conflict.

### Step 4: Test, review, and commit

Test the script:

```bash
./systemreport.sh
```

Review:

```bash
git diff
```

Stage and commit:

```bash
git add systemreport.sh
git commit -m "Add system health check"
```

### Step 5: Push the feature branch

```bash
git push -u origin feature/system-health-check
```

### Step 6: Simulate a teammate making changes on `main`

Switch to `main`:

```bash
git switch main
```

Modify the **same disk-usage heading** that you changed on the feature branch, but change it to different wording.

For example:

- Feature branch: `Disk Usage and Health`
- Main branch: `Filesystem Usage`

Stage and commit the change:

```bash
git add systemreport.sh
git commit -m "Update disk usage heading"
```

Push the `main` branch:

```bash
git push origin main
```

Now `main` and your feature branch have different changes to the same line.

### Step 7: Merge `main` into your feature branch

Switch back to the feature branch:

```bash
git switch feature/system-health-check
```

Merge `main` into your feature branch:

```bash
git merge main
```

A merge conflict should occur because both branches modified the same heading differently.

### Step 8: Resolve the merge conflict

Open the conflicted file:

```bash
cat systemreport.sh
```

Locate the conflict markers.

Open the file and resolve the conflicting section manually. Choose wording that makes sense and preserve your System Health Check section.

Make sure:

- All conflict markers are removed.
- The correct disk-usage heading remains.
- Your System Health Check section is preserved.
- The script syntax and output are correct.

### Step 9: Stage and commit the resolution

```bash
git diff
git add systemreport.sh
git status
git commit -m "Resolve conflict with main"
```

### Step 10: Test and push the updated feature branch

```bash
./systemreport.sh
git status
git log --oneline --graph --decorate -5
git push
```

### Step 11: Create the Pull Request

On GitHub:

1. Open your repository.
2. Click **Pull Requests**.
3. Click **New Pull Request**.
4. Select:
   - **Base:** `main`
   - **Compare:** `feature/system-health-check`
5. Review the changes.
6. Create the PR.

### Step 12: Review and merge

Review the changes in the PR.

If changes are requested:

- Modify the feature branch.
- Test the script.
- Commit the changes.
- Push again.

The PR will update automatically.

Once approved (or after your self-review in this practice exercise), merge the PR on GitHub.

### Step 13: Sync local `main`

After the PR is merged:

```bash
git switch main
git pull origin main
```

Test the final version:

```bash
./systemreport.sh
```

Verify the repository:

```bash
git status
git log --oneline --graph --decorate -5
```

### Step 14: Clean up the feature branch

Delete the local branch:

```bash
git branch -d feature/system-health-check
```

If the remote branch still exists:

```bash
git push origin --delete feature/system-health-check
```

---

## 4. Important Git Commands — Quick Reference

| Command | Purpose |
|---|---|
| `git status` | Check current branch and working-tree status |
| `git branch` | List local branches |
| `git switch main` | Switch to main |
| `git switch -c branch-name` | Create and switch to a new branch |
| `git pull origin main` | Fetch and integrate remote main |
| `git diff` | Review unstaged changes |
| `git add filename` | Stage a specific file |
| `git commit -m "message"` | Commit staged changes |
| `git push -u origin branch-name` | Push branch and set upstream |
| `git push` | Push subsequent commits |
| `git merge main` | Merge main into the current branch |
| `git log --oneline --graph --decorate -5` | Inspect recent commit history |
| `git show --stat HEAD` | Inspect the latest commit's summary |
| `git branch -d branch-name` | Delete a merged local branch |
| `git push origin --delete branch-name` | Delete a remote branch |

---

## 5. Remember These Rules

1. **Do not work directly on `main` for feature development.** Create a feature branch.
2. **Commit your changes before merging.**
3. **A merge conflict happens when Git cannot automatically reconcile overlapping changes.** It is not simply because two branches modified the same file.
4. **To practice a conflict reliably, change the same line differently in both branches.**
5. **Resolve the conflict by editing the file manually.** Remove the conflict markers.
6. **After resolving a conflict, stage and commit the resolution.**
7. **A push is not a Pull Request.** Push uploads your branch; a PR asks to merge it.
8. **After a PR merge, sync local `main` with `git pull origin main`.**
9. **Delete branches only after the merge is confirmed.**
10. **Use `git status` frequently.** It tells you which branch you're on and whether your changes are staged, unstaged, untracked, or committed.

### Basic workflow to remember

```text
main
  |
  | Create feature branch
  v
feature branch
  |
  | Make changes -> Test -> Commit -> Push
  v
GitHub Pull Request
  |
  | Review -> Merge
  v
main
  |
  | Pull latest changes locally
  v
Local main synced -> Delete feature branch
```
