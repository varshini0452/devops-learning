# Day 15 – Bash Scripting

**Date:** November 16, 2026

**GitHub upload date:** November 17, 2026

**Goal:** Understand Bash variables, user input, and conditional statements, and learn to write basic Bash scripts for greeting users, checking files, and identifying numbers.

## 1. What is Bash Scripting?

Bash scripting is a way to automate tasks by writing multiple Linux commands in a file and executing them together.

A Bash script usually has the `.sh` extension.

The first line of a Bash script is commonly:

```bash
#!/bin/bash
```

This is called the **shebang**. It specifies Bash as the interpreter used to execute the script.

## 2. Bash Variables

Variables are used to store values that can be accessed and reused throughout a script.

**Example:**

```bash
name="Varshini"
age=25

echo "$name"
echo "$age"
```

**Important rules:**

- Do not use spaces around the assignment operator (`=`).
- Use `$` to access a variable's value.
- Use double quotes around variables when appropriate.

## 3. User Input in Bash

The `read` command is used to accept input from the user.

**Example:**

```bash
#!/bin/bash

read -p "Enter your name: " name
echo "Hello, $name!"
```

**Important points:**

- `read` accepts user input.
- `-p` displays a prompt.
- The entered value is stored in the specified variable.

## 4. Conditional Statements

Conditional statements allow a Bash script to make decisions based on whether a condition is true or false.

**Basic syntax:**

```bash
if [ condition ]; then
    # Commands if condition is true
elif [ another_condition ]; then
    # Commands if another condition is true
else
    # Commands if conditions are false
fi
```

### Numeric comparison operators

| Operator | Purpose |
|---|---|
| `-eq` | Equal to |
| `-ne` | Not equal to |
| `-gt` | Greater than |
| `-lt` | Less than |
| `-ge` | Greater than or equal to |
| `-le` | Less than or equal to |

**Important keywords:**

- `if` starts a condition.
- `then` specifies the commands to execute when the condition is true.
- `elif` checks another condition.
- `else` executes when previous conditions are false.
- `fi` ends the conditional statement.

## 5. File Test Operators

Bash provides operators to check whether files and directories exist.

| Operator | Purpose |
|---|---|
| `-f` | Checks whether a regular file exists |
| `-d` | Checks whether a directory exists |
| `-e` | Checks whether a file or directory exists |

**Example:**

```bash
if [ -f "$filename" ]; then
    echo "File exists."
else
    echo "File does not exist."
fi
```

## 6. Basic Bash Scripts

### A. Greeting Script

Accepts a user's name and displays a greeting.

```bash
#!/bin/bash

read -p "Enter your name: " name
echo "Hi $name, Welcome to Bash Learning"
```

### B. File Checker Script

Checks whether a specified regular file exists.

```bash
#!/bin/bash

read -p "Enter file name: " filename

if [ -f "$filename" ]; then
    echo "File exists."
else
    echo "File does not exist."
fi
```

### C. Number Checker Script

Checks whether an entered integer is positive, negative, or zero.

```bash
#!/bin/bash

read -p "Enter a number: " num

if [ "$num" -gt 0 ]; then
    echo "Number is Positive"
elif [ "$num" -lt 0 ]; then
    echo "Number is Negative"
else
    echo "Number is Zero"
fi
```

**Note:** This basic number checker expects valid integer input.

## 7. Bash Script Permissions and Execution

The `chmod` command is used to modify file permissions.

**Make a script executable:**

```bash
chmod +x greeting.sh
```

**Execute a script directly:**

```bash
./greeting.sh
```

**Execute a script using Bash:**

```bash
bash greeting.sh
```

**View file permissions:**

```bash
ls -l *.sh
```

The `x` permission indicates that a file is executable.

## 8. Important Commands Learned Today

| Command | Purpose |
|---|---|
| `nano filename.sh` | Creates or edits a Bash script |
| `read` | Accepts user input |
| `echo` | Displays output |
| `chmod +x filename.sh` | Makes a script executable |
| `bash filename.sh` | Executes a script using Bash |
| `./filename.sh` | Executes a script directly |
| `ls -l` | Displays file permissions and details |

## 9. Important Learnings

- Bash scripting helps automate repetitive Linux tasks.
- Variables store values for reuse.
- The `read` command accepts user input.
- The `echo` command displays output.
- Conditional statements help scripts make decisions.
- Numeric comparison operators compare integer values.
- File test operators check whether files and directories exist.
- The shebang (`#!/bin/bash`) specifies the script interpreter.
- The `chmod +x` command makes scripts executable.
- The `.sh` extension is commonly used for Bash scripts for executing.
