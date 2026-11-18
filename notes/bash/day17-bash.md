# Day 17 – Bash Scripting: Exit Codes, Cron Jobs and Best Practices

**Date:** 18/11/2026

**Goal:** Understand command exit codes, schedule automated tasks using cron, write execution logs, and follow Bash scripting best practices.

## 1. Exit Codes in Bash

An exit code is a number returned by a command or script after execution. It indicates whether the operation succeeded or failed.

The special variable `$?` stores the exit status of the most recently executed command.

| Exit Code | Meaning |
|---|---|
| `0` | Success |
| Non-zero | Failure or an error condition |

Example:

```bash
mkdir test_directory

echo $?
```

If the directory is created successfully, the exit code is `0`.

If the command fails, it generally returns a non-zero exit code.

**Important points:**
- `$?` stores the previous command's exit status.
- Check `$?` immediately after the command you want to verify.
- `exit 0` indicates successful script completion.
- `exit 1` indicates failure.
- Non-zero exit codes can have different meanings depending on the command.

A better way to check command success:

```bash
if mkdir test_directory; then
    echo "Directory created successfully"
else
    echo "Directory creation failed"
fi
```

## 2. Cron Jobs

Cron is a Linux utility used to schedule commands or scripts to run automatically at specific times.

It is useful for:
- Automated backups
- Log generation
- System maintenance
- Scheduled scripts

### Important cron commands

| Command | Purpose |
|---|---|
| `crontab -e` | Edit the current user's cron jobs |
| `crontab -l` | List scheduled cron jobs |
| `crontab -r` | Remove all cron jobs for the current user |
| `sudo service cron status` | Check cron service status |
| `sudo service cron start` | Start the cron service |

**Warning:** `crontab -r` removes all cron jobs for the current user.

### Cron syntax

A cron schedule contains five time fields:

```text
* * * * * command
| | | | |
| | | | └── Day of week
| | | └──── Month
| | └────── Day of month
| └──────── Hour
└────────── Minute
```

Examples:

| Schedule | Meaning |
|---|---|
| `* * * * *` | Every minute |
| `*/5 * * * *` | Every 5 minutes |
| `0 * * * *` | Every hour |
| `0 9 * * *` | Every day at 9:00 AM |
| `0 0 * * *` | Every day at midnight |

## 3. Logging in Bash

Logging means saving information about script execution into a file.

Logs help us understand:
- Whether a script executed successfully
- When a script executed
- Whether errors occurred
- What happened during scheduled jobs

### Redirection operators

| Operator | Purpose |
|---|---|
| `>` | Writes output and overwrites existing content |
| `>>` | Appends output to a file |
| `2>` | Redirects error output |
| `&>` | Redirects both standard output and error output |

Example:

```bash
echo "Backup completed" >> backup.log
```

This appends the message to `backup.log` without deleting existing entries.

## 4. Cron Logging Practice

### Script: cron1_log.sh

```bash
#!/bin/bash

LOG_FILE="$HOME/cron1.log"

echo "$(date '+%d-%m-%Y %H:%M:%S') - Successfully executed Cron1 job" >> "$LOG_FILE"
```

### Explanation

- `#!/bin/bash` specifies the Bash interpreter.
- `$HOME` represents the user's home directory.
- `LOG_FILE` stores the path of the log file.
- `date` generates the current date and time.
- `>>` appends the timestamped message to the log file.

### Make the script executable

```bash
chmod +x cron1_log.sh
```

### Run the script manually

```bash
./cron1_log.sh
```

### Check the log

```bash
cat ~/cron1.log
```

### Schedule the script using cron

Example schedule:

```text
* * * * * /home/varshini/devops-learning/practice/bash-practice/cron1_log.sh
```

This executes the script every minute.

Check the installed schedule:

```bash
crontab -l
```

Check the generated log:

```bash
cat ~/cron1.log
```

**Important:** Cron runs independently of your terminal, but in WSL the Linux environment and cron service must be running for scheduled jobs to execute.

## 5. Bash Scripting Best Practices

1. **Use meaningful variable names**

   Example: `BACKUP_DIR` is clearer than `a`.

2. **Quote variables**

   Example:

   ```bash
   mkdir -p "$BACKUP_DIR"
   ```

   Quoting helps handle directory names containing spaces.

3. **Validate inputs**

   Check that required arguments are provided and that source directories exist.

4. **Handle errors**

   Check whether important commands succeed before continuing.

5. **Use comments**

   Comments explain the purpose of important sections of a script.

6. **Use logging**

   Save execution details and errors for troubleshooting.

7. **Use a shebang**

   ```bash
   #!/bin/bash
   ```

8. **Use strict mode thoughtfully**

   ```bash
   set -euo pipefail
   ```

   These options can help detect errors, unset variables, and pipeline failures. However, they should be understood before being added to every script.

## 6. Important Commands Learned Today

| Command | Purpose |
|---|---|
| `echo $?` | Displays the previous command's exit status |
| `exit 0` | Exits successfully |
| `exit 1` | Exits with a failure status |
| `crontab -e` | Edits cron jobs |
| `crontab -l` | Lists cron jobs |
| `chmod +x filename.sh` | Makes a script executable |
| `date` | Displays date and time |
| `cat filename` | Displays file contents |
| `>>` | Appends output to a file |
| `2>` | Redirects error output |

## 7. Important Learnings

- Exit codes help identify command success or failure.
- `$?` stores the previous command's exit status.
- Cron automates scheduled command execution.
- Cron uses five fields to define a schedule.
- Logging records script execution details.
- `>>` appends output without overwriting existing logs.
- Quoting variables helps prevent problems with spaces in paths.
- Input validation and error handling make scripts more reliable.
- Logs are useful for troubleshooting automated jobs.
