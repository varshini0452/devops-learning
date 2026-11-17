# Day 16 – Bash Scripting: Loops, Functions and Backup

**Date:** 17/11/2026

**Goal:** Understand Bash loops, functions, script arguments, and create a backup script to automate directory backups.

## 1. Bash Loops

Loops are used to execute a block of commands repeatedly.

### A. For Loop

A `for` loop executes commands for each item in a list.

**Example:**

```bash
#!/bin/bash

for name in Linux Docker AWS
do
    echo "Learning $name"
done
```

**Output:**

```text
Learning Linux
Learning Docker
Learning AWS
```

### B. While Loop

A `while` loop executes commands as long as a condition is true.

**Example:**

```bash
#!/bin/bash

count=1

while [ "$count" -le 5 ]
do
    echo "$count"
    count=$((count + 1))
done
```

**Output:**

```text
1
2
3
4
5
```

**Important points:**

- `for` iterates through a list of items.
- `while` repeats while a condition remains true.
- `$(( ))` performs arithmetic operations.
- `count=$((count + 1))` increments the counter.

## 2. Bash Functions

A function is a reusable block of commands that performs a specific task.

**Example:**

```bash
#!/bin/bash

greet() {
    echo "Welcome to DevOps!"
}

greet
```

**Function with an argument:**

```bash
greet() {
    echo "Hello, $1"
}

greet "Varshini"
```

**Output:**

```text
Hello, Varshini
```

**Important points:**

- `function_name()` defines a function.
- Commands inside `{ }` belong to the function.
- Calling the function executes its commands.
- `$1` represents the first argument passed to the function.

## 3. Bash Script Arguments

Arguments allow users to pass values to a script when executing it.

**Example:**

```bash
#!/bin/bash

echo "Script name: $0"
echo "First argument: $1"
echo "Second argument: $2"
echo "Total arguments: $#"
```

Execute:

```bash
bash arguments.sh Linux DevOps
```

**Output:**

```text
Script name: arguments.sh
First argument: Linux
Second argument: DevOps
Total arguments: 2
```

### Important argument variables

| Variable | Purpose |
|---|---|
| `$0` | Script name |
| `$1` | First argument |
| `$2` | Second argument |
| `$#` | Number of arguments |
| `$@` | All arguments |
| `$?` | Exit status of the previous command |

An exit status of `0` indicates success. A non-zero status generally indicates failure.

## 4. Bash Backup Script

A backup script automates the process of creating copies of files or directories.

Linux provides the `tar` command to create compressed archive files.

### Important tar options

| Option | Purpose |
|---|---|
| `-c` | Create an archive |
| `-z` | Compress using gzip |
| `-f` | Specify archive filename |
| `-t` | List archive contents |
| `-x` | Extract an archive |

### Backup script

```bash
#!/bin/bash

# Function to display usage
usage() {
    echo "Usage: $0 <source_directory> <backup_directory>"
    exit 1
}

# Check arguments
if [ "$#" -ne 2 ]; then
    usage
fi

SOURCE="$1"
DESTINATION="$2"

# Check source directory
if [ ! -d "$SOURCE" ]; then
    echo "Error: Source directory does not exist."
    exit 1
fi

# Create backup directory
mkdir -p "$DESTINATION"

# Generate timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Get source directory details
SOURCE_PATH=$(realpath "$SOURCE")
SOURCE_NAME=$(basename "$SOURCE_PATH")
SOURCE_PARENT=$(dirname "$SOURCE_PATH")

# Create backup archive
BACKUP_FILE="$DESTINATION/${SOURCE_NAME}_${TIMESTAMP}.tar.gz"

tar -czf "$BACKUP_FILE" -C "$SOURCE_PARENT" "$SOURCE_NAME"

if [ $? -eq 0 ]; then
    echo "Backup successful!"
    echo "Backup saved at: $BACKUP_FILE"
else
    echo "Backup failed!"
    exit 1
fi
```

### How the backup script works

1. Checks whether the required two arguments are provided.
2. Checks whether the source directory exists.
3. Creates the destination directory if it does not exist.
4. Generates a timestamp for the backup filename.
5. Creates a compressed `.tar.gz` archive.
6. Checks the exit status to determine whether the backup succeeded.

## 5. Important Commands Learned Today

| Command | Purpose |
|---|---|
| `touch filename.sh` | Creates an empty file |
| `gedit filename.sh` | Opens a file in the Gedit editor |
| `chmod +x filename.sh` | Makes a script executable |
| `./filename.sh` | Executes a script |
| `mkdir -p directory` | Creates a directory if needed |
| `tar -czf` | Creates a compressed archive |
| `tar -tzf` | Lists compressed archive contents |
| `realpath` | Displays the absolute path |
| `basename` | Extracts the final directory or file name |
| `dirname` | Extracts the parent directory path |
| `date` | Displays or formats date and time |

## 6. Important Learnings

- Loops automate repetitive operations.
- Functions make scripts reusable and organized.
- Script arguments allow dynamic input during execution.
- `$1` and `$2` access positional arguments.
- `$#` counts the arguments passed to a script.
- The `tar` command creates compressed backups.
- Timestamps help distinguish backup versions.
- Exit status helps identify whether a command succeeded or failed.
- Backup scripts reduce manual work and support data protection.
