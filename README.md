# Flask + Celery + Redis Queue/Worker System

## Project Overview

This project demonstrates a simple asynchronous Queue/Worker system using Flask, Celery, and Redis.
It allows you to submit tasks to a queue via an HTTP API, process them in the background with Celery workers, and check the status of tasks.

---

## Features

- Submit a long-running task via a REST API endpoint.
- Tasks are queued in Redis.
- Celery worker processes tasks asynchronously.
- Check task progress or final result using the task ID.
- Fully containerized with Docker and Docker Compose.

---

## Project Structure

queue-worker/
├── api/
│   ├── app.py          # Flask API endpoints
│   ├── tasks.py        # Celery task definitions
│   ├── celery_app.py   # Celery instance configuration
│   ├── requirements.txt
│   └── Dockerfile
└── docker-compose.yml  # Service orchestration

---

## What the Application Does

1. POST /task – Submit a new task:
   - Example: {"duration":5}
   - Returns a task_id.
2. GET /task/<task_id> – Check status of a submitted task:
   - Returns state: PENDING, PROGRESS, SUCCESS
   - Returns result once task is complete: {"message": "Task completed in 5s"}

The task simulates a long-running operation by sleeping for duration seconds, updating progress every second.

---

## Technologies Used

- Flask – lightweight Python web API framework.
- Celery – distributed task queue for background processing.
- Redis – message broker and result backend for Celery.
- Docker – containerization of API, worker, and Redis.
- Docker Compose – multi-container orchestration.

---

## Docker / Compose Setup

1. Build and run the stack:

docker compose up --build

2. Services started:
- api → Flask API (port 5009)
- worker → Celery worker processing tasks
- redis → Redis message broker (port 6379)

3. Test endpoints:

# Submit a task
curl -X POST -H "Content-Type: application/json" -d '{"duration":5}' http://localhost:5009/task

# Check task status
curl http://localhost:5009/task/<task_id>

---

## What We Learned (DevOps Perspective)

- How to containerize a multi-service system (API, worker, broker) using Docker.
- How to orchestrate multiple containers with Docker Compose.
- How to set up service dependencies and environment variables for smooth communication between containers.
- How to configure a message broker (Redis) as a backend service in a containerized environment.
- How to monitor logs and service status to troubleshoot containerized applications.
- Understanding asynchronous task processing architecture and its implications for scalable DevOps deployments.

---

## Notes

- The Flask server is currently using the development server. For production, use a WSGI server like Gunicorn.
- Celery worker should not run as root in production — use a dedicated non-root user.
- This project demonstrates the core pattern used in many real-world systems like sending emails, processing reports, or handling heavy computation asynchronously.