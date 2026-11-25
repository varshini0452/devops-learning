
#!/usr/bin/env bash

# Linux System Monitoring Toolkit

# Thresholds
MEM_WARNING=75
MEM_CRITICAL=90
DISK_WARNING=75
DISK_CRITICAL=90

echo "=================================="
echo "    SYSTEM MONITORING TOOLKIT"
echo "=================================="

# SYSTEM INFORMATION
echo ""
echo "System Information"
echo "------------------"

echo "Hostname: $(hostname)"
echo "Date: $(date)"
echo "Uptime: $(uptime -p)"

# CPU MONITORING
echo ""
echo "CPU Monitoring"
echo "--------------"

read -r load_1 load_5 load_15 _ < /proc/loadavg

cpu_cores=$(nproc)

echo "CPU Load Average (1 min): $load_1"
echo "CPU Load Average (5 min): $load_5"
echo "CPU Load Average (15 min): $load_15"
echo "CPU Cores: $cpu_cores"

if awk -v load="$load_1" -v cores="$cpu_cores" \
    'BEGIN {exit !(load > cores)}'
then
    echo "CPU Load Status: HIGH"
else
    echo "CPU Load Status: NORMAL"
fi

# MEMORY MONITORING
echo ""
echo "Memory Monitoring"
echo "-----------------"

read -r total used available memory_percent < <(
    awk '
    /MemTotal/ {total=$2}
    /MemAvailable/ {available=$2}
    END {
        used=total-available
        printf "%.2f %.2f %.2f %.0f\n",
        total/1024, used/1024, available/1024,
        (used/total)*100
    }
    ' /proc/meminfo
)

echo "Total Memory: $total MB"
echo "Used Memory: $used MB"
echo "Available Memory: $available MB"
echo "Memory Usage: $memory_percent%"

if (( memory_percent >= MEM_CRITICAL )); then
    echo "Memory Status: CRITICAL"
elif (( memory_percent >= MEM_WARNING )); then
    echo "Memory Status: WARNING"
else
    echo "Memory Status: NORMAL"
fi

# DISK MONITORING
echo ""
echo "Disk Monitoring"
echo "---------------"

df -h /

disk_percent=$(df -P / | awk 'NR==2 {
    gsub("%", "", $5)
    print $5
}')

echo ""

if (( disk_percent >= DISK_CRITICAL )); then
    echo "Disk Status: CRITICAL"
elif (( disk_percent >= DISK_WARNING )); then
    echo "Disk Status: WARNING"
else
    echo "Disk Status: NORMAL"
fi

# FINAL REPORT
echo ""
echo "=================================="
echo "       MONITORING COMPLETED"
echo "=================================="
