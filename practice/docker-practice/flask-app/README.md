# Flask + Redis Docker Compose Application

A containerized Flask application connected to Redis using Docker Compose.

## Technologies
- Python 3.12
- Flask
- Redis 7
- Docker
- Docker Compose

## Docker Hub Image

`varshini84/flask-compose-app:1.0`

## Project Structure

```text
flask-app/
├── app.py
├── Dockerfile
├── requirement.txt
├── .dockerignore
├── compose.yaml
└── README.md
```

## Run the Application

Prerequisites: Docker Engine and Docker Compose.

```bash
sudo docker compose pull
sudo docker compose up -d
```

Check containers:

```bash
sudo docker compose ps
```

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Home page |
| `/about` | About page |
| `/health` | Health status |
| `/count` | Redis visit counter |

Open `http://localhost:5000` in your browser.

Test the Redis counter:

```bash
curl http://localhost:5000/count
```

Each request increments the visit count.

## View Logs

```bash
sudo docker compose logs
```

## Stop the Application

```bash
sudo docker compose down
```

The Redis named volume is preserved when using `docker compose down`.

## Learning Outcomes

- Built a Docker image for a Flask application.
- Tagged and pushed an image to Docker Hub.
- Pulled the published image from Docker Hub.
- Connected Flask and Redis using Docker Compose.
- Used a named volume for Redis data persistence.

