# Day 40 – Docker Compose

**Date:** 11 December 2026

**GitHub Upload Date:** 21 December 2026

## 1. What is Docker Compose?

Docker Compose is a tool used to define and manage multi-container Docker applications using a YAML file.

Instead of running multiple `docker run` commands separately, we define all services in `compose.yaml` and manage them together.

**Why use Docker Compose?**

- Manage multiple containers together.
- Configure networking between services.
- Manage persistent storage using volumes.
- Define environment variables.
- Start and stop the entire application easily.

## 2. Important Terminology

| Term | Meaning |
|---|---|
| Compose file | YAML file defining application configuration |
| Service | Configuration for an application component |
| Container | Running instance of an image |
| Network | Enables communication between containers |
| Volume | Stores persistent data |
| depends_on | Defines service dependencies |
| Health check | Checks whether a service is healthy |

**Remember:**

Image = Template 

Service = Configuration 

Container = Runtime instance

## 3. Docker Compose Networking

Docker Compose automatically creates a default network for the application.

Services can communicate using their service names.

Example:

```text
Flask Container
      |
      | redis:6379
      |
Redis Container
```

Important:

- Flask connects to Redis using `redis:6379`.
- `redis` is the service name.
- `6379` is Redis's internal port.
- Redis does not need a published host port for internal communication.

**Remember:** Inside a container, `localhost` refers to that container itself, not another service.

## 4. Important Compose Configurations

| Configuration | Purpose |
|---|---|
| `build` | Builds an image using a Dockerfile |
| `image` | Specifies an existing image |
| `ports` | Publishes container ports to the host |
| `environment` | Passes environment variables |
| `volumes` | Mounts persistent storage |
| `depends_on` | Defines service startup dependencies |
| `healthcheck` | Checks service health |

Example:

```yaml
services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      REDIS_HOST: redis

  redis:
    image: redis:7-alpine
```

**Note:** YAML indentation matters. Use spaces, not tabs.

## 5. Practical: Flask + Redis Using Docker Compose

**Objective:** Run Flask and Redis as separate containers and connect them using Docker Compose.

### Project Structure

```text
flask-app/
|
|-- app.py
|-- requirement.txt
|-- Dockerfile
|-- .dockerignore
|-- compose.yaml
```

### Step 1: Update Dependencies

File: `requirement.txt`

```text
Flask==3.1.2
redis==5.2.1
```

Flask handles HTTP requests. The Redis Python package allows Flask to communicate with Redis.

### Step 2: Flask Application

File: `app.py`

```python
import os
import redis
from flask import Flask

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
)

@app.route("/")
def home():
    return "Hello! My Flask application is running."

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/count")
def count():
    visits = redis_client.incr("visits")
    return {"visits": visits}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
```

**Important code:**

`redis_client.incr("visits")`

Increments the visit counter stored in Redis.

Example:

```json
{"visits": 1}
{"visits": 2}
{"visits": 3}
```

### Step 3: Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirement.txt .

RUN pip install --no-cache-dir -r requirement.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
```

The Dockerfile builds the Flask application image and installs its dependencies.

### Step 4: Create compose.yaml

```yaml
services:
  web:
    build: .
    container_name: flask-web
    ports:
      - "5000:5000"
    environment:
      REDIS_HOST: redis
      REDIS_PORT: "6379"
    depends_on:
      redis:
        condition: service_healthy

  redis:
    image: redis:7-alpine
    container_name: flask-redis
    command: ["redis-server", "--appendonly", "yes"]
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

volumes:
  redis_data:
```

**Important points:**

- `web` runs Flask.
- `redis` runs Redis.
- `build: .` builds the Flask image.
- `ports` publishes Flask on host port 5000.
- `REDIS_HOST: redis` connects Flask to Redis by service name.
- `depends_on` with `service_healthy` waits for Redis readiness.
- `redis_data` preserves Redis data using a named volume.

## 6. Build, Start and Test

Navigate to the project:

```bash
cd ~/devops-learning/practice/docker-practice/flask-app
```

Validate configuration:

```bash
sudo docker compose config
```

Build and start services:

```bash
sudo docker compose up --build -d
```

Check containers:

```bash
sudo docker compose ps
```

Test Flask:

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
```

Test Redis counter:

```bash
curl http://localhost:5000/count
curl http://localhost:5000/count
curl http://localhost:5000/count
```

Expected counter values:

```json
{"visits": 1}
{"visits": 2}
{"visits": 3}
```

## 7. Logs, Networking and Volumes

View all service logs:

```bash
sudo docker compose logs
```

View Flask logs:

```bash
sudo docker compose logs web
```

Follow logs continuously:

```bash
sudo docker compose logs -f
```

List Docker networks:

```bash
sudo docker network ls
```

List Docker volumes:

```bash
sudo docker volume ls
```

Restart Flask:

```bash
sudo docker compose restart web
```

The Redis counter remains stored independently of the Flask container.

## 8. Important Docker Compose Commands

| Command | Purpose |
|---|---|
| `docker compose config` | Validates configuration |
| `docker compose up -d` | Starts services in background |
| `docker compose up --build -d` | Builds images and starts services |
| `docker compose ps` | Checks service containers |
| `docker compose logs` | Displays logs |
| `docker compose restart` | Restarts services |
| `docker compose stop` | Stops services |
| `docker compose start` | Starts stopped services |
| `docker compose build` | Builds images |
| `docker compose down` | Removes containers and network |
| `docker compose down -v` | Also removes Compose-managed volumes |

**Important:** `docker compose down` normally preserves named volumes. Adding `-v` deletes those volumes and their stored data.

## 9. Common Mistakes

| Mistake | Correct Understanding |
|---|---|
| Using localhost for Redis inside Flask | Use `redis:6379` |
| Incorrect YAML indentation | Maintain proper spacing |
| Assuming depends_on guarantees readiness | Use a health check with `service_healthy` |
| Forgetting volume declaration | Declare named volumes at the top level |
| Assuming EXPOSE publishes ports | Use `ports` |
| Running `down -v` carelessly | It deletes Compose-managed volume data |

## 10. Key Learnings

- Docker Compose manages multi-container applications.
- `compose.yaml` defines services and their configurations.
- Services communicate through the Compose network using service names.
- Flask connects to Redis using `redis:6379`.
- Named volumes preserve data beyond container removal.
- Health checks help ensure dependent services are ready.
- `docker compose up` starts the application.
- `docker compose ps` checks running services.
- `docker compose logs` helps troubleshoot problems.
- `docker compose down` removes containers and the network.


