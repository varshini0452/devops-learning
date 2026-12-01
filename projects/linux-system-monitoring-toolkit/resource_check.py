#!/usr/bin/env python3

import psutil


def check_cpu():
    usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {usage}%")


def check_memory():
    memory = psutil.virtual_memory()
    print(f"Memory Usage: {memory.percent}%")


def check_disk():
    disk = psutil.disk_usage("/")
    print(f"Disk Usage: {disk.percent}%")


def main():
    print("===== SYSTEM RESOURCE REPORT =====")

    check_cpu()
    check_memory()
    check_disk()


if __name__ == "__main__":
    main()
