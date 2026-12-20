# Day 39 – Docker: Volumes, Networks, Ports & Container Troubleshooting

**Date:** 10 December 2026

**GitHub Upload Date:** 20 December 2026

## 1. What are Docker Volumes?

A Docker volume is a storage mechanism used to persist data independently of a container's lifecycle.

Normally, data stored inside a container's writable layer is lost when the container is deleted.

Docker volumes solve this problem by storing data outside the container's writable layer.

### Why use Docker Volumes?

- Persist application data.
- Store database files.
- Share data between containers.
- Prevent data loss when containers are recreated.
- Separate application lifecycle from data lifecycle.

### How Volumes Work

```text
       Docker Host
    ┌───────────────────┐
    │                   │
    │   Docker Volume   │
    │   (Persistent)    │
    │         ▲         │
    │         │         │
    │   ┌─────┴─────┐   │
    │   │ Container │   │
    │   │           │   │
    │   │    App    │   │
    │   └───────────┘   │
    │                   │
    └───────────────────┘
```

The volume remains even if the container is removed.

### Types of Docker Storage

| Type | Purpose |
|---|---|
| Docker volume | Persistent storage managed by Docker |
| Bind mount | Mounts a specific host file or directory into a container |
| tmpfs mount | Stores temporary data in host memory |

### Important Docker Volume Commands

**Create a volume:**

```bash
sudo docker volume create my-volume
```

**List volumes:**

```bash
sudo docker volume ls
```

**Inspect a volume:**

```bash
sudo docker volume inspect my-volume
```

**Run a container using a volume:**

```bash
sudo docker run -d --name volume-container -v my-volume:/data nginx
```

Here:

- `my-volume` = Docker volume name.
- `/data` = Mount location inside the container.
- `-v` = Mounts the volume.

**Remove a volume:**

```bash
sudo docker volume rm my-volume
```

Important:

- A named volume survives container deletion.
- Docker will not remove a volume while it is in use.
- Removing a volume permanently deletes its stored data.

## 2. What is Docker Networking?

Docker networking allows containers to communicate with:

- Other containers.
- The Docker host.
- External networks and services.

Example: A web application needs to communicate with a database.

```text
       Docker Network
    ┌───────────────────────┐
    │                       │
    │  ┌──────────────┐     │
    │  │ Web Container│     │
    │  └──────┬───────┘     │
    │         │             │
    │         ▼             │
    │  ┌──────────────┐     │
    │  │ DB Container │     │
    │  └──────────────┘     │
    │                       │
    └───────────────────────┘
```

### Docker Network Types

| Network | Purpose |
|---|---|
| bridge | Connects containers on the same Docker host |
| host | Uses the host's network namespace |
| none | Disables normal container networking |
| overlay | Connects containers across Docker hosts in supported configurations |

### What is a Bridge Network?

A bridge network allows containers on the same Docker host to communicate.

A user-defined bridge network provides automatic DNS resolution between containers using their container names or network aliases.

### Important Docker Network Commands

**List networks:**

```bash
sudo docker network ls
```

**Create a network:**

```bash
sudo docker network create my-network
```

**Inspect a network:**

```bash
sudo docker network inspect my-network
```

**Run a container on a network:**

```bash
sudo docker run -d --name app-container --network my-network nginx
```

**Connect an existing container:**

```bash
sudo docker network connect my-network app-container
```

**Disconnect a container:**

```bash
sudo docker network disconnect my-network app-container
```

**Remove a network:**

```bash
sudo docker network rm my-network
```

Important: A network cannot normally be removed while containers are connected to it.

## 3. Docker Ports and Port Mapping

Containers have their own network interfaces.

Port mapping allows applications running inside containers to be accessed through the host machine.

Example:

```bash
sudo docker run -d --name web-container -p 8080:80 nginx
```

### Understanding Port Mapping

```text
HOST PORT : CONTAINER PORT
   8080   :      80
```

- Host port = 8080.
- Container port = 80.
- `-p` = Publishes the container port.

The application can be accessed using:

```text
http://localhost:8080
```

### Important Port Commands

**Check published ports:**

```bash
sudo docker port web-container
```

**Inspect port mappings:**

```bash
sudo docker inspect web-container
```

**Check running containers:**

```bash
sudo docker ps
```

### EXPOSE vs -p

| EXPOSE | -p |
|---|---|
| Dockerfile instruction | `docker run` option |
| Documents the container port | Publishes a port |
| Does not automatically publish a host port | Makes the service reachable through the published host port |

Remember:

`EXPOSE 80` does not automatically make the application accessible through host port 80.

## 4. Docker Container Logs

Docker captures the standard output (`stdout`) and standard error (`stderr`) of a container's main process, subject to its logging configuration.

Logs help DevOps engineers understand application behaviour and investigate failures.

### Why are Logs Important?

- Identify application errors.
- Understand why a container stopped.
- Investigate failed requests.
- Monitor application behaviour.
- Troubleshoot startup failures.

### Important Docker Log Commands

**View logs:**

```bash
sudo docker logs flask-container
```

**Follow logs continuously:**

```bash
sudo docker logs -f flask-container
```

Press `Ctrl+C` to stop following logs. This does not stop the container.

**Display the latest 20 lines:**

```bash
sudo docker logs --tail 20 flask-container
```

**Display timestamps:**

```bash
sudo docker logs -t flask-container
```

**Follow the latest 50 lines:**

```bash
sudo docker logs --tail 50 -f flask-container
```

Important: `docker logs` may not show application logs if the application writes only to internal files instead of stdout or stderr.

## 5. Docker Container Troubleshooting

A container showing `Exited` does not automatically mean Docker itself is broken.

The application process inside the container may have crashed or completed execution.

### Common Reasons a Container Stops

| Problem | Possible Cause |
|---|---|
| Application crash | Python exception or application bug |
| Missing dependency | Required package not installed |
| Incorrect command | Invalid CMD or startup command |
| Port conflict | Host port already in use |
| Configuration issue | Missing environment variable |
| Permission issue | Application cannot access a required file |
| Resource problem | Out-of-memory termination or resource limits |

### Important Troubleshooting Commands

**1. Check all containers:**

```bash
sudo docker ps -a
```

**2. Check container logs:**

```bash
sudo docker logs flask-container
```

**3. Inspect container details:**

```bash
sudo docker inspect flask-container
```

**4. Check container exit code:**

```bash
sudo docker inspect -f '{{.State.ExitCode}}' flask-container
```

**5. Check container state and error:**

```bash
sudo docker inspect -f '{{json .State}}' flask-container
```

**6. Check resource usage:**

```bash
sudo docker stats --no-stream
```

**7. Check Docker daemon status:**

```bash
sudo systemctl status docker
```

### Professional Troubleshooting Workflow

```text
Container not working
        |
        v
   docker ps -a
        |
        v
  Check container status
        |
        v
   docker logs
        |
        v
 Identify the error
        |
        v
  docker inspect
        |
        v
 Find the root cause
        |
        v
 Fix the configuration/code
        |
        v
 Rebuild or restart
        |
        v
 Verify application works
```

Remember:

Do not randomly restart containers and hope the issue disappears.

Collect evidence, identify the root cause, apply a fix and verify the result.

## 6. Practical A: Docker Volumes – Data Persistence

**Objective:** Create a volume, write data into it, remove the container and verify that the data still exists.

**Step 1: Create a volume**

```bash
sudo docker volume create day39-data
```

**Step 2: List volumes**

```bash
sudo docker volume ls
```

**Step 3: Inspect the volume**

```bash
sudo docker volume inspect day39-data
```

**Step 4: Write data into the volume**

```bash
sudo docker run --rm -v day39-data:/data nginx:latest sh -c 'echo "Docker volume persistence test" > /data/test.txt'
```

**Step 5: Read the data using another container**

```bash
sudo docker run --rm -v day39-data:/data nginx:latest cat /data/test.txt
```

Expected output:

```text
Docker volume persistence test
```

Practical result: Data remained available even after the temporary container was removed because it was stored in a named Docker volume.

## 7. Practical B: Docker Networks – Container Communication

**Objective:** Create a custom bridge network and verify communication through container-name DNS resolution.

**Step 1: Create a network**

```bash
sudo docker network create day39-network
```

**Step 2: List networks**

```bash
sudo docker network ls
```

**Step 3: Start an Nginx container on the network**

```bash
sudo docker run -d --name day39-web --network day39-network nginx:latest
```

**Step 4: Verify the container**

```bash
sudo docker ps
```

**Step 5: Inspect the network**

```bash
sudo docker network inspect day39-network
```

Look for `day39-web` in the connected containers.

**Step 6: Test DNS resolution from another container**

```bash
sudo docker run --rm --network day39-network python:3.12-slim python -c "import socket; print(socket.gethostbyname('day39-web'))"
```

Expected output: An IP address belonging to the `day39-web` container.

Practical result: A container successfully resolved another container using its name on a user-defined bridge network.

## 8. Practical C: Docker Ports and Logs

**Objective:** Publish a container port, access the application and inspect its logs.

**Step 1: Start an Nginx container**

```bash
sudo docker run -d --name day39-port-test -p 8081:80 nginx:latest
```

**Step 2: Verify port mapping**

```bash
sudo docker ps
```

Expected port mapping:

```text
0.0.0.0:8081->80/tcp
```

**Step 3: Inspect published ports**

```bash
sudo docker port day39-port-test
```

**Step 4: Access Nginx**

```bash
curl http://localhost:8081
```

Expected result: Nginx welcome page HTML.

**Step 5: Generate another request**

```bash
curl http://localhost:8081
```

**Step 6: Check logs**

```bash
sudo docker logs day39-port-test
```

Look for HTTP access-log entries.

**Step 7: Follow logs continuously**

```bash
sudo docker logs -f day39-port-test
```

Generate another request from a separate terminal:

```bash
curl http://localhost:8081
```

Practical result: Successfully accessed Nginx through host port 8081 and observed HTTP requests in container logs.

## 9. Practical D: Break a Container and Debug It

**Objective:** Deliberately crash a Python process inside a container, investigate the failure, identify its root cause and verify a corrected execution.

**Step 1: Run a container with an intentional application error**

```bash
sudo docker run --name day39-broken python:3.12-slim python -c "raise RuntimeError('Intentional Day 39 failure')"
```

Expected result: A Python traceback containing:

```text
RuntimeError: Intentional Day 39 failure
```

**Step 2: Check container status**

```bash
sudo docker ps -a
```

Expected status:

```text
Exited (1)
```

**Step 3: Check container logs**

```bash
sudo docker logs day39-broken
```

The logs should show the Python traceback.

**Step 4: Inspect the exit code**

```bash
sudo docker inspect -f '{{.State.ExitCode}}' day39-broken
```

Expected output:

```text
1
```

**Step 5: Inspect the complete container state**

```bash
sudo docker inspect -f '{{json .State}}' day39-broken
```

This provides information about status, exit code, error, start time and finish time.

**Root cause:**

The Python application deliberately raised an exception and terminated.

This is an application failure, not a Docker daemon failure.

**Step 6: Remove the broken container**

```bash
sudo docker rm day39-broken
```

**Step 7: Run a corrected application**

```bash
sudo docker run --name day39-fixed python:3.12-slim python -c "print('Application started successfully')"
```

Expected output:

```text
Application started successfully
```

**Step 8: Verify the corrected container**

```bash
sudo docker ps -a
```

Expected status:

```text
Exited (0)
```

Why?

The Python command completed successfully. The container stopped because its main process finished.

**Step 9: Verify logs**

```bash
sudo docker logs day39-fixed
```

Expected output:

```text
Application started successfully
```

Practical result: Deliberately caused a container application failure, diagnosed it using logs and exit code, and verified a successful corrected execution.

## 10. Practical Cleanup Commands

Run these only after completing and verifying the exercises.

**Remove running containers:**

```bash
sudo docker rm -f day39-web
sudo docker rm -f day39-port-test
```

**Remove the corrected container:**

```bash
sudo docker rm day39-fixed
```

**Remove the custom network:**

```bash
sudo docker network rm day39-network
```

**Remove the volume:**

```bash
sudo docker volume rm day39-data
```

Important: Removing the volume permanently deletes its stored data.

**Verify cleanup:**

```bash
sudo docker ps -a
sudo docker volume ls
sudo docker network ls
```

## 11. Important Commands Summary

| Command | Purpose |
|---|---|
| `sudo docker volume create my-volume` | Creates a named volume |
| `sudo docker volume ls` | Lists volumes |
| `sudo docker volume inspect my-volume` | Displays volume details |
| `sudo docker volume rm my-volume` | Removes a volume |
| `sudo docker network ls` | Lists networks |
| `sudo docker network create my-network` | Creates a network |
| `sudo docker network inspect my-network` | Displays network details |
| `sudo docker network connect my-network app-container` | Connects a container to a network |
| `sudo docker network rm my-network` | Removes a network |
| `sudo docker port web-container` | Displays published ports |
| `sudo docker logs flask-container` | Displays container logs |
| `sudo docker logs -f flask-container` | Follows logs continuously |
| `sudo docker ps -a` | Lists all containers |
| `sudo docker inspect flask-container` | Displays container details |
| `sudo docker stats --no-stream` | Displays resource usage |
| `sudo docker rm container-name` | Removes a stopped container |

## 12. Key Learnings

- Docker volumes provide persistent storage independent of container lifecycle.
- Bind mounts connect host files or directories to containers.
- Docker networking enables communication between containers.
- User-defined bridge networks support container-name DNS resolution.
- Port mapping uses the format `-p HOST_PORT:CONTAINER_PORT`.
- `EXPOSE` documents a port but does not publish it.
- Docker logs help investigate application behaviour and failures.
- `docker inspect` provides detailed container configuration and state.
- Exit code `0` generally indicates successful process completion.
- A non-zero exit code indicates that a process reported failure.
- A container can be stopped without having failed.
- Effective troubleshooting requires identifying the root cause rather than randomly restarting containers.

*
