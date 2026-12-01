# Day 25 – Python JSON, Requests & Subprocess

**Date:** 26 November 2026

**Goal:** Understand JSON handling, REST APIs using the Requests library, and executing Linux commands from Python using Subprocess.

## 1. JSON in Python

JSON stands for **JavaScript Object Notation**. It is a lightweight data format used to store and exchange information between applications.

JSON is commonly used in:
- REST APIs
- Cloud platforms
- Configuration files
- Monitoring and automation tools
- Kubernetes and other DevOps tools

### JSON Example

```json
{
    "name": "web-server",
    "status": "running",
    "cpu": 65,
    "memory": 72
}
```

JSON stores information using key-value pairs, arrays and nested objects.

### JSON vs Python Data Types

| JSON | Python |
|---|---|
| Object | Dictionary |
| Array | List |
| String | String |
| Number | Integer / Float |
| `true` | `True` |
| `false` | `False` |
| `null` | `None` |

### Python json Module

Python provides a built-in module called `json` to work with JSON data.

```python
import json

data = '{"name": "web-server", "cpu": 65}'

server = json.loads(data)

print(server["name"])
print(server["cpu"])
```

Output:

```text
web-server
65
```

### Important JSON Methods

| Method | Description |
|---|---|
| `json.loads()` | Converts a JSON string into Python data |
| `json.dumps()` | Converts Python data into a JSON string |
| `json.load()` | Reads JSON data from a file |
| `json.dump()` | Writes Python data into a JSON file |

Example – Python dictionary to JSON:

```python
import json

server = {
    "name": "web01",
    "status": "running"
}

json_data = json.dumps(server, indent=4)

print(json_data)
```

`indent=4` makes the JSON output easier to read.

**Remember:** JSON is a text-based data format, while a Python dictionary is a Python data structure.

---

## 2. APIs and HTTP Requests

### What is an API?

API stands for **Application Programming Interface**.

An API allows two applications to communicate and exchange information.

Examples:
- A weather application retrieving weather information.
- A monitoring tool retrieving server information.
- Python automation retrieving cloud or GitHub data.

### What is a REST API?

A REST API is an API that follows REST (Representational State Transfer) principles and commonly uses HTTP to communicate between applications.

### Common HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve information |
| POST | Create or submit information |
| PUT | Replace or update information |
| PATCH | Partially update information |
| DELETE | Delete information |

### Requests Library

`requests` is an external Python library used to send HTTP requests and communicate with APIs.

Unlike `json`, it is not included in Python's standard library.

Installation:

```bash
python3 -m pip install requests
```

### Making a GET Request

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())
```

Explanation:

- `import requests` – Imports the requests library.
- `requests.get()` – Sends an HTTP GET request.
- `timeout=10` – Limits how long the program waits for a response.
- `response` – Stores the API response.
- `response.status_code` – Returns the HTTP status code.
- `response.json()` – Converts the JSON response into Python data.

### Extracting Specific API Information

```python
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)
user = response.json()

print("Name:", user["name"])
print("Email:", user["email"])
print("City:", user["address"]["city"])
```

Nested values can be accessed using multiple dictionary keys.

Example: `user["address"]["city"]`

### Common HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 201 | Created – Resource created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Handling HTTP Errors

```python
response = requests.get(url, timeout=10)

response.raise_for_status()
```

`raise_for_status()` raises an HTTP error when the server responds with an unsuccessful HTTP status code (4xx or 5xx).

Common request-related exceptions:

| Exception | Meaning |
|---|---|
| `requests.exceptions.Timeout` | Request timed out |
| `requests.exceptions.ConnectionError` | Connection failed |
| `requests.exceptions.HTTPError` | Unsuccessful HTTP response |
| `requests.exceptions.RequestException` | Base class for request-related errors |

**Remember:** APIs commonly return JSON data, and Python can process that data using the `json` functionality.

---

## 3. Subprocess in Python

### What is subprocess?

`subprocess` is a built-in Python module that allows Python programs to execute external commands and interact with their output.

It is especially useful in DevOps automation.

Common use cases:
- Execute Linux commands from Python.
- Check system information.
- Monitor disk and memory usage.
- Check service status.
- Run shell scripts.
- Automate repetitive system tasks.

### Running a Linux Command

```python
import subprocess

result = subprocess.run(
    ["hostname"],
    capture_output=True,
    text=True
)

print(result.stdout)
```

Output example:

```text
linux-server
```

### Understanding subprocess.run()

| Argument / Attribute | Description |
|---|---|
| `subprocess.run()` | Executes an external command |
| `["hostname"]` | Command and its arguments |
| `capture_output=True` | Captures standard output and errors |
| `text=True` | Returns output as strings instead of bytes |
| `result.stdout` | Contains normal command output |
| `result.stderr` | Contains error output |
| `result.returncode` | Contains the command's exit status |
| `check=True` | Raises an exception if the command exits with a non-zero status |

### Running Commands with Arguments

```python
import subprocess

result = subprocess.run(
    ["uptime", "-p"],
    capture_output=True,
    text=True
)

print(result.stdout.strip())
```

This executes the Linux command:

```bash
uptime -p
```

`strip()` removes unnecessary whitespace and newline characters.

Another example:

```python
result = subprocess.run(
    ["df", "-h", "/"],
    capture_output=True,
    text=True
)

print(result.stdout)
```

This displays disk usage information.

### Checking Command Success

```python
import subprocess

result = subprocess.run(
    ["hostname"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("Command executed successfully")
else:
    print("Command failed")
```

A return code of `0` normally indicates success. A non-zero value generally indicates failure.

### Handling Subprocess Errors

```python
import subprocess

try:
    subprocess.run(
        ["fakecommand"],
        check=True
    )

except subprocess.CalledProcessError:
    print("Command execution failed")

except FileNotFoundError:
    print("Command not found")
```

- `CalledProcessError` – Raised when `check=True` and the command returns a non-zero exit status.
- `FileNotFoundError` – Raised when the executable cannot be found.

**Security note:** Prefer passing commands as a list, such as `["df", "-h", "/"]`. Avoid `shell=True` unless necessary, especially when handling user-provided input, because unsafe shell commands can lead to command injection.

---

## 4. Important Python Concepts Summary

| Concept | Description |
|---|---|
| JSON | Format used to exchange structured data |
| `json.loads()` | Converts JSON string into Python data |
| `json.dumps()` | Converts Python data into JSON string |
| API | Allows applications to communicate |
| REST API | Uses HTTP-based communication following REST principles |
| `requests` | Python library for making HTTP requests |
| GET | Retrieves information |
| POST | Creates or submits information |
| Status code | Indicates the result of an HTTP request |
| `response.json()` | Parses an API response as JSON |
| `subprocess` | Executes external commands from Python |
| `subprocess.run()` | Runs a command and returns a completed-process result |
| `stdout` | Standard output |
| `stderr` | Standard error output |
| `returncode` | Exit status of a command |
| `timeout` | Limits how long an operation waits |
| `check=True` | Raises an exception for a non-zero command exit status |

## 5. Key Learnings

- JSON is a common format for exchanging structured data between applications.
- Python's `json` module converts JSON data into Python objects and vice versa.
- APIs allow applications to communicate and exchange information.
- REST APIs commonly use HTTP methods such as GET, POST, PUT, PATCH and DELETE.
- The `requests` library allows Python to communicate with external APIs.
- HTTP status codes indicate whether an API request succeeded or failed.
- `response.json()` converts an API response into Python data.
- The `subprocess` module allows Python to execute Linux commands.
- `stdout`, `stderr` and `returncode` help us understand command execution results.
- Exception handling helps manage API and command execution failures.
- JSON, APIs and subprocess are useful building blocks for DevOps automation.
