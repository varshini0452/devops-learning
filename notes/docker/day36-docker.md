# Day 36 – Docker Fundamentals: Images, Containers & Nginx

**Date:** 7 December 2026

**GitHub Upload Date:** 16 December 2026

## 1. What is Docker?

Docker is a platform used to build, package and run applications inside containers.

It helps applications run consistently across different environments.

Why do we use Docker?

- Consistent application environments.
- Lightweight application deployment.
- Faster startup compared with traditional virtual machines.
- Application isolation.
- Easier portability between development, testing and production.

## 2. Virtual Machines vs Containers

| Virtual Machines | Containers |
|---|---|
| Run a complete guest operating system | Share the host OS kernel |
| Require more resources | Generally lightweight |
| Usually take longer to start | Usually start faster |
| Managed by a hypervisor | Managed by a container runtime such as Docker |

**Remember:** VMs virtualize hardware; containers isolate applications while sharing the host kernel.

## 3. What is a Docker Image?

A Docker image is a read-only template used to create containers.

It contains the application and the files, libraries and dependencies required to run it.

Examples:

- `nginx`
- `ubuntu`
- `mysql`
- `httpd`

Example:

```bash
sudo docker pull nginx
```

This downloads the Nginx image from a container registry.

**Remember:** Image = Template.

## 4. What is a Docker Container?

A container is a running or stopped instance created from a Docker image.

A container has its own lifecycle. We can:

- Start it.
- Stop it.
- Restart it.
- Remove it.

Example:

```bash
sudo docker run -d --name my-nginx nginx
```

This creates and starts a container using the Nginx image.

**Remember:** Container = Instance created from an image.

### Image vs Container

| Image | Container |
|---|---|
| Template or blueprint | Instance created from an image |
| Read-only | Has a writable container layer |
| Can be used to create multiple containers | Has its own lifecycle |
| Example: `nginx:latest` | Example: `my-nginx` |

Important:

- `nginx:latest` is the image name and tag.
- `my-nginx` is the container name.
- One image can create multiple independent containers.

## 5. Docker Architecture – Basic Understanding

Docker has two important components:

**Docker Client (CLI)**

The command-line interface through which we execute commands such as:

```bash
docker run
docker ps
docker images
docker logs
```

**Docker Daemon**

The background service that manages Docker objects such as images and containers.

Basic workflow:

```text
User
  |
Docker CLI
  |
Docker Daemon
  |
  |---- Images
  |
  |---- Containers
```

## 6. Running an Nginx Container

Nginx is a web server that can serve web pages and handle HTTP requests.

Command used:

```bash
sudo docker run -d --name my-nginx -p 8080:80 nginx
```

### Command Explanation

| Command / Option | Meaning |
|---|---|
| `sudo` | Executes the command with elevated privileges |
| `docker run` | Creates and starts a container |
| `-d` | Runs the container in detached mode (background) |
| `--name my-nginx` | Assigns the container the name `my-nginx` |
| `-p 8080:80` | Maps host port 8080 to container port 80 |
| `nginx` | Image used to create the container |

### Understanding Port Mapping

```bash
-p 8080:80
```

Format:

```text
-p HOST_PORT:CONTAINER_PORT
```

In our example:

- Host port: `8080`
- Container port: `80`

We accessed Nginx using:

```text
http://localhost:8080
```

The browser sends the request to port 8080 on our machine, and Docker forwards it to port 80 inside the container.

**Remember:** Host port comes first; container port comes second.

## 7. Important Docker Commands

| Command | Purpose |
|---|---|
| `docker --version` | Checks Docker CLI version |
| `docker version` | Displays client and server version information |
| `docker pull nginx` | Downloads the Nginx image |
| `docker images` | Lists locally available images |
| `docker run nginx` | Creates and starts a container |
| `docker ps` | Lists running containers |
| `docker ps -a` | Lists all containers, including stopped ones |
| `docker logs my-nginx` | Displays container logs |
| `docker stop my-nginx` | Stops the container |
| `docker start my-nginx` | Starts an existing stopped container |
| `docker restart my-nginx` | Restarts the container |
| `docker rm my-nginx` | Removes a stopped container |
| `docker rmi nginx` | Removes an image, if no container depends on it |

Note: In our WSL2 environment, Docker commands required `sudo` because the current user did not have permission to access the Docker daemon socket.

## 8. Hands-on Practice – Nginx

### Step 1: Create a practice directory

```bash
mkdir -p ~/devops-learning/practice/docker-practice
cd ~/devops-learning/practice/docker-practice
```

### Step 2: Run Nginx

```bash
sudo docker run -d --name my-nginx -p 8080:80 nginx
```

### Step 3: Check running containers

```bash
sudo docker ps
```

Verified that `my-nginx` was running and port mapping was `8080:80`.

### Step 4: Check container logs

```bash
sudo docker logs my-nginx
```

Verified Nginx startup messages and HTTP requests.

### Step 5: Check downloaded images

```bash
sudo docker images
```

Verified that the `nginx:latest` image was available locally.

### Step 6: Test in browser

```text
http://localhost:8080
```

Successfully accessed the default Nginx welcome page.

**Result:** Nginx container successfully created, started and accessed through the browser.

## 9. Important Concepts Summary

| Concept | Meaning |
|---|---|
| Docker | Platform for building and running containers |
| Image | Read-only template used to create containers |
| Container | Isolated instance created from an image |
| Docker CLI | Interface used to execute Docker commands |
| Docker Daemon | Background service managing Docker resources |
| Docker Hub | Public container image registry |
| Nginx | Web server |
| `-d` | Detached/background mode |
| `-p` | Port mapping |
| `docker ps` | Shows running containers |
| `docker ps -a` | Shows all containers |
| `docker logs` | Displays container process output |

## 10. Key Learnings

- Docker packages and runs applications inside containers.
- Containers share the host OS kernel, unlike traditional VMs.
- A Docker image is a template; a container is an instance created from it.
- One image can create multiple independent containers.
- Docker CLI communicates with the Docker daemon.
- `docker run` creates and starts a container.
- `-d` runs a container in the background.
- `-p HOST_PORT:CONTAINER_PORT` maps host traffic to a container port.
- `docker ps` shows running containers; `docker ps -a` shows all containers.
- `docker logs` helps troubleshoot container output.
- Nginx successfully ran inside a Docker container and was accessed through `http://localhost:8080`.

