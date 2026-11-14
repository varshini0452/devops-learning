# Day 11 – Linux SSH, SSH Key Authentication and SCP

**Date:** November 12, 2026
**GitHub upload date:** November 14, 2026 

## Goal

Understand how SSH provides secure remote access, configure key-based authentication, use SSH client configuration, and transfer files securely using SCP.

## 1. Linux Commands Learned Today

| Command | Purpose |
|---|---|
| `ssh -V` | Check SSH client version |
| `sudo service ssh status` | Check SSH server service status |
| `sudo service ssh start` | Start SSH service |
| `sudo ss -tlnp` | Check listening TCP ports |
| `ssh user@host` | Connect to a remote machine |
| `ssh-keygen -t ed25519` | Generate an SSH key pair |
| `ssh-copy-id` | Install a public key on a remote account |
| `chmod 600` | Restrict file access to owner read/write |
| `scp` | Copy files securely between machines |
| `scp -r` | Copy directories recursively |
| `ssh -i` | Specify an identity/private-key file |
| `cat` | Display file contents |
| `diff` | Compare two files |

## 2. Understanding SSH

SSH stands for Secure Shell. It is a network protocol used to securely access and manage remote computers.

**Default SSH port:** TCP 22

Example:

```bash
ssh varshini@localhost
```

Here:
- `ssh` starts the SSH client.
- `varshini` is the remote username.
- `localhost` identifies the machine being connected to.

### SSH server and client

- SSH client: Initiates the connection.
- SSH server: Accepts connections and authenticates users.
- SSH normally uses TCP port 22.

Check the SSH server:

```bash
sudo service ssh status
```

Check listening ports:

```bash
sudo ss -tlnp | grep ':22'
```

## 3. SSH Key-Based Authentication

SSH supports authentication using a public/private key pair.

### Public and private keys

| File | Purpose |
|---|---|
| `id_ed25519_lab` | Private key; stays on the client |
| `id_ed25519_lab.pub` | Public key; can be installed on the server |
| `authorized_keys` | Stores public keys permitted to log in |
| `known_hosts` | Stores identities of previously encountered servers |

**Important:** Never share or upload your private key.

### Generate an Ed25519 key pair

A separate lab key was created without overwriting the existing GitHub SSH key.

```bash
ssh-keygen -t ed25519 -C "varshini-localhost-lab" -f ~/.ssh/id_ed25519_lab
```

This creates:

```text
~/.ssh/id_ed25519_lab
~/.ssh/id_ed25519_lab.pub
```

### Set private-key permissions

```bash
chmod 600 ~/.ssh/id_ed25519_lab
```

Permission `600` means:
- Owner: read and write
- Group: no permissions
- Others: no permissions

### Install the public key

```bash
ssh-copy-id -i ~/.ssh/id_ed25519_lab.pub varshini@localhost
```

This installs the public key in the remote account's `authorized_keys` file.

### Test key-based authentication

```bash
ssh -i ~/.ssh/id_ed25519_lab varshini@localhost
```

If authentication succeeds without asking for the account password, the key-based login is working.

## 4. SSH Configuration File

The SSH client configuration file is:

```text
~/.ssh/config
```

It allows reusable host aliases and connection settings.

Example configuration:

```sshconfig
Host local-lab
    HostName localhost
    User varshini
    IdentityFile ~/.ssh/id_ed25519_lab
    IdentitiesOnly yes
```

Explanation:

| Directive | Purpose |
|---|---|
| `Host` | Defines a shortcut/alias |
| `HostName` | Actual hostname or IP address |
| `User` | Remote username |
| `IdentityFile` | Private key to use |
| `IdentitiesOnly` | Restricts authentication to configured identities |

Set secure permissions:

```bash
chmod 600 ~/.ssh/config
```

Now connect using the shorter command:

```bash
ssh local-lab
```

The SSH client reads the matching configuration entry and applies its settings.

**Important distinction:** `~/.ssh/config` is client-side configuration. It is not the same as the server's `authorized_keys` file.

## 5. Understanding SCP

SCP stands for Secure Copy Protocol. It transfers files securely using SSH.

### Basic syntax

```text
scp SOURCE DESTINATION
```

This is a command pattern, not a command to execute literally. Replace SOURCE and DESTINATION with actual file paths.

### Upload: Local to remote

```bash
scp scp-test.txt local-lab:/tmp/scp-test.txt
```

The file travels from your local machine to the remote machine.

### Download: Remote to local

```bash
scp local-lab:/tmp/scp-test.txt scp-downloaded.txt
```

The file travels from the remote machine to your local machine.

### Copy an entire directory

```bash
scp -r website/ local-lab:/tmp/
```

The `-r` option enables recursive copying of directories and their contents.

### Important SCP rule

The first path is always the source. The second path is always the destination.

| Command pattern | Direction |
|---|---|
| `scp file.txt server:/tmp/` | Local to remote |
| `scp server:/tmp/file.txt .` | Remote to local |

## 6. Practical Work Completed

### Task 1: Inspect SSH installation

```bash
ssh -V
ls -la ~/.ssh
command -v sshd
```

Verified that OpenSSH was installed and inspected existing SSH files.

### Task 2: Check SSH server

```bash
sudo service ssh status
sudo ss -tlnp | grep ':22'
```

Verified that the SSH server was running and listening on TCP port 22.

### Task 3: Test password-based login

```bash
ssh varshini@localhost
```

Successfully connected to the local SSH server using the Ubuntu account password.

### Task 4: Generate a separate lab key

```bash
ssh-keygen -t ed25519 -C "varshini-localhost-lab" -f ~/.ssh/id_ed25519_lab
```

Created a separate key pair without modifying the existing GitHub key.

### Task 5: Configure key-based login

```bash
ssh-copy-id -i ~/.ssh/id_ed25519_lab.pub varshini@localhost
```

Installed the public key and successfully tested authentication:

```bash
ssh -i ~/.ssh/id_ed25519_lab varshini@localhost
```

### Task 6: Configure an SSH alias

Created `~/.ssh/config` with the `local-lab` alias.

```bash
chmod 600 ~/.ssh/config
ssh local-lab
```

Successfully connected using the alias.

### Task 7: Transfer a file using SCP

Created a test file:

```bash
echo "My first SCP file transfer" > scp-test.txt
```

Uploaded it:

```bash
scp scp-test.txt local-lab:/tmp/scp-test.txt
```

Verified the remote file:

```bash
ssh local-lab 'cat /tmp/scp-test.txt'
```

Downloaded it:

```bash
scp local-lab:/tmp/scp-test.txt scp-downloaded.txt
```

Compared both files:

```bash
diff scp-test.txt scp-downloaded.txt
```

No output from `diff` indicated that both files were identical.

## 7. Important SSH File Differences

| File | Location | Function |
|---|---|---|
| `id_ed25519_lab` | Client | Private authentication key |
| `id_ed25519_lab.pub` | Client | Public key |
| `authorized_keys` | Server account | Permitted client public keys |
| `known_hosts` | Client | Previously encountered server identities |
| `config` | Client | Connection aliases and settings |

Remember:

- Private key = proves the client's identity.
- `authorized_keys` = controls which public keys can log in.
- `known_hosts` = helps verify the server's identity.
- `config` = simplifies client connection commands.

## 8. Key Learnings

1. SSH provides secure remote access over TCP.
2. Public/private key authentication avoids repeatedly entering an account password.
3. Private keys must remain secret and have restrictive permissions.
4. `ssh-copy-id` installs a public key on the remote account.
5. SSH aliases simplify repeated connections.
6. SCP uses SSH to transfer files securely.
7. SCP direction depends on the order of source and destination.
8. The `-r` option is used to copy directories recursively.
9. `known_hosts` and `authorized_keys` serve different security purposes.

