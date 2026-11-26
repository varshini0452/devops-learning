# Day 24 – Python Files, Exceptions & Modules

**Date:** 25 November 2026

**Goal:** Understand file handling, exception handling, Python modules, and apply them in the Linux Log Analyzer project.

## 1. File Handling in Python

File handling allows Python to read data from files and write data into files.

Common use cases in DevOps:
- Reading application and system logs
- Reading configuration files
- Writing monitoring reports
- Storing automation results

### File modes

| Mode | Description |
|---|---|
| `r` | Read an existing file |
| `w` | Write; overwrites existing content |
| `a` | Append content to the end |
| `x` | Create a new file; fails if it already exists |

### Reading a file

```python
with open("sample.log", "r") as file:
    content = file.read()

print(content)
```

- `open()` opens the file.
- `"r"` specifies read mode.
- `read()` reads the entire file.
- `with` automatically closes the file when the block finishes.

### Reading line by line

```python
with open("sample.log", "r") as file:
    for line in file:
        print(line)
```

Reading line by line is useful when working with large log files because we don't need to load the entire file into memory at once.

### Writing and appending

```python
with open("report.txt", "w") as file:
    file.write("Monitoring completed\n")
```

`w` overwrites existing content.

```python
with open("report.txt", "a") as file:
    file.write("New report added\n")
```

`a` adds content to the end of the file without replacing existing content.

---

## 2. Exception Handling

An exception is an error that occurs while a program is running.

Exception handling allows us to handle errors gracefully instead of allowing the program to terminate unexpectedly.

### try and except

```python
try:
    with open("sample.log", "r") as file:
        content = file.read()

except FileNotFoundError:
    print("Error: File not found")

except PermissionError:
    print("Error: Permission denied")
```

- `try` – executes code that might cause an error.
- `except` – handles the error if it occurs.
- `FileNotFoundError` – occurs when the requested file does not exist.
- `PermissionError` – occurs when access to the file is denied.

### Common exceptions

| Exception | Meaning |
|---|---|
| `FileNotFoundError` | File does not exist |
| `PermissionError` | Access to the file is denied |
| `ValueError` | Value is invalid for an operation |
| `ZeroDivisionError` | Division by zero |

### Exit status

```python
import sys

sys.exit(1)
```

- `sys.exit(0)` – successful termination
- `sys.exit(1)` – termination with an error

Non-zero exit codes are useful in shell scripts, cron jobs and CI/CD pipelines to identify failures.

---

## 3. Python Modules

A module is a Python file containing reusable code such as functions, variables or classes.

Modules help organize code and reuse existing functionality.

### Importing a module

```python
import sys
```

`sys` is a built-in Python module that provides system-related functionality.

### Command-line arguments

Command-line arguments allow users to pass information to a Python program through the terminal.

Example:

```bash
python3 log_analyzer.py sample.log
```

Using `sys.argv`:

| Index | Value |
|---|---|
| `sys.argv[0]` | Script name (`log_analyzer.py`) |
| `sys.argv[1]` | First argument (`sample.log`) |

```python
filename = sys.argv[1]
```

This stores the filename provided by the user in the `filename` variable.

### Other useful Python modules

| Module | Purpose |
|---|---|
| `os` | Operating system interaction and paths |
| `sys` | Command-line arguments and interpreter functionality |
| `subprocess` | Execute external system commands |
| `datetime` | Work with dates and times |
| `json` | Read and write JSON data |
| `logging` | Generate application logs |

---

## 4. Application in Linux Log Analyzer

Our Log Analyzer uses all three concepts:

| Concept | Application |
|---|---|
| File handling | Opens and reads the log file line by line |
| Exception handling | Handles missing files and permission errors |
| Modules | Uses `sys` to access command-line arguments and exit |
| Command-line arguments | Allows the user to specify which log file to analyze |

### Execution

```bash
python3 log_analyzer.py sample.log
```

### Error handling examples

```bash
python3 log_analyzer.py missing.log
```

Displays a file-not-found error.

```bash
python3 log_analyzer.py
```

Displays usage instructions because the required filename was not provided.

---

## 5. Key Learnings

- File handling allows Python to read, write and append data to files.
- `with open()` automatically closes files after use.
- Reading files line by line is memory-efficient for large files.
- Exceptions help handle runtime errors gracefully.
- `try` and `except` are used to handle errors.
- `sys.argv` allows programs to accept command-line arguments.
- Modules provide reusable functionality.
- Exit codes help other automation tools identify success or failure.
- File handling, modules and exception handling are essential for Python automation in DevOps.
