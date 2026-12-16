# Day 37 – Docker: Dockerfile, Image Layers, Build & Tags

**Date:** 8 December 2026

**GitHub Upload Date:** 16 December 2026

## 1. What is a Dockerfile?

A Dockerfile is a text file containing instructions used to build a Docker image.

It defines how an application and its required dependencies should be packaged into an image.

Why do we use a Dockerfile?

- To automate image creation.
- To package applications with their dependencies.
- To maintain consistent environments.
- To make application deployment easier.
- To build custom Docker images.

Example workflow:

```text
Python Application
       |
       v
   Dockerfile
       |
   docker build
       |
       v
   Docker Image
       |
    docker run
       |
       v
   Container
       |
       v
 Application Runs
```

Important:

A Dockerfile is generally named exactly `Dockerfile`, without any file extension.

## 2. Important Dockerfile Instructions

A Dockerfile contains instructions that define how an image should be built.

### A. FROM

Specifies the base image used to build our custom image.

Example:

```dockerfile
FROM python:3.12-slim
```

This uses a lightweight Python 3.12 environment as the base image.

### B. WORKDIR

Sets the working directory inside the container.

Example:

```dockerfile
WORKDIR /app
```

All subsequent relative paths are interpreted from `/app`.

### C. COPY

Copies files from the host machine into the Docker image.

Example:

```dockerfile
COPY app.py .
```

This copies `app.py` into the current working directory inside the image.

### D. RUN

Executes commands during the image-building process.

Example:

```dockerfile
RUN pip install requests
```

This installs the Python package while building the image.

### E. CMD

Specifies the default command executed when the container starts.

Example:

```dockerfile
CMD ["python", "app.py"]
```

This executes the Python script when the container starts.

### F. EXPOSE

Documents the port on which the application is expected to listen.

Example:

```dockerfile
EXPOSE 8000
```

Important:

`EXPOSE` does not automatically publish a port to the host machine.

We must use `-p` with `docker run` when we need to publish a container port.

## 3. RUN vs CMD

Both are Dockerfile instructions, but they serve different purposes.

| RUN | CMD |
|---|---|
| Executes during image building | Defines the default command when a container starts |
| Used for installing dependencies and preparing the image | Used to start the application |
| Its result becomes part of the image | Does not execute during image building |

Example:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

RUN pip install requests

CMD ["python", "app.py"]
```

Here:

- `RUN` installs the dependency during image building.
- `CMD` executes the Python application when the container starts.

Remember:

**RUN = Build time**

**CMD = Container startup**

## 4. What are Docker Image Layers?

Docker images are built using layers.

Each layer represents a filesystem change or configuration used to construct the image.

Example Dockerfile:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY app.py .

CMD ["python", "app.py"]
```

Conceptual representation:

```text
       Docker Image
    ┌──────────────────┐
    │ CMD configuration│
    ├──────────────────┤
    │ COPY app.py      │
    ├──────────────────┤
    │ WORKDIR /app     │
    ├──────────────────┤
    │ Python base image│
    └──────────────────┘
```

Note: This is a simplified illustration. Base images can contain multiple filesystem layers, and not every Dockerfile instruction creates a filesystem layer.

### Why are layers important?

**A. Reusability**

Docker can reuse existing image layers when building other images.

**B. Faster Builds**

Docker can use cached results for unchanged build instructions and inputs.

**C. Storage Efficiency**

Multiple images can share common layers instead of storing duplicate copies.

### Docker Build Cache

Suppose our Dockerfile contains:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY app.py .

CMD ["python", "app.py"]
```

If we modify only `app.py`, Docker may reuse the earlier unchanged build results and rebuild the affected later steps.

Important:

Dockerfile instruction order affects build-cache efficiency.

For applications with dependencies, copy dependency files before application code.

Example:

```dockerfile
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .
```

This helps avoid reinstalling dependencies every time application code changes, provided the dependency file remains unchanged.

## 5. What is Docker Build?

Docker build is the process of creating a Docker image using a Dockerfile and its build context.

Command:

```bash
sudo docker build -t python-demo:1.0 .
```

Explanation:

| Part | Meaning |
|---|---|
| `docker build` | Builds a Docker image |
| `-t` | Assigns an image name and tag |
| `python-demo` | Image name |
| `1.0` | Image tag |
| `.` | Current directory used as the build context |

### What is Build Context?

Build context is the set of files and directories made available to the Docker build process.

Example:

```bash
sudo docker build -t python-demo:1.0 .
```

The final `.` represents the current directory.

Docker uses the files in this context for instructions such as `COPY` and `ADD`.

Important:

- Docker looks for a file named `Dockerfile` in the build context by default.
- Files outside the build context cannot normally be copied using `COPY`.
- `.dockerignore` can exclude unnecessary files from the build context.

## 6. What are Docker Image Tags?

A Docker image tag identifies a version or label of an image.

Example:

```text
python-demo:1.0
```

Here:

- `python-demo` = Image name.
- `1.0` = Image tag.

### Building an Image with a Tag

```bash
sudo docker build -t python-demo:1.0 .
```

### Adding Another Tag to an Existing Image

```bash
sudo docker tag python-demo:1.0 python-demo:latest
```

Now the same image can be referenced using:

```text
python-demo:1.0
python-demo:latest
```

### Why use Tags?

- Identify application versions.
- Maintain different application releases.
- Manage development and production versions.
- Support rollbacks to previous versions.
- Identify which version is deployed.

Example:

```text
python-demo:1.0
python-demo:1.1
python-demo:2.0
```

Important:

`latest` is just a tag name. It does not automatically guarantee that the image is the newest or safest version.

In production, use deliberate versioning and consider pinning images by digest for reproducibility.

## 7. Practical: Build a Docker Image for a Python Script

Objective:

Create a Python application, write a Dockerfile, build a custom image and run a container.

### Step 1: Create a Practice Directory

```bash
mkdir -p ~/devops-learning/practice/docker-practice/python-app

cd ~/devops-learning/practice/docker-practice/python-app
```

### Step 2: Create a Python Script

Create a file named `app.py`.

```bash
nano app.py
```

Add the following code:

```python
print("Hello from Docker!")
print("My Python application is running inside a container.")
print("Docker makes application deployment easier.")
```

Save and exit.

### Step 3: Create a Dockerfile

```bash
nano Dockerfile
```

Add:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY app.py .

CMD ["python", "app.py"]
```

Explanation:

| Instruction | Purpose |
|---|---|
| `FROM python:3.12-slim` | Uses Python as the base environment |
| `WORKDIR /app` | Sets the working directory |
| `COPY app.py .` | Copies the Python script into the image |
| `CMD ["python", "app.py"]` | Executes the Python script when the container starts |

### Step 4: Build the Docker Image

```bash
sudo docker build -t python-demo:1.0 .
```

Docker performs the following operations:

1. Reads the Dockerfile.
2. Obtains the Python base image if required.
3. Processes the Dockerfile instructions.
4. Builds the image.
5. Assigns the tag `python-demo:1.0`.

### Step 5: Verify the Image

```bash
sudo docker images
```

Expected image entry:

```text
REPOSITORY     TAG
python-demo    1.0
```

The image ID will be generated by Docker.

### Step 6: Run a Container

```bash
sudo docker run --name python-container python-demo:1.0
```

Expected output:

```text
Hello from Docker!
My Python application is running inside a container.
Docker makes application deployment easier.
```

### Step 7: Verify the Container

```bash
sudo docker ps -a
```

The container should show an `Exited` status after the Python script finishes.

Why?

Our Python script executes three print statements and then completes.

Once its main process exits, the container stops.

Important:

An exited container does not necessarily mean an error occurred. Short-lived applications and scripts normally exit after completing their work.

### Step 8: View Container Logs

```bash
sudo docker logs python-container
```

This displays the output generated by the Python application.

### Step 9: Add Another Image Tag

```bash
sudo docker tag python-demo:1.0 python-demo:latest
```

Verify:

```bash
sudo docker images
```

Both tags should refer to the same image ID.

**Practical result:** Created a custom Docker image for a Python application and successfully executed it inside a container.

## 8. What is .dockerignore?

`.dockerignore` is a file used to exclude unnecessary files and directories from the Docker build context.

Example:

```text
.git
__pycache__
*.pyc
.env
```

Why use `.dockerignore`?

- Reduces build context size.
- Avoids copying unnecessary files.
- Keeps Docker builds cleaner.
- Helps prevent accidental inclusion of sensitive files.

Important:

Never copy passwords, API keys or other secrets into Docker images.

## 9. Common Dockerfile Mistakes

| Mistake | Correct Understanding |
|---|---|
| Naming the file `Dockerfile.txt` | Use exactly `Dockerfile` |
| Forgetting `.` in `docker build` | `.` specifies the build context |
| Using `RUN` to start the application | Use `CMD` for the default startup command |
| Assuming `EXPOSE` publishes a port | Use `-p` with `docker run` |
| Assuming `latest` is always the newest version | `latest` is just a tag |
| Assuming an exited container means failure | A script can exit successfully |
| Copying unnecessary files into an image | Use `.dockerignore` |

## 10. Important Concepts Summary

| Concept | Meaning |
|---|---|
| Dockerfile | Instructions used to build an image |
| `FROM` | Specifies the base image |
| `WORKDIR` | Sets the working directory |
| `COPY` | Copies files into the image |
| `RUN` | Executes commands during image building |
| `CMD` | Defines the default container startup command |
| Image Layers | Reusable building blocks of an image |
| Build Cache | Reuses unchanged build results |
| `docker build` | Builds a Docker image |
| `-t` | Assigns an image name and tag |
| Build Context | Files available to the build process |
| Image Tag | Identifies an image version or label |
| `.dockerignore` | Excludes files from the build context |

## 11. Key Learnings

- A Dockerfile contains instructions used to build a Docker image.
- `FROM` specifies the base image.
- `WORKDIR` sets the working directory inside the container.
- `COPY` copies application files into the image.
- `RUN` executes commands during image building, while `CMD` defines the default startup command.
- Docker images consist of reusable layers.
- Build cache helps avoid repeating unchanged build steps.
- `docker build -t name:tag .` builds and tags an image.
- The build context provides files required during image building.
- Image tags help identify application versions.
- `latest` is a tag, not a guarantee of the newest version.
- `.dockerignore` excludes unnecessary files from the build context.
- A Python application can run inside a Docker container without installing Python directly on the host machine.

