# Day 4 – Linux Users, Groups and Permissions

**Date:** 05/11/2026

**Goal:** Learn how Linux manages users and groups, control file and directory access using permissions, and practise changing ownership and permissions.

## 1. Linux Commands Learned Today

Today, I learned and practised commands used for managing users and groups, checking permissions, changing file ownership, and controlling access to files and directories.

| Command | Purpose |
|---|---|
| `whoami` | Displays the current username |
| `id` | Displays user ID, group ID, and group memberships |
| `groups` | Displays the groups a user belongs to |
| `useradd` | Creates a new user |
| `usermod` | Modifies an existing user account |
| `userdel` | Deletes a user account |
| `groupadd` | Creates a new group |
| `groupdel` | Deletes a group |
| `ls -l` | Displays file permissions, ownership, and other details |
| `chmod` | Changes file and directory permissions |
| `chown` | Changes file or directory ownership |
| `chgrp` | Changes the group ownership |
| `sudo` | Executes commands with elevated privileges |

## 2. Understanding Linux Permissions

Linux provides three types of permissions:

| Permission | Symbol | Numeric Value | Purpose |
|---|---|---:|---|
| Read | `r` | 4 | Allows reading file contents |
| Write | `w` | 2 | Allows modifying file contents |
| Execute | `x` | 1 | Allows executing a file |

Permissions are assigned to three categories:

- User (Owner): The owner of the file.
- Group: Users belonging to the file's group.
- Others: All other users.

### Numeric Permission Notation

Numeric permissions are calculated by adding permission values.

| Permission | Calculation | Value |
|---|---|---:|
| `rwx` | 4 + 2 + 1 | 7 |
| `rw-` | 4 + 2 | 6 |
| `r-x` | 4 + 1 | 5 |
| `r--` | 4 | 4 |
| `---` | 0 | 0 |

Example: `754`

- Owner: `rwx` (7)
- Group: `r-x` (5)
- Others: `r--` (4)

## 3. Practical Commands

### Checking users and groups

```bash
whoami
id
groups
```

### Managing users and groups

```bash
sudo groupadd devteam
sudo useradd -m labuser
sudo usermod -aG devteam labuser
id labuser
groups labuser
```

### Checking file permissions

```bash
ls -l test.txt
```

### Changing permissions using chmod

```bash
chmod 755 test.txt
chmod 644 test.txt
chmod u+x test.sh
chmod g+w test.txt
chmod o-r test.txt
```

### Changing ownership using chown

```bash
sudo chown labuser test.txt
sudo chown labuser:devteam test.txt
```

### Changing group ownership

```bash
sudo chgrp devteam test.txt
```

### Creating and testing shared directory access

```bash
mkdir shared
sudo chown "$USER":devteam shared
sudo chmod 770 shared

ls -ld shared

sudo -u labuser touch shared/test-from-labuser.txt
```

### Breaking and restoring permissions

```bash
sudo chmod 000 shared
sudo -u labuser ls shared

sudo chmod 770 shared
sudo -u labuser ls shared
```

## 4. Key Learnings

- Linux uses users and groups to manage access to files and directories.
- `r`, `w`, and `x` represent read, write, and execute permissions.
- Numeric permission values are calculated using 4, 2, and 1.
- `chmod` changes file and directory permissions.
- `chown` changes ownership.
- `chgrp` changes group ownership.
- `sudo` allows authorized users to execute commands with elevated privileges.
- Group permissions allow multiple users to access shared directories.
- Directory execute permission allows users to enter and traverse directories.
- Incorrect permissions can cause access-denied errors, which can be fixed by restoring the required permissions.
