
#!/usr/bin/env python3

"""
Combined Linux Monitoring Report
Checks CPU, memory, disk, a systemd service and log errors.
"""

import subprocess
from pathlib import Path

import psutil


MEM_WARNING = 75
MEM_CRITICAL = 90
DISK_WARNING = 75
DISK_CRITICAL = 90
CPU_WARNING = 80

LOG_FILE = (
    Path(__file__).resolve().parents[1]
    / "linux-log-analyzer"
    / "sample.log"
)


def get_status(value, warning, critical):
    if value >= critical:
        return "CRITICAL"
    if value >= warning:
        return "WARNING"
    return "NORMAL"


def check_service():
    # Find the first installed service from this list.
    for service in ("ssh", "sshd", "cron", "crond"):
        result = subprocess.run(
            [
                "systemctl", "show", service,
                "--property=LoadState", "--value"
            ],
            capture_output=True,
            text=True
        )

        if result.stdout.strip() == "loaded":
            active = subprocess.run(
                ["systemctl", "is-active", service],
                capture_output=True,
                text=True
            )
            return service, active.stdout.strip()

    return "No supported service found", "unknown"


def count_log_errors(filename):
    counts = {}

    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.split()

                if parts:
                    level = parts[0].upper()
                    counts[level] = counts.get(level, 0) + 1

        return counts.get("ERROR", 0)

    except (FileNotFoundError, PermissionError) as error:
        print(f"Log file problem: {error}")
        return None


def main():
    print("\n========== LINUX MONITORING REPORT ==========\n")

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    cpu_status = get_status(cpu, CPU_WARNING, 95)
    memory_status = get_status(
        memory, MEM_WARNING, MEM_CRITICAL
    )
    disk_status = get_status(
        disk, DISK_WARNING, DISK_CRITICAL
    )

    print("RESOURCE MONITORING")
    print("-------------------")
    print(f"CPU Usage: {cpu}% - {cpu_status}")
    print(f"Memory Usage: {memory}% - {memory_status}")
    print(f"Disk Usage: {disk}% - {disk_status}")

    service, service_status = check_service()

    print("\nSERVICE MONITORING")
    print("------------------")
    print(f"Service: {service}")
    print(f"Service Status: {service_status}")

    errors = count_log_errors(LOG_FILE)

    print("\nLOG MONITORING")
    print("--------------")

    if errors is None:
        print("Error count: unavailable")
    else:
        print(f"ERROR entries: {errors}")

    issues = (
        cpu_status != "NORMAL"
        or memory_status != "NORMAL"
        or disk_status != "NORMAL"
        or service_status != "active"
        or errors is None
        or (errors is not None and errors > 0)
    )

    print("\nOVERALL STATUS")
    print("--------------")
    print("WARNING: Issues detected" if issues else "HEALTHY")

    print("\n=============================================\n")


if __name__ == "__main__":
    main()
