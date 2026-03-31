# Basic Docker Example

A simple Node.js application containerization example using Docker and Docker Compose.

## 🚀 Common Docker Commands

### 1. Build and Run (Standard Docker)
```bash
# Build the image from current directory
docker build -t my-node-app .

# Run the container (Mapping port 8080 host to 3000 container)
docker run -p 8080:3000 my-node-app

# List running containers
docker ps

# Stop a container
docker stop <container_id>

# Remove a container
docker rm <container_id>

# List all images
docker images
```

### 2. Using Docker Compose (Recommended)
```bash
# Build and start the services in detached mode
docker compose up -d --build

# View logs for the services
docker compose logs -f

# Stop and remove the containers/networks
docker compose down

# View status of services
docker compose ps
```

### 3. Cleaning Up
```bash
# Remove unused images, containers, networks, and volumes
docker system prune -a --volumes
```

## 🧪 Testing the App
Once the container is running (using standard Docker or Compose), you can visit it at:
[http://localhost:8080](http://localhost:8080)
