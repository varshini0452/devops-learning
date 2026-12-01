# Linux System Monitoring Toolkit

A Linux monitoring project built using Bash and Python. It checks system resources, service status and application log errors.

## Features

### 1. Bash Monitoring
- CPU load average using `/proc/loadavg`
- CPU core count using `nproc`
- Memory usage using `/proc/meminfo`
- Root disk usage using `df`
- Warning and critical thresholds

### 2. Python Resource Monitoring
- CPU utilization using `psutil`
- Memory utilization using `psutil`
- Disk utilization using `psutil`

### 3. Combined Monitoring Report
- CPU, memory and disk status
- Linux systemd service status
- ERROR entry count from the sample log
- Overall health status

### Requirements
- Linux environment
- Python 3
- psutil

Install the Python dependency:

```bash
python3 -m pip install psutil
```

### Run the tools

```bash
bash projects/linux-system-monitoring-toolkit/system_monitor.sh

python3 projects/linux-system-monitoring-toolkit/resource_check.py

python3 projects/linux-system-monitoring-toolkit/monitoring_report.py

python3 projects/linux-log-analyzer/log_analyzer.py projects/linux-log-analyzer/sample.log
```

### Project Structure

```text
linux-system-monitoring-toolkit/
├── system_monitor.sh
├── resource_check.py
├── monitoring_report.py
└── README.md
```

### Concepts Practiced
- Linux `/proc` filesystem
- CPU load average versus CPU utilization
- Memory and disk monitoring
- Bash scripting and conditional statements
- Python functions and exception handling
- Python modules and psutil
- Linux systemd service management
- Log parsing and report generation

### Limitations
- The combined report checks the first available service among SSH and cron service names.
- Log analysis assumes the log level is the first word in each line.
- Resource thresholds are basic examples and should be adjusted for production environments.
- Service checks require systemd.
