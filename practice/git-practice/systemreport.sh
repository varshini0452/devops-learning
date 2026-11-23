
#!/bin/bash

echo "Branching  & pull request revision"

echo "Date/time: $(date '+%d-%m-%Y %H:%M:%S')"

echo "Username: $(whoami)"

echo "Hostname: $(hostname)"

echo "Current directory: $(pwd)"

echo ""
echo "Root Disk Usage:"
df -h /

<<<<<<< HEAD
echo "--------- System Health Check Section ---------"
=======
echo "--------- System Health Checking ---------"
>>>>>>> main

echo "Uptime:"
uptime

<<<<<<< HEAD
echo "Memory usage:"
=======
echo "Memory Usage:"
>>>>>>> main
free -h
