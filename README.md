
# Python Docker API

A containerized REST API built using Python, FastAPI, and Docker.

## Project Overview

This project demonstrates how to develop a Python REST API and package it into a Docker container for consistent deployment.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Docker
- Linux (Ubuntu / WSL)

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Welcome message |
| `/health` | Application health check |
| `/about` | Project information |
| `/docs` | Interactive Swagger API documentation |

## Run Locally

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Open http://localhost:8000/docs

## Build Docker Image

```bash
docker build -t python-docker-api:v1 .
```

## Run Docker Container

```bash
docker run -d --name python-api-container -p 8000:8000 python-docker-api:v1
```

## Verify Container

```bash
docker ps
```

```bash
curl http://localhost:8000/health
```

## Stop and Remove Container

```bash
docker stop python-api-container
docker rm python-api-container
```

## Learning Objectives

- Build REST APIs using FastAPI.
- Understand Docker images and containers.
- Create and use Dockerfiles.
- Configure container port mapping.
- Run and troubleshoot containerized applications.

## Architecture

The following diagram illustrates how the client communicates with the containerized FastAPI application.

```mermaid
flowchart TD
    A["Client / Web Browser"] -->|"HTTP :8000"| B["Docker Host Port 8000"]
    B -->|"Port Mapping 8000:8000"| C["Docker Container"]
    C --> D["Uvicorn Server"]
    D --> E["FastAPI Application"]
    E --> F["REST API Endpoints"]
    F --> G["JSON Response"]

    H["Dockerfile"] -->|"Builds"| I["Docker Image"]
    I -->|"Runs as"| C
```

## Project Screenshots

### FastAPI Swagger Documentation
<!-- Add Swagger screenshot here -->

### Docker Container Running
<!-- Add Docker Desktop screenshot here -->
```## Project Screenshots

### FastAPI Swagger UI
![FastAPI Swagger UI](screenshots/fastapi-swagger-ui.png)

### Docker Container Running
![Docker Container Running](screenshots/docker-container-running.png)
