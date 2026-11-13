# Day 6 – Packages, Environment Variables, PATH and SSH Basics

**Date:** November 7, 2026

## Goal

Understand Linux package management, environment variables, the PATH variable and basic SSH concepts. Learn how to install and manage software, configure the shell environment and understand secure remote connections.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `sudo apt update` | Updates the package repository information |
| `sudo apt upgrade` | Upgrades installed packages |
| `sudo apt install package` | Installs a package |
| `sudo apt remove package` | Removes an installed package |
| `sudo apt purge package` | Removes a package and its system configuration files |
| `sudo apt autoremove` | Removes unused dependencies |
| `apt search package` | Searches for packages |
| `apt show package` | Displays package information |
| `dpkg -l` | Lists installed packages |
| `which command` | Shows the location of a command |
| `command -v command` | Identifies how a command is resolved by the shell |
| `printenv` | Displays environment variables |
| `echo $HOME` | Displays the home directory |
| `echo $USER` | Displays the current username |
| `echo $PATH` | Displays the PATH variable |
| `export NAME=value` | Creates or modifies an environment variable |
| `unset NAME` | Removes an environment variable |
| `source ~/.bashrc` | Reloads Bash configuration |
| `ssh username@server-ip` | Connects to a remote Linux machine |
| `ssh-keygen` | Generates an SSH key pair |
| `ssh-add -l` | Lists identities currently loaded in the SSH agent |
| `exit` | Closes the current shell or SSH session |

## 2. Practical Commands

### A. Package Management

Linux uses package managers to install, update and remove software.

Ubuntu uses APT (Advanced Package Tool).

**Update package information:**

```bash
sudo apt update
```

**Upgrade installed packages:**

```bash
sudo apt upgrade
```

**Install a package:**

```bash
sudo apt install tree
```

**Search for a package:**

```bash
apt search tree
```

**View package information:**

```bash
apt show tree
```

**Remove a package:**

```bash
sudo apt remove tree
```

**List installed packages:**

```bash
dpkg -l
```

**Check the location of a command:**

```bash
which git
which python3
```

### B. Environment Variables

Environment variables are named values that store information used by the shell and running programs.

Common environment variables:

| Variable | Meaning |
|---|---|
| `HOME` | Current user's home directory |
| `USER` | Current username |
| `SHELL` | Default shell |
| `PATH` | Directories searched for executable commands |
| `PWD` | Current working directory |
| `LANG` | Language and locale settings |
| `TMPDIR` | Temporary directory location, when configured |

**Display environment variables:**

```bash
printenv
```

**Display individual variables:**

```bash
echo $HOME
echo $USER
echo $SHELL
echo $PATH
```

**Create an environment variable:**

```bash
export COURSE="DevOps"
```

**Check its value:**

```bash
echo $COURSE
```

**Remove an environment variable:**

```bash
unset COURSE
```

### C. PATH Variable

PATH is an environment variable containing a list of directories where the shell searches for executable commands.

Directories are separated by colons (`:`).

**Display PATH:**

```bash
echo $PATH
```

**Check the location of commands:**

```bash
which git
which python3
```

**Temporarily add a directory to PATH:**

```bash
export PATH="$PATH:$HOME/my-scripts"
```

This change applies to the current shell session and its child processes.

To make a PATH change persistent, it can be added to the `~/.bashrc` file.

### D. Bash Configuration File

The `.bashrc` file contains shell configuration commands that run when an interactive Bash shell starts.

**Open the configuration file:**

```bash
nano ~/.bashrc
```

**Add an environment variable:**

```bash
export COURSE="DevOps"
```

**Reload the configuration:**

```bash
source ~/.bashrc
```

**Verify the variable:**

```bash
echo $COURSE
```

### E. SSH Basics

SSH (Secure Shell) is a protocol used to securely connect to and manage remote computers over a network.

**Basic SSH connection syntax:**

```bash
ssh username@server-ip
```

**Connect using a specific port:**

```bash
ssh -p 2222 username@server-ip
```

**Generate an SSH key pair:**

```bash
ssh-keygen -t ed25519
```

This creates:
- Private key: Used to authenticate securely. Never share it.
- Public key: Can be shared with a remote server.

**Check existing SSH files:**

```bash
ls -la ~/.ssh
```

**List SSH agent identities:**

```bash
ssh-add -l
```

**Test GitHub SSH authentication:**

```bash
ssh -T git@github.com
```

Since GitHub SSH authentication was already configured for this learning repository, there is no need to generate another key or overwrite the existing one.

**Close an SSH session:**

```bash
exit
```

## 3. Key Learnings

1. APT is Ubuntu's package management tool.
2. `apt update` refreshes package information; it does not upgrade installed packages.
3. `apt upgrade` upgrades installed packages.
4. `dpkg -l` displays installed package information.
5. Environment variables store information used by the shell and applications.
6. PATH tells the shell which directories to search when executing commands.
7. The `.bashrc` file stores interactive Bash configuration.
8. `export` makes a shell variable available to child processes.
9. SSH provides secure remote access to Linux machines.
10. SSH uses public and private key pairs for key-based authentication.
11. Private SSH keys must never be shared or uploaded to GitHub.

## 4. Important Differences

| Concept | Difference |
|---|---|
| `apt update` vs `apt upgrade` | Refreshes package information vs upgrades installed packages |
| `apt remove` vs `apt purge` | Removes software vs removes software and its system configuration files |
| Shell variable vs environment variable | Local to the shell vs inherited by child processes when exported |
| Temporary PATH vs persistent PATH | Current session vs configuration saved for future Bash sessions |
| Public key vs private key | Can be shared vs must remain secret |

## 5. Practical Applications in DevOps

- Package management is used to install tools such as Git, Python, Docker and Nginx.
- Environment variables are used to configure applications and deployment environments.
- PATH helps scripts and applications locate executable programs.
- SSH is used to access remote servers and manage cloud infrastructure.
- SSH key authentication is commonly used in GitHub and server administration.
