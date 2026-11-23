
#!/bin/bash

echo "Branching  & pull request revision"

echo "Date/time: $(date '+%d-%m-%Y %H:%M:%S')"

echo "Username: $(whoami)"

echo "Hostname: $(hostname)"

echo "Current directory: $(pwd)"

echo ""
echo "Root Disk Usage:"
df -h /

echo "--------- System Health Check Section ---------"

echo "Uptime:"
uptime

echo "Memory usage:"
free -h
