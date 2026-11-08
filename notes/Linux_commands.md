# Linux Command Cheat Sheet

**Purpose:** Quick reference for commonly used Linux commands during DevOps learning and practical work.

---

## 1. Navigation and Directory Commands

| Command | Purpose | Example |
|---|---|---|
| `pwd` | Display current directory | `pwd` |
| `ls` | List files and directories | `ls` |
| `ls -l` | Detailed file listing | `ls -l` |
| `ls -a` | Show hidden files | `ls -a` |
| `ls -lh` | Human-readable file sizes | `ls -lh` |
| `cd directory` | Change directory | `cd Documents` |
| `cd ..` | Move to parent directory | `cd ..` |
| `cd ~` | Move to home directory | `cd ~` |
| `cd -` | Return to previous directory | `cd -` |
| `mkdir name` | Create directory | `mkdir projects` |
| `mkdir -p a/b` | Create nested directories | `mkdir -p project/src` |

## 2. File Management Commands

| Command | Purpose | Example |
|---|---|---|
| `touch file` | Create an empty file | `touch test.txt` |
| `cp source destination` | Copy a file | `cp a.txt b.txt` |
| `cp -r source destination` | Copy a directory recursively | `cp -r project backup` |
| `mv source destination` | Move or rename a file | `mv old.txt new.txt` |
| `rm file` | Delete a file | `rm test.txt` |
| `rm -r directory` | Delete a directory recursively | `rm -r old-folder` |
| `rmdir directory` | Remove an empty directory | `rmdir empty-folder` |
| `file filename` | Identify file type | `file test.txt` |
| `stat filename` | Display file metadata | `stat test.txt` |

**Note:** Be careful with `rm -r` and especially `rm -rf`. Deleted files may not be recoverable.

## 3. File Viewing Commands

| Command | Purpose | Example |
|---|---|---|
| `cat file` | Display file contents | `cat notes.txt` |
| `less file` | View a file page by page | `less notes.txt` |
| `head file` | Display first 10 lines | `head file.txt` |
| `head -n 5 file` | Display first 5 lines | `head -n 5 file.txt` |
| `tail file` | Display last 10 lines | `tail file.txt` |
| `tail -n 20 file` | Display last 20 lines | `tail -n 20 file.txt` |
| `tail -f file` | Follow file updates live | `tail -f app.log` |
| `wc -l file` | Count lines | `wc -l file.txt` |

## 4. Searching Commands

| Command | Purpose | Example |
|---|---|---|
| `find path -name name` | Find files by name | `find . -name "*.txt"` |
| `grep "text" file` | Search for text | `grep "error" app.log` |
| `grep -i "text" file` | Case-insensitive search | `grep -i "error" app.log` |
| `grep -n "text" file` | Display matching line numbers | `grep -n "error" app.log` |
| `grep -r "text" directory` | Search recursively | `grep -r "TODO" .` |
| `which command` | Find executable location | `which python3` |
| `command -v command` | Check command resolution | `command -v git` |

## 5. Pipes and Redirection

| Operator / Command | Purpose | Example |
|---|---|---|
| `\|` | Send output to another command | `ls \| grep ".txt"` |
| `>` | Redirect output and overwrite file | `echo "Hello" > file.txt` |
| `>>` | Append output to file | `echo "New line" >> file.txt` |
| `<` | Use a file as command input | `sort < names.txt` |
| `2>` | Redirect standard error | `command 2> error.log` |
| `2>&1` | Redirect standard error to standard output | `command > output.log 2>&1` |
| `tee` | Display output and write to a file | `ls \| tee files.txt` |

**Remember:**
- `>` overwrites existing content.
- `>>` appends content.
- A pipe (`|`) connects the output of one command to the input of another.

## 6. User and Group Management

| Command | Purpose | Example |
|---|---|---|
| `whoami` | Display current username | `whoami` |
| `id` | Display user and group IDs | `id` |
| `who` | Show logged-in users | `who` |
| `groups` | Display current user's groups | `groups` |
| `sudo command` | Execute command with elevated privileges | `sudo apt update` |
| `sudo useradd username` | Create a user | `sudo useradd labuser` |
| `sudo usermod -aG group user` | Add user to a supplementary group | `sudo usermod -aG devteam labuser` |
| `sudo groupadd group` | Create a group | `sudo groupadd devteam` |
| `getent group group` | Display group information | `getent group devteam` |

## 7. File Permissions and Ownership

Linux permissions:

| Permission | Symbol | Numeric value |
|---|---|---:|
| Read | `r` | 4 |
| Write | `w` | 2 |
| Execute | `x` | 1 |

| Command | Purpose | Example |
|---|---|---|
| `ls -l` | View file permissions | `ls -l file.txt` |
| `chmod 755 file` | Set numeric permissions | `chmod 755 script.sh` |
| `chmod 644 file` | Set read/write permissions | `chmod 644 file.txt` |
| `chmod +x file` | Add execute permission | `chmod +x script.sh` |
| `chmod u+x file` | Add execute permission for owner | `chmod u+x script.sh` |
| `chmod o-w file` | Remove write permission from others | `chmod o-w file.txt` |
| `chown user file` | Change file owner | `sudo chown user file.txt` |
| `chown user:group file` | Change owner and group | `sudo chown user:devteam file.txt` |
| `chgrp group file` | Change file group | `sudo chgrp devteam file.txt` |

**Permission example:**

`chmod 754 file.txt`

- Owner: `7 = rwx`
- Group: `5 = r-x`
- Others: `4 = r--`

**Note:** Directory permissions behave differently from file permissions. Execute (`x`) on a directory allows traversal through it.

## 8. Process Management

| Command | Purpose | Example |
|---|---|---|
| `ps` | Display processes | `ps` |
| `ps aux` | Display detailed process information | `ps aux` |
| `ps -ef` | Display all processes | `ps -ef` |
| `top` | Monitor processes in real time | `top` |
| `pgrep name` | Find process IDs by name | `pgrep nginx` |
| `kill PID` | Send termination signal to process | `kill 1234` |
| `kill -9 PID` | Forcefully terminate a process | `kill -9 1234` |
| `jobs` | Display background jobs | `jobs` |
| `command &` | Run a command in background | `sleep 300 &` |
| `bg` | Resume a suspended job in background | `bg` |
| `fg` | Bring a background job to foreground | `fg` |

**Note:** Prefer normal termination with `kill PID`. Use `kill -9` only when necessary.

## 9. Service Management

| Command | Purpose | Example |
|---|---|---|
| `systemctl status service` | Check service status | `systemctl status nginx` |
| `systemctl start service` | Start a service | `sudo systemctl start nginx` |
| `systemctl stop service` | Stop a service | `sudo systemctl stop nginx` |
| `systemctl restart service` | Restart a service | `sudo systemctl restart nginx` |
| `systemctl enable service` | Enable service at boot | `sudo systemctl enable nginx` |
| `systemctl disable service` | Disable automatic startup | `sudo systemctl disable nginx` |
| `journalctl -u service` | View service logs | `journalctl -u nginx` |
| `journalctl -f` | Follow system journal live | `journalctl -f` |

On systems without systemd, service management may use:

```bash
sudo service nginx status
sudo service nginx start
sudo service nginx stop
sudo service nginx restart
```

**Note:** WSL environments may not have systemd enabled. Check whether systemd is PID 1 before relying on `systemctl`.

## 10. Package Management (Ubuntu / APT)

| Command | Purpose | Example |
|---|---|---|
| `sudo apt update` | Refresh package information | `sudo apt update` |
| `sudo apt upgrade` | Upgrade installed packages | `sudo apt upgrade` |
| `sudo apt install package` | Install a package | `sudo apt install tree` |
| `sudo apt remove package` | Remove a package | `sudo apt remove tree` |
| `sudo apt purge package` | Remove package and system configuration | `sudo apt purge tree` |
| `sudo apt autoremove` | Remove unused dependencies | `sudo apt autoremove` |
| `apt search package` | Search for a package | `apt search nginx` |
| `apt show package` | Display package information | `apt show nginx` |
| `dpkg -l` | List installed packages | `dpkg -l` |
| `dpkg -s package` | Display installed package status | `dpkg -s tree` |

## 11. Environment Variables

| Command | Purpose | Example |
|---|---|---|
| `printenv` | Display environment variables | `printenv` |
| `echo $HOME` | Display home directory | `echo $HOME` |
| `echo $USER` | Display username | `echo $USER` |
| `echo $SHELL` | Display shell | `echo $SHELL` |
| `echo $PWD` | Display current directory | `echo $PWD` |
| `export NAME=value` | Create/export environment variable | `export COURSE="DevOps"` |
| `unset NAME` | Remove shell variable | `unset COURSE` |
| `source ~/.bashrc` | Reload Bash configuration | `source ~/.bashrc` |
| `env` | Display environment | `env` |

**Important environment variables:**

| Variable | Meaning |
|---|---|
| `HOME` | User's home directory |
| `USER` | Current username |
| `SHELL` | Default shell |
| `PATH` | Executable search directories |
| `PWD` | Current working directory |
| `LANG` | Locale settings |
| `TMPDIR` | Temporary directory, if configured |

## 12. PATH Management

PATH contains directories searched by the shell to locate executable commands.

| Command | Purpose | Example |
|---|---|---|
| `echo $PATH` | Display PATH | `echo $PATH` |
| `which git` | Locate Git executable | `which git` |
| `which python3` | Locate Python executable | `which python3` |
| `export PATH="$PATH:/new/path"` | Temporarily add directory | `export PATH="$PATH:$HOME/my-scripts"` |
| `nano ~/.bashrc` | Edit Bash configuration | `nano ~/.bashrc` |
| `source ~/.bashrc` | Reload configuration | `source ~/.bashrc` |

**Note:** Add only trusted directories to PATH, especially directories that contain executable files.

## 13. SSH Commands

| Command | Purpose | Example |
|---|---|---|
| `ssh user@host` | Connect to remote server | `ssh ubuntu@192.168.1.10` |
| `ssh -p port user@host` | Connect using custom port | `ssh -p 2222 ubuntu@server` |
| `ssh-keygen -t ed25519` | Generate SSH key pair | `ssh-keygen -t ed25519` |
| `ssh-add -l` | List loaded SSH identities | `ssh-add -l` |
| `ls -la ~/.ssh` | Inspect SSH directory | `ls -la ~/.ssh` |
| `ssh -T git@github.com` | Test GitHub SSH authentication | `ssh -T git@github.com` |
| `exit` | Close remote session | `exit` |

**SSH security:**
- Public key can be shared with remote systems.
- Private key must remain secret.
- Never upload private keys to GitHub.
- Never overwrite an existing SSH key without checking it first.

## 14. Networking Basics

| Command | Purpose | Example |
|---|---|---|
| `ip addr` | Display network interfaces and IP addresses | `ip addr` |
| `ip route` | Display routing table | `ip route` |
| `ping host` | Test network reachability | `ping google.com` |
| `curl URL` | Make an HTTP request | `curl http://localhost` |
| `wget URL` | Download a file | `wget https://example.com/file.txt` |
| `ss -tuln` | Display listening TCP/UDP sockets | `ss -tuln` |
| `hostname` | Display system hostname | `hostname` |
| `getent hosts hostname` | Resolve a hostname | `getent hosts google.com` |

## 15. Git Commands

| Command | Purpose | Example |
|---|---|---|
| `git init` | Initialize repository | `git init` |
| `git clone URL` | Clone a repository | `git clone URL` |
| `git status` | Check working tree status | `git status` |
| `git add file` | Stage a file | `git add notes.md` |
| `git add .` | Stage changes in current directory | `git add .` |
| `git commit -m "message"` | Commit staged changes | `git commit -m "Add Linux notes"` |
| `git push` | Push commits to remote | `git push` |
| `git pull` | Fetch and integrate remote changes | `git pull` |
| `git log --oneline` | Display compact commit history | `git log --oneline` |
| `git diff` | View unstaged changes | `git diff` |
| `git branch` | List local branches | `git branch` |
| `git remote -v` | Display remote repositories | `git remote -v` |

## 16. Important Linux Concepts to Remember

1. Linux is case-sensitive.
2. `/` represents the root directory.
3. `~` represents the current user's home directory.
4. `.` represents the current directory.
5. `..` represents the parent directory.
6. Hidden files usually begin with a dot (`.`).
7. `sudo` executes commands with elevated privileges.
8. Linux permissions control access to files and directories.
9. A process is a running program; a service is typically a background process managed by the system.
10. PATH tells the shell where to search for executable commands.
11. SSH provides secure remote access.
12. Never expose passwords, access tokens or private SSH keys.

---

