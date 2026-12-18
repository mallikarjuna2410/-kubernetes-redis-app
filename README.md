# Kubernetes + Redis Application

A containerized Flask web application deployed on Kubernetes with Redis for data storage, persistent volumes for data durability, and multiple Flask replicas for scalability and availability.

## Project Overview

This project demonstrates how to build, containerize, deploy, and manage a Flask application using Docker and Kubernetes.

Users can submit messages through REST APIs. Flask processes the requests, while Redis stores the messages.

Kubernetes manages the application containers, supports scaling, and automatically replaces failed Pods.

## Architecture

```text
                 USER
                   |
                   v
             Flask Service
              (NodePort)
                   |
          +--------+--------+
          |        |        |
       Flask    Flask    Flask
       Pod 1    Pod 2    Pod 3
          |        |        |
          +--------+--------+
                   |
                   v
              Redis Service
               (ClusterIP)
                   |
                   v
                Redis Pod
                   |
                   v
           Persistent Volume
                (1Gi)
```

## Technologies Used

- Python 3.10
- Flask
- Redis
- Docker
- Kubernetes
- YAML
- PowerShell
- Git and GitHub

## Project Features

- REST API development using Flask.
- Redis integration for message storage.
- Docker image creation and containerization.
- Kubernetes Deployment and Service configuration.
- Three Flask replicas for application availability.
- Redis ClusterIP Service for internal communication.
- Persistent Volume Claim (PVC) for Redis storage.
- Readiness and liveness probes.
- Kubernetes self-healing through automatic Pod replacement.
- Application health monitoring through an API endpoint.

## Project Structure

```text
kubernetes-redis-app/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── k8s/
│   ├── flask-deployment.yaml
│   ├── flask-service.yaml
│   ├── redis-deployment.yaml
│   ├── redis-service.yaml
│   └── redis-pvc.yaml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Application API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome page |
| GET | `/health` | Application and Redis health check |
| POST | `/messages` | Store a message in Redis |
| GET | `/messages` | Retrieve stored messages |

### Example: Add a Message

```json
{
  "message": "Hello from Kubernetes!"
}
```

Send a POST request to:

```text
/messages
```

### Example: Health Check

```text
/health
```

Expected response:

```json
{
  "status": "healthy",
  "redis": "connected"
}
```

## Run the Project Using Docker

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd kubernetes-redis-app
```

### 2. Build Docker image

```bash
docker build -t flask-redis-app:v1 .
```

### 3. Run Redis

```bash
docker run -d --name redis-server redis:7-alpine
```

### 4. Create Docker network

```bash
docker network create flask-redis-network
docker network connect flask-redis-network redis-server
```

### 5. Run Flask application

```bash
docker run -d --name flask-app --network flask-redis-network -p 5000:5000 -e REDIS_HOST=redis-server flask-redis-app:v1
```

Open:

```text
http://localhost:5000
```

## Deploy Using Kubernetes

Make sure Docker Desktop Kubernetes is running.

### 1. Create Redis Persistent Volume Claim

```bash
kubectl apply -f k8s/redis-pvc.yaml
```

### 2. Deploy Redis

```bash
kubectl apply -f k8s/redis-deployment.yaml
kubectl apply -f k8s/redis-service.yaml
```

### 3. Deploy Flask

```bash
kubectl apply -f k8s/flask-deployment.yaml
kubectl apply -f k8s/flask-service.yaml
```

### 4. Verify deployments

```bash
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get pvc
```

### 5. Access the application

```bash
kubectl port-forward service/flask-service 5001:5000
```

Open:

```text
http://localhost:5001
```

## Scaling

Scale Flask application replicas:

```bash
kubectl scale deployment flask-deployment --replicas=3
```

Verify:

```bash
kubectl get deployments
```

## Self-Healing Test

Delete one Flask Pod:

```bash
kubectl delete pod POD_NAME
```

Kubernetes automatically creates a replacement Pod to maintain the desired replica count.

Check:

```bash
kubectl get pods
```

## Redis Persistent Storage Test

Delete the Redis Pod:

```bash
kubectl delete pod -l app=redis