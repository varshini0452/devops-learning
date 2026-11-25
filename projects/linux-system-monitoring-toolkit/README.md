# Linux System Monitoring Toolkit

## 📌 About the Project

The Linux System Monitoring Toolkit is a beginner-friendly Bash script that helps monitor the basic health of a Linux system.

It displays system information and checks CPU load, memory usage, and disk space. It also identifies whether memory and disk usage are within normal limits or have reached warning or critical levels.

I built this project as part of my DevOps learning journey to practice Linux commands, Bash scripting, and system monitoring.

## 🚀 Features

- Displays hostname, current date, and system uptime
- Monitors CPU load average (1, 5, and 15 minutes)
- Displays the number of available CPU cores
- Checks memory usage and available memory
- Monitors disk space on the root filesystem
- Displays NORMAL, WARNING, or CRITICAL status for memory and disk usage
- Identifies high CPU load based on CPU core count
- Generates a simple monitoring report in the terminal

## 🛠️ Technologies Used

- Linux
- Bash Scripting
- AWK
- Linux `/proc` filesystem
- Git & GitHub

## 📂 Project Structure

```text
linux-system-monitoring-toolkit/
├── system_monitor.sh
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/varshini0452/devops-learning.git
```

### 2. Navigate to the project directory

```bash
cd devops-learning/projects/linux-system-monitoring-toolkit
```

### 3. Give execution permission

```bash
chmod +x system_monitor.sh
```

### 4. Run the script

```bash
./system_monitor.sh
```

## 📊 Monitoring Thresholds

| Resource | Warning | Critical |
|----------|---------|----------|
| Memory Usage | 75% | 90% |
| Disk Usage | 75% | 90% |

CPU load is compared against the number of available CPU cores to identify high system load.

## 📷 Sample Output

```text
==================================
    SYSTEM MONITORING TOOLKIT
==================================

System Information
------------------
Hostname: linux-system
Date: Wed Nov 25 12:00:00 IST 2026
Uptime: up 2 hours

CPU Monitoring
--------------
CPU Load Average (1 min): 0.10
CPU Load Average (5 min): 0.08
CPU Load Average (15 min): 0.05
CPU Cores: 4
CPU Load Status: NORMAL

Memory Monitoring
-----------------
Total Memory: 7600 MB
Used Memory: 720 MB
Available Memory: 6880 MB
Memory Usage: 9%
Memory Status: NORMAL

Disk Monitoring
---------------
Filesystem      Size  Used Avail Use% Mounted
/dev/sdd       1007G   20G  937G   3% /

Disk Status: NORMAL

==================================
       MONITORING COMPLETED
==================================
```

*Note: The output values will vary depending on the system where the script is executed.*

## 📚 What I Learned

While building this project, I practiced:

- Writing and executing Bash scripts
- Using Linux commands such as `hostname`, `date`, `uptime`, `df`, and `nproc`
- Reading system information from `/proc`
- Using AWK to extract and calculate system information
- Working with variables, conditions, and command substitution in Bash
- Setting warning and critical thresholds
- Using Git to track project changes

## 🔮 Future Improvements

- Add real CPU utilization percentage
- Add color-coded output for alerts
- Monitor multiple disk partitions
- Add logging to a file
- Add continuous monitoring mode
- Send alerts when critical thresholds are reached

## 👩‍💻 Author

Built as part of my Linux and DevOps learning journey.
