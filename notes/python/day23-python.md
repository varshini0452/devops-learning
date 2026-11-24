# Day 23 – Python Lists, Dictionaries, Functions & File Handling

**Date:** 24 November 2026 

**Goal:** Understand Lists, Dictionaries, Functions, File Handling, String Splitting, Dictionary Counting

---

## 1. Lists in Python

A list is a collection used to store multiple values in a single variable.

Lists are:

- Ordered
- Mutable (can be modified)
- Allowed to contain duplicate values
- Able to store different data types

### Syntax

```python
list_name = [value1, value2, value3]
```

### Example

```python
servers = ["web01", "web02", "db01"]

print(servers)
```

Output:

```text
['web01', 'web02', 'db01']
```

### Accessing list elements

Python uses indexing to access list elements. Indexing starts from `0`.

```python
servers = ["web01", "web02", "db01"]

print(servers[0])
print(servers[1])
print(servers[2])
```

Output:

```text
web01
web02
db01
```

| Index | Value |
|---|---|
| `0` | `web01` |
| `1` | `web02` |
| `2` | `db01` |

Negative indexing accesses elements from the end of the list.

```python
print(servers[-1])
```

Output:

```text
db01
```

### Common list methods

| Method | Description |
|---|---|
| `append()` | Adds an element at the end |
| `insert()` | Adds an element at a specific position |
| `remove()` | Removes the first matching element |
| `pop()` | Removes an element by index, or the last element by default |
| `sort()` | Sorts the list |
| `reverse()` | Reverses the list |
| `len()` | Returns the number of elements |

### Adding elements

Using `append()`:

```python
servers = ["web01", "web02"]

servers.append("db01")

print(servers)
```

Output:

```text
['web01', 'web02', 'db01']
```

Using `insert()`:

```python
servers.insert(1, "app01")

print(servers)
```

The value is inserted at index `1`.

### Removing elements

Using `remove()`:

```python
servers.remove("web02")
```

Removes the first matching value.

Using `pop()`:

```python
servers.pop(0)
```

Removes the element at index `0`.

### Finding list length

```python
servers = ["web01", "web02", "db01"]

print(len(servers))
```

Output:

```text
3
```

---

## 2. Dictionaries in Python

A dictionary stores data as key-value pairs.

### Syntax

```python
dictionary_name = {
    "key1": "value1",
    "key2": "value2"
}
```

### Example

```python
server = {
    "name": "web01",
    "ip": "192.168.1.10",
    "status": "running",
    "cpu_usage": 75
}
```

| Key | Value |
|---|---|
| `name` | `web01` |
| `ip` | `192.168.1.10` |
| `status` | `running` |
| `cpu_usage` | `75` |

### Dictionary characteristics

- Stores data as key-value pairs.
- Keys must be unique.
- Values can be duplicated.
- Dictionaries are mutable.
- Values can be accessed using their keys.
- Keys are typically strings or other hashable types.

### Accessing dictionary values

```python
print(server["name"])
print(server["status"])
print(server["cpu_usage"])
```

Output:

```text
web01
running
75
```

### Adding a new key-value pair

```python
server["memory_usage"] = 60
```

### Updating an existing value

```python
server["status"] = "stopped"
```

### Removing a key-value pair

Using `pop()`:

```python
server.pop("ip")
```

Using `del`:

```python
del server["status"]
```

### Using `get()`

The `get()` method retrieves a value without raising a `KeyError` if the key does not exist.

```python
print(server.get("name"))
```

Output:

```text
web01
```

Providing a default value:

```python
print(server.get("disk_usage", "Not available"))
```

Output:

```text
Not available
```

### Dictionary methods

| Method | Description |
|---|---|
| `get()` | Returns the value of a key |
| `keys()` | Returns all keys |
| `values()` | Returns all values |
| `items()` | Returns key-value pairs |
| `update()` | Updates or adds key-value pairs |
| `pop()` | Removes a key and returns its value |
| `clear()` | Removes all elements |

### Accessing keys, values and items

```python
server = {
    "name": "web01",
    "status": "running",
    "cpu_usage": 75
}

print(server.keys())
print(server.values())
print(server.items())
```

### Iterating through a dictionary

```python
for key, value in server.items():
    print(f"{key}: {value}")
```

Output:

```text
name: web01
status: running
cpu_usage: 75
```

---

## 3. Functions in Python

A function is a reusable block of code that performs a specific task.

Functions help avoid repeating the same code multiple times.

### Syntax

```python
def function_name():
    statements
```

- `def` is the keyword used to define a function.
- `function_name` is the name of the function.
- Parentheses may contain parameters.
- The function body is indented.
- The function executes when it is called.

### Creating and calling a function

```python
def greet():
    print("Hello")

greet()
```

Output:

```text
Hello
```

### Functions with parameters

Parameters allow a function to accept input.

```python
def greet(name):
    print(f"Hello, {name}")

greet("Python")
```

Output:

```text
Hello, Python
```

Here:

- `name` is the parameter.
- `"Python"` is the argument passed to the function.

### Multiple parameters

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

Output:

```text
30
```

### Return statement

The `return` statement sends a result back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

### Difference between `print()` and `return`

| `print()` | `return` |
|---|---|
| Displays output on the screen | Sends a value back to the caller |
| Used for displaying information | Used to provide results for further processing |
| Does not return the displayed value | Returns a value from the function |

### Function with conditional statements

```python
def check_cpu(cpu_usage):
    if cpu_usage >= 90:
        return "Critical"
    elif cpu_usage >= 75:
        return "Warning"
    else:
        return "Normal"

status = check_cpu(85)

print(status)
```

Output:

```text
Warning
```

### Default parameters

A default parameter has a predefined value that is used if no argument is provided.

```python
def greet(name="User"):
    print(f"Hello, {name}")

greet()
greet("Python")
```

Output:

```text
Hello, User
Hello, Python
```

---

## 4. File Handling in Python

File handling allows Python to create, read, write, and modify files.

### Opening a file

```python
file = open("example.txt", "r")
```

The `open()` function accepts a filename and a mode.

### File modes

| Mode | Description |
|---|---|
| `r` | Read an existing file |
| `w` | Write to a file; overwrites existing content |
| `a` | Append content to the end of a file |
| `x` | Create a new file; raises an error if it already exists |
| `r+` | Read and write |

### Reading a file

Using `read()`:

```python
with open("example.txt", "r") as file:
    content = file.read()
    print(content)
```

`read()` reads the contents of the file.

Using `readline()`:

```python
with open("example.txt", "r") as file:
    line = file.readline()
    print(line)
```

`readline()` reads one line at a time.

Using a `for` loop:

```python
with open("example.txt", "r") as file:
    for line in file:
        print(line)
```

This reads the file one line at a time.

### Understanding `with`

The `with` statement manages the file automatically.

```python
with open("example.txt", "r") as file:
    content = file.read()
```

When the block finishes, Python automatically closes the file.

This is preferred over manually opening and closing files because it handles cleanup even if an error occurs.

### Writing to a file

```python
with open("example.txt", "w") as file:
    file.write("Hello Python\n")
```

The `w` mode overwrites existing content.

### Appending to a file

```python
with open("example.txt", "a") as file:
    file.write("New line added\n")
```

The `a` mode adds content to the end without replacing existing content.

---

## 5. String `split()` Method

The `split()` method divides a string into a list of smaller strings.

### Syntax

```python
string.split(separator)
```

If the separator is omitted, Python splits on whitespace.

### Example

```python
message = "Python is easy to learn"

words = message.split()

print(words)
```

Output:

```text
['Python', 'is', 'easy', 'to', 'learn']
```

The resulting list contains each word as an individual element.

### Splitting using a separator

```python
data = "INFO,Application started"

parts = data.split(",")

print(parts)
```

Output:

```text
['INFO', 'Application started']
```

The comma is used as the separator.

### Accessing split elements

```python
data = "ERROR Database connection failed"

parts = data.split()

print(parts[0])
```

Output:

```text
ERROR
```

Since indexing starts at `0`, `parts[0]` accesses the first element.

---

## 6. Dictionary Counting

Dictionaries can be used to count how many times each value occurs.

### Example

```python
log_counts = {}

level = "INFO"

log_counts[level] = log_counts.get(level, 0) + 1

print(log_counts)
```

Output:

```text
{'INFO': 1}
```

### Understanding the counting expression

```python
log_counts.get(level, 0)
```

- Checks whether the key exists.
- If the key exists, returns its current value.
- If the key does not exist, returns the default value `0`.

Then:

```python
+ 1
```

Increases the count by one.

Finally:

```python
log_counts[level] = ...
```

Stores the updated count back into the dictionary.

### Counting repeated values

If `"INFO"` is counted multiple times, its value increases each time.

| Occurrence | Dictionary |
|---|---|
| First INFO | `{"INFO": 1}` |
| Second INFO | `{"INFO": 2}` |
| Third INFO | `{"INFO": 3}` |

### Counting multiple values

```python
log_counts = {}

levels = ["INFO", "ERROR", "INFO", "WARNING", "ERROR"]

for level in levels:
    log_counts[level] = log_counts.get(level, 0) + 1

print(log_counts)
```

Output:

```text
{'INFO': 2, 'ERROR': 2, 'WARNING': 1}
```

---

## 7. Important Python Concepts Summary

| Concept | Description |
|---|---|
| List | Stores multiple values in an ordered collection |
| Index | Position of an element in a sequence; starts at `0` |
| Dictionary | Stores data as key-value pairs |
| Key | Identifier used to access a dictionary value |
| Value | Data associated with a dictionary key |
| Function | Reusable block of code |
| Parameter | Variable defined in a function to receive input |
| Argument | Value passed when calling a function |
| `return` | Sends a result back to the caller |
| `open()` | Opens a file |
| `with` | Manages resources such as files automatically |
| `split()` | Divides a string into a list |
| `get()` | Retrieves a dictionary value with an optional default |
| `items()` | Returns dictionary key-value pairs |
| `append()` | Adds an element to a list |
| `len()` | Returns the number of elements |

---

## 8. Key Learnings

- Lists store multiple values in one variable.
- List indexing starts at `0`.
- Lists can be modified using methods such as `append()`, `insert()`, `remove()` and `pop()`.
- Dictionaries store data as key-value pairs.
- Dictionary keys are unique.
- Dictionary values can be accessed using keys.
- `get()` safely retrieves dictionary values with a default.
- Functions allow code reuse and better organization.
- Parameters receive input, while arguments are passed to functions.
- `return` sends results back to the caller.
- File handling allows Python to read and write files.
- `with open()` automatically closes files.
- `split()` separates strings into lists.
- Dictionaries can be used to count repeated values.

