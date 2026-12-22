# Day 41 – Docker Hub & Publishing Images

**Date:** 12 December 2026

**GitHub Upload Date:** 22 December 2026

## 1. What is Docker Hub?

Docker Hub is a cloud-based container registry used to store, share, push and pull Docker images.

Why use Docker Hub?

- Store Docker images remotely.
- Share images with other developers.
- Pull images onto different machines.
- Publish application images for deployment.

**Remember:**

Docker Hub = Stores Docker images.

GitHub = Stores source code and project files.

## 2. Docker Image Naming

Image naming format:

```text
USERNAME/REPOSITORY:TAG
```

Example:

```text
varshini84/flask-compose-app:1.0
```

| Component | Meaning |
|---|---|
| varshini84 | Docker Hub username |
| flask-compose-app | Repository name |
| 1.0 | Image version/tag |

## 3. Docker Hub Authentication

Create a Docker Hub Personal Access Token (PAT).

Required permission for pushing images: **Read & Write**.

Login:

```bash
sudo docker login -u YOUR_USERNAME
```

Enter the PAT when prompted.

Expected output:

```text
Login Succeeded
```

Important: Never share or commit access tokens.

## 4. Build and Tag Docker Image

Navigate to the application directory:

```bash
cd ~/devops-learning/practice/docker-practice/flask-app
```

Build the image:

```bash
sudo docker build -t varshini84/flask-compose-app:1.0 .
```

Check images:

```bash
sudo docker images
```

The image must have the correct Docker Hub username, repository and tag.

## 5. Push Image to Docker Hub

Upload the image:

```bash
sudo docker push varshini84/flask-compose-app:1.0
```

Docker uploads image layers to Docker Hub.

Important:

- Existing layers may be reused.
- New layers are uploaded.
- A successful push displays an image digest.

## 6. Pull Image from Docker Hub

Download the published image:

```bash
sudo docker pull varshini84/flask-compose-app:1.0
```

To verify remote availability, remove the local image tag first:

```bash
sudo docker rmi varshini84/flask-compose-app:1.0
sudo docker pull varshini84/flask-compose-app:1.0
```

If the pull succeeds, the image is available remotely.

## 7. Docker Compose with Docker Hub Image

Instead of building locally:

```yaml
build: .
```

Use the published image:

```yaml
image: varshini84/flask-compose-app:1.0
```

Pull and start:

```bash
sudo docker compose pull
sudo docker compose up -d
```

This allows other users to run the application using the published image.

## 8. README.md

README explains the project and how to run it.

Important sections:

- Project description
- Technologies used
- Project structure
- Docker Hub image
- Installation and execution steps
- Application endpoints
- Useful Docker commands

README helps other developers understand and use the project.

## 9. Push Project to GitHub

Check repository status:

```bash
git status
```

Stage project files:

```bash
git add practice/docker-practice/flask-app/compose.yaml
git add practice/docker-practice/flask-app/README.md
```

Commit:

```bash
git commit -m "Add Docker Hub image and project README"
```

Push:

```bash
git push origin main
```

Verify the files on GitHub.

Important: Never commit passwords, PATs, `.env` files or unnecessary virtual environments.

## 10. Important Commands

| Command | Purpose |
|---|---|
| `docker login` | Authenticate with Docker Hub |
| `docker build -t` | Build and tag an image |
| `docker images` | List local images |
| `docker push` | Upload image |
| `docker pull` | Download image |
| `docker rmi` | Remove local image |
| `git status` | Check Git changes |
| `git add` | Stage files |
| `git commit` | Save changes |
| `git push` | Upload commits to GitHub |

## 11. Key Learnings

- Docker Hub is a container image registry.
- Docker images need correct repository names and tags.
- PAT with Read & Write permission is required to push.
- `docker push` uploads images.
- `docker pull` downloads images.
- Docker Compose can use images published on Docker Hub.
- README documents project setup and usage.
- GitHub stores and tracks project source code.

