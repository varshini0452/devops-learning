# Day 38 – Docker: Flask Application & Containerisation

**Date:** 9 December 2026

**GitHub Upload Date:** 18 December 2026

## 1. What is Flask?

Flask is a lightweight Python web framework used to build web applications and REST APIs.

It allows Python code to respond to HTTP requests through URL routes.

**Why use Flask?**
- Build lightweight web applications.
- Create REST APIs.
- Handle HTTP requests and responses.
- Connect applications to databases and other services.

### What is a Route?

A route maps a URL to a Python function.

Example:

```python
@app.route("/")
def home():
    return "Hello from Flask!"
```

When a user visits `/`, Flask executes the `home()` function and returns its response.

## 2. Understanding HTTP Methods and Status Codes

### Common HTTP Methods

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create or submit data |
| PUT | Replace existing data |
| PATCH | Partially update data |
| DELETE | Delete data |

### Common HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 201 | Created – Resource created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

**Remember:** HTTP status codes help clients understand the result of their requests.

## 3. Flask Application Structure

A basic Flask project can have the following structure:

```text
flask-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

| File | Purpose |
|---|---|
| app.py | Contains Flask application code |
| requirements.txt | Lists Python dependencies |
| Dockerfile | Defines image-building instructions |
| .dockerignore | Excludes unnecessary build-context files |

## 4. Creating a Flask Application

### Step 1: Install Flask

Create a file named `requirements.txt`.

```text
Flask==3.1.2
```

This specifies the Flask dependency and version.

### Step 2: Create app.py

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! My Flask application is running."

@app.route("/about")
def about():
    return "This is my first Dockerized Flask application."

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
```

### Understanding the Code

| Code | Purpose |
|---|---|
| `Flask(__name__)` | Creates the Flask application |
| `@app.route("/")` | Defines a URL route |
| `def home()` | Function executed for that route |
| `return` | Sends a response to the client |
| `host="0.0.0.0"` | Makes the application listen on all container network interfaces |
| `port=5000` | Sets the application listening port |
| `debug=False` | Disables debug mode |

**Important: Why use 0.0.0.0?**

Inside a Docker container:

- `127.0.0.1` listens only on the container's loopback interface.
- `0.0.0.0` listens on all container network interfaces.

For the host machine to reach the Flask application through Docker port publishing, the application must listen on an accessible container interface.

## 5. What is requirements.txt?

`requirements.txt` contains the Python packages required by an application.

Example:

```text
Flask==3.1.2
```

Install dependencies using:

```bash
pip install -r requirements.txt
```

**Why use it?**
- Track application dependencies.
- Install required packages consistently.
- Simplify application setup.
- Support repeatable Docker builds.

**Important:** The filename used in the Dockerfile must match the actual filename. `requirements.txt` and `requirement.txt` are different names.

## 6. What is Dockerising a Flask Application?

Dockerising means packaging an application and its dependencies into a Docker image so that it can run inside a container.

Basic workflow:

```text
Flask Application
       |
       v
  requirements.txt
       |
       v
    Dockerfile
       |
       v
   docker build
       |
       v
   Docker Image
       |
       v
    docker run
       |
       v
 Docker Container
       |
       v
 Flask Application Runs
```

## 7. Dockerfile for Flask Application

Create a file named `Dockerfile`.

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

### Dockerfile Explanation

| Instruction | Purpose |
|---|---|
| `FROM` | Specifies the base image |
| `WORKDIR` | Sets the working directory |
| `COPY` | Copies files into the image |
| `RUN` | Installs application dependencies during image building |
| `EXPOSE` | Documents the application port |
| `CMD` | Defines the default startup command |

### Why Copy requirements.txt Before app.py?

```dockerfile
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
```

This improves Docker build-cache efficiency.

If only `app.py` changes, Docker can reuse the dependency installation layer, provided the requirements file and earlier build inputs remain unchanged.

**Remember:** Copy dependency files first, install dependencies, then copy frequently changing application code.

## 8. What is .dockerignore?

`.dockerignore` excludes unnecessary files from the Docker build context.

Example:

```text
venv
__pycache__
*.pyc
.git
.env
```

**Why use it?**
- Reduce build-context size.
- Avoid copying unnecessary files.
- Keep Docker builds cleaner.
- Reduce the risk of accidentally including sensitive files.

Never include passwords, API keys or other secrets in Docker images.

## 9. Practical: Build and Run a Flask Application Using Docker

**Objective:** Create a Flask application, package it into a Docker image, run a container and test its endpoints.

### Step 1: Create a Project Directory

```bash
mkdir -p ~/devops-learning/practice/docker-practice/flask-app

cd ~/devops-learning/practice/docker-practice/flask-app
```

### Step 2: Create Application Files

Create the dependency file:

```bash
nano requirements.txt
```

Add:

```text
Flask==3.1.2
```

Create the Flask application:

```bash
nano app.py
```

Add the Flask code shown in Section 4.

Create the Dockerfile:

```bash
nano Dockerfile
```

Add the Dockerfile shown in Section 7.

Create `.dockerignore`:

```bash
nano .dockerignore
```

Add the exclusions shown in Section 8.

### Step 3: Build the Docker Image

```bash
sudo docker build -t flask-demo:1.0 .
```

Explanation:

| Part | Meaning |
|---|---|
| `docker build` | Builds a Docker image |
| `-t` | Assigns an image name and tag |
| `flask-demo` | Image name |
| `1.0` | Image tag |
| `.` | Current directory used as the build context |

### Step 4: Verify the Image

```bash
sudo docker images
```

Expected image entry:

```text
REPOSITORY    TAG
flask-demo    1.0
```

### Step 5: Run the Flask Container

```bash
sudo docker run -d --name flask-container -p 5000:5000 flask-demo:1.0
```

Command breakdown:

| Part | Meaning |
|---|---|
| `docker run` | Creates and starts a container |
| `-d` | Runs in detached/background mode |
| `--name` | Assigns a container name |
| `flask-container` | Container name |
| `-p 5000:5000` | Maps host port 5000 to container port 5000 |
| `flask-demo:1.0` | Image used to create the container |

**Important:**

`-p HOST_PORT:CONTAINER_PORT`

In this example:

- Host port = 5000
- Container port = 5000

### Step 6: Verify the Running Container

```bash
sudo docker ps
```

The container should show an `Up` status and port mapping similar to:

```text
0.0.0.0:5000->5000/tcp
```

### Step 7: Test Flask Endpoints

Test the home route:

```bash
curl http://localhost:5000/
```

Expected output:

```text
Hello! My Flask application is running.
```

Test the about route:

```bash
curl http://localhost:5000/about
```

Expected output:

```text
This is my first Dockerized Flask application.
```

Test the health route:

```bash
curl http://localhost:5000/health
```

Expected output:

```json
{"status":"healthy"}
```

All three endpoints should return successful HTTP responses.

### Step 8: View Container Logs

```bash
sudo docker logs flask-container
```

Logs help verify application startup and incoming HTTP requests.

Expected log entries include:

```text
* Serving Flask app 'app'
* Debug mode: off
* Running on all addresses (0.0.0.0)
```

Successful requests should show HTTP `200` responses.

### Step 9: Stop the Container

```bash
sudo docker stop flask-container
```

Verify:

```bash
sudo docker ps
```

The stopped container will no longer appear in the default running-container list.

### Step 10: Start the Existing Container Again

```bash
sudo docker start flask-container
```

Verify:

```bash
sudo docker ps
```

Test the application again:

```bash
curl http://localhost:5000/
```

The application should respond successfully after restarting.

### Step 11: Inspect Container Details

```bash
sudo docker inspect flask-container
```

Check published ports:

```bash
sudo docker port flask-container
```

Check resource usage:

```bash
sudo docker stats --no-stream flask-container
```

## 10. Docker Networking: Port Mapping

Docker containers have their own network interfaces.

Port mapping allows applications running inside containers to be accessed through the host machine.

Example:

```bash
sudo docker run -d --name flask-container -p 5000:5000 flask-demo:1.0
```

Conceptual representation:

```text
Host Machine
localhost:5000
      |
      v
Docker Port Mapping
5000 : 5000
      |
      v
Flask Container
      |
      v
Flask Application
Port 5000
```

**Remember:**

- `EXPOSE 5000` documents the container port.
- `-p 5000:5000` publishes the port to the host.
- Flask must listen on an appropriate container interface, such as `0.0.0.0`.

## 11. Development Server vs Production Server

Flask's built-in development server is useful for learning and local testing.

However, it is not designed for production deployment.

For production, use a production WSGI server such as Gunicorn.

Example:

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

Here:

- `gunicorn` starts the production WSGI server.
- `0.0.0.0:5000` specifies the listening address and port.
- `app:app` means the `app` object inside `app.py`.

**Important:** A production deployment also requires appropriate configuration for security, logging, workers and application operations.

## 12. Common Flask and Docker Mistakes

| Mistake | Correct Understanding |
|---|---|
| Using `127.0.0.1` inside the container | Use `0.0.0.0` when the application must be reachable through container networking |
| Forgetting `requirements.txt` | Include and install application dependencies |
| Filename mismatch in Dockerfile | Ensure `COPY` and `RUN` reference the actual filename |
| Forgetting `-p` | Publish the container port to access it from the host |
| Assuming `EXPOSE` publishes a port | Use `-p` with `docker run` |
| Running Flask debug mode in production | Use a production WSGI server |
| Ignoring container logs | Use `docker logs` to troubleshoot application startup and requests |
| Confusing `docker start` with `docker run` | `run` creates a container; `start` starts an existing container |

## 13. Important Commands Summary

| Command | Purpose |
|---|---|
| `sudo docker build -t flask-demo:1.0 .` | Builds the Flask image |
| `sudo docker images` | Lists available images |
| `sudo docker run -d --name flask-container -p 5000:5000 flask-demo:1.0` | Creates and starts the container |
| `sudo docker ps` | Lists running containers |
| `sudo docker ps -a` | Lists all containers |
| `curl http://localhost:5000/` | Tests the home endpoint |
| `sudo docker logs flask-container` | Displays container logs |
| `sudo docker stop flask-container` | Stops the container |
| `sudo docker start flask-container` | Starts an existing container |
| `sudo docker inspect flask-container` | Displays detailed container information |
| `sudo docker port flask-container` | Displays published ports |
| `sudo docker stats --no-stream flask-container` | Displays resource usage |

## 14. Key Learnings

- Flask is a lightweight Python framework used to build web applications and APIs.
- Routes connect URLs to Python functions.
- `requirements.txt` tracks Python application dependencies.
- A Dockerfile defines how the Flask application is packaged into an image.
- `0.0.0.0` allows Flask to listen on all container network interfaces.
- Docker build creates an image from the Dockerfile and build context.
- `-p HOST_PORT:CONTAINER_PORT` publishes container ports to the host.
- `curl` can test application endpoints.
- `docker logs` helps troubleshoot application behaviour.
- `docker stop` stops a container, while `docker start` restarts an existing container.
- Flask's built-in development server is not recommended for production.
- Gunicorn is an example of a production WSGI server.

