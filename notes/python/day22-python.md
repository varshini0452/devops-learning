# Day 22 – Python Fundamentals: Variables, Conditions and Loops

**Date:** 23 November 2026 

**Goal:** Understand Python variables and data types, use conditional statements to make decisions, and use loops to repeat tasks. Apply these concepts through small DevOps-related practice scripts.

---

## 1. Introduction to Python

Python is a high-level, interpreted programming language known for its simple and readable syntax.

### Why Python is used in DevOps

Python is commonly used for:

- Automation of repetitive tasks
- Monitoring servers and infrastructure
- Working with APIs
- Log analysis
- Cloud automation
- Writing scripts for deployment and maintenance

Compared with Bash, Python is more suitable for complex automation, data processing, and structured programs.

---

## 2. Running Python in Linux

Check the installed Python version:

```bash
python3 --version
```

Check the Python executable location:

```bash
which python3
```

Create a Python file:

```bash
nano day22.py
```

Run the script:

```bash
python3 day22.py
```

---

## 3. Variables in Python

A variable is used to store data that can be accessed and used later in a program.

### Example

```python
server_name = "web-server-01"
cpu_usage = 85
memory_usage = 70
```

Here:

- `server_name` stores a string.
- `cpu_usage` stores an integer.
- `memory_usage` stores an integer.

### Common data types

| Data Type | Description | Example |
|---|---|---|
| `str` | Text | `"Linux"` |
| `int` | Whole number | `85` |
| `float` | Decimal number | `85.5` |
| `bool` | True or False | `True` |

Check the type of a variable:

```python
print(type(cpu_usage))
```

### Naming variables

Python variable names are usually written in `snake_case`.

```python
server_name = "web01"
disk_usage = 80
memory_usage = 65
```

---

## 4. Printing Variables Using f-Strings

An f-string allows us to insert variables directly into a string.

```python
server_name = "web-server-01"
cpu_usage = 85

print(f"Server Name: {server_name}")
print(f"CPU Usage: {cpu_usage}%")
```

Output:

```text
Server Name: web-server-01
CPU Usage: 85%
```

The `f` before the string allows Python to evaluate variables inside `{}`.

---

## 5. Conditional Statements

Conditional statements allow a program to make decisions based on conditions.

### Syntax

```python
if condition:
    statement
elif another_condition:
    statement
else:
    statement
```

- `if` checks the first condition.
- `elif` checks another condition if the previous condition is false.
- `else` executes when none of the preceding conditions are true.

### DevOps example: CPU monitoring

```python
cpu_usage = 85

if cpu_usage >= 90:
    print("Critical: CPU usage is very high")
elif cpu_usage >= 75:
    print("Warning: CPU usage is high")
else:
    print("Normal: CPU usage is within limits")
```

Output:

```text
Warning: CPU usage is high
```

### Condition thresholds

| CPU Usage | Status |
|---|---|
| 90% and above | Critical |
| 75% to less than 90% | Warning |
| Below 75% | Normal |

Python checks conditions from top to bottom and executes the first condition that evaluates to `True`.

---

## 6. Comparison Operators

Comparison operators compare two values and return either `True` or `False`.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `cpu_usage == 90` |
| `!=` | Not equal to | `cpu_usage != 90` |
| `>` | Greater than | `cpu_usage > 75` |
| `<` | Less than | `cpu_usage < 75` |
| `>=` | Greater than or equal to | `cpu_usage >= 90` |
| `<=` | Less than or equal to | `cpu_usage <= 75` |

Example:

```python
cpu_usage = 85

print(cpu_usage >= 90)
```

Output:

```text
False
```

---

## 7. Logical Operators

Logical operators combine multiple conditions.

| Operator | Meaning |
|---|---|
| `and` | Both conditions must be true |
| `or` | At least one condition must be true |
| `not` | Reverses the result |

### Using `and`

```python
cpu_usage = 85

if cpu_usage >= 75 and cpu_usage < 90:
    print("CPU usage is high")
```

Both conditions must be true for the code to execute.

### Using `or`

```python
cpu_usage = 95
memory_usage = 92

if cpu_usage >= 90 or memory_usage >= 90:
    print("Alert: Resource usage is critical")
```

If either CPU or memory usage is 90% or above, the alert is triggered.

### Using `not`

```python
maintenance_mode = False

if not maintenance_mode:
    print("Server is active")
```

`not` reverses the Boolean value.

---

## 8. For Loops

A `for` loop is used to iterate over items in a sequence, such as a list.

It is useful in DevOps when checking multiple servers, files, services, or resources.

### Syntax

```python
for variable in sequence:
    statement
```

### Example: Checking multiple servers

```python
servers = ["web1", "web2", "web3"]

for server in servers:
    print(f"Checking server: {server}")
```

Output:

```text
Checking server: web1
Checking server: web2
Checking server: web3
```

The loop takes each server name from the list and executes the code inside the loop.

---

## 9. The `range()` Function

The `range()` function generates a sequence of numbers, commonly used with `for` loops.

### Syntax

```python
range(start, stop, step)
```

| Parameter | Meaning |
|---|---|
| `start` | Starting number (optional, defaults to 0) |
| `stop` | Ending limit, excluded from the sequence |
| `step` | Increment or decrement (optional, defaults to 1) |

Example:

```python
for number in range(1, 6):
    print(number)
```

Output:

```text
1
2
3
4
5
```

The stop value `6` is not included.

---

## 10. While Loops

A `while` loop executes repeatedly as long as its condition remains true.

### Syntax

```python
while condition:
    statement
```

Example:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Output:

```text
1
2
3
4
5
```

### Important points

- The condition is checked before every iteration.
- The loop continues while the condition is `True`.
- Update the variable appropriately to eventually make the condition `False`.
- If the condition never becomes false, the loop may run forever (infinite loop).

---

## 11. Important Commands

| Command | Purpose |
|---|---|
| `python3 --version` | Check Python version |
| `which python3` | Locate Python executable |
| `python3 filename.py` | Execute a Python script |
| `print()` | Display output |
| `type()` | Identify the data type |
| `if` | Check a condition |
| `elif` | Check an additional condition |
| `else` | Execute when preceding conditions are false |
| `for` | Iterate over a sequence |
| `while` | Repeat while a condition is true |
| `range()` | Generate a sequence of numbers |

---

## 12. Key Learnings

- Python is useful for DevOps automation, monitoring, APIs, and scripting.
- Variables store values.
- Python supports data types such as strings, integers, floats, and Booleans.
- f-strings make output readable by inserting variables into strings.
- Conditional statements allow programs to make decisions.
- Comparison operators evaluate values.
- Logical operators combine conditions.
- `for` loops iterate through sequences.
- `while` loops continue as long as their condition remains true.
- `range()` generates number sequences.
- Indentation is important in Python because it defines code blocks.

