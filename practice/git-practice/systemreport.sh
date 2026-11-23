
#!/bin/bash

echo "Branching  & pull request revision"

echo "Date/time: $(date '+%d-%m-%Y %H:%M:%S')"

echo "Username: $(whoami)"

echo "Hostname: $(hostname)"

echo "Current directory: $(pwd)"

echo ""
echo "Root Disk Usage:"
df -h /

echo "--------- System Health Checking ---------"

echo "Uptime:"
uptime

echo "Memory Usage:"
free -h
