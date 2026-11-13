# Day 5 – Linux Processes, Services and Nginx

**Date:** November 6, 2026

## Goal
To understand Linux process management, manage background services using systemctl, view system logs using journalctl, and install and manage the Nginx web server.

## 1. Linux Commands Learned Today

| Command | Description |
|---|---|
| `ps` | Displays running processes |
| `ps aux` | Displays all running processes with detailed information |
| `ps -ef` | Displays processes in full-format listing |
| `top` | Monitors running processes and system resource usage in real time |
| `kill` | Sends a signal to terminate or control a process |
| `kill -9` | Forcefully terminates a process |
| `systemctl` | Manages systemd services |
| `systemctl status` | Checks the status of a service |
| `systemctl start` | Starts a service |
| `systemctl stop` | Stops a service |
| `systemctl restart` | Restarts a service |
| `systemctl enable` | Enables a service to start automatically at boot |
| `systemctl disable` | Disables automatic startup of a service |
| `journalctl` | Displays system logs |
| `journalctl -n 20` | Displays the latest 20 log entries |
| `journalctl -u` | Displays logs for a specific service |
| `journalctl -f` | Follows logs in real time |
| `curl` | Sends HTTP requests and displays server responses |
| `tail` | Displays the last lines of a file |
| `tail -f` | Follows a file and displays new entries |

## 2. Practical Commands

### A. Viewing Running Processes

```bash
ps
ps aux
ps -ef
```

To search for a specific process:

```bash
ps aux | grep nginx
```

To view the first 10 processes:

```bash
ps aux | head -10
```

Important process information:

- PID – Process ID
- USER – Process owner
- %CPU – CPU usage
- %MEM – Memory usage
- COMMAND – Command being executed

### B. Monitoring Processes Using top

```bash
top
```

Useful keyboard shortcuts:

- `q` – Quit
- `P` – Sort by CPU usage
- `M` – Sort by memory usage

### C. Creating and Terminating a Process

Start a background process:

```bash
sleep 300 &
```

Find its PID:

```bash
ps aux | grep '[s]leep 300'
```

Terminate the process using its PID:

```bash
kill PID
```

Forcefully terminate a process if necessary:

```bash
kill -9 PID
```

**Note:** `kill` sends SIGTERM by default, allowing a process to terminate gracefully. `kill -9` sends SIGKILL and forces termination.

### D. Managing Services Using systemctl

Check service status:

```bash
sudo systemctl status nginx
```

Start a service:

```bash
sudo systemctl start nginx
```

Stop a service:

```bash
sudo systemctl stop nginx
```

Restart a service:

```bash
sudo systemctl restart nginx
```

Enable automatic startup:

```bash
sudo systemctl enable nginx
```

Disable automatic startup:

```bash
sudo systemctl disable nginx
```

### E. Viewing System Logs Using journalctl

Display system logs:

```bash
journalctl
```

Display the latest 20 entries:

```bash
journalctl -n 20
```

View logs for Nginx:

```bash
sudo journalctl -u nginx
```

Follow Nginx logs in real time:

```bash
sudo journalctl -u nginx -f
```

Press `Ctrl + C` to stop following logs.

### F. Installing and Managing Nginx

Update package information:

```bash
sudo apt update
```

Install Nginx:

```bash
sudo apt install nginx -y
```

Check Nginx status:

```bash
sudo systemctl status nginx
```

Stop Nginx:

```bash
sudo systemctl stop nginx
```

Start Nginx:

```bash
sudo systemctl start nginx
```

Restart Nginx:

```bash
sudo systemctl restart nginx
```

### G. Testing Nginx

Send an HTTP request to the local web server:

```bash
curl http://localhost
```

Nginx should return the default welcome page HTML if it is running correctly with its default configuration.

The welcome page can also be accessed through a browser using:

```text
http://localhost
```

### H. Reading Nginx Logs

Nginx log directory:

```text
/var/log/nginx/
```

View access logs:

```bash
sudo tail -n 20 /var/log/nginx/access.log
```

View error logs:

```bash
sudo tail -n 20 /var/log/nginx/error.log
```

Follow access logs in real time:

```bash
sudo tail -f /var/log/nginx/access.log
```

Generate a request from another terminal:

```bash
curl http://localhost
```

The request should appear in the access log.

## 3. Key Learnings

1. A process is a running instance of a program and every process has a unique Process ID (PID).
2. `ps` displays running processes, while `top` monitors them in real time.
3. The `kill` command sends signals to processes to control or terminate them.
4. Services are background programs managed by the operating system.
5. `systemctl` is used to start, stop, restart, enable, disable, and check services.
6. `journalctl` helps inspect system and service logs.
7. Nginx is a web server that handles HTTP requests and serves web content.
8. Nginx access logs record incoming requests, while error logs record server-related errors.
9. `curl` can be used to test whether a local web server is responding.
