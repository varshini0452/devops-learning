# Day 12 – Linux System Monitoring and Log Analysis

**Date:** November 13, 2026

**GitHub upload date:** November 15, 2026

**Goal:** Learn how to monitor disk usage, memory, CPU, system performance, and Linux logs. Understand how to identify resource bottlenecks and investigate errors using monitoring commands.

## 1. Linux System Monitoring

System monitoring helps identify performance issues, resource exhaustion, and failures.

The main resources to monitor are:

- Disk space
- Memory usage
- CPU usage
- System processes
- Disk and I/O activity
- System logs

## 2. Disk Usage Monitoring

### Check filesystem disk usage

```bash
df -h
```

Displays filesystem disk usage in human-readable units.

```bash
df -h /
```

Checks disk usage for the root filesystem.

```bash
df -T
```

Displays filesystem types.

```bash
df -i
```

Displays inode usage.

**Important:** A filesystem can run out of inodes even when free disk space remains.

### Check directory and file usage

```bash
du -sh *
```

Displays the total size of items in the current directory.

```bash
du -sh /var/log
```

Checks the total size of the log directory.

```bash
du -sh ~/devops-learning
```

Checks the size of the DevOps learning repository.

```bash
du -h --max-depth=1 /var
```

Displays the sizes of directories directly under `/var`.

### Difference between `df` and `du`

| Command | Purpose |
|---|---|
| `df` | Shows filesystem-level disk usage |
| `du` | Shows file and directory-level disk usage |

Use `df` to identify a filesystem with low free space. Use `du` to investigate which directories are consuming space.

## 3. Memory Monitoring

### Check memory usage

```bash
free -h
```

Displays memory in human-readable units.

```bash
free -m
```

Displays memory in megabytes.

```bash
free -h -s 2
```

Refreshes memory information every 2 seconds.

### Important memory columns

| Column | Meaning |
|---|---|
| total | Total available physical memory |
| used | Memory currently used |
| free | Completely unused memory |
| shared | Memory used mainly by shared memory |
| buff/cache | Memory used by buffers and cache |
| available | Estimated memory available for new applications without swapping |

**Important:** Linux uses otherwise-unused memory for caching. High `buff/cache` does not automatically indicate a memory problem.

The `available` column is generally more useful than `free` when evaluating whether the system has enough memory.

## 4. CPU and Process Monitoring

### Open the interactive process monitor

```bash
top
```

Displays running processes and system resource usage.

Useful keyboard shortcuts inside `top`:

| Key | Purpose |
|---|---|
| `q` | Quit |
| `P` | Sort by CPU usage |
| `M` | Sort by memory usage |
| `1` | Show individual CPU core usage |
| `k` | Send a signal to a process |

**Caution:** The `k` option can terminate processes. Identify the correct process before using it.

Use `top` to identify processes consuming excessive CPU or memory.

## 5. System Performance Monitoring with vmstat

### Run vmstat

```bash
vmstat 2 5
```

Displays system performance statistics every 2 seconds, for 5 reports.

### Understanding vmstat output

#### A. Procs

| Column | Meaning |
|---|---|
| r | Processes running or waiting for CPU time |
| b | Processes blocked, usually waiting for I/O |

A consistently high `r` value may indicate CPU contention. A high `b` value may indicate processes waiting for I/O.

#### B. Memory

| Column | Meaning |
|---|---|
| swpd | Amount of virtual memory used |
| free | Completely unused memory |
| buff | Memory used for buffers |
| cache | Memory used for filesystem cache |

#### C. Swap

| Column | Meaning |
|---|---|
| si | Memory swapped in from disk |
| so | Memory swapped out to disk |

Repeatedly high swap activity can indicate memory pressure.

#### D. I/O

| Column | Meaning |
|---|---|
| bi | Blocks received from a block device |
| bo | Blocks sent to a block device |

High I/O activity may indicate heavy disk operations. Interpret it alongside other metrics.

#### E. System

| Column | Meaning |
|---|---|
| in | Interrupts per second |
| cs | Context switches per second |

#### F. CPU

| Column | Meaning |
|---|---|
| us | CPU time spent running user processes |
| sy | CPU time spent running system/kernel processes |
| id | CPU idle time |
| wa | CPU time waiting for I/O |
| st | CPU time stolen by the hypervisor |

### Important vmstat observations

- High `r` over repeated samples can indicate CPU contention.
- High `b` with high `wa` can suggest I/O delays.
- Repeated high `si` and `so` can suggest memory pressure.
- High `id` generally means the CPU is mostly idle, not overloaded.
- High `wa` suggests the CPU is spending time waiting for I/O.

**Important:** The first `vmstat` report generally represents averages since system boot. Later reports represent the specified sampling interval.

Do not diagnose a problem from one number alone. Compare multiple reports and correlate CPU, memory, swap, and I/O metrics.

## 6. Linux Log Files

Linux stores system and application events in log files.

The main log directory is:

```bash
/var/log
```

### Important log files and directories

| Log | Purpose |
|---|---|
| `/var/log/syslog` | General system messages on systems using syslog |
| `/var/log/auth.log` | Authentication and authorization events on Ubuntu |
| `/var/log/kern.log` | Kernel-related messages, when configured |
| `/var/log/dpkg.log` | Package installation and removal activity |
| `/var/log/apt/` | APT package manager logs |
| `/var/log/nginx/` | Nginx access and error logs, if installed and configured |

Not every log file exists in every Linux environment. WSL installations may have fewer logs than a full Linux server.

## 7. Reading Log Files

### Display a complete log file

```bash
cat /var/log/dpkg.log
```

Displays the contents of the package management log.

### Read a log page by page

```bash
less /var/log/dpkg.log
```

Useful for large log files.

Press `q` to exit.

### Display the last 20 lines

```bash
tail -n 20 /var/log/dpkg.log
```

### Monitor new log entries

```bash
tail -f /var/log/dpkg.log
```

Displays new log entries as they are written.

Press `Ctrl + C` to stop monitoring.

## 8. Searching Logs with grep

### Search for errors

```bash
grep -i "error" /var/log/dpkg.log
```

Searches for the word `error`, ignoring case.

### Search for multiple terms

```bash
grep -iE "error|failed|critical" /var/log/syslog
```

Searches for any of the specified terms.

### Search for warnings

```bash
grep -i "warning" /var/log/dpkg.log
```

### Search for package status changes

```bash
grep "status" /var/log/dpkg.log
```

Useful for examining package state transitions.

**Important:** Finding no `error` matches does not prove the system is error-free. Errors may be recorded in another log, use different wording, or not be logged at all.

## 9. Understanding dpkg Log Entries

The `dpkg.log` file records package management activity.

Common states include:

| State | Meaning |
|---|---|
| unpacked | Package files have been extracted, but configuration may not be complete |
| half-configured | Package configuration did not complete successfully |
| half-installed | Package installation was interrupted or did not complete |
| installed | Package installation and configuration completed |

### Investigating incomplete package states

If you find `half-configured` or `half-installed`:

1. Inspect surrounding log entries and timestamps.
2. Check the package's current state using the package manager.
3. Look for dependency or configuration errors in relevant system logs.
4. Determine whether the issue is still present before attempting a repair.

A historical incomplete state does not automatically mean the package is currently broken.

## 10. Practical Monitoring Commands

| Command | Purpose |
|---|---|
| `df -h` | Check filesystem disk usage |
| `df -i` | Check inode usage |
| `du -sh *` | Check directory sizes |
| `free -h` | Check memory usage |
| `top` | Monitor processes and CPU |
| `vmstat 2 5` | Monitor system performance |
| `cat` | Display file contents |
| `less` | Read large files |
| `tail -n 20` | Display recent log entries |
| `tail -f` | Monitor live log updates |
| `grep -i` | Search logs without case sensitivity |

## 11. Practical Applications in DevOps

System monitoring and log analysis are important in DevOps because they help identify problems before they cause service failures.

Examples:

- **Disk full:** Use `df -h` to identify the affected filesystem and `du` to find large directories.
- **Inode exhaustion:** Use `df -i` to identify inode usage.
- **Memory pressure:** Use `free -h` and `vmstat` to investigate memory and swap activity.
- **High CPU usage:** Use `top` to identify processes consuming CPU.
- **Slow application:** Correlate CPU, memory, I/O wait, and application logs.
- **Service failure:** Inspect relevant system and application logs.
- **Package installation failure:** Investigate `dpkg.log` and related package errors.

## 12. Key Learnings

1. `df` monitors filesystem usage, while `du` identifies directory-level usage.
2. `df -i` helps detect inode exhaustion.
3. Linux uses available memory for buffers and caching.
4. The `available` memory value is more useful than `free` alone.
5. `top` helps identify CPU- and memory-intensive processes.
6. `vmstat` provides information about processes, memory, swap, I/O, and CPU.
7. The first `vmstat` report generally represents averages since boot.
8. `/var/log` contains important system and application logs.
9. `grep` helps search logs for errors, warnings, and other events.
10. Log entries must be interpreted in context rather than treated as isolated proof of a current problem.

